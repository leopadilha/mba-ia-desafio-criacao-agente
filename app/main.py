"""Aplicação FastAPI do assistente do Residencial Aurora."""

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.config import obter_config


@asynccontextmanager
async def ciclo_de_vida(app: FastAPI) -> AsyncIterator[None]:
    app.state.config = obter_config()
    yield


app = FastAPI(title="Residencial Aurora", lifespan=ciclo_de_vida)
