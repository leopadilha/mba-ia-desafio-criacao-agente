# Plano de implementação

Este diretório divide o desafio em entregas pequenas. A implementação deve seguir a ordem abaixo; nenhuma spec posterior deve depender de regras críticas feitas somente por instrução ao modelo.

| Spec | Entrega | Depende de |
|---|---|---|
| [01](01-fundacao.md) | Projeto uv, FastAPI, configuração e dados iniciais | — |
| [02](02-persistencia-sessoes.md) | SQLite, sessões persistentes e eventos do Runner | 01 |
| [03](03-tools-apartamento.md) | Tools de reserva, visitante e agenda vinculadas à sessão | 01, 02 |
| [04](04-confirmacoes.md) | Pendências, aprovação/negação e retomada de confirmação | 02, 03 |
| [05](05-agentes.md) | Agente principal e especialistas ADK | 02, 03, 04 |
| [06](06-regulamento.md) | Consulta segmentada ao regulamento sem vazamento de contexto | 03, 05 |
| [07](07-exclusividade.md) | Atomicidade, concorrência e código único de reserva | 03 |
| [08](08-api-restauracao-docs.md) | Contrato completo, restauração, README e validação final | Todas |

## Princípio de implementação

O modelo decide a intenção e escolhe tools. O código valida apartamento, disponibilidade, confirmação, exclusividade e persistência. Prompt, texto livre e resposta do usuário nunca são usados como autoridade para essas decisões.
