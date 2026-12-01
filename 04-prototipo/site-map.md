# Site Map — Wagtail (Petsitter de Bairro)

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · 2026/2 · Milestones M1–M3.

O mapa do site organiza a navegação mobile-first (`393×852`) do aplicativo **Wagtail** no Figma ([Wagtail — Petsitter Flow](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=2596-4&p=f&t=j2A3aaDMOKEwH0px-0)), consolidado na página **`ML3 - FLUXO - SD`** (**159 telas** em 9 seções, sem processamento de pagamentos no app).

![Site Map — Wagtail (sem pagamentos no app)](../img/wireframes/site_map.png)

## Estrutura de áreas por perfil

| Área do Site Map | Perfil / Tema | Seção no Figma (`ML3 - FLUXO - SD`) | Qtd. telas | Documentação de telas |
|---|---|---|:---:|---|
| **Boas-vindas, Cadastro e Login** | Visitante / Comum (Amarelo `#FFD85E`) | `01 · Boas-vindas, Cadastro e Login` | 16 | [wireframes/pub/README.md](wireframes/pub/README.md) |
| **Hubs do Tutor, Conta, Notificações e LGPD** | Tutor (Roxo `#3C0576`) | `02 · Hubs do Tutor, Conta, Notificações e Privacidade` | 20 | [wireframes/tutor/README.md](wireframes/tutor/README.md) |
| **Meus Pets** | Tutor (Roxo `#3C0576`) | `03 · Meus Pets` | 19 | [wireframes/tutor/README.md](wireframes/tutor/README.md) |
| **Busca, Localização, Filtros e Perfil do Cuidador** | Tutor (Roxo `#3C0576`) | `04 · Busca, Localização, Filtros e Perfil` | 18 | [wireframes/tutor/README.md](wireframes/tutor/README.md) |
| **Chat Interno e Solicitação de Serviço** | Tutor / Comum | `05 · Chat Interno e Solicitação de Serviço` | 12 | [wireframes/tutor/README.md](wireframes/tutor/README.md) |
| **Ciclo de Vida do Serviço — Tutor** | Tutor (Roxo `#3C0576`) | `06 · Ciclo de Vida do Serviço — Tutor` | 18 | [wireframes/tutor/README.md](wireframes/tutor/README.md) |
| **Ciclo de Vida do Serviço — Cuidador** | Cuidador (Verde `#1F3029`) | `07 · Ciclo de Vida do Serviço — Cuidador` | 15 | [wireframes/cuidador/README.md](wireframes/cuidador/README.md) |
| **Hubs do Cuidador, Agenda, Oferta e Selo** | Cuidador (Verde `#1F3029`) | `08 · Hubs do Cuidador, Agenda, Oferta e Selo` | 26 | [wireframes/cuidador/README.md](wireframes/cuidador/README.md) |
| **Segurança, Denúncia, Bloqueio e LGPD** | Ambos / Comum | `09 · Segurança, Denúncia, Bloqueio e LGPD` | 15 | [wireframes/tutor/README.md](wireframes/tutor/README.md) |

## Regras de navegação e alternância de papel

* Uma mesma conta pode habilitar ambos os papéis (`user_roles`), alternando o contexto ativo (`users.active_role`) entre **Tutor** e **Cuidador** através das telas de conta/perfil (`T_CONTA` / `C04`).
* A identidade visual muda imediatamente com o papel ativo (`RNF-02`), mantendo os mesmos **30 componentes reutilizáveis** ([componentes.png](../img/wireframes/componentes.png)).
* Todas as referências ao checkout e repasse financeiro foram removidas do fluxo final; a confirmação (`SV08t` / `SV08c`) orienta combinar o pagamento diretamente no chat interno.

## Veja também

* [Índice do Protótipo](README.md)
* [Modelos IFML](ifml/README.md)
* [Matriz de Rastreabilidade](../07-rastreabilidade/matriz.md)
