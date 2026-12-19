# Spec 03 — Tools vinculadas ao apartamento da sessão

## Objetivo

Implementar todas as leituras e gravações como tools que derivam o apartamento da sessão.

## Tools mínimas

- consultar reservas do apartamento da sessão;
- consultar disponibilidade de área/data sem revelar outras reservas;
- cancelar reserva própria por área/data;
- preparar reserva própria;
- preparar autorização de visitante;
- listar visitantes próprios;
- consultar capítulos pertinentes do regulamento.

## Regras

- Nenhuma tool pública aceita `apartamento` escolhido pelo modelo.
- O adapter recebe `session_id` ou contexto da sessão e busca o apartamento no state validado.
- Consultas de ocupação retornam apenas livre/ocupada.
- Cancelamento localiza apenas reservas do apartamento da sessão.
- Nenhum resultado pode incluir código ou nome de visitante de outro apartamento.

## Critérios de aceite

- Uma sessão do 101 não consegue ver dados do 302 mesmo pedindo isso por texto.
- Cancelamento solicita somente reserva própria.
- Ocupação não revela reserva ou código da unidade ocupante.
- Verificações administrativas podem ler diretamente os dados armazenados, sem passar pelo modelo.
