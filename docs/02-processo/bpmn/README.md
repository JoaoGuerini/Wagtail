# Processo atual (as-is)

Fábrica de Software I · Milestone 1 · Processo

Como tutores de Vilhena encontram alguém para cuidar do pet hoje, sem o Wagtail. O modelo está em BPMN 2.0: [processo-as-is.bpmn](processo-as-is.bpmn) abre no [bpmn.io](https://demo.bpmn.io/) ou no Camunda Modeler.

![Processo as-is](processo-as-is.svg)

## Problemas que o modelo mostra

| Ponto do processo | Problema | Como o Wagtail resolve |
|:---|:---|:---|
| Postar pedido no grupo | Depende de quem está no grupo e de quem viu a mensagem | Busca por período e raio (RF-20, RF-21) |
| Indicações de conhecidos | Sem avaliação nem histórico de quem cuida | Reputação e avaliações (RF-43, RF-46) |
| Conversa no privado | Telefone pessoal exposto; nada fica registrado | Chat interno (RF-35, US-040) |
| Saber se aceita o animal | Descoberto só na conversa | Filtros de aceite e compatibilidade (RF-22, RF-27, RN04) |
| Combinar verbalmente | Sem termo de responsabilidade em caso de incidente | Termo aceito pelos dois lados (RF-40, RN02) |
| Pagar | Combinado à parte, sem garantia | Pagamento pela plataforma com valor retido até a conclusão, no protótipo (RF-55); sem tabelas no banco v5 (P1) |
