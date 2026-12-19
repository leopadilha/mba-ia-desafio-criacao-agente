"""Ciclo de vida das conversas: cria, lê e continua sessões persistidas."""

import asyncio
from typing import Any
from weakref import WeakValueDictionary

from google.adk.apps import App
from google.adk.runners import Runner
from google.adk.sessions import BaseSessionService, Session
from google.genai import types

CHAVE_APARTAMENTO = "apartamento"

# O id da sessão já é único e é só ele que chega pela API. O apartamento fica no
# state da sessão, gravado uma única vez na criação.
USUARIO = "morador"


class SessaoNaoEncontrada(Exception):
    pass


class Conversas:
    def __init__(self, app: App, sessoes: BaseSessionService):
        self._app = app
        self._sessoes = sessoes
        self._runner = Runner(app=app, session_service=sessoes)
        self._travas: WeakValueDictionary[str, asyncio.Lock] = WeakValueDictionary()

    async def criar(self, apartamento: str) -> str:
        sessao = await self._sessoes.create_session(
            app_name=self._app.name,
            user_id=USUARIO,
            state={CHAVE_APARTAMENTO: apartamento},
        )
        return sessao.id

    async def eventos(self, session_id: str) -> list[dict[str, Any]]:
        sessao = await self._obter(session_id)
        return [e.model_dump(mode="json", exclude_none=True) for e in sessao.events]

    async def enviar(self, session_id: str, texto: str) -> str:
        """Envia a mensagem do morador e devolve o texto da resposta."""
        await self._obter(session_id)
        mensagem = types.Content(role="user", parts=[types.Part(text=texto)])
        partes: list[str] = []
        # O ADK recusa duas execuções simultâneas na mesma sessão; aqui elas esperam.
        async with self._trava(session_id):
            async for evento in self._runner.run_async(
                user_id=USUARIO, session_id=session_id, new_message=mensagem
            ):
                if evento.is_final_response() and evento.content:
                    partes += [
                        p.text
                        for p in evento.content.parts or []
                        if p.text and not p.thought
                    ]
        return "".join(partes)

    async def fechar(self) -> None:
        await self._runner.close()

    async def _obter(self, session_id: str) -> Session:
        sessao = await self._sessoes.get_session(
            app_name=self._app.name, user_id=USUARIO, session_id=session_id
        )
        if sessao is None:
            raise SessaoNaoEncontrada(session_id)
        return sessao

    def _trava(self, session_id: str) -> asyncio.Lock:
        return self._travas.setdefault(session_id, asyncio.Lock())
