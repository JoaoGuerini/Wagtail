# Próximos passos: reorganizar no padrão `docs/` do professor

Pedido: seguir **só a pasta `docs/`** de `gitlab.fslab.dev/gilberto/aula-webservice-2026-2/-/tree/main/filaCidada-sgbd-betherAuth/docs` (apenas leitura, nada de commit no GitLab), com o conteúdo do Wagtail. Trabalhar na branch `amara` deste repositório.

## Já feito
- `docs/04-prototipo/wireframes/{pub,tutor,cuidador}/`: 35 telas exportadas do Figma (lista, RF e US de cada uma em `tools/wdata.py`, variável `TELAS`, com o ID `T-PUB-NN`, `T-TUT-NN`, `T-CUI-NN` e o nó do Figma).
- Diagramas, dicionário e `projeto.md` (ainda na estrutura antiga: `MODELAGEM/`, `img/`, `arquivos/`, `banco_de_dados/`).
- Slides da M3 no Figma, página "SLIDES MILESTONE 3".

## Dados e scripts (pasta `tools/`)
- `gitlab.json`: export das 314 issues do projeto7 (título, labels, descrição, datas de Doing/Closed) e os templates de milestone.
- `schema.json`: banco v5 já parseado (`parse_sql.py`).
- `wdata.py`: catálogos (ACT, UC-01 a UC-17, RF→UC, RF→tabelas, telas, US com história e Gherkin).
- `gen_metrics.py`: gera CSV e estatísticas M2/M3. Achado: os 96 cards da M2 foram criados e fechados em 12–13/10 (lote).
- `diagrams.py` + `astah.py` + `grid.py`: geram os SVG no estilo Astah (`python diagrams.py schema.json out`), `render.sh` converte para PNG.

## Catálogo de UC a usar (do grupo, ver issues RF)
UC-01 a UC-08 do PM Canvas, UC-09 a UC-11 de pagamento (fora do banco v5, pendência P1) e UC-12 a UC-17 acrescentados na M3. Tabela completa em `tools/wdata.py`. **Os diagramas de casos de uso ainda usam a numeração antiga (UC01–UC21) e precisam ser refeitos** (`UCS`, `uc_general` e `uc_diagram` em `diagrams.py`, linhas 160–283).

## Falta criar (estrutura do professor)
1. `docs/README.md` (índice, atores, catálogo de UC, convenções de IDs, divergências), `CHANGELOG.md`, `CONTRIBUTING.md`.
2. `01-visao/`: README, `rfp.md` (pedido do cliente reconstruído do PM Canvas), `pm-canvas.md` + `.svg`, `glossario.md`.
3. `02-processo/`: README (Kanban real: workflow::Opened/Doing/Closed, WIP 1, cards DC/DI, prio/size), `fluxo-processo.svg`, `bpmn/processo-as-is.bpmn` + `.svg` (combinação informal em grupo de bairro), `metricas/` com `export-gitlab-m2.csv`, `export-gitlab-m3.csv` e `kanban-metricas.svg`.
4. `03-requisitos/`: `requisitos-funcionais.md`, `requisitos-nao-funcionais.md`, `historias-de-usuario.md` (135 US com Gherkin, de `wdata.USS`), `backlog.md` (prio:: e size::), `rastreabilidade-requisitos.svg`.
5. `04-prototipo/`: README, `site-map.md` + `.svg`, `ifml/` (2 modelos), READMEs por perfil dos wireframes.
6. `05-modelagem/`: mover os SVG (casos-de-uso, classes, `seq-*`, `ativ-*`, `estado-servico`) e criar `ocl/README.md` (regras dos CHECK/triggers) e `ocl/divergencias-m2.md`.
7. `06-banco-de-dados/`: `schema.sql` (= `arquivos/petssiter_v5.sql`), `dicionario-de-dados.md`, `modelo-logico*.svg`, `modelo-conceitual.svg` (novo), README.
8. `07-rastreabilidade/`: `matriz.md` (RF → UC, US, tabelas, telas, diagramas, de `wdata`), `lacunas.md`, `malha-rastreabilidade.svg`.
9. `08-qualidade/`: `monitorias.md`, `retrospectiva-swebok.md`, `retrospectiva-final.md` (não inventar datas de monitoria: deixar a preencher).
10. `09-entregas/`: `milestone-1.md`, `-2.md`, `-3.md` (checklists dos templates em `gitlab.json` → `templates`).
11. `adr/` (decisões do banco e do produto) e `templates/`.
12. Depois de mover tudo: apagar `MODELAGEM/`, `img/`, `arquivos/`, `banco_de_dados/`, `PROTOTIPO/`, `REQUISITOS/`, `projeto.md` e apontar o `README.md` da raiz para `docs/README.md`.

Regras do usuário: não mencionar IA em commits/PR; não commitar nada no GitLab; não deixar sessões/abas abertas.

## Como retomar (para o próximo agente)
- **Modelo do professor:** o texto da pasta `docs/` dele NÃO foi salvo aqui (não é nosso). Releia pelo Chrome logado no gitlab.fslab.dev, só com leitura: API `/api/v4/projects/gilberto%2Faula-webservice-2026-2/repository/tree?path=filaCidada-sgbd-betherAuth/docs&recursive=true` e `/repository/files/<caminho>/raw?ref=main`. O retorno do javascript_tool corta em ~1000 caracteres; para textos grandes, crie um botão na página que copia para a área de transferência (clique real com a ferramenta computer) e leia com `Get-Clipboard` no PowerShell. Limpe a área de transferência depois.
- **Formato a imitar:** cada arquivo do professor abre com título, linha "Fábrica de Software I · Milestone N · ..." e usa IDs fixos (ACT-xx, UC-xx, RF-xx, US-xxx, T-<perfil>-NN) em todos os documentos.
- **Scripts:** rode de dentro de `tools/` (`python -I diagrams.py schema.json ../saida`, `python -I gen_dict.py schema.json <arquivo.md>`, `python -I gen_metrics.py`). `wdata.py` lê `gitlab.json` e `schema.json` da mesma pasta. Não é preciso acessar o GitLab do projeto de novo.
- **Figma:** arquivo `wsRPSWLGJeuN1d69uD3qlr`. Slides da M3 na página `2814:122`. Telas-fonte nas páginas "FLUXO COMPLETO · PADRÃO" (`963:131`), "FLUXO COMPLETO · PADRÃO · com divisórias" (`1156:4`) e "TODAS AQUI" (`1510:2`).
- **PR:** já existe o PR #1 (`amara` → `main`) em github.com/JoaoGuerini/Wagtail. Atualize a descrição quando terminar.
