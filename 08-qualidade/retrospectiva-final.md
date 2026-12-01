# Retrospectiva Final — Wagtail (Petsitter de Bairro)

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · 2026/2.

Consolidação das dificuldades enfrentadas, aprendizados obtidos e evolução de escopo ao longo dos marcos da disciplina.

## 1. Dificuldades e aprendizados por Milestone (registrados)

| Fase | O que travou (Dificuldades) | O que aprendemos (Aprendizados) |
|---|---|---|
| **Milestone 1 (15/09/2026)** | Separar requisito de solução na conversa com o cliente; prioridades pendentes de validação; manter o board atualizado durante o trabalho. | A RFP traz a oportunidade de negócio, não as regras prontas; rastreabilidade `RF → US → issue` organiza e divide o trabalho; métrica sem período de coleta não gera leitura confiável. |
| **Milestone 2 (20/10/2026)** | Documentação da matéria listava entregas divergentes para a M2; banco de dados e telas evoluíram em paralelo e divergiram; telas copiadas em várias páginas do Figma em versões distintas. | Conferir cada tela contra o banco antes de fechar o modelo; manter uma página de fluxo padrão como fonte única das telas (`ML3 - FLUXO - SD`); toda mudança de escopo (como a remoção dos pagamentos no app) precisa refletir simultaneamente nos RFs, no banco e no protótipo. |
| **Milestone 3 (08/12/2026)** | *Em andamento — consolidar após o encerramento da M3 e a Banca da Fábrica (15/12/2026).* | *Registrar aprendizados finais da entrega M3 e feedback da avaliação.* |

---

## 2. Principais evoluções de produto e arquitetura

1. **Remoção do processamento de pagamentos no app ([ADR 0001](../adr/0001-remocao-pagamentos-no-aplicativo.md)):** reduziu riscos regulatórios e complexidade técnica na fase de Fábrica I, mantendo o valor de referência no resumo e transferindo o acerto para o chat interno.
2. **Conta única com múltiplos papéis ([ADR 0002](../adr/0002-conta-unica-com-multiplos-papeis.md)):** evoluiu a antiga regra `RN07` da M1, permitindo que o mesmo usuário atue como Tutor (tema roxo) e Cuidador (tema verde) sem duplicar cadastro de CPF.
3. **Blindagem de regras críticas no SGBD ([ADR 0003](../adr/0003-mysql-8-triggers-para-regras-criticas.md)):** 21 triggers no MySQL garantem imutabilidade de termos e logs LGPD, faixas de avaliação, proteção de notificações essenciais e trilha automática de status.
4. **Reorganização documental no padrão da disciplina:** separação modular em pastas `01-visao` a `09-entregas`, `adr/` e `templates/`, preservando [projeto.md](../projeto.md) como visão consolidada única.

---

## 3. Pontos de atenção para continuidade (próximo grupo / implementação)

* Consultar [07-rastreabilidade/lacunas.md](../07-rastreabilidade/lacunas.md) antes de iniciar a implementação de backend/frontend, especialmente os itens `L-01` (UCs de Conta/Staff), `L-02` (atualização visual dos EERs da M2) e `L-05` (métricas finais da M3).
* Utilizar [06-banco-de-dados/schema.sql](../06-banco-de-dados/schema.sql) e a página `ML3 - FLUXO - SD` do Figma como fontes oficiais de verdade.

## Veja também

* [Monitorias de Qualidade](monitorias.md)
* [Retrospectiva SWEBOK](retrospectiva-swebok.md)
* [Entregas M3](../09-entregas/milestone-3.md)
