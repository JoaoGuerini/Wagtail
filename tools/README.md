# Ferramentas da documentação

Fábrica de Software I · Milestone 3 (Final) · Scripts

Scripts em Python (3.10+, só biblioteca padrão) que geram a pasta [`docs/`](../docs/README.md) a partir de fontes únicas.
Rode sempre de dentro desta pasta.

```bash
sh build_docs.sh
```

## Fontes de dados

| Arquivo | O que é |
|:---|:---|
| `gitlab.json` | Export das 314 issues do board (título, labels, descrição, datas de Doing e Closed) e os templates de milestone |
| `schema.json` | Banco v5 já lido do script SQL (gerado por `parse_sql.py`) |
| `wdata.py` | Catálogos: atores, casos de uso UC-01 a UC-17, RF → UC, RF → tabelas, telas T-*, histórias com Gherkin |
| `domain.py` | Áreas do banco, descrição das tabelas e nomes das classes UML |
| `docs_common.py`, `docs_uc.py`, `docs_text.py`, `docs_design.py` | Dados dos documentos: equipe, cards da M3 fora do export, escopo, regras de negócio, pendências, casos de uso, glossário, ADRs, OCL, SWEBOK e Design Thinking |
| `figma_ml3.json`, `telas_ml3.py` | Telas da página ML3 - FLUXO - SD do Figma (fluxo final) e os RF, US e cards TP de cada tela |
| `conferencia_ml3.json` | Telas antigas e as equivalentes no fluxo final |

## Scripts

| Script | Gera |
|:---|:---|
| `parse_sql.py SQL JSON` | `schema.json` a partir de `docs/06-banco-de-dados/schema.sql` |
| `diagrams.py schema.json ../docs` | Casos de uso, classes, sequência, atividades e estados (`05-modelagem`) e modelo lógico (`06-banco-de-dados`), no estilo do Astah |
| `gen_figs.py ../docs` | PM Canvas, fluxo do processo, BPMN as-is (`.bpmn` e `.svg`), métricas do Kanban, rastreabilidade, site map, IFML, modelo conceitual e malha |
| `gen_docs.py ../docs` | Todos os Markdown e CSV de `docs/` (usa `gen_dict.py` para o dicionário de dados e `gen_metrics.py` para as métricas) |
| `gen_metrics.py` | Sozinho, imprime as estatísticas das milestones |
| `export_wireframes.py PASTA ../docs` | Recorta as telas a partir das capturas das seções do Figma (requer Pillow) |
| `render.sh DIR` | Opcional (Windows, Chrome): converte os SVG de uma pasta em PNG |

Os arquivos de `docs/` não devem ser editados à mão quando vêm de um script; altere a fonte e rode `build_docs.sh` de novo.
