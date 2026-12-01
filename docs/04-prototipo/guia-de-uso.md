# Guia de uso

Fábrica de Software I · Milestone 3 (Final) · Protótipo

Fluxos principais do Wagtail narrados em passos, com as telas da página ML3 - FLUXO - SD do Figma.

## Tutor: do cadastro à avaliação

1. Abra o Wagtail, passe pelas boas-vindas e escolha começar como tutor. Tutor e cuidador são papéis da mesma conta (uma por CPF, ADR-001); o papel de cuidador pode ser ativado depois. ([T-PUB-01 · A01](wireframes/pub/01-a01-boas-vindas-1-de-3.png), [T-PUB-02 · A02](wireframes/pub/02-a02-o-que-faz-o-tutor-2-de-3.png), [T-PUB-03 · A03](wireframes/pub/03-a03-o-que-faz-o-cuidador-3-de-3.png), [T-PUB-04 · A04](wireframes/pub/04-a04-escolha-do-perfil.png))
2. Crie a conta em três passos: dados, CPF e senha. ([T-PUB-05 · A05](wireframes/pub/05-a05-cadastro-passo-1-dados.png), [T-PUB-06 · A06](wireframes/pub/06-a06-cadastro-passo-2-cpf.png), [T-PUB-07 · A07](wireframes/pub/07-a07-cadastro-passo-3-senha.png), [T-PUB-08 · A08](wireframes/pub/08-a08-conta-criada-com-sucesso.png))
3. Cadastre o pet em sete passos: foto e nome, idade e espécie, raça e porte, temperamento, alergias, medicações e revisão. ([T-TUT-21 · P01](wireframes/tutor/21-p01-meus-pets-lista.png), [T-TUT-23 · P03](wireframes/tutor/23-p03-cadastrar-pet-passo-1-foto-e-nome.png), [T-TUT-29 · P09](wireframes/tutor/29-p09-cadastrar-pet-passo-7-revisao.png), [T-TUT-30 · P10](wireframes/tutor/30-p10-pet-cadastrado-com-sucesso.png))
4. No início, toque em buscar: escolha o tipo de serviço, o período e a localização (atual ou endereço de referência). ([T-TUT-01 · T01](wireframes/tutor/01-t01-inicio-tutor.png), [T-TUT-40 · B00](wireframes/tutor/40-b00-escolher-tipo-de-servico.png), [T-TUT-42 · B01](wireframes/tutor/42-b01-periodo-da-busca.png), [T-TUT-43 · B02](wireframes/tutor/43-b02-localizacao-atual.png))
5. Veja os cuidadores compatíveis por perto, com distância, preço, nota e selo; filtre e abra o perfil completo e as avaliações. ([T-TUT-46 · B03](wireframes/tutor/46-b03-cuidadores-disponiveis.png), [T-TUT-49 · B05](wireframes/tutor/49-b05-filtros-de-compatibilidade.png), [T-TUT-50 · B06](wireframes/tutor/50-b06-resultados-compativeis.png), [T-TUT-51 · B07](wireframes/tutor/51-b07-perfil-completo-priya-r.png), [T-TUT-54 · B09](wireframes/tutor/54-b09-todas-as-avaliacoes.png))
6. Converse pelo chat; o telefone pessoal não aparece. ([T-TUT-58 · CH01](wireframes/tutor/58-ch01-chat-com-marina-rocha.png))
7. Monte a solicitação e revise antes de enviar. Se algum pet não for compatível, o envio é barrado com o motivo. ([T-TUT-61 · REQ01](wireframes/tutor/61-req01-solicitar-servico.png), [T-TUT-62 · REQ02](wireframes/tutor/62-req02-pet-incompativel.png), [T-TUT-64 · REQ03](wireframes/tutor/64-req03-revisar-solicitacao.png), [T-TUT-65 · REQ04](wireframes/tutor/65-req04-solicitacao-enviada-no-chat.png))
8. Acompanhe o pedido. Quando o cuidador aceitar, leia o termo de serviço até o fim e aceite; o serviço fica confirmado com os dois aceites. ([T-TUT-69 · SV01t](wireframes/tutor/69-sv01t-tutor-pedido-pendente.png), [T-TUT-72 · SV04t](wireframes/tutor/72-sv04t-tutor-aceita-falta-seu-aceite.png), [T-TUT-74 · TERM_OK](wireframes/tutor/74-term-ok-termos-lidos-ate-o-fim.png), [T-TUT-76 · SV08t](wireframes/tutor/76-sv08t-tutor-confirmado-combinar-no-chat.png))
9. Combine o pagamento direto com o cuidador pelo chat. O resumo mostra os valores de referência; o Wagtail não processa pagamentos ([ADR-002](../adr/ADR-002-pagamento-fora-da-plataforma.md)).
10. Acompanhe o serviço em andamento e confirme a conclusão. ([T-TUT-79 · SV13t](wireframes/tutor/79-sv13t-tutor-em-andamento.png), [T-TUT-80 · SV14t](wireframes/tutor/80-sv14t-tutor-confirmar-conclusao.png))
11. Avalie o cuidador com nota de 1 a 5, marcadores e comentário opcional. ([T-TUT-81 · SV15t](wireframes/tutor/81-sv15t-tutor-concluido-avaliar.png), [T-TUT-82 · AV01](wireframes/tutor/82-av01-avaliar-o-cuidador.png), [T-TUT-83 · AV02](wireframes/tutor/83-av02-avaliacao-enviada.png))

**Outros caminhos do tutor**

* Entrar com telefone ou e-mail; recuperar a senha. ([T-PUB-09 · A09](wireframes/pub/09-a09-login-entrar.png), [T-PUB-10 · A10](wireframes/pub/10-a10-esqueci-a-senha.png), [T-PUB-12 · A12](wireframes/pub/12-a12-definir-nova-senha.png))
* Cancelar um pedido ainda não confirmado, informando o motivo. ([T-TUT-66 · REQ_CANCEL](wireframes/tutor/66-req-cancel-cancelar-solicitacao.png), [T-TUT-71 · SV03t](wireframes/tutor/71-sv03t-tutor-pedido-cancelado.png))
* Editar o pet (o cuidador recebe um aviso no chat), removê-lo ou declarar o óbito. ([T-TUT-31 · P11](wireframes/tutor/31-p11-editar-pet-passo-1.png), [T-TUT-34 · P12_CHAT](wireframes/tutor/34-p12-chat-aviso-automatico-no-chat.png), [T-TUT-35 · P13](wireframes/tutor/35-p13-escolher-remover-ou-declarar-obito.png), [T-TUT-39 · P17](wireframes/tutor/39-p17-memorial-do-pet-obito-declarado.png))
* Denunciar ou bloquear um usuário pelo chat. ([T-TUT-87 · SEC01](wireframes/tutor/87-sec01-acoes-da-conversa.png), [T-TUT-88 · SEC02](wireframes/tutor/88-sec02-motivo-da-denuncia.png), [T-TUT-99 · SEC_BLK](wireframes/tutor/99-sec-blk-confirmar-bloqueio-de-usuario.png))
* Gerenciar a conta: dados, foto, endereço, senha, aparelhos conectados, notificações e exclusão. ([T-TUT-04 · T_CONTA](wireframes/tutor/04-t-conta-minha-conta-e-privacidade-tutor.png), [T-TUT-11 · T_END](wireframes/tutor/11-t-end-editar-endereco-de-referencia.png), [T-TUT-15 · T_DEV1](wireframes/tutor/15-t-dev1-aparelhos-conectados.png), [T-TUT-06 · T_NOTIF_PREF](wireframes/tutor/06-t-notif-pref-preferencias-de-notificacao.png), [T-TUT-18 · T_EXCL1](wireframes/tutor/18-t-excl1-confirmar-exclusao-de-conta.png))
* Cadastro recusado quando o CPF está impedido. ([T-PUB-15 · BLK05](wireframes/pub/15-blk05-cpf-impedido-no-cadastro.png))

## Cuidador: da configuração à avaliação

1. Crie a conta escolhendo começar como cuidador. ([T-PUB-04 · A04](wireframes/pub/04-a04-escolha-do-perfil.png), [T-PUB-17 · A08c](wireframes/pub/17-a08c-conta-de-cuidador-criada.png))
2. Configure o perfil de oferta: preços de referência, agenda semanal, granularidade por serviço, espécies e filtros de aceite. ([T-CUI-10 · C04](wireframes/cuidador/10-c04-meu-perfil-e-oferta-cuidador.png), [T-CUI-11 · CO01](wireframes/cuidador/11-co01-meus-precos.png), [T-CUI-12 · CO02](wireframes/cuidador/12-co02-agenda-semanal.png), [T-CUI-13 · CO03](wireframes/cuidador/13-co03-granularidade-por-servico.png), [T-CUI-15 · CO04](wireframes/cuidador/15-co04-especies-que-atendo.png), [T-CUI-16 · CO05](wireframes/cuidador/16-co05-filtros-de-aceite.png))
3. Acompanhe a agenda de hoje e a do mês. ([T-CUI-01 · C01](wireframes/cuidador/01-c01-home-cuidador-agenda-de-hoje.png), [T-CUI-02 · C02](wireframes/cuidador/02-c02-minha-agenda-mes-completo.png))
4. Responda ao pedido pendente: aceite ou recuse com motivo. ([T-CUI-27 · SV01c](wireframes/cuidador/27-sv01c-cuidador-pedido-pendente.png), [T-CUI-28 · REQ_RECUSAR](wireframes/cuidador/28-req-recusar-recusar-com-motivo.png))
5. Leia e aceite o termo de serviço; com os dois aceites o serviço fica confirmado e o pagamento é combinado no chat. ([T-CUI-30 · SV05c](wireframes/cuidador/30-sv05c-cuidador-aceita-falta-seu-aceite.png), [T-CUI-32 · SV07c](wireframes/cuidador/32-sv07c-cuidador-termos-aceitos-consulta.png), [T-CUI-33 · SV08c](wireframes/cuidador/33-sv08c-cuidador-confirmado-combinar-no-chat.png))
6. Realize o serviço e envie o retorno sobre o pet (alimentação, comportamento, medicação e foto). ([T-CUI-34 · SV13c](wireframes/cuidador/34-sv13c-cuidador-em-andamento.png), [T-CUI-36 · RET01](wireframes/cuidador/36-ret01-enviar-retorno-sobre-o-rex.png))
7. Avalie o tutor e o pet; para a categoria "Outro", descreva o problema. ([T-CUI-37 · SV15c](wireframes/cuidador/37-sv15c-cuidador-concluido-avaliar.png), [T-CUI-38 · AV03](wireframes/cuidador/38-av03-avaliar-o-tutor-passo-1-de-2-rf-44.png), [T-CUI-39 · AV04](wireframes/cuidador/39-av04-avaliar-o-pet-passo-2-de-2-rf-44-45.png), [T-CUI-40 · AV05](wireframes/cuidador/40-av05-avaliacoes-enviadas-cuidador.png), [T-CUI-41 · SV16c](wireframes/cuidador/41-sv16c-cuidador-concluido-e-avaliado.png))

**Outros caminhos do cuidador**

* Pausar o perfil até uma data, para sumir da busca. ([T-CUI-17 · CO07](wireframes/cuidador/17-co07-pausar-meu-perfil.png))
* Pedir o selo de profissional anexando o comprovante e acompanhar a análise. ([T-CUI-19 · SELO01](wireframes/cuidador/19-selo01-solicitar-selo-sem-anexo.png), [T-CUI-20 · SELO02](wireframes/cuidador/20-selo02-solicitar-selo-com-anexo.png), [T-CUI-22 · SELO04](wireframes/cuidador/22-selo04-acompanhar-analise-do-selo.png), [T-CUI-23 · SELO05](wireframes/cuidador/23-selo05-selo-aprovado.png))

> Pagamento, repasse, estorno, cobrança extra e histórico financeiro ficaram fora do escopo (ADR-002) e não têm telas no protótipo final.
