# ADR-005 · Cópia dos dados do pet em cada serviço

Fábrica de Software I · Milestone 2 · Decisões

**Status:** Aceita  
**Rastreabilidade:** RF-18, RF-19, RF-36

## Contexto

O tutor pode editar, remover ou declarar o óbito do pet depois de um serviço. O histórico do serviço (e uma eventual disputa) precisa mostrar o pet como ele era no pedido.

## Decisão

`service_pets.pet_snapshot` (JSON) guarda a cópia dos dados do pet no momento da solicitação.

## Consequências

* O histórico continua fiel mesmo após edição ou remoção.
* Mudanças no pet não alteram serviços antigos.
