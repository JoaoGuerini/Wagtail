# Protótipo

Fábrica de Software I · Milestone 2 · Protótipo

Protótipo navegável no Figma: [Wagtail — Petsitter Flow](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow).

* Telas mobile de 393×852.
* Roxo identifica o papel de **tutor** e verde o de **cuidador** (RNF-02).
* Cada tela traz o estado de exceção do cenário que a justifica (critério dos cards TP).

## Páginas do arquivo no Figma

| Página | Conteúdo |
|:---|:---|
| [FLUXO COMPLETO · PADRÃO](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=963-131) | Fonte única das telas: fluxo principal, do cadastro ao serviço avaliado |
| [FLUXO COMPLETO · PADRÃO · com divisórias](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=1156-4) | O mesmo fluxo separado por perfil e etapa |
| [TODAS AQUI](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=1510-2) | Todas as telas planejadas na M2 (TP-001 a TP-080), com estados de exceção |
| Site Map · Fluxo principal e Site Map · Modelo do professor | Mapa do site apresentado na M2 (ver [site-map.md](site-map.md)) |
| [SLIDES MILESTONE 3](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=2814-122) e SLIDES MILESTONE 2 | Apresentações das entregas |

## Fluxos planejados na Milestone 2

Cada fluxo (card PT) agrupa cinco telas (cards TP) e tem um responsável.

| Fluxo | Nome | Épico | Requisitos | Telas | Responsável |
|:---|:---|:---|:---|:---|:---|
| PT-01 | Cadastro, boas-vindas e login | Conta e Acesso | RF-01, RF-02, RF-03, RF-06, RF-07 | TP-001 a TP-005 | Amara Liz |
| PT-02 | Recuperação de senha e sessão | Conta e Acesso | RF-04, RF-05 | TP-006 a TP-010 | Amara Liz |
| PT-03 | Perfil de oferta do cuidador | Oferta de Serviço | RF-25, RF-26, RF-27, RF-31, RF-32 | TP-011 a TP-015 | Amara Liz |
| PT-04 | Serviços, pagamento e recebimento | Pagamentos | RF-30, RF-33, RF-34, RF-54, RF-61 | TP-016 a TP-020 | Amara Liz |
| PT-05 | Selo e chat | Confiança | RF-28, RF-29, RF-35 | TP-021 a TP-025 | Erick |
| PT-06 | Solicitação de serviço | Negociação | RF-36, RF-37, RF-38, RF-39 | TP-026 a TP-030 | Erick |
| PT-07 | Termos e confirmação do serviço | Negociação | RF-40, RF-41, RF-42 | TP-031 a TP-035 | Erick |
| PT-08 | Pagamentos e financeiro | Pagamentos | RF-55, RF-56, RF-57, RF-58, RF-59, RF-60, RNF-06 | TP-036 a TP-040 | Erick |
| PT-09 | Cadastro de pet em 7 passos | Meus Pets | RF-14 | TP-041 a TP-045 | João G. |
| PT-10 | Meus pets | Meus Pets | RF-15, RF-16, RF-17, RF-18, RF-19 | TP-046 a TP-050 | João G. |
| PT-11 | Avaliações e retorno | Confiança | RF-43, RF-44, RF-45, RF-46, RF-47 | TP-051 a TP-055 | João G. |
| PT-12 | Acompanhamento, mobile e privacidade | Acompanhamento | RF-48, RF-49, RF-50, RNF-01, RNF-02, RNF-05 | TP-056 a TP-060 | João G. |
| PT-13 | Minha conta | Conta e Acesso | RF-08, RF-09, RF-10, RF-11, RF-12 | TP-061 a TP-065 | Mariana |
| PT-14 | Endereço e busca | Descoberta | RF-13, RF-20, RF-21, RNF-03 | TP-066 a TP-070 | Mariana |
| PT-15 | Resultados e perfil público do cuidador | Descoberta | RF-22, RF-23, RF-24 | TP-071 a TP-075 | Mariana |
| PT-16 | Segurança e chat em tempo real | Conformidade | RF-51, RF-52, RF-53, RNF-04 | TP-076 a TP-080 | Mariana |

## Telas exportadas

As 35 telas do fluxo padrão foram exportadas para [wireframes/](wireframes/README.md) com IDs T-*. Cada uma aponta o requisito e a história que cobre.

| Perfil | Telas | Pasta |
|:---|:---|:---|
| Público (visitante) | 10 | [wireframes/pub](wireframes/pub/README.md) |
| Tutor | 16 | [wireframes/tutor](wireframes/tutor/README.md) |
| Cuidador | 9 | [wireframes/cuidador](wireframes/cuidador/README.md) |

## Nesta pasta

| Arquivo | Conteúdo |
|:---|:---|
| [site-map.md](site-map.md) · [site-map.svg](site-map.svg) | Mapa de navegação por perfil, com os RF de cada tela |
| [ifml/](ifml/README.md) | Dois modelos IFML: solicitar serviço (tutor) e responder pedido (cuidador) |
| [wireframes/](wireframes/README.md) | As 35 telas exportadas, por perfil |
| [guia-de-uso.md](guia-de-uso.md) | Fluxos principais do tutor e do cuidador narrados em passos (DI-013) |
