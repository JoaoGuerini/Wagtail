# Pendências do Projeto — Wagtail (Petsitter de Bairro)

Checklist compartilhado da equipe (**Amara Liz, Erik Vinícius, João Guerini e Mariana Zorzi**) para o fechamento da **Milestone 3 (08/12/2026)** e da **Avaliação da Fábrica (15/12/2026)**.

> Toda a estrutura documental (`01-visao/` a `09-entregas/`, `adr/`, `templates/`) e o banco vigente (`06-banco-de-dados/schema.sql`, com 54 tabelas e 21 triggers sem fluxo de pagamentos no app) já estão organizados. Abaixo está apenas o que falta fechar.

---

## 1. Prioridade Alta — Obrigatório antes da Milestone 3 (`08/12/2026`)

| Feito | Pendência | Onde atualizar | Responsável |
|---|---|---|---|
| [ ] | **Métricas finais da Milestone 3 (`L-05`):** coletar Throughput, Lead Time, Cycle Time, WIP, entregas por integrante e print/CSV do GitLab após o fechamento do marco. | [02-processo/metricas/README.md](02-processo/metricas/README.md) · [projeto.md](projeto.md) · [09-entregas/milestone-3.md](09-entregas/milestone-3.md) | *A definir* |
| [ ] | **Reexportar diagramas visuais de EER do banco (`L-02`):** remover `extra_charges` e `service_fee_changes` dos diagramas visuais (`56 → 54` tabelas, alinhando com `schema.sql`). | [img/modelo_logico_bd.png](img/modelo_logico_bd.png) · [img/banco/er_servico_chat.png](img/banco/er_servico_chat.png) · [06-banco-de-dados/README.md](06-banco-de-dados/README.md) | *A definir* |
| [ ] | **Registrar monitoria presencial da M3:** preencher data, observações da orientação/monitoria e ações tomadas antes da entrega. | [08-qualidade/monitorias.md](08-qualidade/monitorias.md) | *A definir* |
| [ ] | **Finalizar slides de apresentação — Milestone 3 (`DI-018`):** concluir e revisar os slides na seção *"Apresentação · Milestone 3"* do Figma (peso `15 pts` no `DC-04`). | Figma (*Apresentação · Milestone 3*) · [02-processo/tickets.md](02-processo/tickets.md) · [09-entregas/milestone-3.md](09-entregas/milestone-3.md) | Mariana |
| [ ] | **Conferir detalhamento dos índices de performance da v3 (`DI-005`):** verificar se os ajustes específicos da v3 precisam de seção dedicada complementar além de `schema.sql` e [06-banco-de-dados/README.md](06-banco-de-dados/README.md). | [06-banco-de-dados/README.md](06-banco-de-dados/README.md) · [06-banco-de-dados/schema.sql](06-banco-de-dados/schema.sql) | Amara |
| [ ] | **Completar retrospectiva da M3 e pós-banca (`15/12`):** registrar dificuldades, aprendizados da entrega final e parecer da Avaliação da Fábrica. | [08-qualidade/retrospectiva-final.md](08-qualidade/retrospectiva-final.md) | *A definir* |
| [ ] | **Revisão e merge das branches no Git:** revisar as alterações desta branch (`_v01_guerini`) com toda a equipe, alinhar eventuais entregas de outras branches e consolidar em `main`. | Repositório Git / MRs | Toda a equipe |

---

## 2. Prioridade Média — Lacunas de Modelagem e Rastreabilidade

Detalhes técnicos e justificativas em [07-rastreabilidade/lacunas.md](07-rastreabilidade/lacunas.md).

| Feito | Pendência | Onde atualizar | Responsável |
|---|---|---|---|
| [ ] | **Expandir Casos de Uso (`L-01`):** incluir UCs formais para Autenticação/CPF/LGPD (`RF-01`–`RF-12`, `RF-50`–`RF-53`) e ações do ator `Staff` (`badge_requests`, `reports`, `account_blocks`, `disputes`). | [05-modelagem/casos-de-uso/README.md](05-modelagem/casos-de-uso/README.md) · [img/diagrama_casos_de_uso.png](img/diagrama_casos_de_uso.png) | *A definir* |
| [ ] | **Diagramas de sequência complementares (`L-03`):** adicionar fluxos de cadastro com bloqueio de CPF banido e análise de selo/denúncia pelo Staff. | [05-modelagem/sequencia/README.md](05-modelagem/sequencia/README.md) | *A definir* |
| [ ] | **Diagramas visuais de estados auxiliares (`L-04`):** gerar diagramas gráficos (SVG/PNG ou Mermaid) para `badge_requests`, `reports` e `disputes`, caso solicitado na banca. | [05-modelagem/estados/README.md](05-modelagem/estados/README.md) | *A definir* |
| [x] | **Catálogo integral de Histórias de Usuário (`L-06`):** sincronizadas todas as **135 histórias** (`US-001`–`US-135`), os `67` requisitos (`RF-01`–`RF-61`, `RNF-01`–`RNF-06`) e os **319 tickets ativos** (M1–M3). | [03-requisitos/historias-de-usuario.md](03-requisitos/historias-de-usuario.md) · [02-processo/tickets.md](02-processo/tickets.md) | Concluído |

---

## 3. Prioridade Baixa — Higiene e Fechamento do Repositório

| Feito | Pendência | Onde atualizar | Responsável |
|---|---|---|---|
| [ ] | **Definir ou remover `LICENSE` (`L-07`):** o arquivo existe na raiz com `0` bytes. | [LICENSE](LICENSE) | *A definir* |
| [ ] | **Verificar pasta `img/design_thinking/`:** adicionar exportações visuais de Personas, Mapas e Jornadas ou remover a pasta vazia. | `img/design_thinking/` · [03-requisitos/README.md](03-requisitos/README.md) | *A definir* |
| [ ] | **Atualizar status final pós-fechamento:** marcar todos os checkboxes concluídos e alterar o status de *Em andamento* para *Concluído*. | [09-entregas/milestone-3.md](09-entregas/milestone-3.md) · [README.md](README.md) · [CHANGELOG.md](CHANGELOG.md) | *A definir* |

---

## Como atualizar este arquivo

1. Antes de iniciar uma pendência, substitua `*A definir*` pelo seu nome na coluna **Responsável**.
2. Ao concluir, marque `[x]` na coluna **Feito** e atualize também o item correspondente em [07-rastreabilidade/lacunas.md](07-rastreabilidade/lacunas.md) e [09-entregas/milestone-3.md](09-entregas/milestone-3.md).
3. Consulte o fluxo padrão de branches e critérios de pronto em [CONTRIBUTING.md](CONTRIBUTING.md).
