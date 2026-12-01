# ADR-004 · Aceites e logs de acesso imutáveis por trigger

Fábrica de Software I · Milestone 3 (banco v5) · Decisões

**Status:** Aceita  
**Rastreabilidade:** RN02, RF-40, RF-53, RNF-05, US-131

## Contexto

O aceite do termo é a prova de que as duas partes concordaram com as responsabilidades do serviço (RN02). O log de acesso ao endereço é exigido pela LGPD para mostrar quem viu dados sensíveis (US-131).

## Decisão

Seis triggers impedem UPDATE e DELETE em `service_term_acceptances`, `user_term_acceptances` e `address_access_logs`. Outros dois garantem que cada aceite aponte para o tipo certo de termo.

## Consequências

* Correções viram um novo registro, nunca uma edição.
* A regra vale mesmo se a aplicação falhar.
