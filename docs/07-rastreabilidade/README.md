# Rastreabilidade

Fábrica de Software I · Milestone 3 (Final) · Rastreabilidade

Liga cada requisito ao caso de uso que o realiza, às histórias, às telas, às tabelas do banco e aos diagramas. Os catálogos ficam em [`tools/wdata.py`](../../tools/wdata.py) e os documentos são gerados a partir deles.

```text
ACT (ator) → UC (caso de uso) → RF/RNF (requisito) → US (história) → T-* (tela) → tabela do banco → diagrama UML
```

![Malha de rastreabilidade](malha-rastreabilidade.svg)

| Arquivo | Conteúdo |
|:---|:---|
| [matriz.md](matriz.md) | Matriz completa RF/RNF → UC, US, telas, tabelas e diagramas; e o índice inverso por caso de uso |
| [lacunas.md](lacunas.md) | O que não está coberto (requisito sem tabela ou sem tela, tabela sem requisito etc.) e as pendências P1 a P5 |
| [malha-rastreabilidade.svg](malha-rastreabilidade.svg) | Visão gráfica: atores, casos de uso, áreas do banco, telas e diagramas |

## Cobertura

| Ligação | Cobertos | Total |
|:---|:---:|:---:|
| RF com caso de uso | 61 | 61 |
| RF com histórias | 61 | 61 |
| RF ativos com tabela no banco v5 | 53 | 53 |
| RF com tela no protótipo (T-*) | 53 | 61 |
| RF com tela planejada na M2 (TP) | 56 | 61 |
| Tabelas citadas por algum RF | 48 | 54 |
| Casos de uso com diagrama de sequência | 4 | 17 |
