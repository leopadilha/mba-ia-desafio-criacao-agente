# Spec 05 — Arquitetura de agentes

## Objetivo

Criar um agente principal e pelo menos dois especialistas usando Google ADK.

## Composição mínima sugerida

- Agente principal: interpreta intenção geral e roteia para especialistas.
- Especialista de reservas: consulta disponibilidade, cancela reservas próprias e prepara reservas.
- Especialista de visitantes: consulta e prepara autorizações do apartamento da sessão.
- Especialista de regulamento: recupera apenas o capítulo solicitado e responde com base nele.

## Regras

- Cada especialista recebe apenas tools necessárias à sua responsabilidade.
- Tools críticas não dependem de texto livre para apartamento ou confirmação.
- O agente principal não contém o conteúdo de `dados/regulamento.md` nas instruções.
- A topologia e o mecanismo de transferência devem permitir a retomada correta das confirmações no agente que criou a pendência.

## Critérios de aceite

- O repositório contém um agente principal e pelo menos dois agentes especializados.
- Reservas e visitantes são executados por tools especializadas.
- O README final explica a responsabilidade e o acionamento de cada agente.
- Chamadas de tool aparecem nos eventos da sessão.
