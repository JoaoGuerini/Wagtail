# Conferência com a página ML3 - FLUXO - SD

Fábrica de Software I · Milestone 3 (Final) · Protótipo

Conferência feita em 01/12/2026 entre a documentação e as telas da página [ML3 - FLUXO - SD](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=2787-363) do Figma, o fluxo final sem pagamento, lida pelo Figma MCP (estrutura, textos e capturas de cada tela). Os dados ficam em `tools/figma_ml3.json` e `tools/conferencia_ml3.json`.

## Resultado

* **A documentação anterior não batia com o fluxo final.** As 35 telas exportadas vinham das páginas antigas (FLUXO COMPLETO · PADRÃO, com divisórias e TODAS AQUI); a página ML3 - FLUXO - SD tem 159 telas. Das 35: 17 equivalente, 12 redesenhada, 5 mesma tela, com mudanças, 1 não existe mais.
* **Página certa:** a ML3 - FLUXO - SD é a [ML3 - FLUXO](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=2725-4) sem as 31 telas de pagamento, repasse, estorno, cobrança extra, disputa e financeiro. As telas de confirmação passam a dizer "Combine o pagamento direto no chat", de acordo com a ADR-002 e com o banco v5.
* **Corrigido:** as 159 telas foram exportadas para [wireframes/](wireframes/README.md) com novos IDs (T-PUB-01 a T-PUB-17, T-TUT-01 a T-TUT-100, T-CUI-01 a T-CUI-42). Requisitos, histórias, casos de uso, matriz, site map, IFML e guia de uso foram regenerados com elas.
* **Os IDs T-* mudaram.** O ID antigo de cada tela e o equivalente novo estão na tabela abaixo.

## Divergências de conteúdo encontradas

| # | O que o protótipo mostra | O que a documentação ou o banco diz | Encaminhamento |
|:---|:---|:---|:---|
| 1 | Contas separadas: "Dá para ter os dois, mas cada um é uma conta separada" ([T-PUB-04 · A04](wireframes/pub/04-a04-escolha-do-perfil.png)) | O banco v5 usa uma conta por CPF com os dois papéis (ADR-001) | Decidido: vale o banco (P2 encerrada). Texto da A04 corrigido no Figma em 01/12/2026 |
| 2 | Taxa de busca e entrega como valor de referência no resumo ([T-TUT-76 · SV08t](wireframes/tutor/76-sv08t-tutor-confirmado-combinar-no-chat.png), [T-TUT-77 · SV09t](wireframes/tutor/77-sv09t-tutor-nova-taxa-busca-entrega.png)) | O banco v5 não tem coluna para a taxa | Decidido: a taxa entra no total do serviço, sem coluna nova (P3 encerrada) |
| 3 | Seção 04 rotulada "RF-10, RF-11, RF-24, RF-29, RF-33, RF-38" | RF-10 e RF-11 são foto de perfil e troca de senha; as telas da seção cobrem RF-20 a RF-24, RF-29, RF-33 e RNF-03 | Corrigido no Figma em 01/12/2026 (RF-20 a RF-24, RF-29, RF-33, RNF-03) |
| 4 | Seção 02 rotulada "RF-48, RF-50, RF-53" | A seção também cobre a conta (RF-05, RF-08 a RF-13) | Corrigido no Figma em 01/12/2026 |
| 5 | Tela de recusa do pedido ([T-CUI-28 · REQ_RECUSAR](wireframes/cuidador/28-req-recusar-recusar-com-motivo.png)) na seção do chat do tutor | A recusa é do cuidador (RF-37) | Documentada no perfil do cuidador |
| 6 | Central de suporte ([T-TUT-98 · SUP01](wireframes/tutor/98-sup01-central-de-suporte-wagtail.png)) | Nenhum RF cobre suporte | Registrada como suporte operacional da mediação (UC-17); L-10 encerrada |
| 7 | Disputas | O banco tem `disputes` e `dispute_entries`, mas não há RF nem tela própria no fluxo final | Mantidas como suporte operacional da mediação (UC-17, SUP01); L-06 encerrada |
| 8 | Tutor do Rex com dois nomes: João Pedro ([T-CUI-06 · C03](wireframes/cuidador/06-c03-mensagens-conversas-cuidador.png), [T-CUI-07 · CH_C01](wireframes/cuidador/07-ch-c01-chat-com-joao-pedro-cuidador.png)) e Carlos ([T-CUI-36 · RET01](wireframes/cuidador/36-ret01-enviar-retorno-sobre-o-rex.png), [T-CUI-01 · C01](wireframes/cuidador/01-c01-home-cuidador-agenda-de-hoje.png)) | Dado de exemplo inconsistente entre telas | Corrigido no Figma em 01/12/2026: Carlos em todas as telas |
| 9 | Perfil da Marina Rocha em "São Paulo, SP" ([T-TUT-52 · B07b](wireframes/tutor/52-b07b-perfil-com-selo-marina-rocha.png)) | O projeto é para Vilhena (RO) | Corrigido no Figma em 01/12/2026, junto com o endereço de referência das telas de busca |

## Telas antigas e equivalentes no fluxo final

Semelhança: proporção de textos iguais entre a tela antiga e a equivalente (1,00 = mesmos textos).

| ID antigo | Tela antiga | Página antiga | Equivalente na ML3 - FLUXO - SD | Semelhança | Situação |
|:---|:---|:---|:---|:---|:---|
| T-PUB-01 | Boas-vindas | FLUXO COMPLETO · PADRÃO | [T-PUB-01 · A01](wireframes/pub/01-a01-boas-vindas-1-de-3.png) | 0,62 | Equivalente |
| T-PUB-02 | Escolha do perfil no onboarding | FLUXO COMPLETO · PADRÃO | [T-PUB-04 · A04](wireframes/pub/04-a04-escolha-do-perfil.png) | 0,42 | Mesma tela, com mudanças |
| T-PUB-03 | Criar conta · passo 1 (dados) | FLUXO COMPLETO · PADRÃO | [T-PUB-05 · A05](wireframes/pub/05-a05-cadastro-passo-1-dados.png) | 0,60 | Equivalente |
| T-PUB-04 | Criar conta · passo 2 (CPF) | FLUXO COMPLETO · PADRÃO | [T-PUB-06 · A06](wireframes/pub/06-a06-cadastro-passo-2-cpf.png) | 0,54 | Mesma tela, com mudanças |
| T-PUB-05 | Escolha do tipo de conta | FLUXO COMPLETO · PADRÃO | — (A04 escolhe o perfil; A08c confirma a conta de cuidador) | — | Não existe mais |
| T-PUB-06 | Conta criada | FLUXO COMPLETO · PADRÃO | [T-PUB-08 · A08](wireframes/pub/08-a08-conta-criada-com-sucesso.png) | 0,50 | Mesma tela, com mudanças |
| T-PUB-07 | Entrar por telefone ou e-mail | FLUXO COMPLETO · PADRÃO · com divisórias | [T-PUB-09 · A09](wireframes/pub/09-a09-login-entrar.png) | 0,69 | Equivalente |
| T-PUB-08 | Esqueci a senha | FLUXO COMPLETO · PADRÃO · com divisórias | [T-PUB-10 · A10](wireframes/pub/10-a10-esqueci-a-senha.png) | 0,73 | Equivalente |
| T-PUB-09 | Definir nova senha | FLUXO COMPLETO · PADRÃO · com divisórias | [T-PUB-12 · A12](wireframes/pub/12-a12-definir-nova-senha.png) | 0,75 | Equivalente |
| T-PUB-10 | CPF impedido no cadastro | FLUXO COMPLETO · PADRÃO · com divisórias | [T-PUB-15 · BLK05](wireframes/pub/15-blk05-cpf-impedido-no-cadastro.png) | 0,85 | Equivalente |
| T-TUT-01 | Início do tutor | FLUXO COMPLETO · PADRÃO · com divisórias | [T-TUT-01 · T01](wireframes/tutor/01-t01-inicio-tutor.png) | 0,40 | Mesma tela, com mudanças |
| T-TUT-02 | Definir o período da busca | FLUXO COMPLETO · PADRÃO · com divisórias | [T-TUT-42 · B01](wireframes/tutor/42-b01-periodo-da-busca.png) | 0,02 | Redesenhada |
| T-TUT-03 | Cuidadores por perto | FLUXO COMPLETO · PADRÃO · com divisórias | [T-TUT-46 · B03](wireframes/tutor/46-b03-cuidadores-disponiveis.png) | 0,02 | Redesenhada |
| T-TUT-04 | Perfil completo do cuidador | FLUXO COMPLETO · PADRÃO · com divisórias | [T-TUT-51 · B07](wireframes/tutor/51-b07-perfil-completo-priya-r.png) | 0,87 | Equivalente |
| T-TUT-05 | Meus pets (sem pet cadastrado) | FLUXO COMPLETO · PADRÃO · com divisórias | [T-TUT-21 · P01](wireframes/tutor/21-p01-meus-pets-lista.png) | 0,00 | Redesenhada |
| T-TUT-06 | Cadastrar pet · passo 1 (foto e nome) | FLUXO COMPLETO · PADRÃO · com divisórias | [T-TUT-23 · P03](wireframes/tutor/23-p03-cadastrar-pet-passo-1-foto-e-nome.png) | 0,70 | Equivalente |
| T-TUT-07 | Ficha do pet | FLUXO COMPLETO · PADRÃO · com divisórias | [T-TUT-22 · P02](wireframes/tutor/22-p02-detalhes-do-pet.png) | 0,83 | Equivalente |
| T-TUT-08 | Declarar óbito (memorial) | FLUXO COMPLETO · PADRÃO · com divisórias | [T-TUT-39 · P17](wireframes/tutor/39-p17-memorial-do-pet-obito-declarado.png) | 0,87 | Equivalente |
| T-TUT-09 | Chat com a cuidadora | FLUXO COMPLETO · PADRÃO · com divisórias | [T-TUT-58 · CH01](wireframes/tutor/58-ch01-chat-com-marina-rocha.png) | 0,04 | Redesenhada |
| T-TUT-10 | Montar a solicitação | FLUXO COMPLETO · PADRÃO · com divisórias | [T-TUT-61 · REQ01](wireframes/tutor/61-req01-solicitar-servico.png) | 0,14 | Redesenhada |
| T-TUT-11 | Revisar antes de enviar | FLUXO COMPLETO · PADRÃO · com divisórias | [T-TUT-64 · REQ03](wireframes/tutor/64-req03-revisar-solicitacao.png) | 0,26 | Redesenhada |
| T-TUT-12 | Cancelar pedido pendente | FLUXO COMPLETO · PADRÃO · com divisórias | [T-TUT-66 · REQ_CANCEL](wireframes/tutor/66-req-cancel-cancelar-solicitacao.png) | 0,11 | Redesenhada |
| T-TUT-13 | Ler e aceitar os termos | TODAS AQUI | [T-TUT-74 · TERM_OK](wireframes/tutor/74-term-ok-termos-lidos-ate-o-fim.png) | 0,25 | Redesenhada |
| T-TUT-14 | Serviço confirmado | TODAS AQUI | [T-TUT-76 · SV08t](wireframes/tutor/76-sv08t-tutor-confirmado-combinar-no-chat.png) | 0,05 | Redesenhada |
| T-TUT-15 | Avaliar a cuidadora | TODAS AQUI | [T-TUT-82 · AV01](wireframes/tutor/82-av01-avaliar-o-cuidador.png) | 0,89 | Equivalente |
| T-TUT-16 | Denunciar usuário · motivo | FLUXO COMPLETO · PADRÃO · com divisórias | [T-TUT-88 · SEC02](wireframes/tutor/88-sec02-motivo-da-denuncia.png) | 0,88 | Equivalente |
| T-CUI-01 | Início do cuidador · agenda de hoje | TODAS AQUI | [T-CUI-01 · C01](wireframes/cuidador/01-c01-home-cuidador-agenda-de-hoje.png) | 0,93 | Equivalente |
| T-CUI-02 | Agenda da semana | FLUXO COMPLETO · PADRÃO · com divisórias | [T-CUI-12 · CO02](wireframes/cuidador/12-co02-agenda-semanal.png) | 0,63 | Equivalente |
| T-CUI-03 | Meus preços | FLUXO COMPLETO · PADRÃO · com divisórias | [T-CUI-11 · CO01](wireframes/cuidador/11-co01-meus-precos.png) | 0,26 | Redesenhada |
| T-CUI-04 | Espécies que atendo | FLUXO COMPLETO · PADRÃO · com divisórias | [T-CUI-15 · CO04](wireframes/cuidador/15-co04-especies-que-atendo.png) | 0,50 | Mesma tela, com mudanças |
| T-CUI-05 | Filtros de aceite | FLUXO COMPLETO · PADRÃO · com divisórias | [T-CUI-16 · CO05](wireframes/cuidador/16-co05-filtros-de-aceite.png) | 0,74 | Equivalente |
| T-CUI-06 | Pausar o perfil | FLUXO COMPLETO · PADRÃO · com divisórias | [T-CUI-17 · CO07](wireframes/cuidador/17-co07-pausar-meu-perfil.png) | 0,86 | Equivalente |
| T-CUI-07 | Pedido recebido | FLUXO COMPLETO · PADRÃO · com divisórias | [T-CUI-27 · SV01c](wireframes/cuidador/27-sv01c-cuidador-pedido-pendente.png) | 0,14 | Redesenhada |
| T-CUI-08 | Recusar com motivo | FLUXO COMPLETO · PADRÃO · com divisórias | [T-CUI-28 · REQ_RECUSAR](wireframes/cuidador/28-req-recusar-recusar-com-motivo.png) | 0,04 | Redesenhada |
| T-CUI-09 | Avaliar tutor e pet | TODAS AQUI | [T-CUI-38 · AV03](wireframes/cuidador/38-av03-avaliar-o-tutor-passo-1-de-2-rf-44.png) | 0,88 | Equivalente |

## Telas sem requisito

| Tela | Nome | Assunto |
|:---|:---|:---|
| [T-TUT-98 · SUP01](wireframes/tutor/98-sup01-central-de-suporte-wagtail.png) | Central de Suporte Wagtail | suporte operacional: entrada da mediação pela equipe (UC-17) |

## Como refazer a conferência

1. Leia a página com `get_metadata` (nó `2787:363`) e salve seções, telas e textos em `tools/figma_ml3.json`.
2. Capture cada seção com `get_screenshot` em escala 1 e rode `python -I export_wireframes.py PASTA ../docs` em `tools/`.
3. Ajuste RF e US das telas novas em `tools/telas_ml3.py` e rode `sh build_docs.sh`.
