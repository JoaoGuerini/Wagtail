# ADR 0002: Conta única com múltiplos papéis (`tutor` e `caregiver`)

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · Decisões de Arquitetura.

| Campo | Valor |
|---|---|
| Status | Aceita |
| Data da decisão | 2026-10 (Milestone 2) |
| Data do registro | 2026-12-01 |
| Decisor | Equipe Wagtail |

## Contexto

No Milestone 1, a regra inicial (`RN07`) previa contas completamente separadas para **Tutor** e **Cuidador**. Contudo, o cadastro exige CPF único (`RF-07`, `RN-01`), o que impediria uma mesma pessoa de atuar como tutora de seus próprios pets e também prestar serviços como cuidadora na vizinhança sem criar conflito de unicidade de CPF.

## Decisão

Adotar **conta única em `users`** com suporte a múltiplos papéis na tabela de junção `user_roles` (`'tutor'` e `'caregiver'`) e alternância explícita do papel ativo em `users.active_role`:

* Toda conta pode habilitar `tutor`, `caregiver` ou ambos (`RF-02`, `RN-02`).
* O perfil de cuidador (`caregiver_profiles`) exige explicitamente a existência do papel `'caregiver'` em `user_roles` (garantido por FK composta e triggers).
* Na interface, os fluxos permanecem visualmente separados por cor (`RNF-02`): roxo (`#3C0576`) para Tutor e verde (`#1F3029`) para Cuidador.

## Alternativas consideradas

| Alternativa | Situação e motivo |
|---|---|
| Contas separadas por papel (antiga `RN07` da M1) | Rejeitada: conflita com a unicidade de CPF (`users.cpf_hash`) para usuários que atuam nos dois lados. |
| Conta única com `user_roles` + `active_role` + temas distintos | Adotada: preserva unicidade de CPF e separação clara de experiência na UI. |

## Consequências

* **Positivas:** elimina duplicação de usuários/CPFs e facilita alternância de contexto dentro do aplicativo.
* **Negativas:** exige controle explícito de contexto ativo (`users.active_role`) e separação rigorosa de menus e componentes no protótipo.

## Evidências no repositório

* Tabelas `users` (`active_role`), `user_roles` e `caregiver_profiles` em [06-banco-de-dados/schema.sql](../06-banco-de-dados/schema.sql).
* Triggers `trg_check_caregiver_profile_insert` e `trg_check_caregiver_profile_update`.
* Paleta e variantes por papel em [04-prototipo/README.md](../04-prototipo/README.md).

## Veja também

* [Índice de ADRs](README.md)
* [ADR 0003 — MySQL 8+ e triggers](0003-mysql-8-triggers-para-regras-criticas.md)
