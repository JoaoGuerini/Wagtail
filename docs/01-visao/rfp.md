# Pedido do cliente (RFP)

Fábrica de Software I · Milestone 1 · Visão

> Documento reconstruído pela equipe a partir do [PM Canvas](https://fspet-kappa.vercel.app/) e das reuniões com o cliente registradas nos requisitos do board. Não é um documento escrito pelo cliente. Onde o requisito diz "a validar", a validação com o cliente ainda não foi registrada.

**Cliente:** Matheus · **Equipe:** Amara Liz, Erik Vinícius, João Guerini, Mariana Zorzi · **Data de referência:** Milestone 1 (15/09/2026)

## 1. Contexto

Em Vilhena, quem precisa deixar o pet com alguém recorre a conhecidos ou a grupos do bairro. A combinação é informal: não há avaliação de quem cuida, filtro de compatibilidade com o animal nem registro do que foi combinado.

## 2. O que o cliente pede

Uma plataforma com perfis separados de **Tutor** e **Cuidador**, para os serviços de **hospedagem**, **passeio** e **busca/entrega** do pet, em que o tutor encontre um cuidador compatível perto de casa, combine pelo chat, formalize a solicitação com um termo aceito pelos dois lados e avalie o serviço ao final.

## 3. Funcionalidades esperadas (por épico)

| Épico | O que cobre | Requisitos |
|:---|:---|:---|
| Conta e Acesso | Criação de conta, Tipo de conta no cadastro, Login, Recuperação de senha, Logout, Tela de boas-vindas e outros | RF-01, RF-02, RF-03, RF-04, RF-05, RF-06, RF-07, RF-08, RF-09, RF-10, RF-11, RF-12, RF-13 |
| Meus Pets | Cadastro de pet, Listagem de pets, Detalhes do pet, Edição de pet, Remoção de pet, Óbito do pet | RF-14, RF-15, RF-16, RF-17, RF-18, RF-19 |
| Descoberta | Busca por período, Ordenação por proximidade, Filtro de compatibilidade, Dados do resultado da busca, Perfil público do cuidador | RF-20, RF-21, RF-22, RF-23, RF-24 |
| Oferta de Serviço | Valor do serviço, Dias de atendimento, Filtros de aceite, Edição do perfil do cuidador, Espécies atendidas, Granularidade da disponibilidade | RF-25, RF-26, RF-27, RF-30, RF-31, RF-32 |
| Negociação | Tipos de serviço, Taxa de busca e entrega, Chat interno, Envio da solicitação, Aceite ou recusa da solicitação, Indicação de compatibilidade e outros | RF-33, RF-34, RF-35, RF-36, RF-37, RF-38, RF-39, RF-40, RF-41, RF-42 |
| Confiança | Solicitação do selo, Exibição do selo, Avaliação do cuidador, Avaliação do tutor e do pet, Categorias de avaliação, Reputação do cuidador e outros | RF-28, RF-29, RF-43, RF-44, RF-45, RF-46, RF-47 |
| Acompanhamento | Tela inicial do tutor, Agenda do cuidador, Notificações | RF-48, RF-49, RF-50 |
| Conformidade | Denúncia de usuário, Bloqueio de usuário, Proteção de dados sensíveis | RF-51, RF-52, RF-53 |
| Pagamentos | Forma de pagamento do tutor, Pagamento do serviço, Repasse ao cuidador, Comprovante de transação, Estorno, Cobrança extra e outros | RF-54, RF-55, RF-56, RF-57, RF-58, RF-59, RF-60, RF-61 |

Requisitos de qualidade pedidos: uso pelo navegador do celular (RNF-01), interface limpa com cores por papel (RNF-02), busca por geolocalização (RNF-03), chat em tempo real (RNF-04) e proteção de dados conforme a LGPD (RNF-05). A segurança de pagamento (RNF-06) saiu do escopo com a ADR-002.

## 4. Regras que o cliente definiu

| Regra | Descrição |
|:---|:---|
| RN02 | **Aceite do termo de responsabilidade.** Para formalizar o serviço, tutor e cuidador precisam aceitar o termo (incidentes, danos ou fuga) antes da confirmação. |
| RN04 | **Restrição de capacidade e saúde.** Só é possível solicitar o serviço se o pet for 100% compatível com os filtros do cuidador (espécie, porte, medicação, quantidade de animais). |
| RN05 | **Política de banimento.** Usuários (CPF) com denúncias graves ou avaliações recorrentes de inadimplência ou maus-tratos são bloqueados. |
| RN06 | **Selo de profissional capacitado.** Cuidadores com formação técnica comprovada (ex.: Medicina Veterinária) recebem um selo, visível na busca. |
| RN07 | **Papéis de tutor e cuidador na mesma conta.** Cada pessoa tem uma única conta por CPF, que pode ter os papéis de tutor e de cuidador; o papel em uso é trocado na própria conta, sem novo cadastro. Texto ajustado em 01/12/2026 pela ADR-001: no PM Canvas a RN07 pedia contas separadas. |
| RN08 | **CPF obrigatório.** O cadastro exige CPF, para dificultar que um usuário banido volte com outra conta. |
| RN11 | **Reputação do tutor.** Avaliação baixa recorrente do tutor pode levar cuidadores a recusarem os pedidos dele, sem bloqueio automático. O bloqueio automático é só o da RN05. |

## 5. Restrições

* **Prazo:** protótipo até 08/12/2026; avaliação da Fábrica em 15/12/2026.
* **Orçamento:** R$ 12.613,20 (equipe e ferramenta de IA).
* **Formato:** em aberto entre app nativo e site responsivo (sugestão da mentoria); o protótipo é mobile.

## 6. Entregas combinadas

| Entrega | Data | Conteúdo |
|:---|:---|:---|
| E1 · Milestone 1 | 15/09/2026 | PM Canvas, requisitos e métricas |
| E2 · Milestone 2 | 20/10/2026 | Wireframes, protótipos e site map no Figma |
| E3 · Milestone 3 (Final) | 08/12/2026 | Modelagem do banco de dados e documentação do projeto |

## 7. Como o cliente aceita cada entrega

Validação nas apresentações de milestone, com a nota do cliente registrada em cada uma (ver [09-entregas](../09-entregas/README.md)).

## 8. Mudanças depois do pedido original

* RF-34 e RF-54 a RF-61 (taxa de busca e entrega e pagamento) entraram no board durante a Milestone 2.
* Nos slides da Milestone 2 o pagamento passou a ser combinado direto no chat, fora da plataforma ([ADR-002](../adr/ADR-002-pagamento-fora-da-plataforma.md)); o protótipo final e o banco v5 seguem essa decisão. Os RF de pagamento precisam ser marcados como fora do escopo (P1).
