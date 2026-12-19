"""Composição dos agentes do ADK."""

from google.adk.agents import LlmAgent
from google.adk.apps import App
from google.adk.models import BaseLlm

NOME_APP = "residencial_aurora"

# Provisório: especialistas e tools entram nas specs 03 a 06.
INSTRUCAO = """\
Você é o assistente virtual do condomínio Residencial Aurora. Responda em português.
Você ainda não consegue consultar nem alterar reservas e visitantes, nem consultar o
regulamento. Se pedirem isso, diga que o recurso ainda não está disponível. Nunca
invente dados nem afirme que executou uma ação."""


def criar_app(modelo: str | BaseLlm) -> App:
    principal = LlmAgent(name="assistente", model=modelo, instruction=INSTRUCAO)
    return App(name=NOME_APP, root_agent=principal)
