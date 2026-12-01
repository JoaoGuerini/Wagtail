# Catálogo de Telas e Tickets de Protótipo (PT-01 a PT-16 / TP-001 a TP-080)

Este catálogo registra os **16 work items** (`PT-01` a `PT-16`) e **80 issues** de tela (`TP-001` a `TP-080` — todas classificadas como `type::Design`, `prio::P2`, `size::M`) produzidos na **Milestone 2** e conciliados com o protótipo final consolidado na página `ML3 - FLUXO - SD` (**159 telas**) da **Milestone 3**.

* **Ativos sem alteração estrutural (`72` issues):** mantidos no fluxo final do Figma (`ML3 - FLUXO - SD`).
* **Adaptada (`1` issue):** `TP-018` (*Taxa de busca e entrega*, `RF-34`), convertida para exibição informativa de combinação fora do app (`ADR 0001`).
* **Removidas na Milestone 3 (`7` issues):** `TP-019` (`RF-54`), `TP-020` (`RF-61`) e toda a suíte `PT-08` (`TP-036` a `TP-040` — `RF-55` a `RF-60` e `RNF-06`), arquivadas pela [ADR 0001](../adr/0001-remocao-pagamentos-no-aplicativo.md).

---

## Resumo dos Work Items (`PT-01` a `PT-16`)

| ID | Work Item | Épico | Responsável | Issues (`TP`) | Status M3 |
|:---|:---|:---|:---|:---|:---|
| **PT-01** | Cadastro, boas-vindas e login | Conta e Acesso | Amara | `TP-001` a `TP-005` | Ativo |
| **PT-02** | Recuperação de senha e sessão | Conta e Acesso | Amara | `TP-006` a `TP-010` | Ativo |
| **PT-03** | Perfil de oferta do cuidador | Oferta de Serviço | Amara | `TP-011` a `TP-015` | Ativo |
| **PT-04** | Serviços, pagamento e recebimento | Pagamentos | Amara | `TP-016` a `TP-020` | Parcial (`TP-016`/`017` ativos; `TP-018` adapt.; `TP-019`/`020` remov.) |
| **PT-05** | Selo e chat | Confiança | Erick | `TP-021` a `TP-025` | Ativo |
| **PT-06** | Solicitação de serviço | Negociação | Erick | `TP-026` a `TP-030` | Ativo |
| **PT-07** | Termos e confirmação do serviço | Negociação | Erick | `TP-031` a `TP-035` | Ativo |
| ~~**PT-08**~~ | Pagamentos e financeiro | Pagamentos | Erick | `TP-036` a `TP-040` | **Removido (`ADR 0001`)** |
| **PT-09** | Cadastro de pet em 7 passos | Meus Pets | João G. | `TP-041` a `TP-045` | Ativo |
| **PT-10** | Meus pets | Meus Pets | João G. | `TP-046` a `TP-050` | Ativo |
| **PT-11** | Avaliações e retorno | Confiança | João G. | `TP-051` a `TP-055` | Ativo |
| **PT-12** | Acompanhamento, mobile e privacidade | Acompanhamento | João G. | `TP-056` a `TP-060` | Ativo |
| **PT-13** | Minha conta | Conta e Acesso | Mariana | `TP-061` a `TP-065` | Ativo |
| **PT-14** | Endereço e busca | Descoberta | Mariana | `TP-066` a `TP-070` | Ativo |
| **PT-15** | Resultados e perfil público do cuidador | Descoberta | Mariana | `TP-071` a `TP-075` | Ativo |
| **PT-16** | Segurança e chat em tempo real | Conformidade | Mariana | `TP-076` a `TP-080` | Ativo |

---

## Detalhamento das 80 Issues de Protótipo (`TP-001` a `TP-080`)

### Amara (`TP-001` a `TP-020`)

| ID | Work Item | Título do Ticket | Requisitos | Telas no `ML3 - FLUXO - SD` | Status M3 |
|:---|:---|:---|:---|:---|:---|
| **TP-001** | `PT-01` | Tela de boas-vindas | `RF-06` | `A01`, `A02`, `A03` | Ativo |
| **TP-002** | `PT-01` | Escolha do tipo de conta | `RF-02` | `A04` (`ADR 0002` multi-perfil) | Ativo |
| **TP-003** | `PT-01` | Cadastro com dados e CPF | `RF-01`, `RF-07` | `A05`, `A06`, `A07`, `A08` | Ativo |
| **TP-004** | `PT-01` | Estados de erro do cadastro | `RF-01`, `RF-07` | `BLK01` a `BLK05` | Ativo |
| **TP-005** | `PT-01` | Login | `RF-03` | `A09` a `A12`, `BLK06` | Ativo |
| **TP-006** | `PT-02` | Solicitar redefinição de senha | `RF-04` | `REC01` | Ativo |
| **TP-007** | `PT-02` | Confirmação de envio do link | `RF-04` | `REC02` | Ativo |
| **TP-008** | `PT-02` | Definir nova senha pelo link | `RF-04` | `REC03`, `REC04` | Ativo |
| **TP-009** | `PT-02` | Sair da conta | `RF-05` | `T_SAIR` | Ativo |
| **TP-010** | `PT-02` | Sair de todos os aparelhos | `RF-05` | `T_DEV1`, `T_DEV2` | Ativo |
| **TP-011** | `PT-03` | Valor do serviço | `RF-25` | `C05` (valores por serviço) | Ativo |
| **TP-012** | `PT-03` | Dias de atendimento | `RF-26` | `C06`, `C07` | Ativo |
| **TP-013** | `PT-03` | Granularidade da disponibilidade | `RF-32` | `C06`, `C07` | Ativo |
| **TP-014** | `PT-03` | Espécies atendidas | `RF-31` | `C08`, `C09` | Ativo |
| **TP-015** | `PT-03` | Filtros de aceite | `RF-27` | `C08`, `C09`, `C10` | Ativo |
| **TP-016** | `PT-04` | Editar e desativar perfil do cuidador | `RF-30` | `C04`, `C11` | Ativo |
| **TP-017** | `PT-04` | Tipos de serviço | `RF-33` | `C05`, `BUS*`, `REQ01` | Ativo |
| **TP-018** | `PT-04` | Taxa de busca e entrega | `RF-34` | `C05`, `REQ03` | **Adaptado (`ADR 0001` — informativo)** |
| ~~**TP-019**~~ | `PT-04` | Forma de pagamento do tutor | `RF-54` | Arquivado M2 | **Removido (`ADR 0001`)** |
| ~~**TP-020**~~ | `PT-04` | Dados de recebimento do cuidador | `RF-61` | Arquivado M2 | **Removido (`ADR 0001`)** |

### Erick (`TP-021` a `TP-040`)

| ID | Work Item | Título do Ticket | Requisitos | Telas no `ML3 - FLUXO - SD` | Status M3 |
|:---|:---|:---|:---|:---|:---|
| **TP-021** | `PT-05` | Solicitar o selo | `RF-28` | `SELO01`, `SELO02`, `SELO03` | Ativo |
| **TP-022** | `PT-05` | Acompanhar a análise do selo | `RF-28` | `SELO04`, `SELO05`, `SELO06`, `SELO_MOTIVO` | Ativo |
| **TP-023** | `PT-05` | Selo no perfil e na busca | `RF-29` | `BUS*`, `PER01`–`PER06` | Ativo |
| **TP-024** | `PT-05` | Lista de conversas | `RF-35` | `T03`, `C03` | Ativo |
| **TP-025** | `PT-05` | Conversa do chat | `RF-35` | `SV01t`, `SV01c` | Ativo |
| **TP-026** | `PT-06` | Montar e enviar a solicitação | `RF-36` | `REQ01`, `REQ03`, `REQ04` | Ativo |
| **TP-027** | `PT-06` | Resumo antes de enviar | `RF-36` | `REQ03`, `REQ04` | Ativo |
| **TP-028** | `PT-06` | Pet incompatível bloqueia o envio | `RF-38` | `REQ02`, `REQ02b` | Ativo |
| **TP-029** | `PT-06` | Cuidador aceita ou recusa | `RF-37` | `SV02c` a `SV04c` | Ativo |
| **TP-030** | `PT-06` | Cancelar solicitação | `RF-39` | `REQ05`, `REQ06`, `SV02t` | Ativo |
| **TP-031** | `PT-07` | Ler e aceitar os termos | `RF-40` | `SV04t`–`SV06t`, `SV05c`–`SV06c` | Ativo |
| **TP-032** | `PT-07` | Consultar os termos aceitos | `RF-40` | `SV08t`, `SV08c` | Ativo |
| **TP-033** | `PT-07` | Aguardando aceite da outra parte | `RF-41` | `SV07t`, `SV07c` | Ativo |
| **TP-034** | `PT-07` | Tela de confirmação do serviço | `RF-42` | `SV08t`, `SV08c` | Ativo |
| **TP-035** | `PT-07` | Compartilhar o resumo da confirmação | `RF-42` | `SV08t`, `SV08c` | Ativo |
| ~~**TP-036**~~ | `PT-08` | Pagar o serviço | `RF-55`, `RNF-06` | Arquivado M2 | **Removido (`ADR 0001`)** |
| ~~**TP-037**~~ | `PT-08` | Comprovante e histórico financeiro | `RF-57`, `RF-60` | Arquivado M2 | **Removido (`ADR 0001`)** |
| ~~**TP-038**~~ | `PT-08` | Repasse ao cuidador | `RF-56` | Arquivado M2 | **Removido (`ADR 0001`)** |
| ~~**TP-039**~~ | `PT-08` | Estorno do serviço cancelado | `RF-58` | Arquivado M2 | **Removido (`ADR 0001`)** |
| ~~**TP-040**~~ | `PT-08` | Cobrança extra | `RF-59` | Arquivado M2 | **Removido (`ADR 0001`)** |

### João G. (`TP-041` a `TP-060`)

| ID | Work Item | Título do Ticket | Requisitos | Telas no `ML3 - FLUXO - SD` | Status M3 |
|:---|:---|:---|:---|:---|:---|
| **TP-041** | `PT-09` | Foto e nome do pet (passo 1 de 7) | `RF-14` | `P01`, `P02` | Ativo |
| **TP-042** | `PT-09` | Idade, espécie, raça e porte (passos 2 e 3) | `RF-14` | `P03`, `P04`, `P05` | Ativo |
| **TP-043** | `PT-09` | Temperamento (passo 4 de 7) | `RF-14` | `P06` | Ativo |
| **TP-044** | `PT-09` | Alergias e necessidades médicas (passos 5 e 6) | `RF-14` | `P07`, `P08`, `P09` | Ativo |
| **TP-045** | `PT-09` | Revisão e sucesso (passo 7 de 7) | `RF-14` | `P10`, `P11` | Ativo |
| **TP-046** | `PT-10` | Lista dos pets em grade | `RF-15` | `PD01` | Ativo |
| **TP-047** | `PT-10` | Painel de detalhes do pet | `RF-16` | `PD02` | Ativo |
| **TP-048** | `PT-10` | Editar os dados do pet | `RF-17` | `PD03` | Ativo |
| **TP-049** | `PT-10` | Remover pet | `RF-18` | `PD04` | Ativo |
| **TP-050** | `PT-10` | Declarar óbito e arquivar | `RF-19` | `PD04` (variação óbito) | Ativo |
| **TP-051** | `PT-11` | Avaliar o cuidador | `RF-43` | `AV01`, `AV02` | Ativo |
| **TP-052** | `PT-11` | Avaliar o tutor e o pet | `RF-44` | `AV03`, `AV04` | Ativo |
| **TP-053** | `PT-11` | Categorias de avaliação | `RF-45` | `AV05` | Ativo |
| **TP-054** | `PT-11` | Reputação no perfil do cuidador | `RF-46` | `PER01`–`PER06`, `AV06` | Ativo |
| **TP-055** | `PT-11` | Retorno sobre o pet | `RF-47` | `C_RET*` / `SV*` | Ativo |
| **TP-056** | `PT-12` | Tela inicial do tutor | `RF-48` | `T01` | Ativo |
| **TP-057** | `PT-12` | Agenda do cuidador | `RF-49` | `C01`, `C02` | Ativo |
| **TP-058** | `PT-12` | Central de notificações | `RF-50` | `T_NOTIF`, `T_NOTIF_PREF`, `T_NOTIF_ESS` | Ativo |
| **TP-059** | `PT-12` | Padrão mobile-first e identidade visual | `RNF-01`, `RNF-02` | Design system transversal (`ML3 - FLUXO - SD`) | Ativo |
| **TP-060** | `PT-12` | Privacidade e exclusão de dados | `RNF-05` | `T_EXCL1`, `T_EXCL2`, `T_ACESSOS` | Ativo |

### Mariana (`TP-061` a `TP-080`)

| ID | Work Item | Título do Ticket | Requisitos | Telas no `ML3 - FLUXO - SD` | Status M3 |
|:---|:---|:---|:---|:---|:---|
| **TP-061** | `PT-13` | Ver os dados da conta | `RF-08` | `T_CONTA`, `T_DADOS1`, `T_DADOS2` | Ativo |
| **TP-062** | `PT-13` | Editar os dados da conta | `RF-09` | `T_DADOS_EDIT` | Ativo |
| **TP-063** | `PT-13` | Foto de perfil | `RF-10` | `T_FOTO` | Ativo |
| **TP-064** | `PT-13` | Trocar a senha | `RF-11` | `T_SENHA1`, `T_SENHA2` | Ativo |
| **TP-065** | `PT-13` | Excluir a conta | `RF-12` | `T_EXCL1`, `T_EXCL2` | Ativo |
| **TP-066** | `PT-14` | Endereço de referência | `RF-13` | `T_END` | Ativo |
| **TP-067** | `PT-14` | Busca por período | `RF-20` | `BUS01`, `BUS02`, `BUS03` | Ativo |
| **TP-068** | `PT-14` | Ordenação por proximidade e raio | `RF-21` | `BUS04`, `BUS05` | Ativo |
| **TP-069** | `PT-14` | Permissão de localização negada | `RNF-03` | `BUS06`, `BUS07` | Ativo |
| **TP-070** | `PT-14` | Escolher posição atual ou endereço cadastrado | `RNF-03`, `RF-13` | `BUS08`, `T_END` | Ativo |
| **TP-071** | `PT-15` | Filtro de compatibilidade com o pet | `RF-22` | `BUS09` | Ativo |
| **TP-072** | `PT-15` | Busca sem resultado com explicação | `RF-22` | `BUS10`, `BUS11` | Ativo |
| **TP-073** | `PT-15` | Card de resultado da busca | `RF-23` | `BUS01`–`BUS05` | Ativo |
| **TP-074** | `PT-15` | Perfil completo do cuidador | `RF-24` | `PER01` a `PER04` | Ativo |
| **TP-075** | `PT-15` | Avaliações com comentários no perfil | `RF-24` | `PER05`, `PER06` | Ativo |
| **TP-076** | `PT-16` | Denunciar usuário | `RF-51` | `SEC_DEN01`, `SEC_DEN02` | Ativo |
| **TP-077** | `PT-16` | Anexar evidência à denúncia | `RF-51` | `SEC_DEN03` | Ativo |
| **TP-078** | `PT-16` | Aviso de conta bloqueada | `RF-52` | `SEC_BLK01`, `SEC_BLK02`, `SEC_BLK03` | Ativo |
| **TP-079** | `PT-16` | Endereço protegido e registro de acessos | `RF-53` | `SEC_ADDR01`, `SEC_ADDR02`, `T_ACESSOS` | Ativo |
| **TP-080** | `PT-16` | Chat em tempo real | `RNF-04` | `SV01t`, `SV01c` | Ativo |

## Veja também

* [Visão geral do Protótipo](README.md) · [Wireframes](wireframes/README.md)
* [Telas Públicas](wireframes/pub/README.md) · [Telas do Tutor](wireframes/tutor/README.md) · [Telas do Cuidador](wireframes/cuidador/README.md)
* [Catálogo consolidado de tickets (319 itens)](../02-processo/tickets.md)
* [Matriz de Rastreabilidade](../07-rastreabilidade/matriz.md)
