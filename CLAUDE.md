# Instruções do projeto — Residencial Aurora

## Objetivo

Implementar uma API Python com Google ADK para assistência residencial, seguindo integralmente o contrato e as cinco garantias descritas em `README.md`.

## Regras obrigatórias

- Trabalhar em specs pequenas. Antes de implementar uma spec, ler `specs/README.md` e a spec correspondente.
- Não alterar arquivos de `dados/`. Eles são entrada inicial e devem permanecer idênticos ao repositório base.
- Python >= 3.12, gerenciado por uv. Versionar `pyproject.toml` e `uv.lock`.
- Fixar uma versão exata de Google ADK na série 2, igual ou superior a 2.2.0.
- Não versionar chaves ou `.env`. Versionar `.env.example` sem valores reais.
- O apartamento da sessão é autenticado. O modelo não pode fornecer ou alterar esse apartamento.
- Nenhuma ação com cobrança ou acesso pode executar sem confirmação pela rota dedicada.
- Reservas devem ser criadas de forma atomicamente exclusiva por área e data.
- Sessões e dados devem sobreviver ao reinício da API.
- O regulamento deve ser consultado por tool/recuperação e trechos não relacionados não podem entrar nos eventos da sessão.
- Validar o código com testes/simulações dos fluxos antes de declarar uma spec concluída. Usar a skill `validar-garantias`.
- Fazer um commit pequeno ao concluir cada spec, em branch separada da `main`.

## Organização sugerida

- `app/` — API, configuração e composição dos agentes.
- `app/tools/` — tools de reservas, visitantes, agenda e regulamento.
- `app/domain/` — validações e regras de negócio independentes do modelo.
- `app/storage/` — persistência SQLite e restauração.
- `tests/` — testes das garantias e do contrato HTTP.
- `specs/` — plano de implementação dividido por entregas pequenas.

A organização pode mudar, mas o README final deve apontar os arquivos reais que implementam cada garantia.

## Ordem de implementação

1. Fundamentos e dados iniciais.
2. Persistência e ciclo de vida das sessões.
3. Tools verificadas pelo apartamento da sessão.
4. Confirmações no Runner/App.
5. Agentes especialistas e agente principal.
6. Consulta segmentada ao regulamento.
7. Concorrência e idempotência.
8. Contrato HTTP, restauração e documentação final.

## Critérios de conclusão

Uma spec só está concluída quando:

- seus critérios de aceite foram implementados;
- não introduziu regressão nas specs anteriores;
- há uma forma clara de validar o comportamento; e
- a seção final do README aponta os arquivos relevantes.
