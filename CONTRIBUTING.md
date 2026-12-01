# Como Contribuir — Wagtail (Petsitter de Bairro)

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · 2026/2.

Este guia padroniza o fluxo de trabalho no quadro Kanban, nomeação de arquivos, atualização de documentação e critério de pronto para os integrantes do projeto **Wagtail**.

## 1. Fluxo de trabalho no quadro Kanban (GitLab)

1. Toda tarefa nasce de uma issue vinculada a um requisito (`RF`/`RNF`), história (`US`) ou entregável de milestone.
2. Mova a label `workflow::` no momento real de início (`workflow::Doing`) e conclusão (`workflow::Review` → `workflow::QA` → `workflow::Closed`), evitando fechamentos em lote no fim da semana para manter métricas confiáveis de *Lead Time* e *Cycle Time*.
3. Registre na issue os IDs impactados (`RF-XX`, `US-XXX`, `UCXX`, códigos de tela do Figma ou tabelas de `schema.sql`).

## 2. Organização e nomenclatura de arquivos

* Utilize nomes de diretórios e novos arquivos em **`kebab-case`** minúsculo e sem acentos (ex.: `03-requisitos/requisitos-funcionais.md`).
* Utilize os modelos da pasta [templates/](templates/adr.md) ao criar novos requisitos, histórias, casos de uso ou ADRs.
* Decisões estruturais relevantes devem gerar um novo ADR em [adr/](adr/README.md) em vez de sobrescrever decisões anteriores aceitas.

## 3. Sincronização obrigatória entre artefatos

Sempre que uma regra de negócio ou tela mudar:

1. **Requisitos:** atualizar [03-requisitos/requisitos-funcionais.md](03-requisitos/requisitos-funcionais.md) e [03-requisitos/backlog.md](03-requisitos/backlog.md).
2. **Protótipo:** atualizar a página oficial `ML3 - FLUXO - SD` no Figma e a catalogação em [04-prototipo/](04-prototipo/README.md).
3. **Modelagem e Banco:** atualizar os diagramas UML/OCL em [05-modelagem/](05-modelagem/README.md) e o script [06-banco-de-dados/schema.sql](06-banco-de-dados/schema.sql) + [dicionario-de-dados.md](06-banco-de-dados/dicionario-de-dados.md).
4. **Rastreabilidade:** atualizar [07-rastreabilidade/matriz.md](07-rastreabilidade/matriz.md) e registrar eventuais divergências temporárias em [05-modelagem/ocl/divergencias-m2.md](05-modelagem/ocl/divergencias-m2.md) ou [07-rastreabilidade/lacunas.md](07-rastreabilidade/lacunas.md).

## 4. Critério de pronto (*Definition of Done*)

* Conteúdo alinhado à decisão vigente (sem fluxo financeiro dentro do app).
* Links relativos entre arquivos `.md` e imagens (`img/`) conferidos e funcionando.
* Nenhuma informação sensível (senhas, chaves, tokens) versionada no repositório.
* Alteração registrada no [CHANGELOG.md](CHANGELOG.md) quando impactar entrega de milestone.
