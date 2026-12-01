# ADR 0001: Remoção do processamento de pagamentos dentro do aplicativo

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · Decisões de Arquitetura.

| Campo | Valor |
|---|---|
| Status | Aceita |
| Data da decisão | 2026-10 / 2026-11 (consolidação M2 → M3) |
| Data do registro | 2026-12-01 |
| Decisor | Equipe Wagtail e Cliente (Matheus) |

## Contexto

O backlog inicial do Milestone 1 incluía um épico completo de processamento financeiro dentro do aplicativo (`RF-54` a `RF-61`: forma de pagamento, cobrança, repasse ao cuidador, comprovante, estorno, cobrança extra, histórico financeiro e dados de recebimento), além de 9 tabelas financeiras na versão `v2` do banco de dados.

A integração de gateway de pagamento, retenção/repasse e conciliação de estornos introduz alta complexidade regulatória, tributária e técnica, desviando o foco da entrega principal da Fábrica de Software I (cadastro de pets, compatibilidade, chat, termos e confiança local).

## Decisão

Remover integralmente o processamento financeiro dentro do aplicativo, adotando o acerto direto entre tutor e cuidador pelo chat interno (`RN-03`):

* O cuidador continua cadastrando o **valor de referência** em `caregiver_services` (`price_cents`, `price_unit`).
* A solicitação (`services`) continua calculando e exibindo o valor estimado (`unit_price_cents`, `units`, `total_amount_cents`) apenas como referência transparente para ambas as partes.
* Após o aceite bilateral dos termos (`confirmed`), o aplicativo orienta combinar o pagamento diretamente no chat (`SV08t` / `SV08c`).

## Alternativas consideradas

| Alternativa | Situação e motivo |
|---|---|
| Manter gateway/checkout e repasse no app (`RF-54`–`RF-61`) | Rejeitada: aumentava escopo, risco regulatório e complexidade sem necessidade imediata para validar o fluxo local em Vilhena. |
| Combinar pagamento no chat exibindo apenas valor de referência | Adotada: simplifica o ciclo do serviço para 5 fases e concentra o produto em segurança, compatibilidade e termos. |

## Consequências

* **Positivas:** redução de 67 para 53 requisitos ativos; esquema físico enxuto e coerente (`54 tabelas` sem tabelas financeiras); redução de atrito e riscos técnicos na fase de prototipação/modelagem.
* **Negativas / Pendências:** os diagramas EER visuais exportados na M2 (`img/modelo_logico_bd.png` e `img/banco/er_servico_chat.png`) ainda retratam as duas tabelas transitórias `extra_charges` e `service_fee_changes` (56 tabelas) e precisam de reexportação visual (`L-02`).

## Evidências no repositório

* Página consolidada no Figma sem pagamentos: `ML3 - FLUXO - SD` (159 telas) — [04-prototipo/README.md](../04-prototipo/README.md).
* Exclusão das tabelas financeiras em [06-banco-de-dados/schema.sql](../06-banco-de-dados/schema.sql) e nota `v2 → v5` em [05-modelagem/classes/README.md](../05-modelagem/classes/README.md).
* Regra de negócio `RN-03` em [03-requisitos/requisitos-funcionais.md](../03-requisitos/requisitos-funcionais.md).

## Veja também

* [Índice de ADRs](README.md)
* [Divergências M2 → M3](../05-modelagem/ocl/divergencias-m2.md)
