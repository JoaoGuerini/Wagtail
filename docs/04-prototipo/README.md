# Protótipo

Fábrica de Software I · Milestone 3 (Final) · Protótipo

Protótipo navegável no Figma: [Wagtail — Petsitter Flow](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow). A fonte das telas é a página [ML3 - FLUXO - SD](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=2787-363), o fluxo final sem pagamento, com 159 telas em 9 seções.

* Telas mobile de 393×852.
* Roxo identifica o papel de **tutor** e verde o de **cuidador** (RNF-02).
* Cada tela tem um código no Figma (A01, B07, SV08t…) e um ID fixo na documentação (T-PUB-NN, T-TUT-NN, T-CUI-NN).

## Seções da página ML3 - FLUXO - SD

| Seção | Nome | Telas | Requisitos (rótulo no Figma) | Figma |
|:---:|:---|:---:|:---|:---|
| 01 | Boas-vindas, Cadastro e Login | 16 | RF-01 a RF-07 | [abrir](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=2787-364) |
| 02 | Hubs do Tutor, Conta, Notificações e Privacidade | 20 | RF-48, RF-50, RF-53 | [abrir](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=2787-1751) |
| 03 | Meus Pets — Cadastro, Edição, Remoção e Óbito | 19 | RF-14 a RF-19 | [abrir](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=2787-2773) |
| 04 | Busca, Localização, Filtros e Perfil do Cuidador | 18 | RF-10, RF-11, RF-24, RF-29, RF-33, RF-38 | [abrir](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=2787-855) |
| 05 | Chat Interno e Solicitação de Serviço | 12 | RF-35, RF-36, RF-38, RF-39 | [abrir](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=2787-3714) |
| 06 | Ciclo de Vida do Serviço — Tutor | 18 | 5 Fases | [abrir](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=2787-4639) |
| 07 | Ciclo de Vida do Serviço — Cuidador | 15 | 5 Fases | [abrir](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=2787-6302) |
| 08 | Hubs do Cuidador, Agenda, Oferta e Selo | 26 | RF-25 a RF-34, RF-49 | [abrir](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=2787-7628) |
| 09 | Segurança, Denúncia, Bloqueio e LGPD | 15 | RF-51, RF-52, RF-53 | [abrir](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=2787-4172) |

Os rótulos de requisitos das seções foram copiados do Figma. Os RF de cada tela, conferidos tela a tela, estão em [wireframes/README.md](wireframes/README.md); as diferenças entre os rótulos e o conteúdo estão em [conferencia-ml3.md](conferencia-ml3.md).

## Telas por perfil

| Perfil | Telas | Pasta |
|:---|:---|:---|
| Público (visitante) | 17 | [wireframes/pub](wireframes/pub/README.md) |
| Tutor | 100 | [wireframes/tutor](wireframes/tutor/README.md) |
| Cuidador | 42 | [wireframes/cuidador](wireframes/cuidador/README.md) |

## Outras páginas do arquivo

| Página | Uso |
|:---|:---|
| [ML3 - FLUXO](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=2725-4) e [ML3 - FLUXO - BACKUP](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=2775-363) | Versão anterior do fluxo, com pagamento pela plataforma (31 telas a mais). Não é a fonte das telas |
| [FLUXO COMPLETO · PADRÃO](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=963-131), [com divisórias](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=1156-4) e [TODAS AQUI](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=1510-2) | Versões anteriores do fluxo (até a M2). Não são mais a fonte das telas |
| Site Map · Fluxo principal e Site Map · Modelo do professor | Rascunhos do mapa do site na M2 (ainda com pagamento). O mapa apresentado está em [m2/site-map-m2.png](m2/site-map-m2.png) |
| ES-03 de Amara Liz, João Guerini e Mariana Zorzi | Site map, componentes e um modelo IFML de cada integrante (ver [ifml/](ifml/README.md)) |
| [SLIDES MILESTONE 3](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=2814-122) e SLIDES MILESTONE 2 | Apresentações das entregas |

## Fluxos planejados na Milestone 2

Na M2 cada fluxo (card PT) agrupou cinco telas (cards TP). As telas do fluxo final cobrem esses fluxos e acrescentam estados de exceção. A ligação de cada card TP com as telas finais está em [catalogo-telas.md](catalogo-telas.md).

| Fluxo | Nome | Épico | Requisitos | Telas | Responsável |
|:---|:---|:---|:---|:---|:---|
| PT-01 | Cadastro, boas-vindas e login | Conta e Acesso | RF-01, RF-02, RF-03, RF-06, RF-07 | TP-001 a TP-005 | Amara Liz |
| PT-02 | Recuperação de senha e sessão | Conta e Acesso | RF-04, RF-05 | TP-006 a TP-010 | Amara Liz |
| PT-03 | Perfil de oferta do cuidador | Oferta de Serviço | RF-25, RF-26, RF-27, RF-31, RF-32 | TP-011 a TP-015 | Amara Liz |
| PT-04 | Serviços, pagamento e recebimento | Pagamentos | RF-30, RF-33, RF-34, RF-54, RF-61 | TP-016 a TP-020 | Amara Liz |
| PT-05 | Selo e chat | Confiança | RF-28, RF-29, RF-35 | TP-021 a TP-025 | Erik Vinícius |
| PT-06 | Solicitação de serviço | Negociação | RF-36, RF-37, RF-38, RF-39 | TP-026 a TP-030 | Erik Vinícius |
| PT-07 | Termos e confirmação do serviço | Negociação | RF-40, RF-41, RF-42 | TP-031 a TP-035 | Erik Vinícius |
| PT-08 | Pagamentos e financeiro | Pagamentos | RF-55, RF-56, RF-57, RF-58, RF-59, RF-60, RNF-06 | TP-036 a TP-040 | Erik Vinícius |
| PT-09 | Cadastro de pet em 7 passos | Meus Pets | RF-14 | TP-041 a TP-045 | João Guerini |
| PT-10 | Meus pets | Meus Pets | RF-15, RF-16, RF-17, RF-18, RF-19 | TP-046 a TP-050 | João Guerini |
| PT-11 | Avaliações e retorno | Confiança | RF-43, RF-44, RF-45, RF-46, RF-47 | TP-051 a TP-055 | João Guerini |
| PT-12 | Acompanhamento, mobile e privacidade | Acompanhamento | RF-48, RF-49, RF-50, RNF-01, RNF-02, RNF-05 | TP-056 a TP-060 | João Guerini |
| PT-13 | Minha conta | Conta e Acesso | RF-08, RF-09, RF-10, RF-11, RF-12 | TP-061 a TP-065 | Mariana Zorzi |
| PT-14 | Endereço e busca | Descoberta | RF-13, RF-20, RF-21, RNF-03 | TP-066 a TP-070 | Mariana Zorzi |
| PT-15 | Resultados e perfil público do cuidador | Descoberta | RF-22, RF-23, RF-24 | TP-071 a TP-075 | Mariana Zorzi |
| PT-16 | Segurança e chat em tempo real | Conformidade | RF-51, RF-52, RF-53, RNF-04 | TP-076 a TP-080 | Mariana Zorzi |

## Nesta pasta

| Arquivo | Conteúdo |
|:---|:---|
| [catalogo-telas.md](catalogo-telas.md) | Cards PT-01 a PT-16 e TP-001 a TP-080 ligados às telas do fluxo final (DI-014) |
| [conferencia-ml3.md](conferencia-ml3.md) | Conferência da documentação com a página ML3 - FLUXO - SD (01/12/2026) |
| [m2/](m2/site-map-m2.png) | Material apresentado na M2: [site map](m2/site-map-m2.png), [componentes](m2/componentes.png), [fluxo principal](m2/fluxo-principal.png) e [cadastro do pet em 7 passos](m2/cadastro-pet-7-passos.png) |
| [site-map.md](site-map.md) · [site-map.svg](site-map.svg) | Mapa de navegação por perfil e seção, com os RF de cada tela |
| [ifml/](ifml/README.md) | Modelos IFML: os três da M2 (Figma) e dois do fluxo final |
| [wireframes/](wireframes/README.md) | As 159 telas da ML3, por perfil |
| [guia-de-uso.md](guia-de-uso.md) | Fluxos principais do tutor e do cuidador narrados em passos (DI-013) |
