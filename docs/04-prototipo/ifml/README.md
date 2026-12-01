# Modelos IFML

Fábrica de Software I · Milestone 2 · Protótipo

Modelos de interação no padrão IFML (Interaction Flow Modeling Language, OMG) para os dois fluxos centrais do Wagtail. Cada contêiner de tela corresponde a uma tela exportada (T-*).

## Notação

| Elemento | Desenho | Significa |
|:---|:---|:---|
| ViewContainer | Retângulo com título | Tela ou janela |
| ViewComponent | Retângulo interno com estereótipo «List», «Details» ou «Form» | Bloco de conteúdo da tela |
| Event | Círculo pequeno na borda | Ação do usuário (toque em botão ou item) |
| NavigationFlow | Seta contínua | Leva para outra tela |
| Action | Hexágono | Processamento no sistema (grava, valida, notifica) |
| DataFlow | Seta tracejada | Passagem de parâmetro (ex.: o cuidador escolhido) |

## 1. Tutor solicita serviço

Da busca ao envio da solicitação (UC-02 e UC-03; RF-20 a RF-24, RF-33, RF-35, RF-36, RF-38).

![IFML: tutor solicita serviço](ifml-tutor-solicitar-servico.svg)

Telas: T-TUT-02 → T-TUT-03 → T-TUT-04 → T-TUT-09 → T-TUT-10 → T-TUT-11. A ação "Verificar compatibilidade" barra o envio de pet incompatível (RN04) e registra a tentativa; a ação "Criar solicitação" grava o serviço como pendente e manda o cartão no chat.

## 2. Cuidador responde ao pedido

Da agenda à resposta (UC-06; RF-37, RF-49).

![IFML: cuidador responde pedido](ifml-cuidador-responder-pedido.svg)

Telas: T-CUI-01 → T-CUI-07 → (aceitar) termos, ou T-CUI-08 (recusar com motivo). As ações "Aceitar pedido" e "Recusar pedido" mudam o status do serviço e notificam o tutor.
