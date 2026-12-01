# ADR-008 · Site responsivo mobile-first ou app nativo

Fábrica de Software I · Milestone 1 · Decisões

**Status:** Em aberto  
**Rastreabilidade:** RNF-01, RNF-03

## Contexto

O RNF-01 pede uso pelo navegador do celular. A mentoria sugeriu avaliar um app nativo. A decisão afeta notificações push, câmera e geolocalização.

## Decisão

O protótipo foi desenhado em telas mobile (393×852) que servem às duas opções. A decisão final fica para a fase de implementação.

## Consequências

* O banco já prevê `push_devices` para notificações push.
* A busca usa a geolocalização do navegador ou o endereço de referência (RNF-03).
