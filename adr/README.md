# Registros de Decisão de Arquitetura (ADR) — Wagtail

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · 2026/2.

Cada ADR documenta uma decisão estrutural relevante do projeto **Wagtail**, registrando o contexto, as alternativas consideradas, as consequências e as evidências nos artefatos do repositório (`ML3 - FLUXO - SD`, UML e `06-banco-de-dados/schema.sql`).

## Índice

| Nº | Título | Status | Marco |
|---|---|---|---|
| [0001](0001-remocao-pagamentos-no-aplicativo.md) | Remoção do processamento de pagamentos dentro do aplicativo | Aceita | Milestone 2 / 3 |
| [0002](0002-conta-unica-com-multiplos-papeis.md) | Conta única com múltiplos papéis (`tutor` e `caregiver`) e temas separados | Aceita | Milestone 2 |
| [0003](0003-mysql-8-triggers-para-regras-criticas.md) | MySQL 8+ (InnoDB) com 21 triggers para regras críticas e auditoria | Aceita | Milestone 2 / 3 |
| [0004](0004-privacidade-lgpd-criptografia-e-auditoria.md) | Arquitetura de privacidade LGPD com criptografia, endereço protegido e logs imutáveis | Aceita | Milestone 1–3 |

## Como criar um novo ADR

1. Copie o modelo [templates/adr.md](../templates/adr.md).
2. Salve em `adr/NNNN-titulo-em-kebab-case.md` usando o próximo número livre.
3. Atualize o índice acima na mesma alteração. Não reescreva um ADR aceito; caso a decisão mude, crie um novo ADR que o substitua.

## Veja também

* [Divergências e evoluções M2 → M3](../05-modelagem/ocl/divergencias-m2.md)
* [Banco de Dados](../06-banco-de-dados/README.md)
* [Retrospectiva Final](../08-qualidade/retrospectiva-final.md)
