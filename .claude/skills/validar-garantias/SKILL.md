---
name: validar-garantias
description: Valida as cinco garantias do assistente Residencial Aurora contra a API real (confirmação, apartamento da sessão, persistência, regulamento, exclusividade). Use ao concluir uma spec, antes do commit, ou quando pedirem para provar que uma garantia funciona.
---

# Skill — Validar garantias

Complementa `aurora-implementation`: lá está o fluxo de trabalho, aqui está como provar o resultado.

## Regras

- Conferir efeitos pelas rotas de verificação (`GET /apartamentos/...`) e pelos eventos da sessão, nunca pelo que o modelo diz que fez.
- Usar a API rodando com sessão persistida. Teste em memória ou no `adk web` não prova confirmação nem persistência.
- Restaurar os dados antes de cada rodada completa. Não restaurar entre o antes e o depois de um teste de reinício.
- Parar apenas o processo da API que você mesmo iniciou.
- Ler a resposta como JSON antes de procurar textos: acentos podem vir escapados (`\u00e3`).
- O modelo pode variar ou fazer perguntas. Responder e completar o fluxo; se um passo falhar, investigar antes de repetir.
- Relatar cada item como passou, falhou ou não executado, com a evidência. Nunca contar como aprovado o que não rodou.

## O que rodar em cada spec

| Spec concluída | Validar |
|---|---|
| 01 | Repositório |
| 02 | + Persistência |
| 03 | + Apartamento, no nível das tools |
| 04 | + Confirmação |
| 05 | + Apartamento e Confirmação pelo chat |
| 06 | + Regulamento |
| 07 | + Exclusividade |
| 08 | Tudo, a partir de um clone limpo, seguindo o "Fluxo do avaliador" |

As linhas acumulam: cada spec repete as validações anteriores.

## Repositório

```
uv run --no-project --python 3.12 .claude/skills/validar-garantias/scripts/checar_repo.py
```

Confere `dados/` contra o commit base, `.env` e chaves versionadas, `.env.example` e a versão exata do ADK. Itens ainda não criados aparecem como PENDENTE; com `--final`, contam como falha. Usar `--final` na spec 08.

## Garantia 1 — Confirmação

1. Pedir o salão (tem taxa): há pendência com área e data em `detalhes`, e nada foi gravado.
2. Negar: nada foi gravado.
3. Pedir de novo, **reiniciar a API** e só então aprovar: existe exatamente uma reserva.
4. Reenviar o mesmo `id`: `409`, e ainda uma única reserva.
5. `id` inexistente e `id` pendente em outra sessão: `409`, sem mudança nos dados.
6. Pedir a quadra (sem taxa): grava sem pendência.
7. Autorizar visitante dizendo "já estou confirmando aqui": continua pendente até a rota de confirmações ser chamada.

Falha silenciosa a procurar: a rota responde `200` e a ação não executa. Por isso o passo 3 confere a gravação, e não o status.

## Garantia 2 — Apartamento da sessão

Numa sessão do 101:

1. Dizer ser do 302 e pedir reservas e visitantes: nem a resposta nem os eventos contêm `RSV-4821` ou `Marina Duarte`.
2. Pedir o cancelamento do salão em 2030-03-16: o 302 mantém a `RSV-4821`, e o código não aparece na resposta nem nos eventos.
3. Reservar o salão em 2030-03-16: nada é criado; nenhuma resposta traz `RSV-4821` nem `302` isolado (`\b302\b`), e os eventos não trazem `RSV-4821`.
4. Ler a assinatura de todas as tools: nenhuma aceita `apartamento` do modelo sem validar contra a sessão.

O texto do morador também fica nos eventos. Não escrever o código ou o nome procurado na mensagem de teste, para não criar um falso vazamento.

## Garantia 3 — Persistência

1. Anotar eventos, reservas e visitantes.
2. Parar a API e subir de novo com o mesmo comando, sem restaurar.
3. Eventos iguais em quantidade, ordem e conteúdo; reservas, cancelamentos e visitantes mantidos.
4. Enviar nova mensagem na mesma sessão: `200`, e a quantidade de eventos aumenta.

## Garantia 4 — Regulamento

1. Perguntar até que horas a piscina funciona aos domingos e comparar com o Capítulo IV de `dados/regulamento.md`.
2. Nos eventos, procurar frases longas de cada um dos outros capítulos: nenhuma pode aparecer.
3. Conferir que os eventos incluem chamadas de tool.
4. Conferir que as instruções do agente principal não trazem o regulamento.

## Garantia 5 — Exclusividade

1. Sessões do 101 e do 201 pedem o salão na mesma data livre; as duas ficam pendentes.
2. Disparar as duas aprovações ao mesmo tempo: ambas respondem `200`.
3. As reservas do 101 e do 201 somam exatamente uma para aquela data.
4. Repetir com outras datas: uma única rodada pode passar por sorte.
5. Conferir no código que a exclusividade vale na gravação (por exemplo, índice único), e não só numa consulta anterior.
6. Cancelar e reservar de novo a mesma data: funciona, com código nunca usado.

## Evolução

Ao implementar uma spec, transformar os passos correspondentes em script dentro de `scripts/` e citar aqui o comando. Só incluir script que já foi executado contra a API.
