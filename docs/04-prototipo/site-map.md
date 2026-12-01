# Site map

Fábrica de Software I · Milestone 3 (Final) · Protótipo

Mapa de navegação do Wagtail a partir da página ML3 - FLUXO. A entrada é pública; depois do cadastro o usuário cai no início do papel escolhido. Tutor e cuidador navegam por uma barra inferior com quatro abas.

![Site map](site-map.svg)

## Navegação

| Perfil | Abas da barra inferior | Telas de entrada |
|:---|:---|:---|
| Público | — | [T-PUB-01 · A01](wireframes/pub/01-a01-boas-vindas-1-de-3.png) (boas-vindas) → [T-PUB-04 · A04](wireframes/pub/04-a04-escolha-do-perfil.png) (escolha do perfil) → cadastro em 3 passos; [T-PUB-09 · A09](wireframes/pub/09-a09-login-entrar.png) para quem já tem conta |
| Tutor | Início · Agenda · Mensagens · Pets | [T-TUT-01 · T01](wireframes/tutor/01-t01-inicio-tutor.png), [T-TUT-02 · T02](wireframes/tutor/02-t02-agenda-meus-pedidos-tutor.png), [T-TUT-03 · T03](wireframes/tutor/03-t03-mensagens-conversas-tutor.png), [T-TUT-23 · P01](wireframes/tutor/23-p01-meus-pets-lista.png) |
| Cuidador | Início · Agenda · Mensagens · Perfil | [T-CUI-01 · C01](wireframes/cuidador/01-c01-home-cuidador-agenda-de-hoje.png), [T-CUI-02 · C02](wireframes/cuidador/02-c02-minha-agenda-mes-completo.png), [T-CUI-06 · C03](wireframes/cuidador/06-c03-mensagens-conversas-cuidador.png), [T-CUI-10 · C04](wireframes/cuidador/10-c04-meu-perfil-e-oferta-cuidador.png) |

* **Tutor:** do início saem a busca (tipo de serviço → período → localização → resultados → perfil do cuidador → chat → solicitação), os pets (lista → cadastro em 7 passos → ficha → edição, remoção ou óbito) e cada serviço, que segue as seis etapas da seção 06 (pedido, termos, pagamento, execução, conclusão e avaliação, com disputa, cobrança extra e estorno). Conta, notificações e privacidade ficam na seção 02.
* **Cuidador:** do início (agenda de hoje) saem a agenda mensal, as mensagens, o perfil de oferta (preços, agenda semanal, granularidade, espécies, filtros, dados de recebimento, pausa), o selo e o financeiro (seção 08). Cada pedido segue o ciclo da seção 07: responder, aceitar os termos, executar, enviar o retorno sobre o pet, avaliar e receber o repasse.
* **Comum:** denúncia, bloqueio, endereço protegido e suporte (seção 09) abrem a partir do chat e do perfil.

## Perfil → seção → tela

| Perfil | Seção | Tela | Código no Figma | Nome | Requisitos |
|:---|:---|:---|:---|:---|:---|
| Público (visitante) | 01 · Boas-vindas, Cadastro e Login | [T-PUB-01](wireframes/pub/01-a01-boas-vindas-1-de-3.png) | A01 | Boas-vindas (1 de 3) | RF-06 |
| Público (visitante) | 01 · Boas-vindas, Cadastro e Login | [T-PUB-02](wireframes/pub/02-a02-o-que-faz-o-tutor-2-de-3.png) | A02 | O que faz o tutor (2 de 3) | RF-06 |
| Público (visitante) | 01 · Boas-vindas, Cadastro e Login | [T-PUB-03](wireframes/pub/03-a03-o-que-faz-o-cuidador-3-de-3.png) | A03 | O que faz o cuidador (3 de 3) | RF-06 |
| Público (visitante) | 01 · Boas-vindas, Cadastro e Login | [T-PUB-04](wireframes/pub/04-a04-escolha-do-perfil.png) | A04 | Escolha do perfil | RF-02, RF-06 |
| Público (visitante) | 01 · Boas-vindas, Cadastro e Login | [T-PUB-05](wireframes/pub/05-a05-cadastro-passo-1-dados.png) | A05 | Cadastro Passo 1 (dados) | RF-01 |
| Público (visitante) | 01 · Boas-vindas, Cadastro e Login | [T-PUB-06](wireframes/pub/06-a06-cadastro-passo-2-cpf.png) | A06 | Cadastro Passo 2 (CPF) | RF-07 |
| Público (visitante) | 01 · Boas-vindas, Cadastro e Login | [T-PUB-07](wireframes/pub/07-a07-cadastro-passo-3-senha.png) | A07 | Cadastro Passo 3 (senha) | RF-01 |
| Público (visitante) | 01 · Boas-vindas, Cadastro e Login | [T-PUB-08](wireframes/pub/08-a08-conta-criada-com-sucesso.png) | A08 | Conta criada com sucesso | RF-01 |
| Público (visitante) | 01 · Boas-vindas, Cadastro e Login | [T-PUB-09](wireframes/pub/09-a09-login-entrar.png) | A09 | Login (Entrar) | RF-03 |
| Público (visitante) | 01 · Boas-vindas, Cadastro e Login | [T-PUB-10](wireframes/pub/10-a10-esqueci-a-senha.png) | A10 | Esqueci a senha | RF-04 |
| Público (visitante) | 01 · Boas-vindas, Cadastro e Login | [T-PUB-11](wireframes/pub/11-a11-link-de-redefinicao-enviado.png) | A11 | Link de redefinição enviado | RF-04 |
| Público (visitante) | 01 · Boas-vindas, Cadastro e Login | [T-PUB-12](wireframes/pub/12-a12-definir-nova-senha.png) | A12 | Definir nova senha | RF-04 |
| Público (visitante) | 01 · Boas-vindas, Cadastro e Login | [T-PUB-13](wireframes/pub/13-a13-senha-redefinida.png) | A13 | Senha redefinida | RF-04 |
| Público (visitante) | 01 · Boas-vindas, Cadastro e Login | [T-PUB-14](wireframes/pub/14-a06-err-cpf-invalido-excecao.png) | A06_ERR | CPF Inválido (Exceção) | RF-07 |
| Público (visitante) | 09 · Segurança, Denúncia, Bloqueio e LGPD | [T-PUB-15](wireframes/pub/15-blk05-cpf-impedido-no-cadastro.png) | BLK05 | CPF Impedido no Cadastro | RF-07, RF-52 |
| Público (visitante) | 01 · Boas-vindas, Cadastro e Login | [T-PUB-16](wireframes/pub/16-a07-err-senha-nao-confere-excecao.png) | A07_ERR | Senha Não Confere (Exceção) | RF-01 |
| Público (visitante) | 01 · Boas-vindas, Cadastro e Login | [T-PUB-17](wireframes/pub/17-a08c-conta-de-cuidador-criada.png) | A08c | Conta de Cuidador Criada | RF-01, RF-02 |
| Tutor | 02 · Hubs do Tutor, Conta, Notificações e Privacidade | [T-TUT-01](wireframes/tutor/01-t01-inicio-tutor.png) | T01 | Início Tutor (RF-48) | RF-48 |
| Tutor | 02 · Hubs do Tutor, Conta, Notificações e Privacidade | [T-TUT-02](wireframes/tutor/02-t02-agenda-meus-pedidos-tutor.png) | T02 | Agenda · Meus Pedidos (Tutor) | RF-48 |
| Tutor | 02 · Hubs do Tutor, Conta, Notificações e Privacidade | [T-TUT-03](wireframes/tutor/03-t03-mensagens-conversas-tutor.png) | T03 | Mensagens · Conversas (Tutor) | RF-35 |
| Tutor | 02 · Hubs do Tutor, Conta, Notificações e Privacidade | [T-TUT-04](wireframes/tutor/04-t-conta-minha-conta-e-privacidade-tutor.png) | T_CONTA | Minha Conta e Privacidade (Tutor) | RF-08 |
| Tutor | 02 · Hubs do Tutor, Conta, Notificações e Privacidade | [T-TUT-05](wireframes/tutor/05-t-notif-central-de-notificacoes-tutor.png) | T_NOTIF | Central de Notificações (Tutor) | RF-50 |
| Tutor | 02 · Hubs do Tutor, Conta, Notificações e Privacidade | [T-TUT-06](wireframes/tutor/06-t-notif-pref-preferencias-de-notificacao.png) | T_NOTIF_PREF | Preferências de Notificação | RF-50 |
| Tutor | 02 · Hubs do Tutor, Conta, Notificações e Privacidade | [T-TUT-07](wireframes/tutor/07-t-notif-ess-aviso-essencial.png) | T_NOTIF_ESS | Aviso Essencial | RF-50 |
| Tutor | 02 · Hubs do Tutor, Conta, Notificações e Privacidade | [T-TUT-08](wireframes/tutor/08-t-foto-foto-de-perfil-avatar.png) | T_FOTO | Foto de Perfil / Avatar | RF-10 |
| Tutor | 02 · Hubs do Tutor, Conta, Notificações e Privacidade | [T-TUT-09](wireframes/tutor/09-t-dados1-meus-dados-pessoais.png) | T_DADOS1 | Meus Dados Pessoais | RF-08 |
| Tutor | 02 · Hubs do Tutor, Conta, Notificações e Privacidade | [T-TUT-10](wireframes/tutor/10-t-dados2-dados-atualizados.png) | T_DADOS2 | Dados Atualizados | RF-09 |
| Tutor | 02 · Hubs do Tutor, Conta, Notificações e Privacidade | [T-TUT-11](wireframes/tutor/11-t-end-editar-endereco-de-referencia.png) | T_END | Editar Endereço de Referência | RF-13 |
| Tutor | 02 · Hubs do Tutor, Conta, Notificações e Privacidade | [T-TUT-12](wireframes/tutor/12-t-pag-saved-meus-dados-de-pagamento.png) | T_PAG_SAVED | Meus Dados de Pagamento (RNF-06) | RF-54, RNF-06 |
| Tutor | 02 · Hubs do Tutor, Conta, Notificações e Privacidade | [T-TUT-13](wireframes/tutor/13-t-pag-add-cadastrar-forma-de-pagamento.png) | T_PAG_ADD | Cadastrar Forma de Pagamento | RF-54 |
| Tutor | 02 · Hubs do Tutor, Conta, Notificações e Privacidade | [T-TUT-14](wireframes/tutor/14-t-acessos-quem-acessou-meu-endereco.png) | T_ACESSOS | Quem Acessou Meu Endereço (RF-53) | RF-53 |
| Tutor | 02 · Hubs do Tutor, Conta, Notificações e Privacidade | [T-TUT-15](wireframes/tutor/15-t-senha1-trocar-senha-verificar-e-mail.png) | T_SENHA1 | Trocar Senha (Verificar E-mail) | RF-11 |
| Tutor | 02 · Hubs do Tutor, Conta, Notificações e Privacidade | [T-TUT-16](wireframes/tutor/16-t-senha2-senha-alterada-com-sucesso.png) | T_SENHA2 | Senha Alterada com Sucesso | RF-11 |
| Tutor | 02 · Hubs do Tutor, Conta, Notificações e Privacidade | [T-TUT-17](wireframes/tutor/17-t-dev1-aparelhos-conectados.png) | T_DEV1 | Aparelhos Conectados | RF-05 |
| Tutor | 02 · Hubs do Tutor, Conta, Notificações e Privacidade | [T-TUT-18](wireframes/tutor/18-t-dev2-confirmar-encerrar-sessoes.png) | T_DEV2 | Confirmar Encerrar Sessões | RF-05 |
| Tutor | 02 · Hubs do Tutor, Conta, Notificações e Privacidade | [T-TUT-19](wireframes/tutor/19-t-sair-confirmar-saida-da-conta.png) | T_SAIR | Confirmar Saída da Conta | RF-05 |
| Tutor | 02 · Hubs do Tutor, Conta, Notificações e Privacidade | [T-TUT-20](wireframes/tutor/20-t-excl1-confirmar-exclusao-de-conta.png) | T_EXCL1 | Confirmar Exclusão de Conta | RF-12 |
| Tutor | 02 · Hubs do Tutor, Conta, Notificações e Privacidade | [T-TUT-21](wireframes/tutor/21-t-excl2-conta-excluida-com-sucesso.png) | T_EXCL2 | Conta Excluída com Sucesso | RF-12 |
| Tutor | 02 · Hubs do Tutor, Conta, Notificações e Privacidade | [T-TUT-22](wireframes/tutor/22-t-dados-edit-editar-meus-dados.png) | T_DADOS_EDIT | Editar Meus Dados | RF-09 |
| Tutor | 03 · Meus Pets — Cadastro, Edição, Remoção e Óbito | [T-TUT-23](wireframes/tutor/23-p01-meus-pets-lista.png) | P01 | Meus Pets (Lista) | RF-15 |
| Tutor | 03 · Meus Pets — Cadastro, Edição, Remoção e Óbito | [T-TUT-24](wireframes/tutor/24-p02-detalhes-do-pet.png) | P02 | Detalhes do Pet (RF-16) | RF-16 |
| Tutor | 03 · Meus Pets — Cadastro, Edição, Remoção e Óbito | [T-TUT-25](wireframes/tutor/25-p03-cadastrar-pet-passo-1-foto-e-nome.png) | P03 | Cadastrar Pet · Passo 1 (Foto e Nome) | RF-14 |
| Tutor | 03 · Meus Pets — Cadastro, Edição, Remoção e Óbito | [T-TUT-26](wireframes/tutor/26-p04-cadastrar-pet-passo-2-idade-e-especie.png) | P04 | Cadastrar Pet · Passo 2 (Idade e Espécie) | RF-14 |
| Tutor | 03 · Meus Pets — Cadastro, Edição, Remoção e Óbito | [T-TUT-27](wireframes/tutor/27-p05-cadastrar-pet-passo-3-raca-e-porte.png) | P05 | Cadastrar Pet · Passo 3 (Raça e Porte) | RF-14 |
| Tutor | 03 · Meus Pets — Cadastro, Edição, Remoção e Óbito | [T-TUT-28](wireframes/tutor/28-p06-cadastrar-pet-passo-4-temperamento.png) | P06 | Cadastrar Pet · Passo 4 (Temperamento) | RF-14 |
| Tutor | 03 · Meus Pets — Cadastro, Edição, Remoção e Óbito | [T-TUT-29](wireframes/tutor/29-p07-cadastrar-pet-passo-5-alergias.png) | P07 | Cadastrar Pet · Passo 5 (Alergias) | RF-14 |
| Tutor | 03 · Meus Pets — Cadastro, Edição, Remoção e Óbito | [T-TUT-30](wireframes/tutor/30-p08-cadastrar-pet-passo-6-medicacoes.png) | P08 | Cadastrar Pet · Passo 6 (Medicações) | RF-14 |
| Tutor | 03 · Meus Pets — Cadastro, Edição, Remoção e Óbito | [T-TUT-31](wireframes/tutor/31-p09-cadastrar-pet-passo-7-revisao.png) | P09 | Cadastrar Pet · Passo 7 (Revisão) | RF-14 |
| Tutor | 03 · Meus Pets — Cadastro, Edição, Remoção e Óbito | [T-TUT-32](wireframes/tutor/32-p10-pet-cadastrado-com-sucesso.png) | P10 | Pet Cadastrado com Sucesso | RF-14 |
| Tutor | 03 · Meus Pets — Cadastro, Edição, Remoção e Óbito | [T-TUT-33](wireframes/tutor/33-p11-editar-pet-passo-1.png) | P11 | Editar Pet · Passo 1 | RF-17 |
| Tutor | 03 · Meus Pets — Cadastro, Edição, Remoção e Óbito | [T-TUT-34](wireframes/tutor/34-p11-rev-editar-pet-revisao.png) | P11_REV | Editar Pet · Revisão | RF-17 |
| Tutor | 03 · Meus Pets — Cadastro, Edição, Remoção e Óbito | [T-TUT-35](wireframes/tutor/35-p12-pet-atualizado-com-sucesso.png) | P12 | Pet Atualizado com Sucesso | RF-17 |
| Tutor | 03 · Meus Pets — Cadastro, Edição, Remoção e Óbito | [T-TUT-36](wireframes/tutor/36-p12-chat-aviso-automatico-no-chat.png) | P12_CHAT | Aviso Automático no Chat | RF-17, RF-35 |
| Tutor | 03 · Meus Pets — Cadastro, Edição, Remoção e Óbito | [T-TUT-37](wireframes/tutor/37-p13-escolher-remover-ou-declarar-obito.png) | P13 | Escolher Remover ou Declarar Óbito | RF-18, RF-19 |
| Tutor | 03 · Meus Pets — Cadastro, Edição, Remoção e Óbito | [T-TUT-38](wireframes/tutor/38-p14-confirmar-remocao-de-cadastro.png) | P14 | Confirmar Remoção de Cadastro | RF-18 |
| Tutor | 03 · Meus Pets — Cadastro, Edição, Remoção e Óbito | [T-TUT-39](wireframes/tutor/39-p15-pet-removido-da-lista.png) | P15 | Pet Removido da Lista | RF-18 |
| Tutor | 03 · Meus Pets — Cadastro, Edição, Remoção e Óbito | [T-TUT-40](wireframes/tutor/40-p16-declarar-obito-confirmacao.png) | P16 | Declarar Óbito (Confirmação) | RF-19 |
| Tutor | 03 · Meus Pets — Cadastro, Edição, Remoção e Óbito | [T-TUT-41](wireframes/tutor/41-p17-memorial-do-pet-obito-declarado.png) | P17 | Memorial do Pet (Óbito Declarado) | RF-19 |
| Tutor | 04 · Busca, Localização, Filtros e Perfil do Cuidador | [T-TUT-42](wireframes/tutor/42-b00-escolher-tipo-de-servico.png) | B00 | Escolher tipo de serviço | RF-33 |
| Tutor | 04 · Busca, Localização, Filtros e Perfil do Cuidador | [T-TUT-43](wireframes/tutor/43-b00b-o-que-cada-servico-inclui.png) | B00b | O que cada serviço inclui | RF-33 |
| Tutor | 04 · Busca, Localização, Filtros e Perfil do Cuidador | [T-TUT-44](wireframes/tutor/44-b01-periodo-da-busca.png) | B01 | Período da busca | RF-20 |
| Tutor | 04 · Busca, Localização, Filtros e Perfil do Cuidador | [T-TUT-45](wireframes/tutor/45-b02-localizacao-atual.png) | B02 | Localização atual | RF-21, RNF-03 |
| Tutor | 04 · Busca, Localização, Filtros e Perfil do Cuidador | [T-TUT-46](wireframes/tutor/46-b02b-escolher-endereco-de-referencia.png) | B02b | Escolher endereço de referência | RF-13, RNF-03 |
| Tutor | 04 · Busca, Localização, Filtros e Perfil do Cuidador | [T-TUT-47](wireframes/tutor/47-b02c-permissao-de-localizacao-negada.png) | B02c | Permissão de localização negada | RNF-03 |
| Tutor | 04 · Busca, Localização, Filtros e Perfil do Cuidador | [T-TUT-48](wireframes/tutor/48-b03-cuidadores-disponiveis.png) | B03 | Cuidadores disponíveis | RF-21, RF-23 |
| Tutor | 04 · Busca, Localização, Filtros e Perfil do Cuidador | [T-TUT-49](wireframes/tutor/49-b03-selo-resultados-com-selo-certificado.png) | B03_SELO | Resultados com selo certificado | RF-23, RF-29 |
| Tutor | 04 · Busca, Localização, Filtros e Perfil do Cuidador | [T-TUT-50](wireframes/tutor/50-b04-buscar-por-raio.png) | B04 | Buscar por raio | RF-21 |
| Tutor | 04 · Busca, Localização, Filtros e Perfil do Cuidador | [T-TUT-51](wireframes/tutor/51-b05-filtros-de-compatibilidade.png) | B05 | Filtros de compatibilidade | RF-22 |
| Tutor | 04 · Busca, Localização, Filtros e Perfil do Cuidador | [T-TUT-52](wireframes/tutor/52-b06-resultados-compativeis.png) | B06 | Resultados compatíveis | RF-22, RF-23 |
| Tutor | 04 · Busca, Localização, Filtros e Perfil do Cuidador | [T-TUT-53](wireframes/tutor/53-b07-perfil-completo-priya-r.png) | B07 | Perfil completo · Priya R. (RF-24) | RF-24, RF-46 |
| Tutor | 04 · Busca, Localização, Filtros e Perfil do Cuidador | [T-TUT-54](wireframes/tutor/54-b07b-perfil-com-selo-marina-rocha.png) | B07b | Perfil com selo · Marina Rocha | RF-24, RF-29 |
| Tutor | 04 · Busca, Localização, Filtros e Perfil do Cuidador | [T-TUT-55](wireframes/tutor/55-b08-explicacao-do-selo-profissional.png) | B08 | Explicação do selo profissional | RF-29 |
| Tutor | 04 · Busca, Localização, Filtros e Perfil do Cuidador | [T-TUT-56](wireframes/tutor/56-b09-todas-as-avaliacoes.png) | B09 | Todas as avaliações | RF-24, RF-46 |
| Tutor | 04 · Busca, Localização, Filtros e Perfil do Cuidador | [T-TUT-57](wireframes/tutor/57-b-empty-nenhum-cuidador-compativel.png) | B_EMPTY | Nenhum Cuidador Compatível | RF-22 |
| Tutor | 04 · Busca, Localização, Filtros e Perfil do Cuidador | [T-TUT-58](wireframes/tutor/58-b-pick-pet-selecionar-pet-na-busca.png) | B_PICK_PET | Selecionar Pet na Busca | RF-22 |
| Tutor | 04 · Busca, Localização, Filtros e Perfil do Cuidador | [T-TUT-59](wireframes/tutor/59-map01-visualizar-localizacao-no-mapa.png) | MAP01 | Visualizar Localização no Mapa | RF-21, RNF-03 |
| Tutor | 05 · Chat Interno e Solicitação de Serviço | [T-TUT-60](wireframes/tutor/60-ch01-chat-com-marina-rocha.png) | CH01 | Chat com Marina Rocha (RF-35) | RF-35 |
| Tutor | 05 · Chat Interno e Solicitação de Serviço | [T-TUT-61](wireframes/tutor/61-ch02-chat-durante-o-passeio.png) | CH02 | Chat Durante o Passeio | RF-35 |
| Tutor | 05 · Chat Interno e Solicitação de Serviço | [T-TUT-62](wireframes/tutor/62-ch03-chat-conta-encerrada-somente-leitura.png) | CH03 | Chat Conta Encerrada (Somente Leitura) | RF-35, RF-12 |
| Tutor | 05 · Chat Interno e Solicitação de Serviço | [T-TUT-63](wireframes/tutor/63-req01-solicitar-servico.png) | REQ01 | Solicitar Serviço (RF-36) | RF-36, RF-33 |
| Tutor | 05 · Chat Interno e Solicitação de Serviço | [T-TUT-64](wireframes/tutor/64-req02-pet-incompativel.png) | REQ02 | Pet Incompatível (RF-38) | RF-38 |
| Tutor | 05 · Chat Interno e Solicitação de Serviço | [T-TUT-65](wireframes/tutor/65-req02b-detalhe-da-restricao.png) | REQ02b | Detalhe da Restrição (RF-38) | RF-38 |
| Tutor | 05 · Chat Interno e Solicitação de Serviço | [T-TUT-66](wireframes/tutor/66-req03-revisar-solicitacao.png) | REQ03 | Revisar Solicitação (US-043) | RF-36 |
| Tutor | 05 · Chat Interno e Solicitação de Serviço | [T-TUT-67](wireframes/tutor/67-req04-solicitacao-enviada-no-chat.png) | REQ04 | Solicitação Enviada no Chat | RF-36 |
| Tutor | 05 · Chat Interno e Solicitação de Serviço | [T-TUT-68](wireframes/tutor/68-req-cancel-cancelar-solicitacao.png) | REQ_CANCEL | Cancelar Solicitação (RF-39) | RF-39 |
| Tutor | 05 · Chat Interno e Solicitação de Serviço | [T-TUT-69](wireframes/tutor/69-ch-offline-chat-sem-conexao-excecao.png) | CH_OFFLINE | Chat Sem Conexão (Exceção) | RNF-04 |
| Tutor | 05 · Chat Interno e Solicitação de Serviço | [T-TUT-70](wireframes/tutor/70-req-edit-corrigir-solicitacao.png) | REQ_EDIT | Corrigir Solicitação (US-043) | RF-36 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-71](wireframes/tutor/71-sv01t-tutor-pedido-pendente.png) | SV01t | Tutor · Pedido pendente | RF-36, RF-48 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-72](wireframes/tutor/72-sv02t-tutor-pedido-recusado.png) | SV02t | Tutor · Pedido recusado | RF-37 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-73](wireframes/tutor/73-sv03t-tutor-pedido-cancelado.png) | SV03t | Tutor · Pedido cancelado | RF-39 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-74](wireframes/tutor/74-sv04t-tutor-aceita-falta-seu-aceite.png) | SV04t | Tutor · Aceita, falta seu aceite | RF-40, RF-41 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-75](wireframes/tutor/75-sv06t-tutor-termos-leitura-incompleta.png) | SV06t | Tutor · Termos, leitura incompleta | RF-40 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-76](wireframes/tutor/76-term-ok-termos-lidos-ate-o-fim.png) | TERM_OK | Termos lidos até o fim | RF-40 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-77](wireframes/tutor/77-sv07t-tutor-termos-aceitos-consulta.png) | SV07t | Tutor · Termos aceitos, consulta | RF-40 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-78](wireframes/tutor/78-sv08t-tutor-confirmado-aguarda-pagamento.png) | SV08t | Tutor · Confirmado, aguarda pagamento | RF-41, RF-42 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-79](wireframes/tutor/79-sv09t-tutor-nova-taxa-busca-entrega.png) | SV09t | Tutor · Nova taxa busca/entrega | RF-34 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-80](wireframes/tutor/80-sv10t-tutor-sem-busca-e-entrega.png) | SV10t | Tutor · Sem busca e entrega | RF-34 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-81](wireframes/tutor/81-pay01-pagamento-do-servico.png) | PAY01 | Pagamento do serviço (RF-55) | RF-55 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-82](wireframes/tutor/82-sv11t-tutor-pagamento-recusado.png) | SV11t | Tutor · Pagamento recusado | RF-55 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-83](wireframes/tutor/83-sv12t-tutor-pago-em-retencao.png) | SV12t | Tutor · Pago, em retenção | RF-55, RF-57 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-84](wireframes/tutor/84-sv13t-tutor-em-andamento.png) | SV13t | Tutor · Em andamento | RF-48 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-85](wireframes/tutor/85-sv14t-tutor-confirmar-conclusao.png) | SV14t | Tutor · Confirmar conclusão | RF-48 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-86](wireframes/tutor/86-sv15t-tutor-concluido-avaliar.png) | SV15t | Tutor · Concluído, avaliar | RF-43 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-87](wireframes/tutor/87-av01-avaliar-o-cuidador.png) | AV01 | Avaliar o cuidador (RF-43) | RF-43 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-88](wireframes/tutor/88-av02-avaliacao-enviada.png) | AV02 | Avaliação enviada | RF-43 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-89](wireframes/tutor/89-sv16t-tutor-concluido-e-avaliado.png) | SV16t | Tutor · Concluído e avaliado | RF-43 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-90](wireframes/tutor/90-sv17t-tutor-em-disputa-repasse-suspenso.png) | SV17t | Tutor · Em disputa, repasse suspenso | — |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-91](wireframes/tutor/91-sv18t-tutor-cobranca-extra-decidir.png) | SV18t | Tutor · Cobrança extra, decidir | RF-59 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-92](wireframes/tutor/92-sv19t-tutor-cobranca-extra-aceita.png) | SV19t | Tutor · Cobrança extra aceita | RF-59 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-93](wireframes/tutor/93-cob02-recusar-cobranca-com-motivo.png) | COB02 | Recusar cobrança com motivo | RF-59 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-94](wireframes/tutor/94-sv20t-tutor-cobranca-recusada-disputa.png) | SV20t | Tutor · Cobrança recusada, disputa | RF-59 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-95](wireframes/tutor/95-sv21t-tutor-cancelado-estorno-em-andamento.png) | SV21t | Tutor · Cancelado, estorno em andamento | RF-58 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-96](wireframes/tutor/96-sv22t-tutor-estornado.png) | SV22t | Tutor · Estornado | RF-58 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-97](wireframes/tutor/97-sv24t-tutor-comprovante-pago.png) | SV24t | Tutor · Comprovante pago | RF-57 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-98](wireframes/tutor/98-sv26t-tutor-comprovante-estornado.png) | SV26t | Tutor · Comprovante estornado | RF-57, RF-58 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-99](wireframes/tutor/99-comp-pdf-comprovante-gerado-pdf.png) | COMP_PDF | Comprovante gerado (PDF) | RF-57 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-100](wireframes/tutor/100-share-res-resumo-compartilhavel.png) | SHARE_RES | Resumo compartilhável | RF-42 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-101](wireframes/tutor/101-pay-pix-pagamento-via-pix.png) | PAY_PIX | Pagamento via Pix (RF-55) | RF-55 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-102](wireframes/tutor/102-term-full-texto-completo-dos-termos-aceitos.png) | TERM_FULL | Texto Completo dos Termos Aceitos | RF-40 |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-103](wireframes/tutor/103-disp01-abrir-disputa-tutor.png) | DISP01 | Abrir Disputa (Tutor) | — |
| Tutor | 06 · Ciclo de Vida do Serviço — Tutor | [T-TUT-104](wireframes/tutor/104-disp02-acompanhar-disputa.png) | DISP02 | Acompanhar Disputa | — |
| Tutor | 09 · Segurança, Denúncia, Bloqueio e LGPD | [T-TUT-105](wireframes/tutor/105-sec01-acoes-da-conversa.png) | SEC01 | Ações da Conversa (RF-51) | RF-51 |
| Tutor | 09 · Segurança, Denúncia, Bloqueio e LGPD | [T-TUT-106](wireframes/tutor/106-sec02-motivo-da-denuncia.png) | SEC02 | Motivo da Denúncia (RF-51) | RF-51 |
| Tutor | 09 · Segurança, Denúncia, Bloqueio e LGPD | [T-TUT-107](wireframes/tutor/107-sec03-anexar-evidencias.png) | SEC03 | Anexar Evidências (US-127) | RF-51 |
| Tutor | 09 · Segurança, Denúncia, Bloqueio e LGPD | [T-TUT-108](wireframes/tutor/108-sec04-denuncia-enviada-protocolo.png) | SEC04 | Denúncia Enviada (Protocolo) | RF-51 |
| Tutor | 09 · Segurança, Denúncia, Bloqueio e LGPD | [T-TUT-109](wireframes/tutor/109-sec-addr01-perfil-tutor-endereco-oculto.png) | SEC_ADDR01 | Perfil Tutor · Endereço Oculto (RF-53) | RF-53 |
| Tutor | 09 · Segurança, Denúncia, Bloqueio e LGPD | [T-TUT-110](wireframes/tutor/110-sec-addr-exc-excecao-endereco-oculto.png) | SEC_ADDR_EXC | Exceção Endereço Oculto | RF-53 |
| Tutor | 09 · Segurança, Denúncia, Bloqueio e LGPD | [T-TUT-111](wireframes/tutor/111-sec-addr02-endereco-liberado-log.png) | SEC_ADDR02 | Endereço Liberado + Log (RF-53) | RF-53 |
| Tutor | 09 · Segurança, Denúncia, Bloqueio e LGPD | [T-TUT-112](wireframes/tutor/112-blk01-aviso-cuidador-bloqueado.png) | BLK01 | Aviso · Cuidador Bloqueado (RF-52) | RF-52 |
| Tutor | 09 · Segurança, Denúncia, Bloqueio e LGPD | [T-TUT-113](wireframes/tutor/113-blk02-encaminhamento-e-reembolso.png) | BLK02 | Encaminhamento e Reembolso | RF-52, RF-58 |
| Tutor | 09 · Segurança, Denúncia, Bloqueio e LGPD | [T-TUT-114](wireframes/tutor/114-blk03-conta-bloqueada.png) | BLK03 | Conta Bloqueada (US-128) | RF-52 |
| Tutor | 09 · Segurança, Denúncia, Bloqueio e LGPD | [T-TUT-115](wireframes/tutor/115-blk04-mensagem-bloqueada.png) | BLK04 | Mensagem Bloqueada | RF-52 |
| Tutor | 09 · Segurança, Denúncia, Bloqueio e LGPD | [T-TUT-116](wireframes/tutor/116-sup01-central-de-suporte-wagtail.png) | SUP01 | Central de Suporte Wagtail | — |
| Tutor | 09 · Segurança, Denúncia, Bloqueio e LGPD | [T-TUT-117](wireframes/tutor/117-sec-blk-confirmar-bloqueio-de-usuario.png) | SEC_BLK | Confirmar Bloqueio de Usuário | RF-51 |
| Tutor | 09 · Segurança, Denúncia, Bloqueio e LGPD | [T-TUT-118](wireframes/tutor/118-sec-list-minhas-denuncias.png) | SEC_LIST | Minhas Denúncias | RF-51 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-01](wireframes/cuidador/01-c01-home-cuidador-agenda-de-hoje.png) | C01 | Home Cuidador · Agenda de Hoje (RF-49) | RF-49 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-02](wireframes/cuidador/02-c02-minha-agenda-mes-completo.png) | C02 | Minha Agenda · Mês Completo | RF-49 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-03](wireframes/cuidador/03-c02b-escolher-mes-e-ano.png) | C02b | Escolher Mês e Ano | RF-49 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-04](wireframes/cuidador/04-c02c-outro-mes-outubro.png) | C02c | Outro Mês (Outubro) | RF-49 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-05](wireframes/cuidador/05-c02d-dia-livre-sem-compromissos.png) | C02d | Dia Livre (Sem Compromissos) | RF-49 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-06](wireframes/cuidador/06-c03-mensagens-conversas-cuidador.png) | C03 | Mensagens · Conversas (Cuidador) | RF-35 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-07](wireframes/cuidador/07-ch-c01-chat-com-joao-pedro-cuidador.png) | CH_C01 | Chat com João Pedro (Cuidador) | RF-35 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-08](wireframes/cuidador/08-ch-c02-chat-tutor-banido-excecao.png) | CH_C02 | Chat Tutor Banido (Exceção) | RF-35, RF-52 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-09](wireframes/cuidador/09-c-notif-notificacoes-do-cuidador.png) | C_NOTIF | Notificações do Cuidador (RF-50) | RF-50 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-10](wireframes/cuidador/10-c04-meu-perfil-e-oferta-cuidador.png) | C04 | Meu Perfil e Oferta (Cuidador) | RF-30 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-11](wireframes/cuidador/11-co01-meus-precos.png) | CO01 | Meus Preços (RF-25) | RF-25 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-12](wireframes/cuidador/12-co02-agenda-semanal.png) | CO02 | Agenda Semanal (RF-26) | RF-26 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-13](wireframes/cuidador/13-co03-granularidade-por-servico.png) | CO03 | Granularidade por Serviço (RF-32) | RF-32 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-14](wireframes/cuidador/14-co03b-bloqueios-dentro-do-dia.png) | CO03b | Bloqueios Dentro do Dia (RF-32) | RF-32 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-15](wireframes/cuidador/15-co04-especies-que-atendo.png) | CO04 | Espécies que Atendo (RF-31) | RF-31 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-16](wireframes/cuidador/16-co05-filtros-de-aceite.png) | CO05 | Filtros de Aceite (RF-27) | RF-27 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-17](wireframes/cuidador/17-co06-dados-de-recebimento.png) | CO06 | Dados de Recebimento (RF-61) | RF-61 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-18](wireframes/cuidador/18-co07-pausar-meu-perfil.png) | CO07 | Pausar Meu Perfil (RF-30) | RF-30 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-19](wireframes/cuidador/19-c-sair-confirmar-saida-cuidador.png) | C_SAIR | Confirmar Saída (Cuidador) | RF-05 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-20](wireframes/cuidador/20-selo01-solicitar-selo-sem-anexo.png) | SELO01 | Solicitar Selo (Sem Anexo) | RF-28 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-21](wireframes/cuidador/21-selo02-solicitar-selo-com-anexo.png) | SELO02 | Solicitar Selo (Com Anexo) | RF-28 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-22](wireframes/cuidador/22-selo03-solicitacao-enviada.png) | SELO03 | Solicitação Enviada | RF-28 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-23](wireframes/cuidador/23-selo04-acompanhar-analise-do-selo.png) | SELO04 | Acompanhar Análise do Selo | RF-28 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-24](wireframes/cuidador/24-selo05-selo-aprovado.png) | SELO05 | Selo Aprovado | RF-29 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-25](wireframes/cuidador/25-selo06-selo-nao-aprovado.png) | SELO06 | Selo Não Aprovado | RF-28 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-26](wireframes/cuidador/26-fin01-historico-financeiro.png) | FIN01 | Histórico Financeiro (RF-60) | RF-60 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-27](wireframes/cuidador/27-fin02-exportar-periodo.png) | FIN02 | Exportar Período | RF-60 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-28](wireframes/cuidador/28-fin03-arquivo-exportado.png) | FIN03 | Arquivo Exportado | RF-60 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-29](wireframes/cuidador/29-c02-pedidos-meus-servicos-e-ocorrencias-cuidador.png) | C02_PEDIDOS | Meus Serviços e Ocorrências (Cuidador) | RF-49, RF-37 |
| Cuidador | 08 · Hubs do Cuidador, Agenda, Oferta, Selo e Financeiro | [T-CUI-30](wireframes/cuidador/30-selo-motivo-motivo-detalhado-da-recusa.png) | SELO_MOTIVO | Motivo Detalhado da Recusa (RN06) | RF-28 |
| Cuidador | 07 · Ciclo de Vida do Serviço — Cuidador | [T-CUI-31](wireframes/cuidador/31-sv01c-cuidador-pedido-pendente.png) | SV01c | Cuidador · Pedido pendente | RF-37 |
| Cuidador | 05 · Chat Interno e Solicitação de Serviço | [T-CUI-32](wireframes/cuidador/32-req-recusar-recusar-com-motivo.png) | REQ_RECUSAR | Recusar com Motivo (RF-37) | RF-37 |
| Cuidador | 07 · Ciclo de Vida do Serviço — Cuidador | [T-CUI-33](wireframes/cuidador/33-sv02c-cuidador-pedido-recusado.png) | SV02c | Cuidador · Pedido recusado | RF-37 |
| Cuidador | 07 · Ciclo de Vida do Serviço — Cuidador | [T-CUI-34](wireframes/cuidador/34-sv05c-cuidador-aceita-falta-seu-aceite.png) | SV05c | Cuidador · Aceita, falta seu aceite | RF-40, RF-41 |
| Cuidador | 07 · Ciclo de Vida do Serviço — Cuidador | [T-CUI-35](wireframes/cuidador/35-sv06c-cuidador-termos-leitura-incompleta.png) | SV06c | Cuidador · Termos, leitura incompleta | RF-40 |
| Cuidador | 07 · Ciclo de Vida do Serviço — Cuidador | [T-CUI-36](wireframes/cuidador/36-sv07c-cuidador-termos-aceitos-consulta.png) | SV07c | Cuidador · Termos aceitos, consulta | RF-40 |
| Cuidador | 07 · Ciclo de Vida do Serviço — Cuidador | [T-CUI-37](wireframes/cuidador/37-sv08c-cuidador-confirmado-pag-pendente.png) | SV08c | Cuidador · Confirmado, pag. pendente | RF-41 |
| Cuidador | 07 · Ciclo de Vida do Serviço — Cuidador | [T-CUI-38](wireframes/cuidador/38-sv12c-cuidador-pago-valor-garantido.png) | SV12c | Cuidador · Pago, valor garantido | RF-55 |
| Cuidador | 07 · Ciclo de Vida do Serviço — Cuidador | [T-CUI-39](wireframes/cuidador/39-sv13c-cuidador-em-andamento.png) | SV13c | Cuidador · Em andamento | RF-49 |
| Cuidador | 07 · Ciclo de Vida do Serviço — Cuidador | [T-CUI-40](wireframes/cuidador/40-sv14c-cuidador-aguardando-tutor-concluir.png) | SV14c | Cuidador · Aguardando tutor concluir | RF-49 |
| Cuidador | 07 · Ciclo de Vida do Serviço — Cuidador | [T-CUI-41](wireframes/cuidador/41-ret01-enviar-retorno-sobre-o-rex.png) | RET01 | Enviar Retorno sobre o Rex (RF-47) | RF-47 |
| Cuidador | 07 · Ciclo de Vida do Serviço — Cuidador | [T-CUI-42](wireframes/cuidador/42-sv15c-cuidador-concluido-repasse-solicitado.png) | SV15c | Cuidador · Concluído, repasse solicitado | RF-56 |
| Cuidador | 07 · Ciclo de Vida do Serviço — Cuidador | [T-CUI-43](wireframes/cuidador/43-av03-avaliar-o-tutor-passo-1-de-2-rf-44.png) | AV03 | Avaliar o tutor (Passo 1 de 2 · RF-44) | RF-44, RF-45 |
| Cuidador | 07 · Ciclo de Vida do Serviço — Cuidador | [T-CUI-44](wireframes/cuidador/44-av04-avaliar-o-pet-passo-2-de-2-rf-44-45.png) | AV04 | Avaliar o pet (Passo 2 de 2 · RF-44/45) | RF-44, RF-45 |
| Cuidador | 07 · Ciclo de Vida do Serviço — Cuidador | [T-CUI-45](wireframes/cuidador/45-av05-avaliacoes-enviadas-cuidador.png) | AV05 | Avaliações enviadas (Cuidador) | RF-44 |
| Cuidador | 07 · Ciclo de Vida do Serviço — Cuidador | [T-CUI-46](wireframes/cuidador/46-sv16c-cuidador-repasse-concluido.png) | SV16c | Cuidador · Repasse concluído | RF-56 |
| Cuidador | 07 · Ciclo de Vida do Serviço — Cuidador | [T-CUI-47](wireframes/cuidador/47-sv17c-cuidador-repasse-suspenso-disputa.png) | SV17c | Cuidador · Repasse suspenso (disputa) | RF-56 |
| Cuidador | 07 · Ciclo de Vida do Serviço — Cuidador | [T-CUI-48](wireframes/cuidador/48-cob01-registrar-cobranca-extra.png) | COB01 | Registrar cobrança extra (RF-59) | RF-59 |
| Cuidador | 07 · Ciclo de Vida do Serviço — Cuidador | [T-CUI-49](wireframes/cuidador/49-sv18c-cuidador-cobranca-extra-enviada.png) | SV18c | Cuidador · Cobrança extra enviada | RF-59 |
| Cuidador | 07 · Ciclo de Vida do Serviço — Cuidador | [T-CUI-50](wireframes/cuidador/50-sv19c-cuidador-cobranca-aceita.png) | SV19c | Cuidador · Cobrança aceita | RF-59 |
| Cuidador | 07 · Ciclo de Vida do Serviço — Cuidador | [T-CUI-51](wireframes/cuidador/51-sv20c-cuidador-cobranca-recusada-disputa.png) | SV20c | Cuidador · Cobrança recusada, disputa | RF-59 |
| Cuidador | 07 · Ciclo de Vida do Serviço — Cuidador | [T-CUI-52](wireframes/cuidador/52-sv21c-cuidador-cancelado-antes-da-execucao.png) | SV21c | Cuidador · Cancelado antes da execução | RF-39 |
| Cuidador | 07 · Ciclo de Vida do Serviço — Cuidador | [T-CUI-53](wireframes/cuidador/53-sv22c-cuidador-cancelado-e-estornado.png) | SV22c | Cuidador · Cancelado e estornado | RF-58 |
| Cuidador | 07 · Ciclo de Vida do Serviço — Cuidador | [T-CUI-54](wireframes/cuidador/54-sv24c-cuidador-detalhe-do-repasse.png) | SV24c | Cuidador · Detalhe do repasse | RF-56, RF-57 |
| Cuidador | 07 · Ciclo de Vida do Serviço — Cuidador | [T-CUI-55](wireframes/cuidador/55-disp03-enviar-defesa-e-evidencias-cuidador.png) | DISP03 | Enviar Defesa e Evidências (Cuidador) | — |
