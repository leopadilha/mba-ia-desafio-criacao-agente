"""Configuração lida do ambiente e do arquivo .env."""

import os
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

from dotenv import load_dotenv

RAIZ = Path(__file__).resolve().parent.parent
PASTA_DADOS = RAIZ / "dados"
MODELO_PADRAO = "gemini-flash-latest"


@dataclass(frozen=True)
class Config:
    modelo: str
    pasta_banco: Path


@lru_cache
def obter_config() -> Config:
    # Também deixa GOOGLE_API_KEY no ambiente, de onde o ADK a lê.
    # Variáveis já definidas no ambiente têm prioridade sobre o .env.
    load_dotenv(RAIZ / ".env")
    # "or" porque o .env.example copiado deixa as variáveis opcionais vazias.
    # Caminho relativo vale a partir da raiz, não de onde o comando foi rodado.
    return Config(
        modelo=os.getenv("AURORA_MODELO") or MODELO_PADRAO,
        pasta_banco=RAIZ / (os.getenv("AURORA_PASTA_BANCO") or "var"),
    )
