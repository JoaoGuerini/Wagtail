# Modelo de Requisito — Wagtail

Fábrica de Software I · Especificação conforme IEEE Std-830-1998 ([caracteristicas-requisitos.md](../03-requisitos/caracteristicas-requisitos.md)).

| Campo | Conteúdo |
|---|---|
| ID | `RF-XX` ou `RNF-XX` |
| Tipo | Funcional ou Não Funcional (usabilidade, segurança/LGPD, confiabilidade, etc.) |
| Caso de uso | `UCNN` (ou transversal) |
| Prioridade | `Essencial`, `Importante` ou `Desejável` |
| Status | `Proposto`, `Consolidado`, `Verificado` ou `Removido` |

## Descrição

Enunciado claro, verificável e não ambíguo do comportamento ou atributo de qualidade esperado.

## Critério de verificação

| Método | Evidência no repositório |
|---|---|
| Inspeção de protótipo | Telas em `ML3 - FLUXO - SD` ([04-prototipo/](../04-prototipo/README.md)) |
| Inspeção de banco / OCL | Tabelas, FKs ou triggers em [schema.sql](../06-banco-de-dados/schema.sql) |

## Rastreabilidade

* **Origem:** RFP ([rfp.md](../01-visao/rfp.md)), PM Canvas ou ADR
* **Histórias:** `US-XXX`
* **Matriz completa:** [07-rastreabilidade/matriz.md](../07-rastreabilidade/matriz.md)

## Veja também

* [Requisitos Funcionais](../03-requisitos/requisitos-funcionais.md)
* [Requisitos Não Funcionais](../03-requisitos/requisitos-nao-funcionais.md)
* [Modelo de Caso de Uso](caso-de-uso.md)
