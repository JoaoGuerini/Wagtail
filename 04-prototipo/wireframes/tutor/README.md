# Telas do Tutor e Área Comum (`ML3 - FLUXO - SD`)

Documentação das telas da página **`ML3 - FLUXO - SD`** no Figma correspondentes à entrada do aplicativo, aos hubs do Tutor (identidade roxa), gestão de pets, busca geolocalizada, chat interno, ciclo de vida de 5 fases do serviço (pagamento combinado no chat) e segurança/LGPD.

## 01 · Boas-vindas, Cadastro e Login (`RF-01` a `RF-07`) — 16 telas

> Catálogo dedicado em [wireframes públicos e onboarding](../pub/README.md).

Telas: `A01` a `A13`, `A06_ERR` (CPF inválido), `A07_ERR` (senha não confere) e `A08c` (conta de cuidador criada).

| Boas-vindas | Escolha de perfil | Cadastro (CPF) | Login |
|:---:|:---:|:---:|:---:|
| ![Boas-vindas](../../../img/prototipo/01_boas_vindas.png) | ![Escolha do perfil](../../../img/prototipo/02_escolha_perfil.png) | ![Cadastro CPF](../../../img/prototipo/03_cadastro_cpf.png) | ![Login](../../../img/prototipo/04_login.png) |

## 02 · Hubs do Tutor, Conta, Notificações e Privacidade (`RF-08` a `RF-12`, `RF-48`, `RF-50`, `RF-53`) — 20 telas

Telas: `T01` (Início Tutor), `T02` (Agenda/Pedidos), `T03` (Mensagens), `T_CONTA`, `T_NOTIF`, `T_NOTIF_PREF`, `T_NOTIF_ESS` (aviso de notificação essencial), `T_FOTO`, `T_DADOS1/2`, `T_DADOS_EDIT`, `T_END`, `T_ACESSOS` (quem acessou meu endereço), `T_SENHA1/2`, `T_DEV1/2` (aparelhos conectados), `T_SAIR`, `T_EXCL1/2` (exclusão LGPD).

| Início Tutor (`T01`) | Conta e Privacidade (`T_CONTA`) |
|:---:|:---:|
| ![Início Tutor](../../../img/prototipo/05_home_tutor.png) | ![Conta e Privacidade](../../../img/prototipo/06_conta_privacidade.png) |

## 03 · Meus Pets (`RF-14` a `RF-19`) — 19 telas

Telas: `P01` (grade de pets), `P02` (detalhes do pet), `P03` a `P10` (cadastro em 7 passos + sucesso), `P11`/`P11_REV`/`P12`/`P12_CHAT` (edição e aviso automático no chat), `P13` a `P17` (remoção, bloqueio por serviço ativo e declaração de óbito/memorial).

| Meus Pets (`P01`) | Detalhes do Pet (`P02`) | Revisão do Cadastro (`P09`) |
|:---:|:---:|:---:|
| ![Meus Pets](../../../img/prototipo/07_meus_pets.png) | ![Detalhes do Pet](../../../img/prototipo/08_detalhes_pet.png) | ![Revisão do Cadastro](../../../img/prototipo/09_cadastro_pet_revisao.png) |

## 04 · Busca, Localização, Filtros e Perfil do Cuidador (`RF-13`, `RF-20` a `RF-24`, `RF-29`, `RF-33`, `RF-38`, `RNF-03`) — 18 telas

Telas: `B00`/`B00b` (serviços), `B01` (período), `B02`/`B02b`/`B02c` (GPS, endereço de referência e permissão negada), `B03`/`B03_SELO` (listagem por distância e selo), `B04` (raio), `B05`/`B06` (filtros e resultados compatíveis), `B07`/`B07b` (perfil público), `B08` (explicação do selo), `B09` (avaliações), `B_EMPTY`, `B_PICK_PET` e `MAP01`.

| Cuidadores Disponíveis (`B03`) | Perfil com Selo (`B07b`) |
|:---:|:---:|
| ![Cuidadores disponíveis](../../../img/prototipo/10_busca_cuidadores.png) | ![Perfil com selo](../../../img/prototipo/11_perfil_cuidador_selo.png) |

## 05 · Chat Interno e Solicitação de Serviço (`RF-35` a `RF-39`) — 12 telas

Telas: `CH01`/`CH02`/`CH03`/`CH_OFFLINE`, `REQ01` (solicitar serviço), `REQ02`/`REQ02b` (pet incompatível e detalhe da restrição), `REQ03`/`REQ_EDIT` (revisão e correção), `REQ04` (enviada no chat), `REQ_CANCEL` e `REQ_RECUSAR`.

| Chat Interno (`CH01`) | Solicitar Serviço (`REQ01`) | Pet Incompatível (`REQ02`) |
|:---:|:---:|:---:|
| ![Chat Interno](../../../img/prototipo/12_chat_interno.png) | ![Solicitar Serviço](../../../img/prototipo/13_solicitar_servico.png) | ![Pet Incompatível](../../../img/prototipo/14_pet_incompativel.png) |

## 06 · Ciclo de Vida do Serviço — Tutor (5 Fases · Pagamento no Chat) — 18 telas

Telas: `SV01t` (pendente), `SV02t` (recusado), `SV03t` (cancelado), `SV04t`/`SV06t`/`TERM_OK`/`SV07t`/`TERM_FULL` (leitura integral e aceite de termos), `SV08t` (confirmado — combinar pagamento no chat), `SV09t`/`SV10t` (busca/entrega), `SV13t` (em andamento), `SV14t` (confirmar conclusão), `SV15t`/`AV01`/`AV02`/`SV16t` (avaliação do cuidador) e `SHARE_RES`.

| Aceite de Termos (`SV04t`) | Confirmado — Chat (`SV08t`) | Em Andamento (`SV13t`) | Avaliar Cuidador (`AV01`) |
|:---:|:---:|:---:|:---:|
| ![Aceite de termos](../../../img/prototipo/15_aceite_termos_tutor.png) | ![Confirmado no chat](../../../img/prototipo/16_servico_confirmado_chat.png) | ![Em andamento](../../../img/prototipo/17_servico_em_andamento.png) | ![Avaliar cuidador](../../../img/prototipo/18_avaliar_cuidador.png) |

## 09 · Segurança, Denúncia, Bloqueio e LGPD (`RF-51`, `RF-52`, `RF-53`) — 15 telas

Telas: `SEC01` a `SEC04` (denúncia com motivo, evidências e protocolo), `SEC_ADDR01`/`SEC_ADDR_EXC`/`SEC_ADDR02` (endereço oculto até confirmação e log de acesso), `BLK01` a `BLK05` (bloqueio, encaminhamento e segurança, conta bloqueada e CPF impedido no cadastro), `SUP01`, `SEC_BLK` e `SEC_LIST`.

| Motivo da Denúncia (`SEC02`) | Endereço Liberado + Log (`SEC_ADDR02`) | CPF Banido (`BLK05`) |
|:---:|:---:|:---:|
| ![Motivo da denúncia](../../../img/prototipo/26_denuncia_usuario.png) | ![Endereço liberado + log](../../../img/prototipo/27_endereco_log_lgpd.png) | ![CPF impedido](../../../img/prototipo/28_cpf_banido.png) |
