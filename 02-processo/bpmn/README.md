# Processo Atual (*As-Is*) — Contratação Informal de Petsitter

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · 2026/2 · Milestone 1.

Este documento modela o processo atual (*as-is*) observado antes da implantação do **Wagtail**: tutores que precisam viajar ou passar o dia fora combinam cuidados para seus pets de maneira informal por meio de conhecidos ou grupos de WhatsApp e Facebook em Vilhena/RO.

## Diagrama BPMN (*As-Is*)

![Processo atual informal de contratação de petsitter (BPMN as-is)](processo-as-is.svg)

* **Arquivo fonte BPMN 2.0:** [processo-as-is.bpmn](processo-as-is.bpmn)

## Participantes

| Participante | Papel no processo atual |
|---|---|
| **Tutor** | Busca indicações manualmente, envia informações dispersas do pet por mensagem, negocia valores/datas sem padronização e entrega o pet sem respaldo formal. |
| **Canais informais (WhatsApp / Facebook / Conhecidos)** | Repassam contatos ou anúncios sem filtro de compatibilidade, disponibilidade verificada ou histórico confiável de avaliações. |
| **Cuidador informal** | Responde conforme disponibilidade momentânea, sem agenda estruturada, sem filtro automático de espécie/porte/medicação e sem termo assinado. |

## Gargalos e dores identificadas no processo *As-Is*

| Gargalo (*As-Is*) | Impacto para Tutor e Cuidador | Como o Wagtail resolve (*To-Be*) |
|---|---|---|
| **Sem filtro de compatibilidade** | Risco de acidentes ou recusa tardia quando o cuidador não aceita determinado porte, espécie ou pet medicado. | Cruzamento automático entre ficha do pet (`pets`, `pet_allergies`, `pet_medications`) e perfil do cuidador (`caregiver_profiles`), bloqueando incompatibilidades (`compat_block_attempts`). |
| **Sem histórico confiável de avaliações** | Tutor contrata sem saber a reputação real; cuidador não sabe o comportamento prévio do pet ou do tutor. | Avaliação mútua após conclusão (`caregiver_reviews`, `tutor_reviews`, `pet_reviews`) e selo profissional auditado (`badge_requests`). |
| **Agenda desorganizada** | Conflitos de datas e sobrecarga de animais no mesmo período. | Agenda semanal recorrente (`caregiver_weekly_availability`), bloqueios pontuais (`caregiver_unavailability`) e capacidade máxima simultânea. |
| **Ausência de termo formal** | Falta de clareza jurídica sobre responsabilidades, cuidados e cancelamentos. | Leitura integral e aceite bilateral imutável do termo vigente (`service_term_acceptances`) antes da confirmação. |
| **Exposição precoce de dados pessoais** | Telefone pessoal e endereço residencial compartilhados com desconhecidos antes de fechar o serviço. | Chat interno criptografado (`conversations`, `messages`) e endereço completo liberado somente após `confirmed`, com log imutável (`address_access_logs`). |

## Veja também

* [Minimundo e requisitos](../../03-requisitos/requisitos-funcionais.md)
* [Diagramas de atividades (fluxo *To-Be*)](../../05-modelagem/atividades/README.md)
* [RFP — Contexto e necessidades](../../01-visao/rfp.md)
