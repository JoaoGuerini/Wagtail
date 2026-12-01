# Modelos IFML

Fábrica de Software I · Milestone 3 (Final) · Protótipo

Modelos de interação no padrão IFML (Interaction Flow Modeling Language, OMG) para os dois fluxos centrais do Wagtail. Cada contêiner de tela corresponde a uma tela da página ML3 - FLUXO - SD.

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

Telas: [T-TUT-42 · B01](../wireframes/tutor/42-b01-periodo-da-busca.png) → [T-TUT-50 · B06](../wireframes/tutor/50-b06-resultados-compativeis.png) → [T-TUT-51 · B07](../wireframes/tutor/51-b07-perfil-completo-priya-r.png) → [T-TUT-58 · CH01](../wireframes/tutor/58-ch01-chat-com-marina-rocha.png) → [T-TUT-61 · REQ01](../wireframes/tutor/61-req01-solicitar-servico.png) → [T-TUT-64 · REQ03](../wireframes/tutor/64-req03-revisar-solicitacao.png). A ação "Verificar compatibilidade" barra o envio de pet incompatível (RN04), mostra o motivo ([T-TUT-62 · REQ02](../wireframes/tutor/62-req02-pet-incompativel.png)) e registra a tentativa; a ação "Criar solicitação" grava o serviço como pendente e manda o cartão no chat ([T-TUT-65 · REQ04](../wireframes/tutor/65-req04-solicitacao-enviada-no-chat.png)).

## 2. Cuidador responde ao pedido

Da agenda à resposta (UC-06; RF-37, RF-49).

![IFML: cuidador responde pedido](ifml-cuidador-responder-pedido.svg)

Telas: [T-CUI-01 · C01](../wireframes/cuidador/01-c01-home-cuidador-agenda-de-hoje.png) → [T-CUI-27 · SV01c](../wireframes/cuidador/27-sv01c-cuidador-pedido-pendente.png) → (aceitar) [T-CUI-30 · SV05c](../wireframes/cuidador/30-sv05c-cuidador-aceita-falta-seu-aceite.png), ou [T-CUI-28 · REQ_RECUSAR](../wireframes/cuidador/28-req-recusar-recusar-com-motivo.png) (recusar com motivo) → [T-CUI-29 · SV02c](../wireframes/cuidador/29-sv02c-cuidador-pedido-recusado.png). As ações "Aceitar pedido" e "Recusar pedido" mudam o status do serviço e notificam o tutor.

## Modelos IFML da Milestone 2 (Figma)

Cada integrante modelou um trecho do protótipo na atividade ES-03, nas páginas individuais do Figma. As imagens são exportações dessas páginas.

| Integrante | Trecho | Telas equivalentes no fluxo final | Figma |
|:---|:---|:---|:---|
| Amara Liz | Cuidadores por perto → Solicitação do serviço | [T-TUT-50 · B06](../wireframes/tutor/50-b06-resultados-compativeis.png) → [T-TUT-61 · REQ01](../wireframes/tutor/61-req01-solicitar-servico.png) | [ES-03 · Amara Liz](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=1219-127) |
| João Guerini | Cadastro do pet → Meus pets | [T-TUT-29 · P09](../wireframes/tutor/29-p09-cadastrar-pet-passo-7-revisao.png) → [T-TUT-21 · P01](../wireframes/tutor/21-p01-meus-pets-lista.png) | [ES-03 · João Guerini](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=1279-35) |
| Mariana Zorzi | Escolher endereço de referência → Editar endereço | [T-TUT-44 · B02b](../wireframes/tutor/44-b02b-escolher-endereco-de-referencia.png) → [T-TUT-11 · T_END](../wireframes/tutor/11-t-end-editar-endereco-de-referencia.png) | [ES-03 · Mariana Zorzi](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=1235-37) |

![IFML da M2: busca e solicitação (Amara Liz)](ifml-m2-amara-busca-solicitacao.png)

![IFML da M2: cadastro do pet (João Guerini)](ifml-m2-joao-cadastro-pet.png)

![IFML da M2: endereço de referência (Mariana Zorzi)](ifml-m2-mariana-endereco.png)

No modelo da Mariana, o componente da tela "Escolher referência" está rotulado como «List» Lista de pedidos, mas mostra endereços; o rótulo certo seria Lista de endereços.
