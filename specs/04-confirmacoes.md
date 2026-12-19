# Spec 04 — Confirmações server-side

## Objetivo

Criar pendências explícitas e um endpoint que aprova ou nega ações sem depender da conversa.

## Tarefas

1. Representar confirmação com `id`, `session_id`, `acao`, `detalhes`, status e payload seguro.
2. Criar pendência para áreas com taxa > 0 e para toda autorização de visitante.
3. Não criar pendência para quadra ou área com taxa zero.
4. Persistir pendências na sessão e listá-las em toda resposta relevante.
5. Implementar aprovação com execução exatamente uma vez.
6. Implementar negação sem mudança de dados.
7. Retornar 409 para id inexistente nesta sessão ou já respondido.
8. Garantir que texto como "já confirmei" não aprova nada.

## Contrato

- Resposta de mensagem lista todas as pendências da sessão.
- Resposta de confirmação usa o mesmo formato da rota de mensagens.
- `confirmado: true` executa; `false` cancela; nenhum outro estado muda dados.

## Critérios de aceite

- Área paga mostra confirmação antes da gravação.
- Área gratuita grava diretamente.
- Visitante mostra confirmação antes da gravação.
- Id já respondido recebe 409.
- Id de outra sessão recebe 409.
- Ação negada não altera reservas ou visitantes.
