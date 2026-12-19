# Spec 07 — Exclusividade e idempotência de reservas

## Objetivo

Garantir que duas reservas simultâneas não possam ocupar a mesma área na mesma data.

## Tarefas

1. Persistir reservas em SQLite com restrição única de `(area, data)` para reservas ativas.
2. Executar conferência e gravação na transação de confirmação, não antes em uma tool isolada.
3. Gerar código novo sem colisão com reservas ativas ou canceladas.
4. Processar perda de disputa como resultado normal de negócio, não erro HTTP.
5. Tornar a execução da confirmação idempotente pelo próprio id de confirmação.
6. Remover a restrição efetiva ao cancelar a reserva e registrar o cancelamento sem reutilizar o código.

## Critérios de aceite

- Duas aprovações simultâneas produzem exatamente uma reserva ativa.
- Ambas as respostas HTTP são 200, sendo uma com sucesso e outra com recusa normal.
- Nenhuma reserva duplicada existe no banco.
- Reenviar confirmação aprovada continua 409 e não cria segunda reserva.
- Códigos criados não repetem qualquer código anterior ou cancelado.
