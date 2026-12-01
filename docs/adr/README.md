# Registros de decisão (ADR)

Fábrica de Software I · Milestones 2 e 3 · Decisões

Cada decisão que muda o banco ou o produto tem um registro curto: contexto, decisão e consequências. Modelo em [templates/adr.md](../templates/adr.md).

| ID | Decisão | Status | Quando |
|:---|:---|:---|:---|
| [ADR-001](ADR-001-conta-unica-por-cpf.md) | Uma conta por CPF, com os papéis de tutor e cuidador | Aceita no banco v5 · em conflito com a RN07 e com o protótipo da M3 (P2) | Milestone 3 (banco v5) |
| [ADR-002](ADR-002-pagamento-fora-da-plataforma.md) | Pagamento combinado fora da plataforma | Aceita · seguida pelo protótipo final (ML3 - FLUXO - SD) e pelo banco v5 | Milestone 2 |
| [ADR-003](ADR-003-cpf-em-hash-e-criptografado.md) | CPF guardado como hash único e cópia criptografada | Aceita | Milestone 2 |
| [ADR-004](ADR-004-registros-imutaveis.md) | Aceites e logs de acesso imutáveis por trigger | Aceita | Milestone 3 (banco v5) |
| [ADR-005](ADR-005-copia-do-pet-no-servico.md) | Cópia dos dados do pet em cada serviço | Aceita | Milestone 2 |
| [ADR-006](ADR-006-exclusao-logica.md) | Exclusão lógica e arquivamento por data | Aceita | Milestone 2 |
| [ADR-007](ADR-007-uuid-char36.md) | Identificadores UUID em CHAR(36) | Aceita · troca por BINARY(16) em avaliação (DI-005) | Milestone 2 |
| [ADR-008](ADR-008-site-responsivo-ou-app-nativo.md) | Site responsivo mobile-first ou app nativo | Em aberto | Milestone 1 |
| [ADR-009](ADR-009-catalogo-de-casos-de-uso.md) | Catálogo de casos de uso UC-01 a UC-17 | Aceita | Milestone 3 |
