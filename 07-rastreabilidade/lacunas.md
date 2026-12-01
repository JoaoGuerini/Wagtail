# Lacunas e Órfãos de Rastreabilidade — Wagtail

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · 2026/2 · Milestone 3.

Este documento audita objetivamente a malha de rastreabilidade do projeto ([matriz.md](matriz.md)), respondendo às quatro perguntas fundamentais de rastreabilidade e listando os elos que ainda precisam de complemento ou sincronização.

---

## 1. Resumo das quatro perguntas de rastreabilidade

| Pergunta | Resposta atual | Situação |
|---|---|---|
| **Toda História de Usuário tem Caso de Uso?** | Não integralmente. Histórias de Meus Pets, Busca, Oferta, Chat, Termos e Avaliação ligam-se a `UC01`–`UC08`; histórias de Conta/CPF, Notificações, Denúncia e LGPD (`RF-01`–`RF-09`, `RF-50`–`RF-53`) têm telas e tabelas, mas não têm `UC` próprio no diagrama atual. | Parcial (`L-01`) |
| **Todo dado do protótipo existe em classe/tabela?** | Sim, na camada física (`schema.sql` tem 54 tabelas alinhadas ao fluxo sem pagamentos `ML3 - FLUXO - SD`). A ressalva está nos PNGs de EER da M2, que ainda mostram 2 tabelas removidas (`56` vs `54`). | Sim, com ressalva (`L-02`) |
| **Todo cenário principal tem diagrama de sequência?** | Não. Há diagramas de sequência para o ciclo de serviço/termos e para cadastro de pet/busca compatível; faltam sequências dedicadas para cadastro com CPF/banimento, selo profissional (`badge_requests`) e denúncia/LGPD. | Parcial (`L-03`) |
| **Toda entidade com `status` tem máquina de estados?** | Sim para `services.status` (diagrama UML dedicado em `img/diagrama_estados_servico.png`) e tabela de ciclos em [05-modelagem/estados/README.md](../05-modelagem/estados/README.md); `badge_requests`, `reports`, `disputes` e `users` ainda não possuem SVG individual de estados. | Sim, com ressalva (`L-04`) |

---

## 2. Catálogo de lacunas verificadas

| ID | Lacuna observada | Onde aparece | Ação recomendada |
|---|---|---|---|
| **L-01** | **Casos de uso faltantes para Autenticação, Notificações, Segurança/Denúncia e Staff:** `UC01`–`UC08` cobrem os fluxos centrais de Tutor e Cuidador, mas `RF-01`–`RF-12` e `RF-50`–`RF-53` (assim como ações de `staff_users` em `badge_requests`, `reports`, `account_blocks` e `disputes`) não possuem UC formal no diagrama. | [05-modelagem/casos-de-uso/README.md](../05-modelagem/casos-de-uso/README.md) · [matriz.md](matriz.md) | Expandir o catálogo de Casos de Uso ou formalizar o ator `Staff` no diagrama de casos de uso (`UC09`–`UC11` financeiros foram arquivados na `ADR 0001`). |
| **L-02** | **Diagramas visuais de EER do M2 com 56 tabelas vs `schema.sql` com 54 tabelas:** `img/modelo_logico_bd.png` e `img/banco/er_servico_chat.png` ainda exibem `extra_charges` e `service_fee_changes`. | [06-banco-de-dados/README.md](../06-banco-de-dados/README.md) · [divergencias-m2.md](../05-modelagem/ocl/divergencias-m2.md) | Reexportar os dois PNGs de EER a partir do esquema vigente de 54 tabelas antes da entrega final da M3. |
| **L-03** | **Cobertura parcial de diagramas de sequência:** apenas 2 fluxos críticos estão detalhados em [05-modelagem/sequencia/README.md](../05-modelagem/sequencia/README.md). | [05-modelagem/sequencia/README.md](../05-modelagem/sequencia/README.md) | Adicionar diagramas de sequência para cadastro com validação de CPF banido e para análise de selo/denúncia pelo Staff. |
| **L-04** | **Entidades auxiliares com `status` sem diagrama gráfico próprio:** apenas `services.status` possui diagrama visual exportado (`diagrama_estados_servico.png`). | [05-modelagem/estados/README.md](../05-modelagem/estados/README.md) | Documentar ou exportar diagramas visuais de estados para `badge_requests`, `reports` e `disputes` se exigido na banca. |
| **L-05** | **Métricas da Milestone 3 e export CSV pendentes:** o repositório possui métricas consolidadas de M1 e M2, mas ainda aguarda fechamento da M3 (08/12/2026). | [02-processo/metricas/README.md](../02-processo/metricas/README.md) | Coletar métricas finais do GitLab no encerramento da M3 e registrar sem estimativas. |
| ~~**L-06**~~ | ~~**Catálogo individualizado de Histórias de Usuário (`US-001` a `US-135`):**~~ **Resolvida na auditoria de tickets M1–M3.** Todas as **135 histórias** (`US-001` a `US-135`), os **67 requisitos** (`RF-01`–`RF-61` e `RNF-01`–`RNF-06`), os **96 itens de protótipo** (`PT-01`–`PT-16` / `TP-001`–`TP-080`) e os **21 itens ativos da M3** (`DC-01`–`DC-04` / `DI-001`–`DI-018`) foram sincronizados (**319 tickets ativos**; `DI-015` ausente e `DI-019` removida a pedido). | [historias-de-usuario.md](../03-requisitos/historias-de-usuario.md) · [tickets.md](../02-processo/tickets.md) · [matriz.md](matriz.md) | **Resolvida** — manter sincronizado em caso de novas issues na M3. |
| **L-07** | **Arquivo `LICENSE` vazio na raiz:** o arquivo existe com 0 bytes. | [LICENSE](../LICENSE) | Definir o texto de licença (ex.: MIT) ou remover se não aplicável antes da entrega final. |

## Veja também

* [Matriz de Rastreabilidade](matriz.md)
* [Malha de Rastreabilidade](malha-rastreabilidade.svg)
* [Monitorias de Qualidade](../08-qualidade/monitorias.md)
