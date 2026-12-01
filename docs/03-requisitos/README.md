# Requisitos

Fábrica de Software I · Milestone 1 · Requisitos

A especificação segue as recomendações da IEEE Std 830-1998. Os requisitos estão registrados como issues no board (RF-01 a RF-61 e RNF-01 a RNF-06), cada um com duas histórias de usuário.

| Item | Quantidade | Arquivo |
|:---|:---|:---|
| Requisitos funcionais | 61 (RF-01 a RF-53 do PM Canvas; RF-34 e RF-54 a RF-61 do board na M2) | [requisitos-funcionais.md](requisitos-funcionais.md) |
| Regras de negócio | 7 (RN02, RN04 a RN08 e RN11) | [requisitos-funcionais.md](requisitos-funcionais.md#regras-de-negócio) |
| Requisitos não funcionais | 6 | [requisitos-nao-funcionais.md](requisitos-nao-funcionais.md) |
| Histórias de usuário | 135, com critérios de aceite em Gherkin | [historias-de-usuario.md](historias-de-usuario.md) |
| Backlog (prioridade e tamanho) | Requisitos, histórias e cards da M3 | [backlog.md](backlog.md) |
| Características dos requisitos | Critérios da IEEE 830 e onde cada um é atendido | [caracteristicas-requisitos.md](caracteristicas-requisitos.md) |
| Personas | 2 (tutor e cuidadora) | [personas/](personas/README.md) |
| Mapas de empatia | 2 (tutor e cuidador) | [mapa-de-empatia/](mapa-de-empatia/README.md) |
| Mapa de experiência | 5 fases do serviço | [mapa-de-experiencia/](mapa-de-experiencia/README.md) |
| Jornadas dos usuários | Tutor e cuidador | [jornadas-dos-usuarios/](jornadas-dos-usuarios/README.md) |

**Escopo:** 53 RF e 5 RNF ativos. RF-54 a RF-61 e RNF-06 (pagamento) estão fora do escopo pela [ADR-002](../adr/ADR-002-pagamento-fora-da-plataforma.md), e o RF-34 foi adaptado: a taxa de busca e entrega é só um valor de referência. Eles continuam listados para manter a numeração do board.


## Minimundo

Uma plataforma conecta tutores de pets a cuidadores do mesmo bairro. Cada pessoa tem uma conta com CPF, telefone e, opcionalmente, e-mail, e atua como tutor, como cuidador ou nos dois papéis. O endereço de referência guarda bairro, cidade e coordenadas abertos para a busca, e rua, número, complemento e CEP criptografados.

O tutor cadastra seus pets com espécie, porte, data de nascimento, alergias, medicações e temperamento. O cuidador informa os serviços que oferece (hospedagem, passeio, visita, busca e entrega), com preço por hora ou diária, as espécies e portes que aceita, quantos animais recebe por vez, se aceita pets medicados, a disponibilidade semanal e os períodos em que não atende. Pode pedir o selo de profissional enviando um comprovante, que é analisado pela equipe.

O tutor busca cuidadores compatíveis por período e raio, conversa pelo chat e envia uma solicitação formal com os pets e o período. Se algum pet não atende aos filtros do cuidador, a tentativa é registrada e o pedido não sai. O cuidador aceita ou recusa. Depois do aceite, tutor e cuidador aceitam o termo de serviço vigente e o serviço fica confirmado. O cuidador recebe o pet, realiza o serviço e devolve o pet, podendo enviar um retorno sobre alimentação, comportamento e medicação. Ao fim, o tutor avalia o cuidador e o cuidador avalia o tutor e cada pet, com nota de 1 a 5 e marcadores.

Qualquer usuário pode denunciar outro. A equipe analisa a denúncia e pode bloquear a conta e banir o CPF. Disputas sobre um serviço são mediadas pela equipe. As notificações avisam sobre mensagens, solicitações e avaliações, e as essenciais não podem ser desligadas.

## Requisitos por épico

| Épico | Requisitos funcionais | Histórias | Casos de uso |
|:---|:---|:---|:---|
| Conta e Acesso | RF-01, RF-02, RF-03, RF-04, RF-05, RF-06, RF-07, RF-08, RF-09, RF-10, RF-11, RF-12, RF-13 | 26 | UC-12, UC-13 |
| Meus Pets | RF-14, RF-15, RF-16, RF-17, RF-18, RF-19 | 12 | UC-01 |
| Descoberta | RF-20, RF-21, RF-22, RF-23, RF-24 | 10 | UC-02 |
| Oferta de Serviço | RF-25, RF-26, RF-27, RF-30, RF-31, RF-32 | 12 | UC-05 |
| Negociação | RF-33, RF-34, RF-35, RF-36, RF-37, RF-38, RF-39, RF-40, RF-41, RF-42 | 21 | UC-03, UC-06, UC-08 |
| Confiança | RF-28, RF-29, RF-43, RF-44, RF-45, RF-46, RF-47 | 14 | UC-04, UC-07, UC-14 |
| Acompanhamento | RF-48, RF-49, RF-50 | 6 | UC-06, UC-15 |
| Conformidade | RF-51, RF-52, RF-53 | 6 | UC-08, UC-16, UC-17 |
| Pagamentos | RF-54, RF-55, RF-56, RF-57, RF-58, RF-59, RF-60, RF-61 | 16 | UC-09, UC-10, UC-11 |

## Rastreabilidade dos requisitos

Cada célula marca o caso de uso que realiza o requisito; as colunas da direita contam histórias, telas exportadas e tabelas do banco. A matriz completa, com IDs, está em [07-rastreabilidade/matriz.md](../07-rastreabilidade/matriz.md).

![Rastreabilidade dos requisitos](rastreabilidade-requisitos.svg)

## Pendências com o banco de dados

| ID | Pendência | Requisitos | Situação |
|:---|:---|:---|:---|
| P1 | Pagamento pela plataforma | RF-54 a RF-61, RNF-06, UC-09 a UC-11 | Aberta (board e PM Canvas) |
| P2 | Contas separadas para tutor e cuidador | RN07, RF-02, US-003, US-004 | Encerrada em 01/12/2026 |
| P3 | Taxa de busca e entrega | RF-34, US-029, US-030 | Encerrada em 01/12/2026 |
| P4 | Política de cancelamento | RF-39, US-048, US-049 | Aberta |
| P5 | RF-43 duplicado no PM Canvas | RF-43 | Aberta |

Detalhes e decisão esperada em [07-rastreabilidade/lacunas.md](../07-rastreabilidade/lacunas.md).
