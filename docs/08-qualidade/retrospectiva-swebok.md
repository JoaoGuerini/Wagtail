# Retrospectiva pelo SWEBOK

Fábrica de Software I · Milestone 3 (Final) · Qualidade

Balanço do projeto pelas áreas de conhecimento do SWEBOK (Guide to the Software Engineering Body of Knowledge, IEEE). Para cada área: o que a equipe praticou, onde está a evidência e o que melhorar.

| Área de conhecimento | O que fizemos | Evidência | O que melhorar |
|:---|:---|:---|:---|
| Requisitos de software | Elicitação com o cliente e a mentoria, 61 RF, 6 RNF, 7 regras de negócio e 135 histórias com critérios de aceite em Gherkin. | [03-requisitos](../03-requisitos/README.md) | Mudanças de escopo (pagamento) não voltaram para os RF na hora (P1). A validação com o cliente ficou "a validar" em vários requisitos. |
| Arquitetura e design de software | Modelo de domínio em classes, decisões registradas em ADR e protótipo de interação (IFML). | [05-modelagem](../05-modelagem/README.md), [adr](../adr/README.md) | As decisões de banco e produto foram registradas tarde, só na M3. |
| Modelos e métodos de engenharia de software | UML (casos de uso, classes, sequência, atividades, estados), BPMN, IFML, OCL e modelo entidade-relacionamento. | [05-modelagem](../05-modelagem/README.md), [06-banco-de-dados](../06-banco-de-dados/README.md) | A numeração dos casos de uso divergiu entre o catálogo e os diagramas até a reorganização (ADR-009). |
| Construção de software | Fora do escopo da Fábrica de Software I. O script do banco (MySQL 8) é o único artefato executável. | [schema.sql](../06-banco-de-dados/schema.sql) | — |
| Testes de software | Critérios de aceite em Gherkin e campo "como se prova" em cada requisito, prontos para virar testes. | [historias-de-usuario.md](../03-requisitos/historias-de-usuario.md) | Não houve teste do script do banco com dados de exemplo nem medição registrada dos índices (DI-005). |
| Gerência de configuração | Repositório Git com histórico, board no GitLab e arquivos gerados por script a partir de fontes únicas. | [tools/](../../tools/README.md), [CHANGELOG](../CHANGELOG.md) | Telas copiadas em várias páginas do Figma, cada uma numa versão; versões v2 e v3 do banco sem arquivo no repositório. |
| Gerência de engenharia de software | PM Canvas, planejamento por milestones, orçamento e riscos. | [pm-canvas.md](../01-visao/pm-canvas.md) | WIP acima do limite perto dos prazos da M3. |
| Processo de engenharia de software | Kanban com WIP 1, cards por família (RF/US, PT/TP, DC/DI) e Definition of Done. | [02-processo](../02-processo/README.md) | Na M2 os cards foram registrados em lote depois do trabalho, o que tirou o valor das métricas. |
| Qualidade de software | Revisão por outro integrante em todos os cards, triggers que garantem regras no banco e rastreabilidade RF → UC → US → tela → tabela. | [07-rastreabilidade](../07-rastreabilidade/README.md) | Lacunas de telas e de diagramas de sequência para parte dos casos de uso. |
| Segurança de software | CPF em hash, colunas criptografadas, logs imutáveis e exclusão de dados conforme a LGPD. | [ADR-003](../adr/ADR-003-cpf-em-hash-e-criptografado.md), [ADR-004](../adr/ADR-004-registros-imutaveis.md) | Política de retenção de dados ainda sem prazos definidos. |
| Prática profissional | Trabalho com cliente real, apresentações e autoavaliação a cada milestone. | [09-entregas](../09-entregas/README.md) | Registro das monitorias e da nota do cliente incompleto. |
| Economia da engenharia de software | Orçamento de R$ 12.613,20 calculado por horas da equipe e custo de ferramenta. | [pm-canvas.md](../01-visao/pm-canvas.md) | Horas reais não foram registradas para comparar com as 150 h previstas por pessoa. |
