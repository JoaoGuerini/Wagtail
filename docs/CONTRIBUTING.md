# Como contribuir

Fábrica de Software I · Milestone 3 (Final) · Regras do repositório

Regras combinadas pela equipe para manter a documentação consistente.

## Fluxo de trabalho

1. Abra ou pegue um card no [board](https://gitlab.fslab.dev/fabrica-de-software-i-2026/projeto7) e mova para `workflow::Doing` só quando começar (limite de 1 card em Doing por pessoa; cards `DC` guarda-chuva não contam).
2. Trabalhe em uma branch própria e faça commits pequenos.
3. Peça a revisão de outro integrante antes de fechar o card.
4. Mova para `workflow::Closed` só com o checklist de Definition of Done completo.

## Commits

* Mensagem em português, no imperativo e com até 72 caracteres no título (ex.: "Documenta índices de performance do banco v5").
* No corpo, explique o que mudou e por quê. Cite os IDs afetados (RF-xx, UC-xx, DI-xxx).

## Documentos

* Todo arquivo novo abre com o título e a linha "Fábrica de Software I · Milestone N · assunto".
* Use sempre os IDs fixos (ACT, UC, RF, RNF, RN, US, T-PUB/T-TUT/T-CUI). A lista está no [índice](README.md#convenções-de-ids).
* Não renumere requisitos, histórias ou casos de uso. Se um item sair do escopo, marque como fora do escopo e registre no [CHANGELOG](CHANGELOG.md).
* Toda decisão que muda o banco ou o produto vira um ADR em [adr/](adr/README.md).
* Datas e números só entram com fonte (board, script do banco, slides). O que não tem fonte fica como "a preencher".

## Arquivos gerados

Tabelas de requisitos, histórias, matriz, métricas e diagramas são gerados pelos scripts de `tools/`. Para mudar um deles, altere a fonte (`gitlab.json`, `schema.json` ou os catálogos de `tools/wdata.py`) e rode:

```bash
cd tools
sh build_docs.sh
```

O banco é editado no script [schema.sql](06-banco-de-dados/schema.sql). Depois de mudar o script, rode `python -I parse_sql.py ../docs/06-banco-de-dados/schema.sql schema.json` antes do `build_docs.sh`.
