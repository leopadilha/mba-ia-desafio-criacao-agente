# Spec 02 — Persistência de sessões

## Objetivo

Persistir sessões, estado e eventos do ADK em SQLite ou outro armazenamento reinicializável.

## Tarefas

1. Implementar `POST /sessoes` com validação livre ou controlada do apartamento.
2. Armazenar o apartamento no state da sessão como dado de infraestrutura.
3. Integrar Runner/App ao serviço de sessão persistente do ADK.
4. Implementar `GET /sessoes/{session_id}/eventos`, retornando 404 para sessão inexistente.
5. Garantir que envio de mensagens e retomada usem exatamente a mesma sessão persistida.
6. Escolher formato estável dos eventos para que o reinício não altere o número ou conteúdo disponíveis.

## Critérios de aceite

- A sessão criada continua reconhecida após reiniciar a API.
- Os eventos anteriores permanecem disponíveis na mesma ordem.
- Sessão inexistente retorna 404.
- Mensagens novas após reinício aumentam o histórico sem perder eventos anteriores.

## Risco a resolver

Persistência não pode quebrar a retomada de confirmações. A combinação de App, agente que pediu confirmação e serviço de sessão precisa ser testada no SQLite, não apenas em memória.
