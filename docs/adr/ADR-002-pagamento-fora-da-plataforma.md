# ADR-002 · Pagamento combinado fora da plataforma

Fábrica de Software I · Milestone 2 · Decisões

**Status:** Aceita · seguida pelo protótipo final (ML3 - FLUXO - SD) e pelo banco v5  
**Rastreabilidade:** RF-54 a RF-61, RNF-06, UC-09 a UC-11, P1

## Contexto

RF-54 a RF-61 e RNF-06 pedem pagamento, repasse, estorno, cobrança extra e histórico financeiro pela plataforma. Isso traz exigências de segurança de cartão e de intermediação financeira que não cabem no escopo da disciplina.

## Decisão

O pagamento é combinado direto no chat entre tutor e cuidador. O banco v5 não tem tabelas de pagamento; `service_fee_changes` e `extra_charges`, que existiam na Milestone 2, foram removidas. O valor combinado fica em `services.total_amount_cents`.

## Consequências

* UC-09, UC-10 e UC-11 saem do escopo da Fábrica de Software I.
* O protótipo final (página ML3 - FLUXO - SD) tira as telas de pagamento, repasse, estorno, cobrança extra, disputa e financeiro que existiam na página ML3 - FLUXO; as telas de confirmação mostram valores de referência e pedem para combinar o pagamento no chat.
* RF-54 a RF-61 e RNF-06 precisam ser marcados como fora do escopo no board e no PM Canvas, com o cliente.
