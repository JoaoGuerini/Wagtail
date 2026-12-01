# Entrega · Milestone 3 (Final)

Fábrica de Software I · Milestone 3 (Final) · Entregas

**Período:** 21/10 a 08/12/2026 · **Entrega:** 08/12/2026 · **Situação:** Em andamento  
**Template do GitLab:** Milestone 3 (Final) — Semanas 13ª–18ª (Monitoria: 16ª semana · Apresentação final: 18ª semana, 10–15 min)

**Conteúdo planejado (PM Canvas):** Banco de dados final (v5), diagramas UML, processos e documentação do projeto.

## Checklist de entrega

- [x] Modelagem do Banco de Dados (10 pts): [06-banco-de-dados](../06-banco-de-dados/README.md): script v5, dicionário, modelos conceitual e lógico (DC-01)
- [x] Diagramas UML (20 pts): [05-modelagem](../05-modelagem/README.md): casos de uso, classes, sequência, atividades, estados e OCL (DC-02, DI-006 a DI-010)
- [x] Processos (5 pts): [02-processo](../02-processo/README.md): fluxo do processo e BPMN as-is
- [x] Documentação do Projeto (40 pts): Esta pasta `docs/` (índice em [README.md](../README.md)); requisitos (DI-012) e guia de uso (DI-013)
- [ ] Apresentação (15 pts): Página SLIDES MILESTONE 3 do Figma (DI-018 em andamento)
- [ ] Auto-avaliação (5 pts): _a preencher_ ([retrospectiva-final.md](../08-qualidade/retrospectiva-final.md#autoavaliação-360))
- [ ] Nota do Cliente (5 pts): _a preencher_

## Descrição do produto

O Wagtail liga tutores de pets a cuidadores do bairro, do primeiro contato ao fim do serviço: cadastro dos pets, busca por proximidade e compatibilidade, chat, solicitação formal, termo de serviço aceito pelos dois lados e avaliação nos dois sentidos. Visão completa em [01-visao](../01-visao/README.md).

## Equipe

| Integrante | Usuário | Frentes no board |
|:---|:---|:---|
| Amara Liz | `amara-liz` | Banco de dados (DC-01) e protótipo de conta e oferta do cuidador (PT-01 a PT-04) |
| Erik Vinícius | `erik-beatto` | Diagramas UML (DC-02) e protótipo de selo, chat, solicitação, termos e pagamento (PT-05 a PT-08) |
| João Guerini | `joao-pasquali` | README, requisitos consolidados e guia de uso (DC-03) e protótipo de pets, avaliações e acompanhamento (PT-09 a PT-12) |
| Mariana Zorzi | `mariana-zorzi` | Site map, glossário e slides (DC-04) e protótipo de conta, busca e segurança (PT-13 a PT-16) |

## Métricas do processo (Kanban)

| Métrica | Valor |
|:---|:---|
| Cards no período | 15 |
| Concluídos | 9 |
| Cycle time (média · mediana) | 7,3 · 4,8 dias |
| Lead time (média · mediana) | 15,5 · 10,0 dias |
| Throughput | 1,9 cards por semana |
| WIP (pico diário) | 7 |
| Rework rate | 1 de 15 cards voltaram para Doing (7%) |

Números apresentados nos slides (painel do FSLab, 27/10 a 08/12/2026): throughput de 11 entregas, lead time médio de 15,1 dias e WIP de 3 (João 2, Mariana 1; idade média de 24 dias). Entregas por pessoa: Amara Liz 6, Mariana Zorzi 3 e João Guerini 2.

Fonte e definições: [02-processo/metricas](../02-processo/metricas/README.md).

## Dificuldades encontradas e aprendizagem com o processo

| Dificuldade | Aprendizagem |
|:---|:---|
| Banco e telas evoluíram em paralelo e divergiram | Conferir cada tela contra o banco antes de fechar o modelo |
| O banco passou por cinco versões até a v5 | Registrar cada ajuste no card da versão |
| Numeração de casos de uso diferente entre catálogo e diagramas | Uma fonte única de IDs e documentos gerados a partir dela |
