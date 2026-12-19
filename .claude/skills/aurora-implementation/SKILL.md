---
name: aurora-implementation
description: Workflow de implementação das specs pequenas do assistente Residencial Aurora. Use para implementar uma spec por vez e validar cada garantia.
---

# Skill — Implementação Aurora

## Antes de alterar código

1. Ler `CLAUDE.md` e `specs/README.md`.
2. Ler a spec selecionada e informar o escopo da entrega.
3. Identificar dependências já concluídas.
4. Não começar pela seguinte spec se houver critério da atual sem validação.

## Durante a implementação

- Preferir pequenas mudanças verificáveis.
- Separar domínio, storage, tools, agentes e API.
- Regra crítica deve existir em código, não apenas no prompt.
- Registrar toda decisão relevante em comentário curto ou README final.

## Depois de implementar

- Executar `uv sync` e os testes relevantes.
- Conferir se o endpoint e os dados mudaram conforme o contrato.
- Rechecar garantias afetadas, não apenas o happy path.
- Atualizar a spec com status ou observações reais, quando necessário.
- Atualizar a seção Garantias do README ao fechar a spec 08.

## Ordem de validação

1. Persistência e reinício.
2. Isolamento por apartamento.
3. Confirmação/negação e idempotência.
4. Exclusividade concorrente.
5. Consulta ao regulamento.
6. Contrato completo.
