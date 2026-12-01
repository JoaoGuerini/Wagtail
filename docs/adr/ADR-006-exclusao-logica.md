# ADR-006 · Exclusão lógica e arquivamento por data

Fábrica de Software I · Milestone 2 · Decisões

**Status:** Aceita  
**Rastreabilidade:** RF-12, RF-18, RF-19, RNF-05

## Contexto

Pets, endereços e contas são referenciados por serviços, avaliações e denúncias. Apagar a linha quebraria o histórico.

## Decisão

Remoção vira uma data: `deleted_at` em pets, endereços e usuários; `deceased_at` para o óbito do pet. Consultas do dia a dia filtram os registros excluídos (índices `(tutor_id, deleted_at)` e `(user_id, deleted_at)`).

## Consequências

* Histórico preservado.
* A exclusão de dados pessoais (LGPD) segue o fluxo de `data_deletion_requests`, com prazo e registro do que foi retido.
