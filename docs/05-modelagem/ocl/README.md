# Restrições OCL

Fábrica de Software I · Milestone 3 (Final) · Modelagem

Regras do domínio que o diagrama de classes não mostra, escritas em OCL (Object Constraint Language) sobre as classes de [05-modelagem](../README.md). A coluna "Onde é garantida" diz se o banco v5 impõe a regra (trigger ou índice único) ou se ela depende da aplicação. O banco v5 não usa `CHECK`: as regras de valor ficam em triggers e ENUMs.

| ID | Regra | Onde é garantida | Requisitos |
|:---|:---|:---|:---|
| OCL-01 | A nota de toda avaliação vai de 1 a 5. | Triggers `trg_check_caregiver_review`, `trg_check_tutor_review`, `trg_check_pet_review` | RF-43, RF-44 |
| OCL-02 | O marcador da avaliação do tutor é do escopo de problemas do tutor e, se exigir texto, o texto está preenchido. | Trigger `trg_check_tutor_review_tag` | RF-45 |
| OCL-03 | Cada marcador pertence ao escopo da avaliação em que é usado. | Triggers `trg_check_caregiver_review_tag`, `trg_check_pet_review_tag` | RF-43, RF-44 |
| OCL-04 | Só tem perfil de cuidador quem tem o papel de cuidador. | FK composta `caregiver_profiles (user_id, role)` e triggers `trg_check_caregiver_profile_*` | RF-02, RN07 |
| OCL-05 | O aceite do serviço aponta para uma versão do termo de serviço; o aceite do cadastro, para os termos de uso. | Triggers `trg_check_service_term_acceptance`, `trg_check_user_term_acceptance` | RF-40, RN02 |
| OCL-06 | Cada parte aceita o termo uma única vez por serviço. | Índice único `service_term_acceptances (service_id, party)` | RN02 |
| OCL-07 | Aceites e logs de acesso não são alterados nem apagados. | Seis triggers `*_no_update` e `*_no_delete` | RN02, RF-53, RNF-05 |
| OCL-08 | O serviço só fica confirmado com o aceite das duas partes. | Aplicação (não há trigger no banco v5) | RF-41, RN02 |
| OCL-09 | Todos os pets do serviço são compatíveis com os filtros do cuidador. | Aplicação; tentativas barradas ficam em `compat_block_attempts` | RN04, RF-22, RF-38 |
| OCL-10 | O período do serviço termina depois de começar. | Aplicação (o banco v5 não tem CHECK) | RF-20, RF-36 |
| OCL-11 | Só se avalia serviço concluído, uma vez por serviço (e por pet). | Status: aplicação. Unicidade: índices únicos `caregiver_reviews (service_id)`, `tutor_reviews (service_id)`, `pet_reviews (service_id, pet_id)` | RF-43, RF-44 |
| OCL-12 | Um cadastro por CPF, e nenhum cadastro com CPF banido. | Índice único `users (cpf_hash)`; a consulta a `banned_cpfs` é feita pela aplicação no cadastro | RN05, RN08, RF-07 |
| OCL-13 | Notificação essencial não pode ser desligada. | Triggers `trg_guard_essential_notifications_insert` e `_update` | RF-50, US-097 |
| OCL-14 | Existe no máximo uma conversa por par tutor e cuidador. | Índice único `conversations (tutor_id, caregiver_id)` | RF-35 |
| OCL-15 | Uma mensagem reenviada pelo aparelho não é gravada duas vezes. | Índice único `messages (conversation_id, sender_id, client_message_id)` | RNF-04 |
| OCL-16 | Pet com óbito declarado ou removido não aparece na busca nem em novas solicitações. | Aplicação | RF-18, RF-19 |

## OCL-01 · Avaliacao

A nota de toda avaliação vai de 1 a 5.

```ocl
context AvaliacaoCuidador inv notaValida:
  self.rating >= 1 and self.rating <= 5
-- idem para AvaliacaoTutor e AvaliacaoPet
```

**Onde é garantida:** Triggers `trg_check_caregiver_review`, `trg_check_tutor_review`, `trg_check_pet_review` · **Requisitos:** RF-43, RF-44

## OCL-02 · MarcadorAvalTutor

O marcador da avaliação do tutor é do escopo de problemas do tutor e, se exigir texto, o texto está preenchido.

```ocl
context MarcadorAvalTutor inv escopo:
  self.marcador.scope = Scope::tutor_issue
context MarcadorAvalTutor inv outroComTexto:
  self.marcador.requires_text implies
    (self.free_text <> null and self.free_text.size() > 0)
```

**Onde é garantida:** Trigger `trg_check_tutor_review_tag` · **Requisitos:** RF-45

## OCL-03 · MarcadorAvalCuidador, MarcadorAvalPet

Cada marcador pertence ao escopo da avaliação em que é usado.

```ocl
context MarcadorAvalCuidador inv escopo:
  self.marcador.scope = Scope::caregiver_highlight
context MarcadorAvalPet inv escopo:
  self.marcador.scope = Scope::pet_behavior
```

**Onde é garantida:** Triggers `trg_check_caregiver_review_tag`, `trg_check_pet_review_tag` · **Requisitos:** RF-43, RF-44

## OCL-04 · PerfilCuidador

Só tem perfil de cuidador quem tem o papel de cuidador.

```ocl
context PerfilCuidador inv exigePapel:
  self.usuario.papeis->exists(p | p.role = Role::caregiver)
```

**Onde é garantida:** FK composta `caregiver_profiles (user_id, role)` e triggers `trg_check_caregiver_profile_*` · **Requisitos:** RF-02, RN07

## OCL-05 · AceiteTermoServico

O aceite do serviço aponta para uma versão do termo de serviço; o aceite do cadastro, para os termos de uso.

```ocl
context AceiteTermoServico inv termoCerto:
  self.versao.kind = Kind::service
context AceiteTermosUso inv termoCerto:
  self.versao.kind = Kind::terms_of_use
```

**Onde é garantida:** Triggers `trg_check_service_term_acceptance`, `trg_check_user_term_acceptance` · **Requisitos:** RF-40, RN02

## OCL-06 · AceiteTermoServico

Cada parte aceita o termo uma única vez por serviço.

```ocl
context Servico inv umAceitePorParte:
  self.aceites->isUnique(a | a.party)
```

**Onde é garantida:** Índice único `service_term_acceptances (service_id, party)` · **Requisitos:** RN02

## OCL-07 · AceiteTermoServico, AceiteTermosUso, LogAcessoEndereco

Aceites e logs de acesso não são alterados nem apagados.

```ocl
context AceiteTermoServico::alterar() pre: false
context AceiteTermoServico::excluir() pre: false
-- idem para AceiteTermosUso e LogAcessoEndereco
```

**Onde é garantida:** Seis triggers `*_no_update` e `*_no_delete` · **Requisitos:** RN02, RF-53, RNF-05

## OCL-08 · Servico

O serviço só fica confirmado com o aceite das duas partes.

```ocl
context Servico inv confirmadoComDoisAceites:
  self.status = Status::confirmed implies
    self.aceites->exists(a | a.party = Party::tutor) and
    self.aceites->exists(a | a.party = Party::caregiver)
```

**Onde é garantida:** Aplicação (não há trigger no banco v5) · **Requisitos:** RF-41, RN02

## OCL-09 · Servico

Todos os pets do serviço são compatíveis com os filtros do cuidador.

```ocl
context Servico inv petsCompativeis:
  let perfil = self.cuidador.perfilCuidador in
  self.pets->size() <= perfil.max_simultaneous_pets and
  self.pets->forAll(p |
    perfil.especies->exists(e | e.especie = p.especie) and
    perfil.portes->exists(s | s.size = p.size) and
    (p.medicacoes->notEmpty() implies perfil.accepts_medicated_pets))
```

**Onde é garantida:** Aplicação; tentativas barradas ficam em `compat_block_attempts` · **Requisitos:** RN04, RF-22, RF-38

## OCL-10 · Servico

O período do serviço termina depois de começar.

```ocl
context Servico inv periodoValido:
  self.end_at > self.start_at
```

**Onde é garantida:** Aplicação (o banco v5 não tem CHECK) · **Requisitos:** RF-20, RF-36

## OCL-11 · Avaliacao

Só se avalia serviço concluído, uma vez por serviço (e por pet).

```ocl
context AvaliacaoCuidador inv servicoConcluido:
  self.servico.status = Status::completed
context AvaliacaoCuidador inv umaPorServico:
  AvaliacaoCuidador.allInstances()->isUnique(a | a.servico)
context AvaliacaoPet inv umaPorPetPorServico:
  AvaliacaoPet.allInstances()->isUnique(a | Tuple{s = a.servico, p = a.pet})
```

**Onde é garantida:** Status: aplicação. Unicidade: índices únicos `caregiver_reviews (service_id)`, `tutor_reviews (service_id)`, `pet_reviews (service_id, pet_id)` · **Requisitos:** RF-43, RF-44

## OCL-12 · Usuario

Um cadastro por CPF, e nenhum cadastro com CPF banido.

```ocl
context Usuario inv cpfUnico:
  Usuario.allInstances()->isUnique(u | u.cpf_hash)
context Usuario inv naoBanido:
  CpfBanido.allInstances()->forAll(b | b.cpf_hash <> self.cpf_hash)
```

**Onde é garantida:** Índice único `users (cpf_hash)`; a consulta a `banned_cpfs` é feita pela aplicação no cadastro · **Requisitos:** RN05, RN08, RF-07

## OCL-13 · PreferenciaNotificacao

Notificação essencial não pode ser desligada.

```ocl
context PreferenciaNotificacao inv essencialLigada:
  self.tipo.is_essential implies self.enabled
```

**Onde é garantida:** Triggers `trg_guard_essential_notifications_insert` e `_update` · **Requisitos:** RF-50, US-097

## OCL-14 · Conversa

Existe no máximo uma conversa por par tutor e cuidador.

```ocl
context Conversa inv umaPorPar:
  Conversa.allInstances()->isUnique(c | Tuple{t = c.tutor, k = c.cuidador})
```

**Onde é garantida:** Índice único `conversations (tutor_id, caregiver_id)` · **Requisitos:** RF-35

## OCL-15 · Mensagem

Uma mensagem reenviada pelo aparelho não é gravada duas vezes.

```ocl
context Mensagem inv semDuplicidade:
  Mensagem.allInstances()->select(m | m.conversa = self.conversa and m.remetente = self.remetente)
    ->isUnique(m | m.client_message_id)
```

**Onde é garantida:** Índice único `messages (conversation_id, sender_id, client_message_id)` · **Requisitos:** RNF-04

## OCL-16 · Pet

Pet com óbito declarado ou removido não aparece na busca nem em novas solicitações.

```ocl
context Servico inv petsAtivos:
  self.oclIsNew() implies
    self.pets->forAll(p | p.deceased_at = null and p.deleted_at = null)
```

**Onde é garantida:** Aplicação · **Requisitos:** RF-18, RF-19

## Regras que dependem só da aplicação

OCL-08, OCL-09, OCL-10 e OCL-16 não têm garantia no banco v5. Ficam como candidatas a trigger ou `CHECK` numa próxima versão do script, ou como testes obrigatórios na implementação (critérios de aceite das histórias US-046, US-047, US-052 e US-053).
