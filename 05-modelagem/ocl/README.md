# Restrições OCL do Domínio — Wagtail

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · 2026/2 · Milestone 2/3.

Este documento formaliza em **OCL (Object Constraint Language 2.4)** as regras de negócio do **Wagtail** que não são representáveis apenas por multiplicidades no diagrama de classes. Todas as restrições derivam diretamente das Regras de Negócio (`RN-01` a `RN-10`) e das **21 triggers** e constraints de [06-banco-de-dados/schema.sql](../../06-banco-de-dados/schema.sql).

---

## Convenções

* Os nomes das classes seguem as tabelas/entidades do domínio em [classes/README.md](../classes/README.md).
* Enumerações utilizam os literais exatos definidos em `schema.sql`.
* As invariantes garantidas por triggers no MySQL são rastreadas na tabela final deste documento.

---

## Invariantes (`inv`)

### INV-01 — Papel `caregiver` obrigatório para perfil de cuidador (`RN-02`)
Um registro em `caregiver_profiles` só pode existir se o usuário possuir o papel `'caregiver'` habilitado em `user_roles`.

```ocl
context CaregiverProfile
inv PapelCuidadorObrigatorio:
  self.role = 'caregiver' and
  self.user.roles->exists(r | r.role = 'caregiver')
```

### INV-02 — Faixa válida de notas nas avaliações (`RN-07`)
Todas as avaliações (`caregiver_reviews`, `tutor_reviews`, `pet_reviews`) exigem nota inteira entre `1` e `5`, além de no máximo uma avaliação por serviço (ou por serviço+pet no caso de `pet_reviews`).

```ocl
context CaregiverReview
inv NotaCuidadorEntre1e5:
  self.rating >= 1 and self.rating <= 5 and
  self.service.status = 'completed'

context TutorReview
inv NotaTutorEntre1e5:
  self.rating >= 1 and self.rating <= 5 and
  self.service.status = 'completed'

context PetReview
inv NotaPetEntre1e5:
  self.rating >= 1 and self.rating <= 5 and
  self.service.status = 'completed'
```

### INV-03 — Escopo de marcadores e texto obrigatório em `tutor_review_tags` (`RN-07`)
Cada associação de tag deve respeitar o escopo correspondente (`caregiver_highlight`, `tutor_issue`, `pet_behavior`). Em `tutor_review_tags`, se a tag escolhida tiver `requires_text = true`, `free_text` deve estar preenchido.

```ocl
context CaregiverReviewTag
inv EscopoHighlightCuidador:
  self.tag.scope = 'caregiver_highlight'

context PetReviewTag
inv EscopoComportamentoPet:
  self.tag.scope = 'pet_behavior'

context TutorReviewTag
inv EscopoETextoObrigatorioTutor:
  self.tag.scope = 'tutor_issue' and
  (self.tag.requires_text implies (self.free_text->notEmpty() and self.free_text.trim().size() > 0))
```

### INV-04 — Proteção a notificações essenciais (`RN-08`)
Preferências ligadas a um `NotificationType` marcado com `is_essential = true` nunca podem ser gravadas ou alteradas para `enabled = false`.

```ocl
context NotificationPreference
inv NotificacaoEssencialSempreAtiva:
  self.notificationType.is_essential implies self.enabled = true
```

### INV-05 — Imutabilidade jurídica de aceites de termos e logs de endereço (`RN-05`, `RN-09`)
Registros em `user_term_acceptances`, `service_term_acceptances` e `address_access_logs` são *append-only*: não sofrem alteração nem exclusão após persistidos.

```ocl
context ServiceTermAcceptance
inv TipoTermoDeServicoELeituraCompleta:
  self.termsVersion.kind = 'service' and
  self.read_completed_at->notEmpty() and
  self.accepted_at >= self.read_completed_at

context UserTermAcceptance
inv TipoTermoDeUsoCadastro:
  self.termsVersion.kind = 'terms_of_use'
```

### INV-06 — Confirmação bilateral do serviço (`RN-05`)
Um serviço só atinge o estado `'confirmed'` quando existem aceites válidos tanto da parte `'tutor'` quanto da parte `'caregiver'` em `service_term_acceptances`.

```ocl
context Service
inv ConfirmacaoExigeAceiteBilateral:
  self.status = 'confirmed' implies (
    self.termAcceptances->exists(a | a.party = 'tutor') and
    self.termAcceptances->exists(a | a.party = 'caregiver')
  )
```

### INV-07 — Bloqueio de CPF banido (`RN-01`)
Nenhum usuário ativo pode possuir `cpf_hash` presente em `banned_cpfs`. Tentativas de cadastro bloqueadas geram registro em `banned_cpf_attempts`.

```ocl
context User
inv CpfNaoBanido:
  self.status = 'active' implies
  BannedCpf.allInstances()->forAll(b | b.cpf_hash <> self.cpf_hash)
```

### INV-08 — Compatibilidade de pet antes de criar serviço (`RN-04`)
Todo pet vinculado em `service_pets` deve ser compatível com a espécie, o porte e o aceite de medicação configurados pelo cuidador no momento da solicitação.

```ocl
context Service
inv PetCompativelComCuidador:
  self.servicePets->forAll(sp |
    self.caregiver.species->exists(cs | cs.species_id = sp.pet.species_id) and
    self.caregiver.sizes->exists(sz | sz.size = sp.pet.size) and
    (sp.pet.medications->notEmpty() implies self.caregiver.accepts_medicated_pets = true)
  )
```

---

## Rastreabilidade OCL ↔ Triggers / Constraints em `schema.sql`

| Invariante OCL | Regra | Mecanismo em `06-banco-de-dados/schema.sql` |
|---|---|---|
| `INV-01` | `RN-02` | FK composta + triggers `trg_check_caregiver_profile_insert`, `trg_check_caregiver_profile_update` |
| `INV-02` | `RN-07` | Triggers `trg_check_caregiver_review`, `trg_check_tutor_review`, `trg_check_pet_review` + `UNIQUE` por serviço |
| `INV-03` | `RN-07` | Triggers `trg_check_caregiver_review_tag`, `trg_check_pet_review_tag`, `trg_check_tutor_review_tag` |
| `INV-04` | `RN-08` | Triggers `trg_guard_essential_notifications_insert`, `trg_guard_essential_notifications_update` |
| `INV-05` | `RN-05`, `RN-09` | Triggers `trg_check_service_term_acceptance`, `trg_check_user_term_acceptance`, `*_no_update`, `*_no_delete` |
| `INV-06` | `RN-05` | Regra de aplicação validada pelas telas `SV04t`–`SV08t` / `SV05c`–`SV08c` e `service_term_acceptances` |
| `INV-07` | `RN-01` | `users.cpf_hash` (`UNIQUE`), `banned_cpfs`, `banned_cpf_attempts` |
| `INV-08` | `RN-04` | Validação pré-criação do serviço (`REQ02`) + auditoria em `compat_block_attempts` |

## Veja também

* [Divergências e evoluções M2 → M3](divergencias-m2.md)
* [Diagramas de Estados](../estados/README.md)
* [Diagrama de Classes](../classes/README.md)
