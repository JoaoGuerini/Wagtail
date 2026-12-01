# Catálogo de telas por card

Fábrica de Software I · Milestone 3 (Final) · Protótipo

Cada card de tela da Milestone 2 (TP-001 a TP-080, agrupados nos fluxos PT-01 a PT-16) ligado às telas que o atendem no fluxo final (página [ML3 - FLUXO - SD](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=2787-363)). Os títulos, os requisitos e os responsáveis vêm dos cards do board.

| Situação | Cards |
|:---|:---:|
| Atendido no fluxo final | 71 |
| Adaptado | 1 |
| Padrão visual (sem tela própria) | 1 |
| Fora do escopo (pagamento, ADR-002) | 7 |

## PT-01 · Cadastro, boas-vindas e login

**Épico:** Conta e Acesso · **Requisitos:** RF-01, RF-02, RF-03, RF-06, RF-07 · **Responsável:** Amara Liz

| Card | Tela planejada | Requisito | Telas no fluxo final | Situação |
|:---|:---|:---|:---|:---|
| TP-001 | Tela de boas-vindas | RF-06 | [T-PUB-01 · A01](wireframes/pub/01-a01-boas-vindas-1-de-3.png), [T-PUB-02 · A02](wireframes/pub/02-a02-o-que-faz-o-tutor-2-de-3.png), [T-PUB-03 · A03](wireframes/pub/03-a03-o-que-faz-o-cuidador-3-de-3.png) | Atendido |
| TP-002 | Escolha do tipo de conta | RF-02 | [T-PUB-04 · A04](wireframes/pub/04-a04-escolha-do-perfil.png), [T-PUB-17 · A08c](wireframes/pub/17-a08c-conta-de-cuidador-criada.png) | Atendido |
| TP-003 | Cadastro com dados e CPF | RF-01, RF-07 | [T-PUB-05 · A05](wireframes/pub/05-a05-cadastro-passo-1-dados.png), [T-PUB-06 · A06](wireframes/pub/06-a06-cadastro-passo-2-cpf.png), [T-PUB-07 · A07](wireframes/pub/07-a07-cadastro-passo-3-senha.png) | Atendido |
| TP-004 | Estados de erro do cadastro | RF-01, RF-07 | [T-PUB-14 · A06_ERR](wireframes/pub/14-a06-err-cpf-invalido-excecao.png), [T-PUB-16 · A07_ERR](wireframes/pub/16-a07-err-senha-nao-confere-excecao.png), [T-PUB-15 · BLK05](wireframes/pub/15-blk05-cpf-impedido-no-cadastro.png) | Atendido |
| TP-005 | Login | RF-03 | [T-PUB-09 · A09](wireframes/pub/09-a09-login-entrar.png) | Atendido |

## PT-02 · Recuperação de senha e sessão

**Épico:** Conta e Acesso · **Requisitos:** RF-04, RF-05 · **Responsável:** Amara Liz

| Card | Tela planejada | Requisito | Telas no fluxo final | Situação |
|:---|:---|:---|:---|:---|
| TP-006 | Solicitar redefinição de senha | RF-04 | [T-PUB-10 · A10](wireframes/pub/10-a10-esqueci-a-senha.png) | Atendido |
| TP-007 | Confirmação de envio do link | RF-04 | [T-PUB-11 · A11](wireframes/pub/11-a11-link-de-redefinicao-enviado.png) | Atendido |
| TP-008 | Definir nova senha pelo link | RF-04 | [T-PUB-12 · A12](wireframes/pub/12-a12-definir-nova-senha.png), [T-PUB-13 · A13](wireframes/pub/13-a13-senha-redefinida.png) | Atendido |
| TP-009 | Sair da conta | RF-05 | [T-TUT-17 · T_SAIR](wireframes/tutor/17-t-sair-confirmar-saida-da-conta.png), [T-CUI-18 · C_SAIR](wireframes/cuidador/18-c-sair-confirmar-saida-cuidador.png) | Atendido |
| TP-010 | Sair de todos os aparelhos | RF-05 | [T-TUT-15 · T_DEV1](wireframes/tutor/15-t-dev1-aparelhos-conectados.png), [T-TUT-16 · T_DEV2](wireframes/tutor/16-t-dev2-confirmar-encerrar-sessoes.png) | Atendido |

## PT-03 · Perfil de oferta do cuidador

**Épico:** Oferta de Serviço · **Requisitos:** RF-25, RF-26, RF-27, RF-31, RF-32 · **Responsável:** Amara Liz

| Card | Tela planejada | Requisito | Telas no fluxo final | Situação |
|:---|:---|:---|:---|:---|
| TP-011 | Valor do serviço | RF-25 | [T-CUI-11 · CO01](wireframes/cuidador/11-co01-meus-precos.png) | Atendido |
| TP-012 | Dias de atendimento | RF-26 | [T-CUI-12 · CO02](wireframes/cuidador/12-co02-agenda-semanal.png) | Atendido |
| TP-013 | Granularidade da disponibilidade | RF-32 | [T-CUI-13 · CO03](wireframes/cuidador/13-co03-granularidade-por-servico.png), [T-CUI-14 · CO03b](wireframes/cuidador/14-co03b-bloqueios-dentro-do-dia.png) | Atendido |
| TP-014 | Espécies atendidas | RF-31 | [T-CUI-15 · CO04](wireframes/cuidador/15-co04-especies-que-atendo.png) | Atendido |
| TP-015 | Filtros de aceite | RF-27 | [T-CUI-16 · CO05](wireframes/cuidador/16-co05-filtros-de-aceite.png) | Atendido |

## PT-04 · Serviços, pagamento e recebimento

**Épico:** Pagamentos · **Requisitos:** RF-30, RF-33, RF-34, RF-54, RF-61 · **Responsável:** Amara Liz

| Card | Tela planejada | Requisito | Telas no fluxo final | Situação |
|:---|:---|:---|:---|:---|
| TP-016 | Editar e desativar perfil do cuidador | RF-30 | [T-CUI-10 · C04](wireframes/cuidador/10-c04-meu-perfil-e-oferta-cuidador.png), [T-CUI-17 · CO07](wireframes/cuidador/17-co07-pausar-meu-perfil.png) | Atendido |
| TP-017 | Tipos de serviço | RF-33 | [T-TUT-40 · B00](wireframes/tutor/40-b00-escolher-tipo-de-servico.png), [T-TUT-41 · B00b](wireframes/tutor/41-b00b-o-que-cada-servico-inclui.png) | Atendido |
| TP-018 | Taxa de busca e entrega | RF-34 | [T-TUT-77 · SV09t](wireframes/tutor/77-sv09t-tutor-nova-taxa-busca-entrega.png), [T-TUT-78 · SV10t](wireframes/tutor/78-sv10t-tutor-sem-busca-e-entrega.png) | Adaptado: a taxa aparece como valor de referência no resumo (ADR-002) |
| TP-019 | Forma de pagamento do tutor | RF-54 | — | Fora do escopo (ADR-002): forma de pagamento |
| TP-020 | Dados de recebimento do cuidador | RF-61 | — | Fora do escopo (ADR-002): dados de recebimento |

## PT-05 · Selo e chat

**Épico:** Confiança · **Requisitos:** RF-28, RF-29, RF-35 · **Responsável:** Erik Vinícius

| Card | Tela planejada | Requisito | Telas no fluxo final | Situação |
|:---|:---|:---|:---|:---|
| TP-021 | Solicitar o selo | RF-28 | [T-CUI-19 · SELO01](wireframes/cuidador/19-selo01-solicitar-selo-sem-anexo.png), [T-CUI-20 · SELO02](wireframes/cuidador/20-selo02-solicitar-selo-com-anexo.png), [T-CUI-21 · SELO03](wireframes/cuidador/21-selo03-solicitacao-enviada.png) | Atendido |
| TP-022 | Acompanhar a análise do selo | RF-28 | [T-CUI-22 · SELO04](wireframes/cuidador/22-selo04-acompanhar-analise-do-selo.png), [T-CUI-23 · SELO05](wireframes/cuidador/23-selo05-selo-aprovado.png), [T-CUI-24 · SELO06](wireframes/cuidador/24-selo06-selo-nao-aprovado.png), [T-CUI-26 · SELO_MOTIVO](wireframes/cuidador/26-selo-motivo-motivo-detalhado-da-recusa.png) | Atendido |
| TP-023 | Selo no perfil e na busca | RF-29 | [T-TUT-47 · B03_SELO](wireframes/tutor/47-b03-selo-resultados-com-selo-certificado.png), [T-TUT-52 · B07b](wireframes/tutor/52-b07b-perfil-com-selo-marina-rocha.png), [T-TUT-53 · B08](wireframes/tutor/53-b08-explicacao-do-selo-profissional.png) | Atendido |
| TP-024 | Lista de conversas | RF-35 | [T-TUT-03 · T03](wireframes/tutor/03-t03-mensagens-conversas-tutor.png), [T-CUI-06 · C03](wireframes/cuidador/06-c03-mensagens-conversas-cuidador.png) | Atendido |
| TP-025 | Conversa do chat | RF-35 | [T-TUT-58 · CH01](wireframes/tutor/58-ch01-chat-com-marina-rocha.png), [T-CUI-07 · CH_C01](wireframes/cuidador/07-ch-c01-chat-com-joao-pedro-cuidador.png), [T-TUT-67 · CH_OFFLINE](wireframes/tutor/67-ch-offline-chat-sem-conexao-excecao.png) | Atendido |

## PT-06 · Solicitação de serviço

**Épico:** Negociação · **Requisitos:** RF-36, RF-37, RF-38, RF-39 · **Responsável:** Erik Vinícius

| Card | Tela planejada | Requisito | Telas no fluxo final | Situação |
|:---|:---|:---|:---|:---|
| TP-026 | Montar e enviar a solicitação | RF-36 | [T-TUT-61 · REQ01](wireframes/tutor/61-req01-solicitar-servico.png) | Atendido |
| TP-027 | Resumo antes de enviar | RF-36 | [T-TUT-64 · REQ03](wireframes/tutor/64-req03-revisar-solicitacao.png), [T-TUT-68 · REQ_EDIT](wireframes/tutor/68-req-edit-corrigir-solicitacao.png) | Atendido |
| TP-028 | Pet incompatível bloqueia o envio | RF-38 | [T-TUT-62 · REQ02](wireframes/tutor/62-req02-pet-incompativel.png), [T-TUT-63 · REQ02b](wireframes/tutor/63-req02b-detalhe-da-restricao.png) | Atendido |
| TP-029 | Cuidador aceita ou recusa | RF-37 | [T-CUI-27 · SV01c](wireframes/cuidador/27-sv01c-cuidador-pedido-pendente.png), [T-CUI-28 · REQ_RECUSAR](wireframes/cuidador/28-req-recusar-recusar-com-motivo.png) | Atendido |
| TP-030 | Cancelar solicitação | RF-39 | [T-TUT-66 · REQ_CANCEL](wireframes/tutor/66-req-cancel-cancelar-solicitacao.png), [T-TUT-71 · SV03t](wireframes/tutor/71-sv03t-tutor-pedido-cancelado.png) | Atendido |

## PT-07 · Termos e confirmação do serviço

**Épico:** Negociação · **Requisitos:** RF-40, RF-41, RF-42 · **Responsável:** Erik Vinícius

| Card | Tela planejada | Requisito | Telas no fluxo final | Situação |
|:---|:---|:---|:---|:---|
| TP-031 | Ler e aceitar os termos | RF-40 | [T-TUT-73 · SV06t](wireframes/tutor/73-sv06t-tutor-termos-leitura-incompleta.png), [T-TUT-74 · TERM_OK](wireframes/tutor/74-term-ok-termos-lidos-ate-o-fim.png), [T-CUI-31 · SV06c](wireframes/cuidador/31-sv06c-cuidador-termos-leitura-incompleta.png) | Atendido |
| TP-032 | Consultar os termos aceitos | RF-40 | [T-TUT-75 · SV07t](wireframes/tutor/75-sv07t-tutor-termos-aceitos-consulta.png), [T-TUT-86 · TERM_FULL](wireframes/tutor/86-term-full-texto-completo-dos-termos-aceitos.png), [T-CUI-32 · SV07c](wireframes/cuidador/32-sv07c-cuidador-termos-aceitos-consulta.png) | Atendido |
| TP-033 | Aguardando aceite da outra parte | RF-41 | [T-TUT-72 · SV04t](wireframes/tutor/72-sv04t-tutor-aceita-falta-seu-aceite.png), [T-CUI-30 · SV05c](wireframes/cuidador/30-sv05c-cuidador-aceita-falta-seu-aceite.png) | Atendido |
| TP-034 | Tela de confirmação do serviço | RF-42 | [T-TUT-76 · SV08t](wireframes/tutor/76-sv08t-tutor-confirmado-combinar-no-chat.png), [T-CUI-33 · SV08c](wireframes/cuidador/33-sv08c-cuidador-confirmado-combinar-no-chat.png) | Atendido |
| TP-035 | Compartilhar o resumo da confirmação | RF-42 | [T-TUT-85 · SHARE_RES](wireframes/tutor/85-share-res-resumo-compartilhavel.png) | Atendido |

## PT-08 · Pagamentos e financeiro

**Épico:** Pagamentos · **Requisitos:** RF-55, RF-56, RF-57, RF-58, RF-59, RF-60, RNF-06 · **Responsável:** Erik Vinícius

| Card | Tela planejada | Requisito | Telas no fluxo final | Situação |
|:---|:---|:---|:---|:---|
| TP-036 | Pagar o serviço | RF-55, RNF-06 | — | Fora do escopo (ADR-002): pagamento |
| TP-037 | Comprovante e histórico financeiro | RF-57, RF-60 | — | Fora do escopo (ADR-002): comprovante e histórico financeiro |
| TP-038 | Repasse ao cuidador | RF-56 | — | Fora do escopo (ADR-002): repasse |
| TP-039 | Estorno do serviço cancelado | RF-58 | — | Fora do escopo (ADR-002): estorno |
| TP-040 | Cobrança extra | RF-59 | — | Fora do escopo (ADR-002): cobrança extra |

## PT-09 · Cadastro de pet em 7 passos

**Épico:** Meus Pets · **Requisitos:** RF-14 · **Responsável:** João Guerini

| Card | Tela planejada | Requisito | Telas no fluxo final | Situação |
|:---|:---|:---|:---|:---|
| TP-041 | Foto e nome do pet (passo 1 de 7) | RF-14 | [T-TUT-23 · P03](wireframes/tutor/23-p03-cadastrar-pet-passo-1-foto-e-nome.png) | Atendido |
| TP-042 | Idade, espécie, raça e porte (passos 2 e 3) | RF-14 | [T-TUT-24 · P04](wireframes/tutor/24-p04-cadastrar-pet-passo-2-idade-e-especie.png), [T-TUT-25 · P05](wireframes/tutor/25-p05-cadastrar-pet-passo-3-raca-e-porte.png) | Atendido |
| TP-043 | Temperamento (passo 4 de 7) | RF-14 | [T-TUT-26 · P06](wireframes/tutor/26-p06-cadastrar-pet-passo-4-temperamento.png) | Atendido |
| TP-044 | Alergias e necessidades médicas (passos 5 e 6) | RF-14 | [T-TUT-27 · P07](wireframes/tutor/27-p07-cadastrar-pet-passo-5-alergias.png), [T-TUT-28 · P08](wireframes/tutor/28-p08-cadastrar-pet-passo-6-medicacoes.png) | Atendido |
| TP-045 | Revisão e sucesso (passo 7 de 7) | RF-14 | [T-TUT-29 · P09](wireframes/tutor/29-p09-cadastrar-pet-passo-7-revisao.png), [T-TUT-30 · P10](wireframes/tutor/30-p10-pet-cadastrado-com-sucesso.png) | Atendido |

## PT-10 · Meus pets

**Épico:** Meus Pets · **Requisitos:** RF-15, RF-16, RF-17, RF-18, RF-19 · **Responsável:** João Guerini

| Card | Tela planejada | Requisito | Telas no fluxo final | Situação |
|:---|:---|:---|:---|:---|
| TP-046 | Lista dos pets em grade | RF-15 | [T-TUT-21 · P01](wireframes/tutor/21-p01-meus-pets-lista.png) | Atendido |
| TP-047 | Painel de detalhes do pet | RF-16 | [T-TUT-22 · P02](wireframes/tutor/22-p02-detalhes-do-pet.png) | Atendido |
| TP-048 | Editar os dados do pet | RF-17 | [T-TUT-31 · P11](wireframes/tutor/31-p11-editar-pet-passo-1.png), [T-TUT-32 · P11_REV](wireframes/tutor/32-p11-rev-editar-pet-revisao.png), [T-TUT-33 · P12](wireframes/tutor/33-p12-pet-atualizado-com-sucesso.png), [T-TUT-34 · P12_CHAT](wireframes/tutor/34-p12-chat-aviso-automatico-no-chat.png) | Atendido |
| TP-049 | Remover pet | RF-18 | [T-TUT-35 · P13](wireframes/tutor/35-p13-escolher-remover-ou-declarar-obito.png), [T-TUT-36 · P14](wireframes/tutor/36-p14-confirmar-remocao-de-cadastro.png), [T-TUT-37 · P15](wireframes/tutor/37-p15-pet-removido-da-lista.png) | Atendido |
| TP-050 | Declarar óbito e arquivar | RF-19 | [T-TUT-38 · P16](wireframes/tutor/38-p16-declarar-obito-confirmacao.png), [T-TUT-39 · P17](wireframes/tutor/39-p17-memorial-do-pet-obito-declarado.png) | Atendido |

## PT-11 · Avaliações e retorno

**Épico:** Confiança · **Requisitos:** RF-43, RF-44, RF-45, RF-46, RF-47 · **Responsável:** João Guerini

| Card | Tela planejada | Requisito | Telas no fluxo final | Situação |
|:---|:---|:---|:---|:---|
| TP-051 | Avaliar o cuidador | RF-43 | [T-TUT-82 · AV01](wireframes/tutor/82-av01-avaliar-o-cuidador.png), [T-TUT-83 · AV02](wireframes/tutor/83-av02-avaliacao-enviada.png) | Atendido |
| TP-052 | Avaliar o tutor e o pet | RF-44 | [T-CUI-38 · AV03](wireframes/cuidador/38-av03-avaliar-o-tutor-passo-1-de-2-rf-44.png), [T-CUI-39 · AV04](wireframes/cuidador/39-av04-avaliar-o-pet-passo-2-de-2-rf-44-45.png) | Atendido |
| TP-053 | Categorias de avaliação | RF-45 | [T-CUI-38 · AV03](wireframes/cuidador/38-av03-avaliar-o-tutor-passo-1-de-2-rf-44.png) | Atendido |
| TP-054 | Reputação no perfil do cuidador | RF-46 | [T-TUT-51 · B07](wireframes/tutor/51-b07-perfil-completo-priya-r.png), [T-TUT-54 · B09](wireframes/tutor/54-b09-todas-as-avaliacoes.png) | Atendido |
| TP-055 | Retorno sobre o pet | RF-47 | [T-CUI-36 · RET01](wireframes/cuidador/36-ret01-enviar-retorno-sobre-o-rex.png) | Atendido |

## PT-12 · Acompanhamento, mobile e privacidade

**Épico:** Acompanhamento · **Requisitos:** RF-48, RF-49, RF-50, RNF-01, RNF-02, RNF-05 · **Responsável:** João Guerini

| Card | Tela planejada | Requisito | Telas no fluxo final | Situação |
|:---|:---|:---|:---|:---|
| TP-056 | Tela inicial do tutor | RF-48 | [T-TUT-01 · T01](wireframes/tutor/01-t01-inicio-tutor.png), [T-TUT-02 · T02](wireframes/tutor/02-t02-agenda-meus-pedidos-tutor.png) | Atendido |
| TP-057 | Agenda do cuidador | RF-49 | [T-CUI-01 · C01](wireframes/cuidador/01-c01-home-cuidador-agenda-de-hoje.png), [T-CUI-02 · C02](wireframes/cuidador/02-c02-minha-agenda-mes-completo.png) | Atendido |
| TP-058 | Central de notificações | RF-50 | [T-TUT-05 · T_NOTIF](wireframes/tutor/05-t-notif-central-de-notificacoes-tutor.png), [T-CUI-09 · C_NOTIF](wireframes/cuidador/09-c-notif-notificacoes-do-cuidador.png) | Atendido |
| TP-059 | Padrão mobile-first e identidade visual | RNF-01, RNF-02 | — | Padrão visual aplicado a todas as telas (393×852, roxo para tutor, verde para cuidador) |
| TP-060 | Privacidade e exclusão de dados | RNF-05 | [T-TUT-04 · T_CONTA](wireframes/tutor/04-t-conta-minha-conta-e-privacidade-tutor.png), [T-TUT-18 · T_EXCL1](wireframes/tutor/18-t-excl1-confirmar-exclusao-de-conta.png) | Atendido |

## PT-13 · Minha conta

**Épico:** Conta e Acesso · **Requisitos:** RF-08, RF-09, RF-10, RF-11, RF-12 · **Responsável:** Mariana Zorzi

| Card | Tela planejada | Requisito | Telas no fluxo final | Situação |
|:---|:---|:---|:---|:---|
| TP-061 | Ver os dados da conta | RF-08 | [T-TUT-04 · T_CONTA](wireframes/tutor/04-t-conta-minha-conta-e-privacidade-tutor.png), [T-TUT-09 · T_DADOS1](wireframes/tutor/09-t-dados1-meus-dados-pessoais.png) | Atendido |
| TP-062 | Editar os dados da conta | RF-09 | [T-TUT-20 · T_DADOS_EDIT](wireframes/tutor/20-t-dados-edit-editar-meus-dados.png), [T-TUT-10 · T_DADOS2](wireframes/tutor/10-t-dados2-dados-atualizados.png) | Atendido |
| TP-063 | Foto de perfil | RF-10 | [T-TUT-08 · T_FOTO](wireframes/tutor/08-t-foto-foto-de-perfil-avatar.png) | Atendido |
| TP-064 | Trocar a senha | RF-11 | [T-TUT-13 · T_SENHA1](wireframes/tutor/13-t-senha1-trocar-senha-verificar-e-mail.png), [T-TUT-14 · T_SENHA2](wireframes/tutor/14-t-senha2-senha-alterada-com-sucesso.png) | Atendido |
| TP-065 | Excluir a conta | RF-12 | [T-TUT-18 · T_EXCL1](wireframes/tutor/18-t-excl1-confirmar-exclusao-de-conta.png), [T-TUT-19 · T_EXCL2](wireframes/tutor/19-t-excl2-conta-excluida-com-sucesso.png) | Atendido |

## PT-14 · Endereço e busca

**Épico:** Descoberta · **Requisitos:** RF-13, RF-20, RF-21, RNF-03 · **Responsável:** Mariana Zorzi

| Card | Tela planejada | Requisito | Telas no fluxo final | Situação |
|:---|:---|:---|:---|:---|
| TP-066 | Endereço de referência | RF-13 | [T-TUT-11 · T_END](wireframes/tutor/11-t-end-editar-endereco-de-referencia.png) | Atendido |
| TP-067 | Busca por período | RF-20 | [T-TUT-42 · B01](wireframes/tutor/42-b01-periodo-da-busca.png) | Atendido |
| TP-068 | Ordenação por proximidade e raio | RF-21 | [T-TUT-46 · B03](wireframes/tutor/46-b03-cuidadores-disponiveis.png), [T-TUT-48 · B04](wireframes/tutor/48-b04-buscar-por-raio.png), [T-TUT-50 · B06](wireframes/tutor/50-b06-resultados-compativeis.png) | Atendido |
| TP-069 | Permissão de localização negada | RNF-03 | [T-TUT-45 · B02c](wireframes/tutor/45-b02c-permissao-de-localizacao-negada.png) | Atendido |
| TP-070 | Escolher posição atual ou endereço cadastrado | RNF-03, RF-13 | [T-TUT-43 · B02](wireframes/tutor/43-b02-localizacao-atual.png), [T-TUT-44 · B02b](wireframes/tutor/44-b02b-escolher-endereco-de-referencia.png) | Atendido |

## PT-15 · Resultados e perfil público do cuidador

**Épico:** Descoberta · **Requisitos:** RF-22, RF-23, RF-24 · **Responsável:** Mariana Zorzi

| Card | Tela planejada | Requisito | Telas no fluxo final | Situação |
|:---|:---|:---|:---|:---|
| TP-071 | Filtro de compatibilidade com o pet | RF-22 | [T-TUT-56 · B_PICK_PET](wireframes/tutor/56-b-pick-pet-selecionar-pet-na-busca.png), [T-TUT-49 · B05](wireframes/tutor/49-b05-filtros-de-compatibilidade.png), [T-TUT-50 · B06](wireframes/tutor/50-b06-resultados-compativeis.png) | Atendido |
| TP-072 | Busca sem resultado com explicação | RF-22 | [T-TUT-55 · B_EMPTY](wireframes/tutor/55-b-empty-nenhum-cuidador-compativel.png) | Atendido |
| TP-073 | Card de resultado da busca | RF-23 | [T-TUT-46 · B03](wireframes/tutor/46-b03-cuidadores-disponiveis.png) | Atendido |
| TP-074 | Perfil completo do cuidador | RF-24 | [T-TUT-51 · B07](wireframes/tutor/51-b07-perfil-completo-priya-r.png) | Atendido |
| TP-075 | Avaliações com comentários no perfil | RF-24 | [T-TUT-54 · B09](wireframes/tutor/54-b09-todas-as-avaliacoes.png) | Atendido |

## PT-16 · Segurança e chat em tempo real

**Épico:** Conformidade · **Requisitos:** RF-51, RF-52, RF-53, RNF-04 · **Responsável:** Mariana Zorzi

| Card | Tela planejada | Requisito | Telas no fluxo final | Situação |
|:---|:---|:---|:---|:---|
| TP-076 | Denunciar usuário | RF-51 | [T-TUT-87 · SEC01](wireframes/tutor/87-sec01-acoes-da-conversa.png), [T-TUT-88 · SEC02](wireframes/tutor/88-sec02-motivo-da-denuncia.png) | Atendido |
| TP-077 | Anexar evidência à denúncia | RF-51 | [T-TUT-89 · SEC03](wireframes/tutor/89-sec03-anexar-evidencias.png), [T-TUT-90 · SEC04](wireframes/tutor/90-sec04-denuncia-enviada-protocolo.png) | Atendido |
| TP-078 | Aviso de conta bloqueada | RF-52 | [T-TUT-94 · BLK01](wireframes/tutor/94-blk01-aviso-cuidador-bloqueado.png), [T-TUT-95 · BLK02](wireframes/tutor/95-blk02-encaminhamento-e-seguranca.png), [T-TUT-96 · BLK03](wireframes/tutor/96-blk03-conta-bloqueada.png) | Atendido |
| TP-079 | Endereço protegido e registro de acessos | RF-53 | [T-TUT-91 · SEC_ADDR01](wireframes/tutor/91-sec-addr01-perfil-tutor-endereco-oculto.png), [T-TUT-93 · SEC_ADDR02](wireframes/tutor/93-sec-addr02-endereco-liberado-log.png), [T-TUT-12 · T_ACESSOS](wireframes/tutor/12-t-acessos-quem-acessou-meu-endereco.png) | Atendido |
| TP-080 | Chat em tempo real | RNF-04 | [T-TUT-58 · CH01](wireframes/tutor/58-ch01-chat-com-marina-rocha.png), [T-TUT-67 · CH_OFFLINE](wireframes/tutor/67-ch-offline-chat-sem-conexao-excecao.png) | Atendido |
