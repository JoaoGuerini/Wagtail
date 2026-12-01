# ADR-002 · Pagamento combinado fora da plataforma

Fábrica de Software I · Milestone 2 · Decisões

**Status:** Em revisão: o protótipo da M3 desenha o pagamento pela plataforma (P1)  
**Rastreabilidade:** RF-54 a RF-61, RNF-06, UC-09 a UC-11, P1

## Contexto

RF-54 a RF-61 e RNF-06 pedem pagamento, repasse, estorno, cobrança extra e histórico financeiro pela plataforma. Isso traz exigências de segurança de cartão e de intermediação financeira que não cabem no escopo da disciplina.

## Decisão

O pagamento é combinado direto no chat entre tutor e cuidador. O banco v5 não tem tabelas de pagamento; `service_fee_changes` e `extra_charges`, que existiam na Milestone 2, foram removidas. O valor combinado fica em `services.total_amount_cents`.

## Consequências

* O protótipo da M3 (página ML3 - FLUXO, seções 06 a 08) voltou a desenhar o pagamento pela plataforma: cartão e Pix, valor retido até a conclusão, repasse, estorno, cobrança extra, disputa e histórico financeiro. Protótipo e banco discordam.
* UC-09, UC-10 e UC-11 têm fluxo e telas no protótipo, mas nenhuma tabela no banco v5.
* É preciso decidir com o cliente entre criar as tabelas de pagamento no banco ou retirar as telas e os RF de pagamento.
