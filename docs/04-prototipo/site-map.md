# Site map

Fábrica de Software I · Milestone 2 · Protótipo

Mapa de navegação do Wagtail. A entrada é pública; depois do cadastro o usuário cai no início do papel escolhido (tutor ou cuidador). O mapa cobre as telas exportadas do fluxo padrão; a versão apresentada na M2 está nas páginas "Site Map" do Figma.

![Site map](site-map.svg)

## Área → tela → requisitos

| Área | Seção | Tela | Nome | Requisitos | Histórias |
|:---|:---|:---|:---|:---|:---|
| Público | Entrada | [T-PUB-01](wireframes/pub/01-boas-vindas.png) | Boas-vindas | RF-06 | US-011 |
| Público | Entrada | [T-PUB-02](wireframes/pub/02-escolha-do-perfil.png) | Escolha do perfil no onboarding | RF-06 | US-011 |
| Público | Cadastro | [T-PUB-03](wireframes/pub/03-criar-conta-dados.png) | Criar conta · passo 1 (dados) | RF-01 | US-001 |
| Público | Cadastro | [T-PUB-04](wireframes/pub/04-criar-conta-cpf.png) | Criar conta · passo 2 (CPF) | RF-07 | US-013 |
| Público | Cadastro | [T-PUB-05](wireframes/pub/05-tipo-de-conta.png) | Escolha do tipo de conta | RF-02 | US-003 |
| Público | Cadastro | [T-PUB-06](wireframes/pub/06-conta-criada.png) | Conta criada | RF-01 | US-001 |
| Público | Cadastro | [T-PUB-10](wireframes/pub/10-cpf-impedido.png) | CPF impedido no cadastro | RF-07, RF-52 | US-014, US-128 |
| Público | Acesso | [T-PUB-07](wireframes/pub/07-entrar.png) | Entrar por telefone ou e-mail | RF-03 | US-005, US-006 |
| Público | Acesso | [T-PUB-08](wireframes/pub/08-esqueci-a-senha.png) | Esqueci a senha | RF-04 | US-007 |
| Público | Acesso | [T-PUB-09](wireframes/pub/09-nova-senha.png) | Definir nova senha | RF-04 | US-007 |
| Tutor | Início | [T-TUT-01](wireframes/tutor/01-inicio-do-tutor.png) | Início do tutor | RF-48 | US-092 |
| Tutor | Busca | [T-TUT-02](wireframes/tutor/02-definir-periodo.png) | Definir o período da busca | RF-20 | US-116 |
| Tutor | Busca | [T-TUT-03](wireframes/tutor/03-cuidadores-por-perto.png) | Cuidadores por perto | RF-21, RF-23 | US-118, US-122 |
| Tutor | Busca | [T-TUT-04](wireframes/tutor/04-perfil-do-cuidador.png) | Perfil completo do cuidador | RF-24, RF-46 | US-124 |
| Tutor | Meus pets | [T-TUT-05](wireframes/tutor/05-meus-pets.png) | Meus pets (sem pet cadastrado) | RF-15, RF-14 | US-071 |
| Tutor | Meus pets | [T-TUT-06](wireframes/tutor/06-cadastrar-pet.png) | Cadastrar pet · passo 1 (foto e nome) | RF-14 | US-070, US-071 |
| Tutor | Meus pets | [T-TUT-07](wireframes/tutor/07-ficha-do-pet.png) | Ficha do pet | RF-16 | US-074, US-075 |
| Tutor | Meus pets | [T-TUT-08](wireframes/tutor/08-declarar-obito.png) | Declarar óbito (memorial) | RF-19 | US-080 |
| Tutor | Chat e solicitação | [T-TUT-09](wireframes/tutor/09-chat.png) | Chat com a cuidadora | RF-35 | US-039 |
| Tutor | Chat e solicitação | [T-TUT-10](wireframes/tutor/10-montar-solicitacao.png) | Montar a solicitação | RF-36, RF-33 | US-042 |
| Tutor | Chat e solicitação | [T-TUT-11](wireframes/tutor/11-revisar-solicitacao.png) | Revisar antes de enviar | RF-36 | US-043 |
| Tutor | Chat e solicitação | [T-TUT-12](wireframes/tutor/12-cancelar-pedido.png) | Cancelar pedido pendente | RF-39 | US-048 |
| Tutor | Termos e confirmação | [T-TUT-13](wireframes/tutor/13-ler-termos.png) | Ler e aceitar os termos | RF-40 | US-050 |
| Tutor | Termos e confirmação | [T-TUT-14](wireframes/tutor/14-servico-confirmado.png) | Serviço confirmado | RF-42 | US-054 |
| Tutor | Pós-serviço | [T-TUT-15](wireframes/tutor/15-avaliar-cuidador.png) | Avaliar a cuidadora | RF-43 | US-082 |
| Tutor | Pós-serviço | [T-TUT-16](wireframes/tutor/16-denunciar-usuario.png) | Denunciar usuário · motivo | RF-51 | US-126 |
| Cuidador | Início | [T-CUI-01](wireframes/cuidador/01-inicio-agenda-de-hoje.png) | Início do cuidador · agenda de hoje | RF-49 | US-094 |
| Cuidador | Agenda | [T-CUI-02](wireframes/cuidador/02-agenda-da-semana.png) | Agenda da semana | RF-26 | US-017 |
| Cuidador | Perfil de oferta | [T-CUI-03](wireframes/cuidador/03-meus-precos.png) | Meus preços | RF-25 | US-015 |
| Cuidador | Perfil de oferta | [T-CUI-04](wireframes/cuidador/04-especies-que-atendo.png) | Espécies que atendo | RF-31 | US-023 |
| Cuidador | Perfil de oferta | [T-CUI-05](wireframes/cuidador/05-filtros-de-aceite.png) | Filtros de aceite | RF-27 | US-019 |
| Cuidador | Perfil de oferta | [T-CUI-06](wireframes/cuidador/06-pausar-perfil.png) | Pausar o perfil | RF-30 | US-022 |
| Cuidador | Pedidos | [T-CUI-07](wireframes/cuidador/07-pedido-recebido.png) | Pedido recebido | RF-37 | US-044 |
| Cuidador | Pedidos | [T-CUI-08](wireframes/cuidador/08-recusar-com-motivo.png) | Recusar com motivo | RF-37 | US-044 |
| Cuidador | Pós-serviço | [T-CUI-09](wireframes/cuidador/09-avaliar-tutor-e-pet.png) | Avaliar tutor e pet | RF-44, RF-45 | US-084, US-086 |

## Navegação

* **Público:** boas-vindas → escolha do perfil → cadastro em dois passos (dados e CPF) → tipo de conta → conta criada. Quem já tem conta vai de boas-vindas para entrar; esqueci a senha leva à nova senha.
* **Tutor:** o início mostra pets e solicitações. Dele saem a busca (período → cuidadores por perto → perfil do cuidador → chat), os pets (lista → cadastro → ficha → óbito) e os serviços (solicitação → termos → confirmação → avaliação).
* **Cuidador:** o início é a agenda de hoje. Dele saem a agenda da semana, o perfil de oferta (preços, espécies, filtros de aceite e pausa) e os pedidos (pedido recebido → aceitar ou recusar com motivo → avaliar tutor e pet).
* **Comum aos dois:** chat, notificações, minha conta e denúncia ficam disponíveis a partir de qualquer tela do papel.
