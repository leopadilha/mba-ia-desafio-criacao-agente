from collections.abc import AsyncGenerator

import pytest
from google.adk.models import BaseLlm, LlmRequest, LlmResponse
from google.genai import types

from app import config


class ModeloFalso(BaseLlm):
    """Devolve as respostas do roteiro, em ordem; depois dele, sempre "ok"."""

    model: str = "falso"
    roteiro: list[types.Part] = []

    async def generate_content_async(
        self, llm_request: LlmRequest, stream: bool = False
    ) -> AsyncGenerator[LlmResponse, None]:
        parte = self.roteiro.pop(0) if self.roteiro else types.Part(text="ok")
        yield LlmResponse(content=types.Content(role="model", parts=[parte]))


@pytest.fixture(autouse=True)
def config_isolada(monkeypatch, tmp_path):
    """Ignora o .env de quem roda os testes e grava os bancos em pasta temporária."""
    monkeypatch.setattr(config, "load_dotenv", lambda *_: False)
    monkeypatch.delenv("GOOGLE_API_KEY", raising=False)
    monkeypatch.delenv("AURORA_MODELO", raising=False)
    monkeypatch.setenv("AURORA_PASTA_BANCO", str(tmp_path / "banco"))
    config.obter_config.cache_clear()
    yield
    config.obter_config.cache_clear()
