# Modelos IFML — Wagtail (Petsitter de Bairro)

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · 2026/2 · Milestone 2.

Os diagramas em **IFML (Interaction Flow Modeling Language)** modelam a interação entre contêineres de interface, ações de sistema, eventos do usuário e desvios de exceção nos fluxos críticos do **Wagtail**.

---

## 1. Busca de Cuidadores → Solicitação de Serviço

Modela o percurso desde a definição de parâmetros de busca (com GPS ou fallback de endereço de referência), listagem compatível, consulta ao perfil público do cuidador, conversa no chat interno até a formalização da solicitação de serviço (`REQ01`–`REQ04`) ou bloqueio por incompatibilidade (`REQ02`).

![Modelo IFML — Busca para Solicitação](../../img/ifml_busca_solicitacao.png)

* **Requisitos associados:** `RF-13`, `RF-20` a `RF-24`, `RF-35`, `RF-36`, `RF-38`, `RNF-03`, `RNF-04`.
* **Tabelas envolvidas:** `caregiver_profiles`, `caregiver_services`, `search_alerts`, `conversations`, `messages`, `services`, `service_pets`, `compat_block_attempts`.

---

## 2. Cadastro do Pet → Meus Pets

Modela o fluxo guiado em 7 passos para criação da ficha do pet (`P03`–`P10`), revisão final (`P09`), persistência em banco e retorno à grade **Meus Pets** (`P01`) com visualização de detalhes (`P02`), edição (`P11`/`P12`) e remoção/memorial (`P13`–`P17`).

![Modelo IFML — Cadastro de Pet para Meus Pets](../../img/ifml_cadastro_pet.png)

* **Requisitos associados:** `RF-14` a `RF-19`, `RNF-01`.
* **Tabelas envolvidas:** `pets`, `species`, `pet_temperaments`, `pet_allergies`, `pet_medications`.

## Veja também

* [Índice do Protótipo](../README.md)
* [Site Map](../site-map.md)
* [Wireframes do Tutor](../wireframes/tutor/README.md)
* [Diagramas de Atividades](../../05-modelagem/atividades/README.md)
