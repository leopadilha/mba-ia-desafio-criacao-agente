# Spec 08 — Contrato, restauração e entrega

## Objetivo

Fechar todas as rotas HTTP, scripts operacionais e documentação final.

## Tarefas

1. Implementar exatamente:
   - `POST /sessoes`
   - `POST /sessoes/{session_id}/mensagens`
   - `POST /sessoes/{session_id}/confirmacoes`
   - `GET /sessoes/{session_id}/eventos`
   - `GET /apartamentos/{apartamento}/reservas`
   - `GET /apartamentos/{apartamento}/visitantes`
2. Garantir JSON, campos e códigos HTTP do contrato.
3. Criar comando de restauração que reconstrói reservas e visitantes a partir dos JSON, sem alterar os arquivos fonte.
4. Criar comando de subida da API.
5. Substituir o README atual pelas três seções exigidas: Arquitetura, Garantias e Como rodar.
6. Na seção Garantias, apontar cada garantia para arquivo, função/trecho e explicação da garantia crítica.
7. Validar os fluxos principais em testes ou scripts reproduzíveis.

## Critérios de aceite

- Todas as rotas usam status 200/201/404/409 conforme o contrato.
- Restauração devolve dados iniciais de reservas e visitantes.
- Reinstalação limpa com `uv sync` não exige serviço externo externo.
- README permite subir e restaurar o projeto com comandos claros.
- Nenhuma chave aparece no repositório.
