# Requisitos não funcionais

Fábrica de Software I · Milestone 1 · Requisitos

Requisitos de qualidade do Wagtail. Os dados vêm das issues RNF-01 a RNF-06 do board.

| ID | Nome | Épico | Prioridade | Histórias |
|:---|:---|:---|:---|:---|
| [RNF-01](#rnf-01--usabilidade-mobile-first) | Usabilidade mobile-first | Experiência | Essencial | US-098, US-099 |
| [RNF-02](#rnf-02--identidade-visual) | Identidade visual | Experiência | Desejável | US-100, US-101 |
| [RNF-03](#rnf-03--geolocalização) | Geolocalização | Descoberta | Essencial | US-132, US-133 |
| [RNF-04](#rnf-04--chat-em-tempo-real) | Chat em tempo real | Negociação | Importante | US-134, US-135 |
| [RNF-05](#rnf-05--privacidade-e-lgpd) | Privacidade e LGPD | Conformidade | Essencial | US-102, US-103 |
| [RNF-06](#rnf-06--segurança-de-pagamento) | Segurança de pagamento | Conformidade | Essencial | US-068, US-069 |

## RNF-01 · Usabilidade mobile-first

A interface deve ser utilizável em telas a partir de 360px de largura, sem rolagem horizontal e com alvos de toque de no mínimo 44px. CONFLITO EM ABERTO: navegador responsivo x aplicativo nativo — a decisão trava os wireframes do Milestone 2.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Não funcional · Essencial |
| Origem | reunião 01 · conflito com sugestão da mentoria |
| Épico | Experiência |
| Histórias | [US-098](../03-requisitos/historias-de-usuario.md#us-098--usar-a-plataforma-pelo-celular), [US-099](../03-requisitos/historias-de-usuario.md#us-099--usar-o-app-com-uma-mão-só) |
| Protótipo (M2) | PT-12 |
| Telas (ML3) | — |
| Como se prova | Abrir as principais telas em 360px de largura e conferir que nada é cortado e que os botões podem ser tocados sem ampliar. |
| Situação no modelo | O protótipo foi desenhado em telas de 393×852. A decisão entre app nativo e site responsivo segue em aberto ([ADR-008](../adr/ADR-008-site-responsivo-ou-app-nativo.md)). |

## RNF-02 · Identidade visual

A identidade visual deve seguir uma paleta única aplicada a todas as telas, com contraste mínimo de 4,5:1 entre texto e fundo. CONFLITO EM ABERTO: tons pastéis de azul e branco x amarelo.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Não funcional · Desejável |
| Origem | reunião 01 · decisão pendente do grupo e do cliente |
| Épico | Experiência |
| Histórias | [US-100](../03-requisitos/historias-de-usuario.md#us-100--ler-as-telas-com-contraste-adequado), [US-101](../03-requisitos/historias-de-usuario.md#us-101--reconhecer-a-plataforma-pela-aparência) |
| Protótipo (M2) | PT-12 |
| Telas (ML3) | — |
| Como se prova | Medir o contraste entre texto e fundo nas telas principais e conferir que nenhuma fica abaixo de 4,5:1. |
| Situação no modelo | O protótipo usa roxo para o papel de tutor e verde para o de cuidador. |

## RNF-03 · Geolocalização

A busca por proximidade deve usar a geolocalização do navegador, com raio definido pelo tutor, e recorrer ao endereço de referência quando a permissão for negada.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Não funcional · Essencial |
| Origem | reunião 01 com Matheus (a validar) |
| Épico | Descoberta |
| Histórias | [US-132](../03-requisitos/historias-de-usuario.md#us-132--buscar-mesmo-sem-liberar-minha-localização), [US-133](../03-requisitos/historias-de-usuario.md#us-133--ajustar-minha-referência-quando-estou-fora-de-casa) |
| Protótipo (M2) | PT-14 |
| Telas (ML3) | [T-TUT-45](../04-prototipo/wireframes/tutor/45-b02-localizacao-atual.png), [T-TUT-46](../04-prototipo/wireframes/tutor/46-b02b-escolher-endereco-de-referencia.png), [T-TUT-47](../04-prototipo/wireframes/tutor/47-b02c-permissao-de-localizacao-negada.png), [T-TUT-59](../04-prototipo/wireframes/tutor/59-map01-visualizar-localizacao-no-mapa.png) |
| Como se prova | Negar a permissão de localização e conferir que a busca funciona a partir do endereço de referência. |
| Situação no modelo | O banco guarda latitude e longitude em `user_addresses` com índice composto para a busca por raio; o raio padrão fica em `platform_settings`. |

## RNF-04 · Chat em tempo real

O chat deve entregar mensagens em tempo real, por WebSockets ou polling otimizado, sem exigir recarga da tela pelo destinatário.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Não funcional · Importante |
| Origem | reunião 01 com Matheus (a validar) |
| Épico | Negociação |
| Histórias | [US-134](../03-requisitos/historias-de-usuario.md#us-134--receber-as-mensagens-em-tempo-real), [US-135](../03-requisitos/historias-de-usuario.md#us-135--saber-se-a-outra-pessoa-recebeu) |
| Protótipo (M2) | PT-16 |
| Telas (ML3) | [T-TUT-69](../04-prototipo/wireframes/tutor/69-ch-offline-chat-sem-conexao-excecao.png) |
| Como se prova | Enviar uma mensagem de uma conta com a conversa aberta na outra e conferir que ela aparece sem recarregar a página. |
| Situação no modelo | O índice único `messages (conversation_id, sender_id, client_message_id)` impede mensagem duplicada quando o aparelho reenvia. |

## RNF-05 · Privacidade e LGPD

Dados pessoais sensíveis — CPF, endereço exato, histórico de conversas e dados financeiros — devem ser armazenados criptografados e expostos apenas mediante autorização decorrente de serviço confirmado, conforme a LGPD. Dados de cartão seguem o RNF-06 e não são armazenados.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Não funcional · Essencial |
| Origem | LGPD (Lei nº 13.709/2018), art. 5º e art. 6º |
| Épico | Conformidade |
| Histórias | [US-102](../03-requisitos/historias-de-usuario.md#us-102--ter-meus-dados-sensíveis-protegidos), [US-103](../03-requisitos/historias-de-usuario.md#us-103--pedir-a-exclusão-dos-meus-dados) |
| Protótipo (M2) | PT-12 |
| Telas (ML3) | — |
| Como se prova | Conferir que o CPF não aparece em nenhuma tela acessível a outro usuário e que o endereço exato some após o encerramento do serviço. |
| Situação no modelo | CPF, endereço exato e texto do chat ficam em colunas `*_encrypted`; quem viu o endereço fica em `address_access_logs`, que não aceita UPDATE nem DELETE. |

## RNF-06 · Segurança de pagamento

O tratamento de dados de pagamento deve seguir o padrão PCI-DSS: a plataforma não armazena número completo de cartão, CVV nem validade, operando apenas com tokens da API de pagamento, e todo tráfego de dados financeiros ocorre sobre canal criptografado.

| Campo | Valor |
|:---|:---|
| Tipo · prioridade | Não funcional · Essencial |
| Origem | PCI-DSS · LGPD (Lei nº 13.709/2018) · decisão do grupo |
| Épico | Conformidade |
| Histórias | [US-068](../03-requisitos/historias-de-usuario.md#us-068--ter-meu-cartão-tratado-com-segurança), [US-069](../03-requisitos/historias-de-usuario.md#us-069--pagar-sem-digitar-o-cartão-de-novo) |
| Protótipo (M2) | PT-08 |
| Telas (ML3) | [T-TUT-12](../04-prototipo/wireframes/tutor/12-t-pag-saved-meus-dados-de-pagamento.png) |
| Como se prova | Inspecionar banco e logs após um pagamento e conferir que não há número completo de cartão, CVV ou validade em nenhum registro. |
| Situação no modelo | O protótipo mostra só a bandeira e os últimos dígitos do cartão (tela T_PAG_SAVED). Sem tabelas de pagamento no banco v5 (P1). |
