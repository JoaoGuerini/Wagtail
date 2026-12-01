# Retrospectiva final

Fábrica de Software I · Milestone 3 (Final) · Qualidade

Balanço do semestre a partir das métricas do board e das dificuldades registradas nas entregas. As seções de autoavaliação e nota do cliente são preenchidas pela equipe na apresentação final.

## Números do semestre

| Métrica | Milestone 1 | Milestone 2 | Milestone 3 |
|:---|:---:|:---:|:---:|
| Cards | 203 | 96 | 15 |
| Lead time médio (dias) | 16,2 | 0,4 (lote) | 15,5 |
| Cycle time médio (dias) | 1,9 | 0,1 (lote) | 7,3 |
| Pico de WIP | 60 | 72 | 7 |

Detalhes e definições em [02-processo/metricas](../02-processo/metricas/README.md).

## Dificuldades e aprendizados

| Dificuldade | Aprendizado |
|:---|:---|
| A documentação da matéria listava entregas diferentes para o Milestone 2 | Conferir o template da milestone no GitLab antes de abrir os cards |
| Banco e telas evoluíram em paralelo e divergiram | Conferir cada tela contra o banco antes de fechar o modelo |
| Telas copiadas em várias páginas do Figma, cada uma numa versão | Ter uma página de fluxo padrão como fonte única das telas |
| Mudança de escopo (ex.: pagamento fora da plataforma) não voltou para os RF | Mudança de escopo precisa voltar para o RF e para o board |
| O banco passou por cinco versões até a v5 | Registrar cada ajuste (triggers, índices, tabelas removidas) no card da versão |
| Cards da M2 registrados em lote depois do trabalho | Mover o card para Doing quando o trabalho começa; só assim o cycle time mede algo |
| Numeração de casos de uso diferente entre catálogo e diagramas | Uma fonte única de IDs (tools/wdata.py) e documentos gerados a partir dela |

## O que manter

* Critérios de aceite em Gherkin com cenário de exceção em toda história e tela.
* Regras críticas garantidas no banco (triggers e índices únicos), não só na aplicação.
* Revisão por outro integrante antes de fechar o card.

## O que mudar num próximo semestre

* Registrar as monitorias e as horas trabalhadas no dia em que acontecem.
* Versionar no repositório cada versão do banco junto com o arquivo de alterações.
* Respeitar o WIP de 1 card por pessoa também perto do prazo.

## Autoavaliação 360°

Preencher coletivamente (modelo em [templates/autoavaliacao-360.md](../templates/autoavaliacao-360.md)).

| Integrante | Contribuição | Observações |
|:---|:---|:---|
| Amara Liz | _a preencher_ | _a preencher_ |
| Erik Vinícius | _a preencher_ | _a preencher_ |
| João Guerini | _a preencher_ | _a preencher_ |
| Mariana Zorzi | _a preencher_ | _a preencher_ |

## Nota do cliente

_A preencher com a nota e o comentário do cliente na apresentação final._
