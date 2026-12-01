# ADR 0004: Privacidade LGPD com criptografia, endereço protegido e auditoria imutável

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · Decisões de Arquitetura.

| Campo | Valor |
|---|---|
| Status | Aceita |
| Data da decisão | 2026-09 a 2026-11 (Milestones 1–3) |
| Data do registro | 2026-12-01 |
| Decisor | Equipe Wagtail |

## Contexto

O **Wagtail** trata dados pessoais sensíveis de moradores de Vilhena/RO, incluindo CPF, endereço residencial completo e conversas privadas, além de precisar mitigar dois riscos mapeados no PM Canvas: exposição de dados pessoais (LGPD, Lei nº 13.709/2018) e tentativa de reingresso por usuários banidos usando o mesmo CPF.

## Decisão

Estruturar a proteção de dados em cinco mecanismos combinados (`RF-07`, `RF-09`, `RF-53`, `RNF-05`):

1. **CPF criptografado + hash único:** armazenamento de `cpf_encrypted` (`BLOB`) para uso restrito e `cpf_hash` (`VARBINARY`, `UNIQUE`) para impedir duplicidade e cruzar contra `banned_cpfs` (registrando tentativas bloqueadas em `banned_cpf_attempts`).
2. **Endereço oculto até confirmação (`RN-09`):** durante busca e chat, apenas a localização aproximada fica visível; o endereço completo (`user_addresses`, campos criptografados) só é liberado após `services.status = 'confirmed'`.
3. **Log imutável de acesso ao endereço:** toda visualização do endereço completo grava registro em `address_access_logs`, protegido contra alteração/exclusão por triggers e visível ao titular na tela `T_ACESSOS`.
4. **Chat criptografado:** corpo das mensagens armazenado em formato criptografado em `messages`, evitando exposição de telefone pessoal fora da plataforma.
5. **Aceites imutáveis e exclusão LGPD:** registro de aceites de termos (`user_term_acceptances`, `service_term_acceptances`) com versão e IP, além de fluxo dedicado de exclusão de dados (`data_deletion_requests`, telas `T_EXCL1/2`).

## Alternativas consideradas

| Alternativa | Situação e motivo |
|---|---|
| Armazenar CPF/endereço em texto plano e exibir endereço já no perfil público | Rejeitada: viola a LGPD e expõe moradores durante negociações não confirmadas. |
| Criptografia de colunas sensíveis + hash determinístico + liberação condicionada com auditoria | Adotada: equilibra segurança, unicidade de CPF, prevenção de banimento e transparência ao titular. |

## Consequências

* **Positivas:** alta aderência à LGPD desde a fase de modelagem e prototipação (`ML3 - FLUXO - SD`).
* **Negativas / Pendências:** na etapa de implementação, será necessário definir o KMS/algoritmo de cifragem simétrica e o *pepper* do `cpf_hash`.

## Evidências no repositório

* Telas `A06`, `T_ACESSOS`, `T_EXCL1/2`, `SEC_ADDR01`, `SEC_ADDR02`, `BLK05` em [04-prototipo/wireframes/tutor/README.md](../04-prototipo/wireframes/tutor/README.md).
* Tabelas e triggers em [06-banco-de-dados/schema.sql](../06-banco-de-dados/schema.sql).

## Veja também

* [Índice de ADRs](README.md)
* [ADR 0003 — MySQL 8+ e triggers](0003-mysql-8-triggers-para-regras-criticas.md)
