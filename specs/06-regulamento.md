# Spec 06 — Consulta segmentada do regulamento

## Objetivo

Responder dúvidas sem carregar o regulamento inteiro no contexto ou nos eventos.

## Tarefas

1. Identificar capítulos por tópicos: piscina, áreas comuns, portaria, visitantes, silêncio etc.
2. Implementar tool que recebe uma consulta curta e retorna somente o trecho necessário.
3. Evitar que o texto integral do regulamento seja enviado às instruções do principal.
4. Fazer o resultado da tool aparecer no evento como resposta da tool, mas apenas com o trecho relacionado.

## Estratégia mínima

- Dividir o Markdown por `## Capítulo` ou por artigo conforme necessário.
- Selecionar capítulo por índice determinístico ou recuperação semântica limitada.
- Formatar retorno curto, citando apenas artigos relevantes.

## Critérios de aceite

- Pergunta sobre horário da piscina aos domingos responde 20h.
- Eventos da sessão não contêm capítulos alheios à pergunta.
- O principal não recebe o texto do regulamento nas instruções.
