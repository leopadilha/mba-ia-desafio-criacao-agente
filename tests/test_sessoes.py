import asyncio
from concurrent.futures import ThreadPoolExecutor

from conftest import ModeloFalso
from fastapi.testclient import TestClient
from google.adk.agents import LlmAgent
from google.adk.apps import App
from google.adk.events import Event
from google.adk.runners import Runner
from google.adk.tools import FunctionTool
from google.genai import types
from google.genai.errors import ServerError

from app.agentes import NOME_APP
from app.conversas import USUARIO
from app.main import criar_api
from app.storage.sessoes import ServicoSessoes


def subir():
    """Cada chamada é uma API nova sobre o mesmo banco, como em um reinício."""
    return TestClient(criar_api(ModeloFalso()))


def criar_sessao(api, apartamento="101"):
    resposta = api.post("/sessoes", json={"apartamento": apartamento})
    assert resposta.status_code == 201
    assert list(resposta.json()) == ["session_id"]
    return resposta.json()["session_id"]


def test_apartamento_fica_no_state_da_sessao(tmp_path):
    with subir() as api:
        sid = criar_sessao(api, "302")
    sessao = asyncio.run(
        ServicoSessoes(tmp_path / "banco" / "sessoes.db").get_session(
            app_name=NOME_APP, user_id=USUARIO, session_id=sid
        )
    )
    assert sessao.state == {"apartamento": "302"}


def test_apartamento_desconhecido_e_recusado():
    with subir() as api:
        assert api.post("/sessoes", json={"apartamento": "999"}).status_code == 422


def test_sessao_inexistente_devolve_404():
    for api_nova in (subir(), TestClient(criar_api())):
        with api_nova as api:
            assert api.get("/sessoes/nada/eventos").status_code == 404
            envio = api.post("/sessoes/nada/mensagens", json={"texto": "oi"})
            assert envio.status_code == 404


def test_conversa_continua_depois_do_reinicio():
    with subir() as api:
        sid = criar_sessao(api)
        assert api.get(f"/sessoes/{sid}/eventos").json() == []
        envio = api.post(f"/sessoes/{sid}/mensagens", json={"texto": "Olá, açaí"})
        assert envio.status_code == 200
        assert envio.json() == {"resposta": "ok", "confirmacoes_pendentes": []}
        antes = api.get(f"/sessoes/{sid}/eventos").json()
    assert [e["author"] for e in antes] == ["user", "assistente"]
    assert antes[0]["content"]["parts"][0]["text"] == "Olá, açaí"

    with subir() as api:
        assert api.get(f"/sessoes/{sid}/eventos").json() == antes
        api.post(f"/sessoes/{sid}/mensagens", json={"texto": "de novo"})
        depois = api.get(f"/sessoes/{sid}/eventos").json()
    assert depois[: len(antes)] == antes
    assert len(depois) == len(antes) + 2


def test_mensagens_simultaneas_na_mesma_sessao():
    with subir() as api, ThreadPoolExecutor(5) as executor:
        sid = criar_sessao(api)
        envios = executor.map(
            lambda n: api.post(f"/sessoes/{sid}/mensagens", json={"texto": str(n)}),
            range(5),
        )
        assert [e.status_code for e in envios] == [200] * 5
        autores = [e["author"] for e in api.get(f"/sessoes/{sid}/eventos").json()]
    assert autores == ["user", "assistente"] * 5


def test_sem_chave_avisa_em_vez_de_quebrar():
    with TestClient(criar_api()) as api:
        sid = criar_sessao(api)
        envio = api.post(f"/sessoes/{sid}/mensagens", json={"texto": "oi"})
        assert envio.status_code == 503
        assert "GOOGLE_API_KEY" in envio.json()["detail"]


def test_falha_do_gemini_devolve_502():
    class ModeloForaDoAr(ModeloFalso):
        async def generate_content_async(self, llm_request, stream=False):
            raise ServerError(503, {"error": {"message": "sobrecarga"}})
            yield

    with TestClient(criar_api(ModeloForaDoAr())) as api:
        sid = criar_sessao(api)
        envio = api.post(f"/sessoes/{sid}/mensagens", json={"texto": "oi"})
        assert envio.status_code == 502


def test_eventos_no_mesmo_instante_mantem_a_ordem(tmp_path):
    async def cenario():
        servico = ServicoSessoes(tmp_path / "ordem.db")
        sessao = await servico.create_session(app_name="a", user_id="u")
        instante = sessao.last_update_time
        # Ids decrescentes: o desempate do ADK devolveria a ordem invertida.
        ids = ["e", "d", "c", "b", "a"]
        for id_ in ids:
            evento = Event(id=id_, author="user", invocation_id="i", timestamp=instante)
            await servico.append_event(sessao, evento)
        lida = await ServicoSessoes(tmp_path / "ordem.db").get_session(
            app_name="a", user_id="u", session_id=sessao.id
        )
        assert [e.id for e in lida.events] == ids

    asyncio.run(cenario())


def test_confirmacao_do_adk_e_retomada_depois_do_reinicio(tmp_path):
    """Risco da spec 02: em SQLite, a aprovação precisa mesmo executar a tool."""
    execucoes = []

    def liberar(nome: str) -> str:
        execucoes.append(nome)
        return "liberado"

    async def rodar(sid, mensagem, roteiro):
        agente = LlmAgent(
            name="assistente",
            model=ModeloFalso(roteiro=roteiro),
            tools=[FunctionTool(liberar, require_confirmation=True)],
        )
        servico = ServicoSessoes(tmp_path / "confirmacao.db")
        if sid is None:
            sid = (await servico.create_session(app_name="t", user_id="u")).id
        runner = Runner(app=App(name="t", root_agent=agente), session_service=servico)
        conteudo = types.Content(role="user", parts=[mensagem])
        eventos = [
            e
            async for e in runner.run_async(
                user_id="u", session_id=sid, new_message=conteudo
            )
        ]
        return sid, eventos

    chamada = types.Part.from_function_call(name="liberar", args={"nome": "Joana"})
    sid, eventos = asyncio.run(rodar(None, types.Part(text="libera"), [chamada]))
    pedidos = [
        c
        for e in eventos
        for c in e.get_function_calls()
        if c.name == "adk_request_confirmation"
    ]
    assert len(pedidos) == 1
    assert execucoes == []

    aprovacao = types.Part(
        function_response=types.FunctionResponse(
            id=pedidos[0].id, name=pedidos[0].name, response={"confirmed": True}
        )
    )
    asyncio.run(rodar(sid, aprovacao, []))
    assert execucoes == ["Joana"]
