# Monitorias de Qualidade — Wagtail

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · 2026/2 · Milestones M1, M2 e M3.

Monitoria, neste projeto, é o registro cumulativo das verificações de qualidade executadas sobre os artefatos de requisitos, prototipação, modelagem UML e banco de dados (`schema.sql`), além dos apontamentos feitos nas revisões de disciplina. Uma linha nova por medição; registros anteriores não são apagados.

## Quando monitorar

* Antes da entrega de cada milestone (`M1`, `M2`, `M3`).
* Após qualquer alteração estrutural em [06-banco-de-dados/schema.sql](../06-banco-de-dados/schema.sql) ou no fluxo do Figma (`ML3 - FLUXO - SD`).
* Após mudanças de escopo ou regras de negócio (ex.: remoção dos pagamentos no app, evolução de papéis ou regras LGPD).

## Verificações aplicáveis ao repositório

| Verificação | O que confere | Fonte / Evidência |
|---|---|---|
| **Consistência SQL × Dicionário × UML** | Contagem de tabelas (`54`), colunas (`398`), FKs (`99`) e triggers (`21`) sem tabelas de pagamento | [schema.sql](../06-banco-de-dados/schema.sql) · [dicionario-de-dados.md](../06-banco-de-dados/dicionario-de-dados.md) · [classes/README.md](../05-modelagem/classes/README.md) |
| **Aderência Protótipo × Requisitos** | Cobertura das 159 telas de `ML3 - FLUXO - SD` contra `RF-01`–`RF-53` sem fluxo financeiro | [04-prototipo/site-map.md](../04-prototipo/site-map.md) · [07-rastreabilidade/matriz.md](../07-rastreabilidade/matriz.md) |
| **Conformidade LGPD e Auditoria** | Criptografia/hash de CPF, endereço oculto até `confirmed`, logs imutáveis e aceites de termos | [ADR 0004](../adr/0004-privacidade-lgpd-criptografia-e-auditoria.md) · [05-modelagem/ocl/README.md](../05-modelagem/ocl/README.md) |
| **Integridade da Documentação** | Links relativos entre pastas `01`–`09`, `adr/`, `templates/` e `img/` sem referências quebradas | Verificação estática nos arquivos `.md` |

## Registro de verificações

| Data | Verificação | Resultado observado | Ação / Encaminhamento |
|---|---|---|---|
| **2026-09-15** | Revisão de fechamento do **Milestone 1** | PM Canvas, RFP, requisitos iniciais, histórias e métricas M1 (`196` entregas no board, Lead Time `15,8d`) entregues; identificadas pendências de priorização e padronização do board. | Reforçar atualização diária de labels `workflow::` e rastreabilidade `RF → US → issue`. |
| **2026-10-20** | Revisão de fechamento do **Milestone 2** | Wireframes, Site Map, UML e EER produzidos (`147` entregas, Lead Time `10,7d`). Identificada evolução paralela entre telas do Figma e banco, além da presença de tabelas transitórias (`56` tabelas no EER visual). | Consolidar página única `ML3 - FLUXO - SD` no Figma e alinhar banco à remoção de pagamentos. |
| **2026-12-01** | Auditoria estrutural de **Milestone 3** (`schema.sql` × Dicionário × UML × Documentação) | `schema.sql` verificado com `54` tabelas e `21` triggers sem tabelas financeiras; dicionário e UML de classes alinhados. Identificadas lacunas `L-01` a `L-07` (PNGs de EER da M2 ainda com `56` tabelas, ausência de UC explícito para Conta/Staff e ausência das métricas finais da M3). | Lacunas catalogadas em [07-rastreabilidade/lacunas.md](../07-rastreabilidade/lacunas.md) e divergências em [divergencias-m2.md](../05-modelagem/ocl/divergencias-m2.md). |
| *Pendente* | Monitoria presencial M3 com orientação da disciplina | *A preencher com data, parecer do professor/monitor e ajustes solicitados antes de 08/12/2026.* | Registrar resultado antes do fechamento de [milestone-3.md](../09-entregas/milestone-3.md). |

## Modelo de registro para novas medições

```markdown
| AAAA-MM-DD | Tipo de verificação / Monitoria | Resultado observado | Ação / Issue |
```

## Veja também

* [Retrospectiva SWEBOK](retrospectiva-swebok.md)
* [Retrospectiva Final](retrospectiva-final.md)
* [Lacunas de Rastreabilidade](../07-rastreabilidade/lacunas.md)
