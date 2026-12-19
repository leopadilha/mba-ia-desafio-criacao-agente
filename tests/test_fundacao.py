import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from app import config, dados_iniciais
from app.main import app


@pytest.fixture(autouse=True)
def config_isolada(monkeypatch):
    """Ignora o .env de quem roda os testes e o cache entre eles."""
    monkeypatch.setattr(config, "load_dotenv", lambda *_: False)
    monkeypatch.delenv("AURORA_MODELO", raising=False)
    monkeypatch.delenv("AURORA_PASTA_BANCO", raising=False)
    config.obter_config.cache_clear()
    yield
    config.obter_config.cache_clear()


def test_aplicacao_inicia():
    with TestClient(app) as cliente:
        assert cliente.get("/openapi.json").status_code == 200


def test_variaveis_vazias_usam_o_padrao(monkeypatch):
    monkeypatch.setenv("AURORA_MODELO", "")
    monkeypatch.setenv("AURORA_PASTA_BANCO", "")
    atual = config.obter_config()
    assert atual.modelo == config.MODELO_PADRAO
    assert atual.pasta_banco == config.RAIZ / "var"


def test_variaveis_preenchidas_tem_prioridade(monkeypatch, tmp_path):
    monkeypatch.setenv("AURORA_MODELO", "outro-modelo")
    monkeypatch.setenv("AURORA_PASTA_BANCO", str(tmp_path))
    assert config.obter_config() == config.Config("outro-modelo", tmp_path)


@pytest.mark.parametrize(
    ("ler", "arquivo"),
    [
        (dados_iniciais.ler_apartamentos, "apartamentos.json"),
        (dados_iniciais.ler_areas, "areas.json"),
        (dados_iniciais.ler_reservas, "reservas.json"),
        (dados_iniciais.ler_visitantes, "visitantes.json"),
    ],
)
def test_json_lido_sem_perda(ler, arquivo):
    original = json.loads((config.PASTA_DADOS / arquivo).read_text(encoding="utf-8"))
    assert [item.model_dump(mode="json") for item in ler()] == original


def test_regulamento_lido_com_acentos():
    assert "## Capítulo IV: Piscina" in dados_iniciais.ler_regulamento()


def test_dado_invalido_e_recusado(tmp_path: Path):
    (tmp_path / "reservas.json").write_text(
        '[{"codigo": "X", "apartamento": "101", "area": "quadra", "data": "ontem"}]',
        encoding="utf-8",
    )
    with pytest.raises(ValidationError):
        dados_iniciais.ler_reservas(tmp_path)
