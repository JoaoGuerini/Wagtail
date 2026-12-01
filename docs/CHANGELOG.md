# Histórico de versões

Fábrica de Software I · Milestone 3 (Final) · CHANGELOG

Mudanças relevantes da documentação e dos artefatos, da mais nova para a mais antiga.

## 2026-12-01 · Correções no Figma (ML3 - FLUXO - SD)

* Tela A04 fala em dois papéis na mesma conta; rótulos de RF das seções 02 e 04 corrigidos; tutor do Rex é Carlos em todas as telas; Marina Rocha e o endereço de referência em Vilhena (RO).
* As capturas em `04-prototipo/wireframes/` são de antes dessas correções; exportar de novo as telas A04, B02, B02b, B02c, B06, B07b, B_EMPTY, C03 e CH_C01 quando possível.

## 2026-12-01 · Decisões finais da revisão da Milestone 3

* P2 encerrada: vale uma conta por CPF com os dois papéis (ADR-001). RN07, RF-02, US-003 e US-004 reescritos com a troca de papel na mesma conta.
* P3 encerrada: a taxa de busca e entrega entra no total do serviço, sem coluna nova (RF-34).
* L-06 e L-10 encerradas: `disputes`, `dispute_entries` e outras tabelas sem RF ficam como suporte operacional (UC-17, SUP01); `pet_review_tags` ligada ao RF-45.
* L-08 encerrada: triggers e índices da v5 consolidam DI-004 e DI-005, sem benchmark medido.

## 2026-12-01 · Ajustes da revisão da PR da Milestone 3

* RF-34 passa para o épico Negociação e para o UC-08, com texto sem cobrança na plataforma; RNF-05 sem menção a dados financeiros nem ao RNF-06.
* Casos de uso de pagamento (UC-09 a UC-11) saem dos diagramas; `casos-de-uso-pagamento.svg` removido. Mapeamentos das 31 telas de pagamento removidos de `telas_ml3.py`.
* Guia de uso alinhado à conta única por CPF (ADR-001) e sem "repasse" no título do cuidador; sequência de criar conta termina na tela A08; estado `confirmed → cancelled` sem política inexistente.
* PM Canvas (`.md` e `.svg`) com RNF-01 a RNF-05 ativos. Registro de verificações das monitorias, diagrama de classes para impressão e ciclos de status de outras 5 entidades trazidos da `_v01_guerini`.
* Removidos `PROXIMOS-PASSOS.md` (notas internas) e o `LICENSE` vazio.

## 2026-12-01 · Conteúdo da branch _v01_guerini incorporado

* Design Thinking: personas, mapas de empatia, mapa de experiência e jornadas, com as telas do protótipo final.
* Características dos requisitos (IEEE 830), catálogo dos cards TP-001 a TP-080 ligados às telas finais e cards DC-02 e DI-006 a DI-010 no backlog.
* Métricas apresentadas nos slides da M1 e da M2, IFML e site map da M2 exportados do Figma e versão interativa do PM Canvas.
* RF-54 a RF-61, RNF-06 e as histórias deles marcados como fora do escopo (ADR-002); RF-34 marcado como adaptado.

## 2026-12-01 · Protótipo conferido com a página ML3 - FLUXO - SD

* As 159 telas da página ML3 - FLUXO - SD (fluxo final, sem pagamento) substituem as 35 telas exportadas de páginas antigas; os IDs T-* foram refeitos.
* Requisitos, histórias, casos de uso, matriz, site map, IFML e guia de uso regenerados com as telas novas.
* Divergências registradas: texto de contas separadas na tela A04 (P2) e rótulos de RF das seções 02 e 04 no Figma.

## 2026-12-01 · Documentação reorganizada em `docs/`

* Toda a documentação passa a seguir a estrutura de pastas `docs/01-visao` a `docs/09-entregas`, com `adr/` e `templates/`.
* Diagramas de casos de uso refeitos com o catálogo do grupo (UC-01 a UC-17); a numeração antiga (UC01 a UC21) foi aposentada.
* Novos artefatos: RFP reconstruído, glossário, BPMN do processo atual, fluxo do processo, gráfico de métricas, site map, modelos IFML, modelo conceitual, restrições OCL, matriz e malha de rastreabilidade, lacunas, ADRs e checklists de entrega.
* Requisitos e histórias de usuário passam a ser gerados do export do board, com os critérios de aceite em Gherkin.
* Saem as pastas antigas `MODELAGEM/`, `img/`, `arquivos/`, `banco_de_dados/`, `PROTOTIPO/`, `REQUISITOS/` e o `projeto.md`; o conteúdo foi distribuído nas pastas novas.

## 2026-11-30 · Índices do banco e wireframes

* Seção de índices de performance do banco v5 (26 índices compostos) e índices de cada tabela no dicionário de dados.
* 35 telas do fluxo padrão exportadas do Figma para `04-prototipo/wireframes` (T-PUB, T-TUT, T-CUI).
* Projeto renomeado de HERA para WAGTAIL.

## Milestone 3 (Final) · banco v5 e UML

* Banco `petssiter` v5 (MySQL 8.0+): 54 tabelas, 99 chaves estrangeiras e 21 triggers.
* Saem `service_fee_changes` e `extra_charges`, porque o pagamento passou a ser combinado fora da plataforma (P1).
* Diagramas de classes, modelo lógico, sequência, atividades e estados gerados a partir do banco.
* Casos de uso UC-12 a UC-17 acrescentados ao catálogo do grupo para cobrir requisitos que não tinham caso de uso.

## Milestone 2 · 20/10/2026

* 16 fluxos de protótipo (PT-01 a PT-16) e 80 telas planejadas (TP-001 a TP-080) no Figma.
* Site map, primeira versão do banco (56 tabelas e 104 chaves estrangeiras) e slides da apresentação.
* RF-34 e RF-54 a RF-61 incluídos no board.

## Milestone 1 · 15/09/2026

* PM Canvas publicado, RF-01 a RF-53, RNF-01 a RNF-06, regras de negócio e 135 histórias de usuário com critérios de aceite.
* Board Kanban montado no GitLab com as colunas `workflow::Opened`, `workflow::Doing` e `workflow::Closed`.
