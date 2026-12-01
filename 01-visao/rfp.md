# RFP — Wagtail: Petsitter de Bairro

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · 2026/2 · Milestone 1.

Este documento consolida o pedido do cliente (**Matheus**), o contexto do problema, as necessidades de negócio e as fronteiras de escopo que orientaram a elicitação de requisitos, a prototipação no Figma e a modelagem do banco de dados do **Wagtail**.

## 1. Cliente solicitante

* **Cliente:** Matheus (validação de escopo, requisitos e entregas).
* **Equipe executora:** Amara Liz, Erik Vinícius, João Guerini e Mariana Zorzi (Fábrica de Software I · IFRO Campus Vilhena).
* **Praça inicial:** Vilhena/RO.

## 2. Contexto e problema

Atualmente, tutores que precisam viajar ou passar o dia fora trabalhando dependem de combinações informais com conhecidos ou grupos de bairro em redes sociais (WhatsApp e Facebook) para deixar seus pets. Esse processo informal apresenta falhas críticas:

* Ausência de histórico estruturado de avaliações entre tutores, cuidadores e pets;
* Ausência de filtro automático de compatibilidade com espécie, porte, temperamento, alergias e medicações do animal;
* Falta de controle de agenda e capacidade simultânea por parte dos cuidadores;
* Inexistência de termo de responsabilidade formal com leitura integral e registro auditável;
* Exposição direta de telefone e endereço residencial antes mesmo da confirmação do serviço.

## 3. Objetivo e objeto do projeto

Entregar até **08/12/2026** o protótipo navegável (`ML3 - FLUXO - SD` no Figma, 159 telas) e a modelagem completa do banco de dados (`schema.sql`, 54 tabelas e 21 triggers) para uma plataforma mobile-first (`393×852`) que permita ao tutor cadastrar pets e contratar serviços locais de cuidado animal (hospedagem, passeio, visita e busca/entrega) junto a cuidadores compatíveis do bairro.

## 4. Necessidades do cliente

| Código | Necessidade de negócio | Desdobramento principal |
|---|---|---|
| `N01` | Garantir identificação confiável de tutores e cuidadores, impedindo retorno de contas banidas. | Cadastro com CPF obrigatório, hash único e bloqueio por `banned_cpfs` (`RF-01`, `RF-07`). |
| `N02` | Permitir que um usuário atue como Tutor e/ou Cuidador sem confundir os fluxos. | Conta única com múltiplos papéis e alternância visual por cor (`RF-02`, `RNF-02`). |
| `N03` | Registrar ficha completa do pet, incluindo saúde, alergias, medicações e temperamento. | Cadastro guiado em 7 passos, edição com aviso no chat e memorial (`RF-14`–`RF-19`). |
| `N04` | Encontrar cuidadores próximos e compatíveis com as características do pet e o período desejado. | Busca geolocalizada (GPS com fallback para endereço de referência) e filtros de compatibilidade (`RF-10`, `RF-20`–`RF-24`, `RNF-03`). |
| `N05` | Permitir ao cuidador configurar serviços, preços de referência, agenda, filtros de aceite e selo profissional. | Oferta, agenda semanal, bloqueios pontuais, filtros e solicitação de selo (`RF-25`–`RF-34`, `RF-49`). |
| `N06` | Negociar detalhes sem expor telefone pessoal e formalizar a contratação com segurança. | Chat interno criptografado, solicitação formal com snapshot do pet e bloqueio de incompatibilidade (`RF-35`–`RF-39`). |
| `N07` | Garantir compromisso jurídico antes de liberar endereço exato e confirmar o serviço. | Leitura integral e aceite bilateral imutável do termo de responsabilidade (`RF-40`–`RF-42`). |
| `N08` | Acompanhar o bem-estar do pet durante o atendimento. | Envio de retorno estruturado com foto, alimentação, comportamento e medicação (`RF-47`). |
| `N09` | Construir reputação confiável nos dois sentidos. | Avaliação mútua após conclusão: tutor avalia cuidador; cuidador avalia tutor e pet (`RF-43`–`RF-46`). |
| `N10` | Proteger dados pessoais e oferecer canais de denúncia, bloqueio e moderação. | Criptografia de dados sensíveis, log imutável de acesso a endereço, denúncias, disputas e exclusão LGPD (`RF-08`–`RF-09`, `RF-51`–`RF-53`). |

## 5. Perfis de usuários

| Perfil | Papel no sistema | Principais responsabilidades |
|---|---|---|
| **Visitante** | Não autenticado | Visualiza boas-vindas, escolhe perfil inicial, cria conta com CPF ou faz login. |
| **Tutor** | `tutor` (tema roxo `#3C0576`) | Cadastra pets, busca cuidadores, negocia no chat, solicita serviço, aceita termos, confirma conclusão e avalia cuidador. |
| **Cuidador** | `caregiver` (tema verde `#1F3029`) | Configura serviços, preços, agenda, filtros de aceite e selo; aceita/recusa pedidos; aceita termos; envia retorno do pet; avalia tutor e pet. |
| **Equipe Interna (Staff)** | `staff_users` | Analisa solicitações de selo profissional (`badge_requests`), modera denúncias (`reports`), aplica/revoga bloqueios (`account_blocks`) e resolve disputas (`disputes`). |

## 6. Restrições e premissas

* **Privacidade e LGPD (Lei nº 13.709/2018):** CPF, endereço completo e mensagens devem ser armazenados criptografados; consultas ao endereço exato geram log imutável; exclusão de conta/dados disponível ao usuário.
* **Formato mobile-first:** prototipação dimensionada para smartphones (`393×852`), com fallback para endereço de referência quando a permissão de GPS for negada.
* **Prazo e orçamento:** calendário da disciplina Fábrica de Software I (21 encontros, entregas M1 em 15/09/2026, M2 em 20/10/2026, M3 em 08/12/2026 e Avaliação em 15/12/2026) e orçamento de referência de R\$ 12.613,20.
* **Dependências externas:** envio de códigos de verificação e notificações push depende de provedores externos de e-mail, SMS e mensageria.

## 7. Fora do escopo vigente

* **Processamento de pagamentos dentro do aplicativo:** removido por decisão de escopo (antigos `RF-54` a `RF-61` e tabelas financeiras excluídos); o valor de referência aparece no resumo da solicitação e o acerto ocorre diretamente entre tutor e cuidador no chat.
* **Prontuário veterinário clínico ou prescrição médica:** a ficha do pet registra apenas cuidados informados pelo tutor (alergias, medicações e temperamento).
* **Venda de produtos para pets (marketplace/pet shop):** fora do escopo da plataforma.

## 8. Critérios gerais de aceitação

* Todo cadastro exige CPF válido, único e não presente em `banned_cpfs`.
* Solicitação para pet incompatível com os filtros do cuidador deve ser bloqueada antes da criação do serviço, com explicação clara e registro em `compat_block_attempts`.
* O endereço completo só é liberado após confirmação mútua com aceite dos termos (`service_term_acceptances`), gerando registro imutável em `address_access_logs`.
* Regras críticas de integridade e auditoria devem estar garantidas tanto no fluxo do protótipo quanto nas chaves e triggers de [schema.sql](../06-banco-de-dados/schema.sql).

## 9. Marcos de entrega

| Marco | Data | Escopo acordado | Situação |
|---|---|---|---|
| **Milestone 1** | 15/09/2026 | PM Canvas, requisitos, histórias e métricas | Concluído |
| **Milestone 2** | 20/10/2026 | Wireframes, protótipo no Figma, Site Map, diagramas UML e modelagem do banco | Concluído |
| **Milestone 3** | 08/12/2026 | Modelagem final do banco (`schema.sql`) e consolidação do protótipo sem pagamentos (`ML3 - FLUXO - SD`) | Em andamento |
| **Avaliação da Fábrica** | 15/12/2026 | Apresentação final e banca da disciplina | Previsto |

## Veja também

* [PM Canvas](pm-canvas.md)
* [Glossário](glossario.md)
* [Requisitos Funcionais](../03-requisitos/requisitos-funcionais.md)
* [ADR 0001 — Remoção de pagamentos no aplicativo](../adr/0001-remocao-pagamentos-no-aplicativo.md)
