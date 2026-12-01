# Modelos IFML

Fábrica de Software I · Milestone 3 (Final) · Protótipo

Modelos de interação no padrão IFML (Interaction Flow Modeling Language, OMG) para os dois fluxos centrais do Wagtail. Cada contêiner de tela corresponde a uma tela da página ML3 - FLUXO.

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

Telas: [T-TUT-44 · B01](../wireframes/tutor/44-b01-periodo-da-busca.png) → [T-TUT-52 · B06](../wireframes/tutor/52-b06-resultados-compativeis.png) → [T-TUT-53 · B07](../wireframes/tutor/53-b07-perfil-completo-priya-r.png) → [T-TUT-60 · CH01](../wireframes/tutor/60-ch01-chat-com-marina-rocha.png) → [T-TUT-63 · REQ01](../wireframes/tutor/63-req01-solicitar-servico.png) → [T-TUT-66 · REQ03](../wireframes/tutor/66-req03-revisar-solicitacao.png). A ação "Verificar compatibilidade" barra o envio de pet incompatível (RN04), mostra o motivo ([T-TUT-64 · REQ02](../wireframes/tutor/64-req02-pet-incompativel.png)) e registra a tentativa; a ação "Criar solicitação" grava o serviço como pendente e manda o cartão no chat ([T-TUT-67 · REQ04](../wireframes/tutor/67-req04-solicitacao-enviada-no-chat.png)).

## 2. Cuidador responde ao pedido

Da agenda à resposta (UC-06; RF-37, RF-49).

![IFML: cuidador responde pedido](ifml-cuidador-responder-pedido.svg)

Telas: [T-CUI-01 · C01](../wireframes/cuidador/01-c01-home-cuidador-agenda-de-hoje.png) → [T-CUI-31 · SV01c](../wireframes/cuidador/31-sv01c-cuidador-pedido-pendente.png) → (aceitar) [T-CUI-34 · SV05c](../wireframes/cuidador/34-sv05c-cuidador-aceita-falta-seu-aceite.png), ou [T-CUI-32 · REQ_RECUSAR](../wireframes/cuidador/32-req-recusar-recusar-com-motivo.png) (recusar com motivo) → [T-CUI-33 · SV02c](../wireframes/cuidador/33-sv02c-cuidador-pedido-recusado.png). As ações "Aceitar pedido" e "Recusar pedido" mudam o status do serviço e notificam o tutor.
