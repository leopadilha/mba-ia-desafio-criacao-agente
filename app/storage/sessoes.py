"""Persistência das sessões do ADK em SQLite."""

from pathlib import Path

from google.adk.events import Event
from google.adk.sessions import Session
from google.adk.sessions.sqlite_session_service import SqliteSessionService

# Menor avanço que um float ainda representa com folga em horários atuais.
PASSO_SEGUNDOS = 1e-6


class ServicoSessoes(SqliteSessionService):
    """Serviço do ADK que também preserva a ordem de gravação dos eventos.

    O ADK lê os eventos por horário e desempata pelo id, que é aleatório. No
    Windows o relógio do Python 3.12 repete o mesmo valor por até 15 ms, então
    a resposta de uma tool poderia voltar do banco antes da própria chamada.
    """

    def __init__(self, arquivo: Path):
        arquivo.parent.mkdir(parents=True, exist_ok=True)
        super().__init__(str(arquivo))

    async def append_event(self, session: Session, event: Event) -> Event:
        if not event.partial and event.timestamp <= session.last_update_time:
            event.timestamp = session.last_update_time + PASSO_SEGUNDOS
        return await super().append_event(session, event)
