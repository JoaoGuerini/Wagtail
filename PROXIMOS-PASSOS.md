# Próximos passos

Situação da reorganização da documentação no padrão `docs/` do professor (modelo: `gitlab.fslab.dev/gilberto/aula-webservice-2026-2/-/tree/main/filaCidada-sgbd-betherAuth/docs`, só leitura). Trabalho na branch `amara`.

Regras do usuário: não mencionar IA em commits e PR; não commitar nada no GitLab; não deixar sessões ou abas abertas.

## Feito (01/12/2026)

- Estrutura completa: `docs/README.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `01-visao` a `09-entregas`, `adr/` (ADR-001 a ADR-009) e `templates/`.
- Diagramas de casos de uso refeitos com o catálogo do grupo (UC-01 a UC-17): visão geral e quatro diagramas por área, em `docs/05-modelagem`.
- Protótipo conferido com a página ML3 - FLUXO - SD do Figma (fluxo final sem pagamento, 159 telas, ver docs/04-prototipo/conferencia-ml3.md).
- Novos artefatos: RFP reconstruído, glossário (50 termos), PM Canvas em SVG, fluxo do processo, BPMN as-is (`.bpmn` e `.svg`), gráfico de métricas e CSV da M2 e M3, site map, dois modelos IFML, guia de uso, especificação dos 17 casos de uso, 16 restrições OCL, divergências desde a M2, modelo conceitual, matriz, lacunas e malha de rastreabilidade, checklists das três milestones.
- Incorporado da branch `_v01_guerini`: personas, mapas de empatia, mapa de experiência, jornadas, características dos requisitos, cards DC-02 e DI-006 a DI-010, métricas dos slides, IFML e site map da M2 e PM Canvas interativo. Cards TP-001 a TP-080 ligados às telas finais em `docs/04-prototipo/catalogo-telas.md`.
- Pastas antigas removidas (`MODELAGEM/`, `img/`, `arquivos/`, `banco_de_dados/`, `PROTOTIPO/`, `REQUISITOS/`, `projeto.md`); o `README.md` da raiz aponta para `docs/README.md`.
- Tudo é gerado por `tools/build_docs.sh` (ver `tools/README.md`). O script do banco agora vive em `docs/06-banco-de-dados/schema.sql`.

## Falta (precisa da equipe ou de acesso que esta sessão não teve)

1. **Conferir o texto do modelo do professor.** O GitLab do FSLab não abre fora do navegador logado; a estrutura seguiu a lista de pastas registrada aqui antes. Se algum arquivo do modelo tiver seções que não estão nos nossos, acrescentar.
2. **Preencher o que não tem fonte:** datas e orientações das monitorias (`docs/08-qualidade/monitorias.md`), autoavaliação 360° e nota do cliente (`docs/08-qualidade/retrospectiva-final.md` e `docs/09-entregas`).
3. **Decidir com o cliente as pendências P1 a P5** (`docs/07-rastreabilidade/lacunas.md`), principalmente P1 (pagamento) e P2 (contas separadas, ADR-001).
4. **Publicar os arquivos citados nos cards:** `alteracoes-banco-v2.md` (DI-004) e `alteracoes-banco-v3-performance.md` (DI-005, com os tempos medidos).
5. **Lacunas de cobertura:** exportar as telas que faltam (L-02) e desenhar diagramas de sequência para UC-02 e UC-17 (L-04).
6. **No board:** mover RF-54 a RF-61, RNF-06 e os cards TP de pagamento para fora do escopo; trocar "Daniele" por Matheus nos cards DI-012 e DI-019; atualizar o export (`tools/gitlab.json`) para trazer DC-02 e DI-006 a DI-010.
7. **No Figma:** corrigir os rótulos de RF das seções 02 e 04, o nome do tutor do Rex (João Pedro ou Carlos) e o "São Paulo, SP" no perfil da Marina.
8. **LICENSE:** o arquivo está vazio; escolher uma licença ou apagar.
9. **Slides da M3** (DI-018) no Figma, página `2814:122`.

## Como retomar

- Edite as fontes, nunca os arquivos gerados: catálogos em `tools/wdata.py`, textos em `tools/docs_*.py`, banco em `docs/06-banco-de-dados/schema.sql`. Depois rode `cd tools && sh build_docs.sh`.
- Para atualizar o export do board, substitua `tools/gitlab.json` (mesmo formato) e rode o build.
- **Figma:** arquivo `wsRPSWLGJeuN1d69uD3qlr`. Fonte das telas: página "ML3 - FLUXO - SD" (`2787:363`), o fluxo final sem pagamento. A "ML3 - FLUXO" (`2725:4`) é a versão anterior, com pagamento.
- **PR:** PR #1 (`amara` → `main`) em github.com/JoaoGuerini/Wagtail.
