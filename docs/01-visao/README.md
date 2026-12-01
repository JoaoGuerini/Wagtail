# Visão do produto

Fábrica de Software I · Milestone 1 · Visão

## Problema

Quem precisa viajar ou passar o dia fora depende de indicação informal no grupo do bairro para encontrar alguém que cuide do pet. Não dá para comparar avaliações, ver quem está livre no dia, saber se a pessoa aceita aquele animal nem registrar o que foi combinado. O processo atual está desenhado em [02-processo/bpmn](../02-processo/bpmn/processo-as-is.svg).

## Proposta

O Wagtail liga o **tutor** a **cuidadores** da vizinhança, do primeiro contato ao fim do serviço. O tutor cadastra os pets com perfil de saúde e temperamento, busca cuidadores compatíveis perto de casa, combina pelo chat e envia uma solicitação formal. O cuidador configura o que oferece (preço, agenda, espécies, portes e filtros de aceite), aceita ou recusa os pedidos e, ao fim, as duas partes se avaliam.

## Para quem

| Ator | O que precisa |
|:---|:---|
| **Tutor** (ACT-01) | Dono do pet. Cadastra pets, busca cuidadores, conversa, solicita, aceita o termo e avalia o cuidador. |
| **Cuidador** (ACT-02) | Pessoa do bairro que hospeda, passeia ou busca e entrega pets. Configura a oferta, aceita ou recusa pedidos e avalia tutor e pet. |
| **Equipe da plataforma** (ACT-03) | Analisa pedidos de selo, denúncias e disputas e aplica bloqueios. |
| **Visitante** (ACT-04) | Pessoa sem conta. Vê as boas-vindas e cria a conta. |

## Objetivo (SMART)

Entregar até 08/12/2026 o protótipo do sistema que permita ao tutor cadastrar pets e solicitar serviços.

## Benefícios esperados

* Busca rápida por cuidadores capacitados, para os tutores.
* Visibilidade e renda extra para os cuidadores.
* Mais segurança na combinação: termo de responsabilidade, CPF obrigatório, avaliação nos dois sentidos e selo de profissional.

## Escopo

| Dentro do escopo da Fábrica de Software I | Fora do escopo |
|:---|:---|
| Elicitação e análise: requisitos, histórias de usuário, regras de negócio | Código da aplicação (não há implementação nesta fase) |
| Protótipo navegável no Figma (telas mobile 393×852) | Pagamento pela plataforma: combinado direto no chat (ADR-002) |
| Modelo de dados completo (MySQL 8, v5) e diagramas UML | Decisão final entre app nativo e site responsivo (ADR-008) |
| Processo Kanban e métricas no GitLab | Integrações reais de e-mail, SMS e geolocalização |

## Restrições e premissas

* Prazo limitado ao calendário da disciplina (21/07 a 08/12/2026, 21 encontros às terças).
* Orçamento fixo de **R$ 12.613,20**: 4 pessoas × 150 h × R$ 20,00/h = R$ 12.000,00, mais 6 meses de ferramenta de IA (US$ 20,00/mês) = R$ 613,20.
* O cliente (Matheus) está disponível para validar decisões; há demanda real de tutores e cuidadores em Vilhena.
* Os usuários têm smartphone com navegador atualizado e GPS.

## Sistemas similares

DogHero, PetBacker, hotéis para pets, creches e clínicas com hospedagem, e grupos de WhatsApp e Facebook do bairro (gratuitos, mas sem avaliação nem respaldo).

## Nesta pasta

| Arquivo | Conteúdo |
|:---|:---|
| [rfp.md](rfp.md) | Pedido do cliente reconstruído a partir do PM Canvas |
| [pm-canvas.md](pm-canvas.md) · [pm-canvas.svg](pm-canvas.svg) · [pm-canvas.html](pm-canvas.html) · [pm-canvas.png](pm-canvas.png) | Project Model Canvas da Milestone 1 (resumo, diagrama, página interativa e captura) |
| [glossario.md](glossario.md) | Termos do domínio com o nome usado no banco v5 |
