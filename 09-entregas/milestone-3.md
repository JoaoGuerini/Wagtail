# Milestone 3: Banco Final, Consolidação Sem Pagamentos, Rastreabilidade e Banca

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · 2026/2 · **Entrega em 08/12/2026 (Em andamento)** · **Avaliação da Fábrica em 15/12/2026**.

Checklist de entrega final para fechamento do **Milestone 3** (período de 21/10 a 08/12/2026).

## Checklist

| Feito | Entrega | Artefato | Critério de verificação |
|---|---|---|---|
| [x] | Consolidação do protótipo sem pagamentos | [04-prototipo/README.md](../04-prototipo/README.md) | Página única `ML3 - FLUXO - SD` no Figma (159 telas em 9 seções, pagamento combinado no chat) |
| [x] | Banco de dados final (`v5`) | [schema.sql](../06-banco-de-dados/schema.sql), [dicionario-de-dados.md](../06-banco-de-dados/dicionario-de-dados.md), [modelo-conceitual.svg](../06-banco-de-dados/modelo-conceitual.svg) | 54 tabelas, 398 colunas, 99 FKs e 21 triggers sem tabelas financeiras |
| [x] | Restrições OCL e Divergências | [ocl/README.md](../05-modelagem/ocl/README.md), [divergencias-m2.md](../05-modelagem/ocl/divergencias-m2.md) | Invariantes mapeadas às 21 triggers e registro da evolução M2 → M3 |
| [x] | Decisões de Arquitetura (ADRs) | [adr/README.md](../adr/README.md) | ADRs `0001` a `0004` documentados |
| [x] | Rastreabilidade completa | [matriz.md](../07-rastreabilidade/matriz.md), [lacunas.md](../07-rastreabilidade/lacunas.md), [malha-rastreabilidade.svg](../07-rastreabilidade/malha-rastreabilidade.svg) | Matriz ponta a ponta e auditoria transparente de lacunas (`L-01`–`L-07`) |
| [x] | Retrospectiva SWEBOK e Templates | [retrospectiva-swebok.md](../08-qualidade/retrospectiva-swebok.md), [templates/](../templates/adr.md) | Avaliação por área SWEBOK e modelos padronizados |
| [ ] | Atualização visual dos PNGs de EER (`L-02`) | [modelo_logico_bd.png](../img/modelo_logico_bd.png), [er_servico_chat.png](../img/banco/er_servico_chat.png) | Reexportar imagens removendo `extra_charges` e `service_fee_changes` (56 → 54 tabelas) |
| [ ] | Métricas finais da Milestone 3 (`L-05`) | [02-processo/metricas/README.md](../02-processo/metricas/README.md) | Exportar e registrar Throughput, Lead Time, Cycle Time e WIP finais da M3 |
| [ ] | Monitoria presencial e Retrospectiva pós-banca | [monitorias.md](../08-qualidade/monitorias.md), [retrospectiva-final.md](../08-qualidade/retrospectiva-final.md) | Registrar parecer da monitoria M3 e resultados da Avaliação da Fábrica (15/12) |

## Veja também

* [Milestone 1](milestone-1.md)
* [Milestone 2](milestone-2.md)
* [Lacunas de Rastreabilidade](../07-rastreabilidade/lacunas.md)
