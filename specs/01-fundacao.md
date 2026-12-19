# Spec 01 — Fundação do projeto

## Objetivo

Criar a base executável em Python/FastAPI sem alterar os dados fornecidos.

## Arquivos esperados

- `pyproject.toml`
- `uv.lock`
- `.env.example`
- `app/main.py`
- `app/config.py`
- `app/models.py` opcional

## Tarefas

1. Inicializar projeto Python 3.12+ com uv.
2. Fixar Google ADK em versão exata >= 2.2.0 da série 2.
3. Criar aplicação FastAPI com estrutura de configuração por variáveis de ambiente.
4. Definir `.env.example` para a chave Google, modelo e caminho do banco, sem valores reais.
5. Adicionar comando de execução documentável em `uv run uvicorn app.main:app --host 0.0.0.0 --port 8000` ou equivalente.
6. Criar carregadores somente leitura dos JSON e do Markdown iniciais.

## Critérios de aceite

- `uv sync` funciona em clone limpo.
- A aplicação inicia em `localhost:8000`.
- O `.env` não é versionado e nenhum segredo aparece no repositório.
- Os arquivos em `dados/` permanecem byte a byte iguais ao baseline.
