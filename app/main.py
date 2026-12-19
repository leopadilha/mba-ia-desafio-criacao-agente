"""API do assistente do Residencial Aurora."""

import logging
import os
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from typing import Any

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from google.adk.models import BaseLlm
from google.genai.errors import APIError
from pydantic import BaseModel, Field

from app.agentes import criar_app
from app.config import obter_config
from app.conversas import Conversas, SessaoNaoEncontrada
from app.dados_iniciais import ler_apartamentos
from app.storage.sessoes import ServicoSessoes

logger = logging.getLogger("uvicorn.error")


class NovaSessao(BaseModel):
    apartamento: str


class SessaoCriada(BaseModel):
    session_id: str


class NovaMensagem(BaseModel):
    texto: str = Field(min_length=1)


class RespostaConversa(BaseModel):
    resposta: str
    # Nenhuma tool pede confirmação ainda; a lista é preenchida na spec 04.
    confirmacoes_pendentes: list[dict[str, Any]] = []


def criar_api(modelo: BaseLlm | None = None) -> FastAPI:
    """Monta a API. Os testes passam um modelo falso para não chamar o Gemini."""

    @asynccontextmanager
    async def ciclo_de_vida(api: FastAPI) -> AsyncIterator[None]:
        config = obter_config()
        conversas = Conversas(
            criar_app(modelo or config.modelo),
            ServicoSessoes(config.pasta_banco / "sessoes.db"),
        )
        api.state.conversas = conversas
        api.state.apartamentos = {a.numero for a in ler_apartamentos()}
        yield
        await conversas.fechar()

    api = FastAPI(title="Residencial Aurora", lifespan=ciclo_de_vida)

    @api.exception_handler(SessaoNaoEncontrada)
    async def sessao_nao_encontrada(request: Request, erro: SessaoNaoEncontrada):
        return JSONResponse({"detail": "Sessão não encontrada."}, status_code=404)

    @api.exception_handler(APIError)
    async def falha_no_gemini(request: Request, erro: APIError):
        logger.error("Falha no Gemini: %s", erro)
        return JSONResponse(
            {"detail": "O modelo não respondeu. Tente de novo em instantes."},
            status_code=502,
        )

    @api.post("/sessoes", status_code=201)
    async def criar_sessao(dados: NovaSessao, request: Request) -> SessaoCriada:
        if dados.apartamento not in request.app.state.apartamentos:
            raise HTTPException(422, "Apartamento não cadastrado.")
        conversas: Conversas = request.app.state.conversas
        return SessaoCriada(session_id=await conversas.criar(dados.apartamento))

    @api.get("/sessoes/{session_id}/eventos")
    async def listar_eventos(session_id: str, request: Request) -> list[dict[str, Any]]:
        conversas: Conversas = request.app.state.conversas
        return await conversas.eventos(session_id)

    @api.post("/sessoes/{session_id}/mensagens")
    async def enviar_mensagem(
        session_id: str, dados: NovaMensagem, request: Request
    ) -> RespostaConversa:
        conversas: Conversas = request.app.state.conversas
        if modelo is None and not os.getenv("GOOGLE_API_KEY"):
            await conversas.eventos(session_id)  # sessão inexistente continua 404
            raise HTTPException(503, "Defina GOOGLE_API_KEY no arquivo .env.")
        return RespostaConversa(resposta=await conversas.enviar(session_id, dados.texto))

    return api


app = criar_api()
