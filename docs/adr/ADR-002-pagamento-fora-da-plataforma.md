# ADR-002 · Pagamento combinado fora da plataforma

Fábrica de Software I · Milestone 2 · Decisões

**Status:** Aceita (slides da Milestone 2) · RF de pagamento aguardam retirada formal (P1)  
**Rastreabilidade:** RF-54 a RF-61, RNF-06, UC-09 a UC-11, P1

## Contexto

RF-54 a RF-61 e RNF-06 pedem pagamento, repasse, estorno, cobrança extra e histórico financeiro pela plataforma. Isso traz exigências de segurança de cartão e de intermediação financeira que não cabem no escopo da disciplina.

## Decisão

O pagamento é combinado direto no chat entre tutor e cuidador. O banco v5 não tem tabelas de pagamento; `service_fee_changes` e `extra_charges`, que existiam na Milestone 2, foram removidas. O valor combinado fica em `services.total_amount_cents`.

## Consequências

* UC-09, UC-10 e UC-11 ficam sem especificação detalhada e marcados como fora do banco v5.
* As telas de pagamento desenhadas na M2 (PT-04 em parte e PT-08) ficam como referência.
* Os RF de pagamento precisam ser retirados ou marcados como fora do escopo com o cliente.
