# ADR-007 · Identificadores UUID em CHAR(36)

Fábrica de Software I · Milestone 2 · Decisões

**Status:** Aceita · troca por BINARY(16) em avaliação (DI-005)  
**Rastreabilidade:** DI-005

## Contexto

Tabelas de dados de usuário precisam de identificadores que não revelem a quantidade de registros e que possam ser gerados fora do banco.

## Decisão

As tabelas de dados usam UUID em `CHAR(36)` com `DEFAULT (uuid())`; as tabelas de catálogo usam `SMALLINT` autoincremento.

## Consequências

* Índices maiores que com inteiros.
* Fica para decidir: guardar o UUID como `BINARY(16)` e manter a nota média do cuidador já calculada (`rating_avg`).
