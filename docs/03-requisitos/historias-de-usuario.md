# Histórias de usuário

Fábrica de Software I · Milestone 1 · Requisitos

São 135 histórias, duas por requisito (RF-35 tem três), registradas no board no formato "RF-xx/US-yyy · título". Cada história segue o formato "Como [perfil], quero [ação], para [benefício]" e tem critérios de aceite em Gherkin (Dado / Quando / Então), com ao menos um cenário de exceção.

## Índice

As histórias de RF-54 a RF-61 e RNF-06 (18) estão fora do escopo pela ADR-002 e ficam listadas para manter a numeração do board.

| ID | História | Requisito | Situação | Prioridade | Tamanho |
|:---|:---|:---|:---|:---|:---|
| [US-001](#us-001--criar-minha-conta-na-plataforma) | Criar minha conta na plataforma | RF-01 | Ativo | Essencial | M |
| [US-002](#us-002--corrigir-o-cadastro-sem-recomeçar-do-zero) | Corrigir o cadastro sem recomeçar do zero | RF-01 | Ativo | Importante | P |
| [US-003](#us-003--escolher-meu-perfil-já-no-cadastro) | Escolher meu perfil já no cadastro | RF-02 | Ativo | Essencial | M |
| [US-004](#us-004--atuar-nos-dois-papéis-com-contas-separadas) | Atuar nos dois papéis com contas separadas | RF-02 | Ativo | Importante | P |
| [US-005](#us-005--entrar-na-conta-com-telefone-e-senha) | Entrar na conta com telefone e senha | RF-03 | Ativo | Essencial | P |
| [US-006](#us-006--entrar-pelo-e-mail-quando-não-lembro-qual-telefone-usei) | Entrar pelo e-mail quando não lembro qual telefone usei | RF-03 | Ativo | Importante | P |
| [US-007](#us-007--redefinir-a-senha-esquecida) | Redefinir a senha esquecida | RF-04 | Ativo | Importante | M |
| [US-008](#us-008--saber-que-o-pedido-de-recuperação-foi-enviado) | Saber que o pedido de recuperação foi enviado | RF-04 | Ativo | Desejável | P |
| [US-009](#us-009--encerrar-minha-sessão) | Encerrar minha sessão | RF-05 | Ativo | Desejável | P |
| [US-010](#us-010--sair-de-todos-os-aparelhos-de-uma-vez) | Sair de todos os aparelhos de uma vez | RF-05 | Ativo | Importante | M |
| [US-011](#us-011--entender-a-plataforma-antes-de-me-cadastrar) | Entender a plataforma antes de me cadastrar | RF-06 | Ativo | Desejável | P |
| [US-012](#us-012--pular-a-apresentação-quando-já-sei-o-que-quero) | Pular a apresentação quando já sei o que quero | RF-06 | Ativo | Desejável | P |
| [US-013](#us-013--informar-meu-cpf-no-cadastro) | Informar meu CPF no cadastro | RF-07 | Ativo | Importante | P |
| [US-014](#us-014--barrar-novo-cadastro-de-quem-já-foi-banido) | Barrar novo cadastro de quem já foi banido | RF-07 | Ativo | Essencial | M |
| [US-015](#us-015--definir-meu-valor-por-hora-ou-diária) | Definir meu valor por hora ou diária | RF-25 | Ativo | Importante | P |
| [US-016](#us-016--diferenciar-preço-por-tipo-de-serviço) | Diferenciar preço por tipo de serviço | RF-25 | Ativo | Importante | M |
| [US-017](#us-017--publicar-minha-disponibilidade-da-semana) | Publicar minha disponibilidade da semana | RF-26 | Ativo | Essencial | M |
| [US-018](#us-018--repetir-a-mesma-agenda-toda-semana) | Repetir a mesma agenda toda semana | RF-26 | Ativo | Desejável | M |
| [US-019](#us-019--limitar-quantos-animais-recebo-por-vez) | Limitar quantos animais recebo por vez | RF-27 | Ativo | Essencial | M |
| [US-020](#us-020--revisar-meus-filtros-quando-recuso-muitos-pedidos) | Revisar meus filtros quando recuso muitos pedidos | RF-27 | Ativo | Desejável | M |
| [US-021](#us-021--editar-as-configurações-do-meu-perfil) | Editar as configurações do meu perfil | RF-30 | Ativo | Importante | M |
| [US-022](#us-022--desativar-meu-perfil-temporariamente) | Desativar meu perfil temporariamente | RF-30 | Ativo | Importante | M |
| [US-023](#us-023--aceitar-apenas-os-animais-que-sei-cuidar) | Aceitar apenas os animais que sei cuidar | RF-31 | Ativo | Essencial | M |
| [US-024](#us-024--descrever-minha-experiência-com-espécies-incomuns) | Descrever minha experiência com espécies incomuns | RF-31 | Ativo | Desejável | P |
| [US-025](#us-025--oferecer-passeio-por-hora-e-hospedagem-por-semana) | Oferecer passeio por hora e hospedagem por semana | RF-32 | Ativo | Essencial | M |
| [US-026](#us-026--bloquear-horários-pontuais-no-meu-dia) | Bloquear horários pontuais no meu dia | RF-32 | Ativo | Importante | M |
| [US-027](#us-027--pedir-exatamente-o-serviço-que-preciso) | Pedir exatamente o serviço que preciso | RF-33 | Ativo | Essencial | M |
| [US-028](#us-028--entender-o-que-cada-tipo-de-serviço-inclui) | Entender o que cada tipo de serviço inclui | RF-33 | Ativo | Importante | P |
| [US-029](#us-029--saber-o-custo-total-antes-de-confirmar) | Saber o custo total antes de confirmar | RF-34 | Adaptado (ADR-002) | Importante | M |
| [US-030](#us-030--recusar-a-buscaentrega-e-levar-eu-mesmo) | Recusar a busca/entrega e levar eu mesmo | RF-34 | Adaptado (ADR-002) | Importante | P |
| [US-031](#us-031--cadastrar-minha-forma-de-pagamento) | Cadastrar minha forma de pagamento | RF-54 | Fora do escopo (ADR-002) | Essencial | M |
| [US-032](#us-032--trocar-a-forma-de-pagamento-padrão) | Trocar a forma de pagamento padrão | RF-54 | Fora do escopo (ADR-002) | Importante | P |
| [US-033](#us-033--cadastrar-meus-dados-de-recebimento) | Cadastrar meus dados de recebimento | RF-61 | Fora do escopo (ADR-002) | Essencial | M |
| [US-034](#us-034--corrigir-meus-dados-de-recebimento) | Corrigir meus dados de recebimento | RF-61 | Fora do escopo (ADR-002) | Essencial | M |
| [US-035](#us-035--solicitar-o-selo-anexando-minha-comprovação) | Solicitar o selo anexando minha comprovação | RF-28 | Ativo | Importante | M |
| [US-036](#us-036--acompanhar-a-análise-do-meu-comprovante) | Acompanhar a análise do meu comprovante | RF-28 | Ativo | Importante | P |
| [US-037](#us-037--identificar-quem-tem-preparo-comprovado) | Identificar quem tem preparo comprovado | RF-29 | Ativo | Importante | P |
| [US-038](#us-038--entender-o-que-o-selo-significa) | Entender o que o selo significa | RF-29 | Ativo | Desejável | P |
| [US-039](#us-039--conversar-com-o-cuidador-pelo-chat-interno) | Conversar com o cuidador pelo chat interno | RF-35 | Ativo | Essencial | M |
| [US-040](#us-040--conversar-sem-expor-meu-telefone-pessoal) | Conversar sem expor meu telefone pessoal | RF-35 | Ativo | Essencial | P |
| [US-041](#us-041--encontrar-uma-conversa-antiga) | Encontrar uma conversa antiga | RF-35 | Ativo | Desejável | P |
| [US-042](#us-042--solicitar-hospedagem-para-o-período-da-viagem) | Solicitar hospedagem para o período da viagem | RF-36 | Ativo | Essencial | M |
| [US-043](#us-043--rever-o-que-estou-pedindo-antes-de-enviar) | Rever o que estou pedindo antes de enviar | RF-36 | Ativo | Importante | P |
| [US-044](#us-044--decidir-sobre-cada-pedido-que-recebo) | Decidir sobre cada pedido que recebo | RF-37 | Ativo | Essencial | M |
| [US-045](#us-045--responder-rápido-sem-perder-o-pedido-de-vista) | Responder rápido sem perder o pedido de vista | RF-37 | Ativo | Desejável | P |
| [US-046](#us-046--saber-antes-se-meu-pet-será-aceito) | Saber antes se meu pet será aceito | RF-38 | Ativo | Essencial | M |
| [US-047](#us-047--entender-exatamente-o-que-impede-meu-pedido) | Entender exatamente o que impede meu pedido | RF-38 | Ativo | Importante | P |
| [US-048](#us-048--cancelar-quando-meus-planos-mudam) | Cancelar quando meus planos mudam | RF-39 | Ativo | Importante | P |
| [US-049](#us-049--explicar-por-que-estou-cancelando) | Explicar por que estou cancelando | RF-39 | Ativo | Desejável | P |
| [US-050](#us-050--saber-o-que-cada-parte-assume-antes-do-serviço) | Saber o que cada parte assume antes do serviço | RF-40 | Ativo | Essencial | M |
| [US-051](#us-051--consultar-os-termos-depois-de-aceitos) | Consultar os termos depois de aceitos | RF-40 | Ativo | Importante | P |
| [US-052](#us-052--não-me-deslocar-por-um-combinado-que-não-fechou) | Não me deslocar por um combinado que não fechou | RF-41 | Ativo | Essencial | M |
| [US-053](#us-053--saber-o-que-falta-para-confirmar) | Saber o que falta para confirmar | RF-41 | Ativo | Importante | P |
| [US-054](#us-054--ver-a-tela-de-confirmação-do-serviço) | Ver a tela de confirmação do serviço | RF-42 | Ativo | Importante | P |
| [US-055](#us-055--guardar-os-dados-do-combinado) | Guardar os dados do combinado | RF-42 | Ativo | Desejável | P |
| [US-056](#us-056--pagar-o-serviço-pela-plataforma) | Pagar o serviço pela plataforma | RF-55 | Fora do escopo (ADR-002) | Essencial | M |
| [US-057](#us-057--saber-que-o-valor-está-garantido-antes-de-receber-o-pet) | Saber que o valor está garantido antes de receber o pet | RF-55 | Fora do escopo (ADR-002) | Essencial | M |
| [US-058](#us-058--receber-o-repasse-ao-concluir-o-serviço) | Receber o repasse ao concluir o serviço | RF-56 | Fora do escopo (ADR-002) | Essencial | M |
| [US-059](#us-059--entender-quanto-foi-descontado-do-meu-valor) | Entender quanto foi descontado do meu valor | RF-56 | Fora do escopo (ADR-002) | Importante | P |
| [US-060](#us-060--acessar-o-comprovante-da-transação) | Acessar o comprovante da transação | RF-57 | Fora do escopo (ADR-002) | Importante | M |
| [US-061](#us-061--compartilhar-o-comprovante) | Compartilhar o comprovante | RF-57 | Fora do escopo (ADR-002) | Desejável | P |
| [US-062](#us-062--receber-o-estorno-do-serviço-cancelado) | Receber o estorno do serviço cancelado | RF-58 | Fora do escopo (ADR-002) | Essencial | M |
| [US-063](#us-063--acompanhar-até-o-dinheiro-voltar) | Acompanhar até o dinheiro voltar | RF-58 | Fora do escopo (ADR-002) | Importante | P |
| [US-064](#us-064--cobrar-por-um-dano-causado-durante-a-hospedagem) | Cobrar por um dano causado durante a hospedagem | RF-59 | Fora do escopo (ADR-002) | Importante | M |
| [US-065](#us-065--contestar-uma-cobrança-que-considero-indevida) | Contestar uma cobrança que considero indevida | RF-59 | Fora do escopo (ADR-002) | Essencial | M |
| [US-066](#us-066--consultar-meu-histórico-financeiro) | Consultar meu histórico financeiro | RF-60 | Fora do escopo (ADR-002) | Importante | M |
| [US-067](#us-067--exportar-meu-histórico-financeiro) | Exportar meu histórico financeiro | RF-60 | Fora do escopo (ADR-002) | Desejável | P |
| [US-068](#us-068--ter-meu-cartão-tratado-com-segurança) | Ter meu cartão tratado com segurança | RNF-06 | Fora do escopo (ADR-002) | Essencial | M |
| [US-069](#us-069--pagar-sem-digitar-o-cartão-de-novo) | Pagar sem digitar o cartão de novo | RNF-06 | Fora do escopo (ADR-002) | Importante | P |
| [US-070](#us-070--cadastrar-meu-pet) | Cadastrar meu pet | RF-14 | Ativo | Essencial | M |
| [US-071](#us-071--cadastrar-meu-primeiro-pet-para-poder-buscar) | Cadastrar meu primeiro pet para poder buscar | RF-14 | Ativo | Essencial | P |
| [US-072](#us-072--ver-a-lista-dos-meus-pets) | Ver a lista dos meus pets | RF-15 | Ativo | Importante | P |
| [US-073](#us-073--distinguir-meus-pets-rapidamente-no-card) | Distinguir meus pets rapidamente no card | RF-15 | Ativo | Importante | P |
| [US-074](#us-074--conferir-os-dados-do-pet-sem-perder-o-contexto) | Conferir os dados do pet sem perder o contexto | RF-16 | Ativo | Importante | P |
| [US-075](#us-075--ver-alergias-e-medicação-em-destaque-no-detalhe) | Ver alergias e medicação em destaque no detalhe | RF-16 | Ativo | Importante | P |
| [US-076](#us-076--editar-os-dados-do-meu-pet) | Editar os dados do meu pet | RF-17 | Ativo | Importante | P |
| [US-077](#us-077--saber-quando-alterei-os-dados-pela-última-vez) | Saber quando alterei os dados pela última vez | RF-17 | Ativo | Desejável | P |
| [US-078](#us-078--tirar-da-lista-um-pet-que-não-é-mais-meu) | Tirar da lista um pet que não é mais meu | RF-18 | Ativo | Importante |  |
| [US-079](#us-079--confirmar-a-remoção-antes-de-perder-o-cadastro) | Confirmar a remoção antes de perder o cadastro | RF-18 | Ativo | Importante | P |
| [US-080](#us-080--declarar-o-óbito-do-meu-pet) | Declarar o óbito do meu pet | RF-19 | Ativo | Desejável | M |
| [US-081](#us-081--consultar-o-perfil-arquivado-quando-quiser) | Consultar o perfil arquivado quando quiser | RF-19 | Ativo | Desejável | P |
| [US-082](#us-082--avaliar-o-cuidador-após-o-serviço) | Avaliar o cuidador após o serviço | RF-43 | Ativo | Essencial | M |
| [US-083](#us-083--avaliar-sem-escrever-comentário) | Avaliar sem escrever comentário | RF-43 | Ativo | Importante | P |
| [US-084](#us-084--avaliar-como-foi-lidar-com-o-tutor-e-o-pet) | Avaliar como foi lidar com o tutor e o pet | RF-44 | Ativo | Essencial | M |
| [US-085](#us-085--avaliar-o-pet-separado-do-tutor) | Avaliar o pet separado do tutor | RF-44 | Ativo | Importante | P |
| [US-086](#us-086--sinalizar-problemas-objetivos-com-o-tutor) | Sinalizar problemas objetivos com o tutor | RF-45 | Ativo | Importante | P |
| [US-087](#us-087--marcar-mais-de-um-problema-no-mesmo-atendimento) | Marcar mais de um problema no mesmo atendimento | RF-45 | Ativo | Importante | P |
| [US-088](#us-088--julgar-se-a-reputação-é-consistente) | Julgar se a reputação é consistente | RF-46 | Ativo | Importante | P |
| [US-089](#us-089--ver-como-a-nota-evoluiu) | Ver como a nota evoluiu | RF-46 | Ativo | Desejável | P |
| [US-090](#us-090--contar-ao-tutor-como-o-pet-passou) | Contar ao tutor como o pet passou | RF-47 | Ativo | Desejável | P |
| [US-091](#us-091--enviar-foto-junto-com-o-retorno) | Enviar foto junto com o retorno | RF-47 | Ativo | Desejável | P |
| [US-092](#us-092--ver-meus-pets-e-solicitações-na-tela-inicial) | Ver meus pets e solicitações na tela inicial | RF-48 | Ativo | Essencial | M |
| [US-093](#us-093--ver-primeiro-o-que-exige-ação-minha) | Ver primeiro o que exige ação minha | RF-48 | Ativo | Importante | M |
| [US-094](#us-094--ver-minha-agenda-do-dia) | Ver minha agenda do dia | RF-49 | Ativo | Essencial | M |
| [US-095](#us-095--navegar-entre-os-dias-da-agenda) | Navegar entre os dias da agenda | RF-49 | Ativo | Importante | P |
| [US-096](#us-096--não-perder-uma-resposta-importante) | Não perder uma resposta importante | RF-50 | Ativo | Importante | M |
| [US-097](#us-097--escolher-sobre-o-que-quero-ser-avisado) | Escolher sobre o que quero ser avisado | RF-50 | Ativo | Desejável | M |
| [US-098](#us-098--usar-a-plataforma-pelo-celular) | Usar a plataforma pelo celular | RNF-01 | Ativo | Essencial | M |
| [US-099](#us-099--usar-o-app-com-uma-mão-só) | Usar o app com uma mão só | RNF-01 | Ativo | Importante | M |
| [US-100](#us-100--ler-as-telas-com-contraste-adequado) | Ler as telas com contraste adequado | RNF-02 | Ativo | Desejável | P |
| [US-101](#us-101--reconhecer-a-plataforma-pela-aparência) | Reconhecer a plataforma pela aparência | RNF-02 | Ativo | Desejável | P |
| [US-102](#us-102--ter-meus-dados-sensíveis-protegidos) | Ter meus dados sensíveis protegidos | RNF-05 | Ativo | Essencial | M |
| [US-103](#us-103--pedir-a-exclusão-dos-meus-dados) | Pedir a exclusão dos meus dados | RNF-05 | Ativo | Essencial | M |
| [US-104](#us-104--conferir-meus-dados-de-cadastro) | Conferir meus dados de cadastro | RF-08 | Ativo | Importante | P |
| [US-105](#us-105--confirmar-qual-tipo-de-conta-eu-tenho) | Confirmar qual tipo de conta eu tenho | RF-08 | Ativo | Importante | P |
| [US-106](#us-106--manter-meu-contato-atualizado) | Manter meu contato atualizado | RF-09 | Ativo | Importante | P |
| [US-107](#us-107--ser-avisada-quando-meu-novo-e-mail-já-está-em-uso) | Ser avisada quando meu novo e-mail já está em uso | RF-09 | Ativo | Importante | P |
| [US-108](#us-108--colocar-uma-foto-que-me-identifique) | Colocar uma foto que me identifique | RF-10 | Ativo | Desejável | P |
| [US-109](#us-109--remover-minha-foto-sem-colocar-outra) | Remover minha foto sem colocar outra | RF-10 | Ativo | Desejável | P |
| [US-110](#us-110--trocar-minha-senha-por-segurança) | Trocar minha senha por segurança | RF-11 | Ativo | Importante | P |
| [US-111](#us-111--ser-avisado-se-a-nova-senha-é-fraca-demais) | Ser avisado se a nova senha é fraca demais | RF-11 | Ativo | Importante | P |
| [US-112](#us-112--encerrar-minha-conta-e-sair-da-plataforma) | Encerrar minha conta e sair da plataforma | RF-12 | Ativo | Importante | M |
| [US-113](#us-113--entender-o-que-perco-ao-excluir-a-conta) | Entender o que perco ao excluir a conta | RF-12 | Ativo | Importante | P |
| [US-114](#us-114--informar-meu-endereço-de-referência) | Informar meu endereço de referência | RF-13 | Ativo | Importante | M |
| [US-115](#us-115--ajustar-meu-endereço-quando-eu-mudo-de-bairro) | Ajustar meu endereço quando eu mudo de bairro | RF-13 | Ativo | Importante | P |
| [US-116](#us-116--encontrar-quem-atende-nas-datas-da-minha-viagem) | Encontrar quem atende nas datas da minha viagem | RF-20 | Ativo | Essencial | M |
| [US-117](#us-117--buscar-sem-saber-a-data-exata-do-retorno) | Buscar sem saber a data exata do retorno | RF-20 | Ativo | Desejável | M |
| [US-118](#us-118--ver-os-cuidadores-ordenados-por-proximidade) | Ver os cuidadores ordenados por proximidade | RF-21 | Ativo | Essencial | M |
| [US-119](#us-119--definir-até-onde-estou-disposto-a-ir) | Definir até onde estou disposto a ir | RF-21 | Ativo | Importante | M |
| [US-120](#us-120--ver-só-quem-pode-receber-o-meu-pet) | Ver só quem pode receber o meu pet | RF-22 | Ativo | Essencial | M |
| [US-121](#us-121--trocar-de-pet-sem-refazer-a-busca) | Trocar de pet sem refazer a busca | RF-22 | Ativo | Importante | P |
| [US-122](#us-122--comparar-opções-sem-abrir-cada-perfil) | Comparar opções sem abrir cada perfil | RF-23 | Ativo | Importante | P |
| [US-123](#us-123--saber-se-o-cuidador-costuma-responder) | Saber se o cuidador costuma responder | RF-23 | Ativo | Desejável | P |
| [US-124](#us-124--abrir-o-perfil-completo-do-cuidador) | Abrir o perfil completo do cuidador | RF-24 | Ativo | Importante | M |
| [US-125](#us-125--ler-os-comentários-não-só-a-nota) | Ler os comentários, não só a nota | RF-24 | Ativo | Importante | P |
| [US-126](#us-126--denunciar-uma-conduta-que-coloca-animais-em-risco) | Denunciar uma conduta que coloca animais em risco | RF-51 | Ativo | Essencial | M |
| [US-127](#us-127--anexar-evidência-à-denúncia) | Anexar evidência à denúncia | RF-51 | Ativo | Importante | M |
| [US-128](#us-128--manter-fora-quem-coloca-animais-em-risco) | Manter fora quem coloca animais em risco | RF-52 | Ativo | Essencial | M |
| [US-129](#us-129--saber-o-que-acontece-com-meus-serviços-em-andamento) | Saber o que acontece com meus serviços em andamento | RF-52 | Ativo | Essencial | M |
| [US-130](#us-130--revelar-meu-endereço-só-a-quem-vai-buscar-meu-pet) | Revelar meu endereço só a quem vai buscar meu pet | RF-53 | Ativo | Essencial | M |
| [US-131](#us-131--consultar-quem-acessou-meus-dados) | Consultar quem acessou meus dados | RF-53 | Ativo | Importante | M |
| [US-132](#us-132--buscar-mesmo-sem-liberar-minha-localização) | Buscar mesmo sem liberar minha localização | RNF-03 | Ativo | Essencial | M |
| [US-133](#us-133--ajustar-minha-referência-quando-estou-fora-de-casa) | Ajustar minha referência quando estou fora de casa | RNF-03 | Ativo | Importante | M |
| [US-134](#us-134--receber-as-mensagens-em-tempo-real) | Receber as mensagens em tempo real | RNF-04 | Ativo | Importante | M |
| [US-135](#us-135--saber-se-a-outra-pessoa-recebeu) | Saber se a outra pessoa recebeu | RNF-04 | Ativo | Desejável | P |

## Conta e Acesso

### US-001 · Criar minha conta na plataforma

**Requisito:** [RF-01](../03-requisitos/requisitos-funcionais.md#rf-01--criação-de-conta) Criação de conta · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M · **Telas:** [T-PUB-05](../04-prototipo/wireframes/pub/05-a05-cadastro-passo-1-dados.png), [T-PUB-07](../04-prototipo/wireframes/pub/07-a07-cadastro-passo-3-senha.png), [T-PUB-08](../04-prototipo/wireframes/pub/08-a08-conta-criada-com-sucesso.png)

**Como** morador que precisa de alguém para cuidar do pet, **quero** criar uma conta informando meus dados básicos, **para** passar a usar a plataforma em vez de pedir indicação no grupo do bairro.

```gherkin
Dado   que estou na tela de cadastro
Quando informo nome, telefone, senha e confirmação corretas
Então  minha conta é criada
E      sou levado ao próximo passo do cadastro

Dado   que informo uma confirmação diferente da senha
Quando tento concluir o cadastro
Então  a conta não é criada
E      o campo a corrigir é indicado, mantendo os demais preenchidos
```

### US-002 · Corrigir o cadastro sem recomeçar do zero

**Requisito:** [RF-01](../03-requisitos/requisitos-funcionais.md#rf-01--criação-de-conta) Criação de conta · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-PUB-16](../04-prototipo/wireframes/pub/16-a07-err-senha-nao-confere-excecao.png)

**Como** visitante que errou o e-mail ao digitar, **quero** corrigir o campo apontado sem perder o que já preenchi, **para** não desistir do cadastro por ter que digitar tudo de novo.

```gherkin
Dado   que preenchi todo o formulário com um e-mail inválido
Quando tento concluir
Então  vejo qual campo está errado
E      os demais campos continuam preenchidos

Dado   que corrijo o campo apontado
Quando concluo o cadastro
Então  a conta é criada normalmente
```

### US-003 · Escolher meu perfil já no cadastro

**Requisito:** [RF-02](../03-requisitos/requisitos-funcionais.md#rf-02--tipo-de-conta-no-cadastro) Tipo de conta no cadastro · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M · **Telas:** [T-PUB-04](../04-prototipo/wireframes/pub/04-a04-escolha-do-perfil.png), [T-PUB-17](../04-prototipo/wireframes/pub/17-a08c-conta-de-cuidador-criada.png)

**Como** morador que vai viajar e tem um cachorro, **quero** criar minha conta já indicando que sou Tutor, **para** ver desde o início as telas de quem contrata, e não as de quem presta serviço.

```gherkin
Dado   que estou na tela de cadastro
Quando escolho o perfil "Tutor" e concluo
Então  minha conta é criada com o perfil Tutor
E      vejo a tela inicial de quem contrata serviços

Dado   que criei minha conta como Tutor
Quando procuro no perfil uma opção para atuar como Cuidador
Então  essa opção não existe
E      vejo a orientação de que Cuidador é uma conta separada
```

### US-004 · Atuar nos dois papéis com contas separadas

**Requisito:** [RF-02](../03-requisitos/requisitos-funcionais.md#rf-02--tipo-de-conta-no-cadastro) Tipo de conta no cadastro · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-PUB-04](../04-prototipo/wireframes/pub/04-a04-escolha-do-perfil.png)

**Como** cuidadora que também tem gatos em casa, **quero** manter uma conta de Cuidador e outra de Tutor, **para** não misturar minhas avaliações de prestadora com meus pedidos pessoais.

```gherkin
Dado   que já tenho uma conta de Cuidador
Quando crio uma segunda conta como Tutor com outro contato
Então  as duas contas existem de forma independente

Dado   que estou na conta de Cuidador
Quando abro minhas avaliações
Então  vejo apenas as avaliações recebidas como prestadora
```

### US-005 · Entrar na conta com telefone e senha

**Requisito:** [RF-03](../03-requisitos/requisitos-funcionais.md#rf-03--login) Login · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** P · **Telas:** [T-PUB-09](../04-prototipo/wireframes/pub/09-a09-login-entrar.png)

**Como** tutor que já negociava com um cuidador, **quero** entrar com meu telefone e senha, **para** voltar à conversa de onde parei sem refazer a busca.

```gherkin
Dado   que tenho conta ativa
Quando entro com telefone e senha corretos
Então  acesso a tela inicial com meus pets e solicitações

Dado   que informo a senha errada
Quando tento entrar
Então  o acesso é recusado
E      a mensagem não revela se o problema foi o usuário ou a senha
```

### US-006 · Entrar pelo e-mail quando não lembro qual telefone usei

**Requisito:** [RF-03](../03-requisitos/requisitos-funcionais.md#rf-03--login) Login · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-PUB-09](../04-prototipo/wireframes/pub/09-a09-login-entrar.png)

**Como** tutor que trocou de número, **quero** poder entrar tanto por e-mail quanto por telefone, **para** não ficar trancado fora da conta por ter mudado de operadora.

```gherkin
Dado   que me cadastrei com e-mail e telefone
Quando entro usando o e-mail e a senha
Então  acesso minha conta normalmente

Dado   um contato que não existe na plataforma
Quando tento entrar com ele
Então  o acesso é recusado com mensagem genérica
```

### US-007 · Redefinir a senha esquecida

**Requisito:** [RF-04](../03-requisitos/requisitos-funcionais.md#rf-04--recuperação-de-senha) Recuperação de senha · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** M · **Telas:** [T-PUB-10](../04-prototipo/wireframes/pub/10-a10-esqueci-a-senha.png), [T-PUB-12](../04-prototipo/wireframes/pub/12-a12-definir-nova-senha.png)

**Como** cuidadora que não entra há semanas, **quero** redefinir minha senha pelo contato que cadastrei, **para** voltar a receber solicitações sem perder minhas avaliações criando outra conta.

```gherkin
Dado   que esqueci minha senha
Quando solicito a redefinição informando meu e-mail cadastrado
Então  recebo um link de uso único no contato cadastrado
E      consigo definir uma nova senha por esse link

Dado   um link de redefinição já utilizado
Quando tento abri-lo novamente
Então  o link é recusado
E      minha senha atual continua valendo, com a opção de pedir outro link
```

### US-008 · Saber que o pedido de recuperação foi enviado

**Requisito:** [RF-04](../03-requisitos/requisitos-funcionais.md#rf-04--recuperação-de-senha) Recuperação de senha · **Situação:** Ativo · **Prioridade:** Desejável · **Tamanho:** P · **Telas:** [T-PUB-11](../04-prototipo/wireframes/pub/11-a11-link-de-redefinicao-enviado.png)

**Como** cuidadora insegura se digitou o e-mail certo, **quero** ver a confirmação de que o pedido foi enviado, **para** não ficar pedindo a redefinição várias vezes seguidas.

```gherkin
Dado   que solicito a redefinição
Quando o pedido é processado
Então  vejo a confirmação de envio para o contato cadastrado

Dado   um contato que não existe na plataforma
Quando solicito a redefinição
Então  vejo a mesma confirmação genérica
E      nenhum e-mail é enviado
```

### US-009 · Encerrar minha sessão

**Requisito:** [RF-05](../03-requisitos/requisitos-funcionais.md#rf-05--logout) Logout · **Situação:** Ativo · **Prioridade:** Desejável · **Tamanho:** P · **Telas:** [T-TUT-17](../04-prototipo/wireframes/tutor/17-t-sair-confirmar-saida-da-conta.png), [T-CUI-18](../04-prototipo/wireframes/cuidador/18-c-sair-confirmar-saida-cuidador.png)

**Como** tutora que usa o celular da família, **quero** encerrar minha sessão ao terminar, **para** que ninguém de casa veja minhas conversas com o cuidador.

```gherkin
Dado   que estou com a sessão aberta
Quando escolho sair da conta
Então  volto à tela de login
E      meus dados deixam de aparecer no aplicativo

Dado   que acabei de sair
Quando uso o botão voltar para uma tela protegida
Então  sou levado ao login
E      nenhum dado da sessão anterior é exibido
```

### US-010 · Sair de todos os aparelhos de uma vez

**Requisito:** [RF-05](../03-requisitos/requisitos-funcionais.md#rf-05--logout) Logout · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** M · **Telas:** [T-TUT-15](../04-prototipo/wireframes/tutor/15-t-dev1-aparelhos-conectados.png), [T-TUT-16](../04-prototipo/wireframes/tutor/16-t-dev2-confirmar-encerrar-sessoes.png)

**Como** tutor que perdeu o celular, **quero** encerrar a sessão em todos os aparelhos conectados, **para** impedir que quem achou o aparelho leia minhas conversas.

```gherkin
Dado   que estou conectado em dois aparelhos
Quando encerro todas as sessões
Então  os dois exigem login novamente

Dado   que encerrei todas as sessões
Quando alguém abre o app no aparelho perdido
Então  vê apenas a tela de login
```

### US-011 · Entender a plataforma antes de me cadastrar

**Requisito:** [RF-06](../03-requisitos/requisitos-funcionais.md#rf-06--tela-de-boas-vindas) Tela de boas-vindas · **Situação:** Ativo · **Prioridade:** Desejável · **Tamanho:** P · **Telas:** [T-PUB-01](../04-prototipo/wireframes/pub/01-a01-boas-vindas-1-de-3.png), [T-PUB-02](../04-prototipo/wireframes/pub/02-a02-o-que-faz-o-tutor-2-de-3.png), [T-PUB-03](../04-prototipo/wireframes/pub/03-a03-o-que-faz-o-cuidador-3-de-3.png)

**Como** visitante que ainda não tem conta, **quero** ver o que a plataforma faz e a diferença entre Tutor e Cuidador, **para** escolher o perfil certo já na primeira vez, sem precisar recomeçar depois.

```gherkin
Dado   que abro o aplicativo pela primeira vez
Quando a tela de boas-vindas é exibida
Então  vejo em linguagem simples o que cada perfil faz
E      tenho os caminhos "Sou Tutor" e "Sou Cuidador"

Dado   que já tenho conta e fiz logout
Quando abro o aplicativo de novo
Então  vou direto para o login, sem repetir o onboarding
```

### US-012 · Pular a apresentação quando já sei o que quero

**Requisito:** [RF-06](../03-requisitos/requisitos-funcionais.md#rf-06--tela-de-boas-vindas) Tela de boas-vindas · **Situação:** Ativo · **Prioridade:** Desejável · **Tamanho:** P

**Como** visitante indicado por um vizinho, **quero** ir direto ao cadastro sem ver toda a apresentação, **para** criar minha conta rápido, já sabendo do que se trata.

```gherkin
Dado   a tela de boas-vindas aberta
Quando escolho ir direto ao cadastro
Então  sou levado ao formulário sem passar pelas demais telas

Dado   que fechei o app durante o onboarding
Quando abro novamente
Então  o onboarding é retomado, sem travar meu acesso
```

### US-013 · Informar meu CPF no cadastro

**Requisito:** [RF-07](../03-requisitos/requisitos-funcionais.md#rf-07--cpf-no-cadastro) CPF no cadastro · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-PUB-06](../04-prototipo/wireframes/pub/06-a06-cadastro-passo-2-cpf.png), [T-PUB-14](../04-prototipo/wireframes/pub/14-a06-err-cpf-invalido-excecao.png)

**Como** tutora desconfiada de pedir CPF em app, **quero** ver a explicação de por que o CPF é necessário, **para** decidir com informação se quero mesmo me cadastrar.

```gherkin
Dado   o campo de CPF no cadastro
Quando abro a explicação ao lado do campo
Então  vejo que o CPF serve para impedir o retorno de usuários banidos

Dado   um CPF em formato inválido
Quando tento concluir
Então  o cadastro é recusado antes de qualquer consulta
```

### US-014 · Barrar novo cadastro de quem já foi banido

**Requisito:** [RF-07](../03-requisitos/requisitos-funcionais.md#rf-07--cpf-no-cadastro) CPF no cadastro · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M · **Telas:** [T-PUB-15](../04-prototipo/wireframes/pub/15-blk05-cpf-impedido-no-cadastro.png)

**Como** responsável pela plataforma, **quero** que o CPF seja único e impeça o cadastro de quem já foi banido, **para** que uma pessoa afastada por maus-tratos não reapareça com outro cadastro.

```gherkin
Dado   um CPF sem nenhuma conta na plataforma
Quando alguém se cadastra com esse CPF
Então  a conta é criada normalmente

Dado   um CPF vinculado a uma conta banida
Quando essa pessoa tenta se cadastrar com outro e-mail e telefone
Então  o cadastro é recusado
E      a mensagem orienta procurar o suporte, sem expor dados da outra conta
```

### US-104 · Conferir meus dados de cadastro

**Requisito:** [RF-08](../03-requisitos/requisitos-funcionais.md#rf-08--visualização-dos-dados-da-conta) Visualização dos dados da conta · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-TUT-04](../04-prototipo/wireframes/tutor/04-t-conta-minha-conta-e-privacidade-tutor.png), [T-TUT-09](../04-prototipo/wireframes/tutor/09-t-dados1-meus-dados-pessoais.png)

**Como** tutor que não lembra qual e-mail usou, **quero** ver os dados da minha conta reunidos em uma tela, **para** conferir se o contato cadastrado é o que uso hoje.

```gherkin
Dado   que abro meu perfil
Quando a tela de dados da conta é exibida
Então  vejo nome, foto, tipo de conta e contato

Dado   que meu CPF está cadastrado
Quando visualizo meus dados
Então  vejo apenas os últimos dígitos do CPF
E      não há opção de editá-lo pela tela
```

### US-105 · Confirmar qual tipo de conta eu tenho

**Requisito:** [RF-08](../03-requisitos/requisitos-funcionais.md#rf-08--visualização-dos-dados-da-conta) Visualização dos dados da conta · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-TUT-04](../04-prototipo/wireframes/tutor/04-t-conta-minha-conta-e-privacidade-tutor.png)

**Como** pessoa que criou as duas contas, **quero** ver com clareza se estou na conta de Tutor ou de Cuidador, **para** não tentar buscar cuidador estando na conta errada.

```gherkin
Dado   que estou na conta de Cuidador
Quando abro meus dados
Então  o tipo de conta aparece em destaque

Dado   que estou na conta de Cuidador
Quando procuro a busca de cuidadores
Então  ela não está disponível nesse perfil
```

### US-106 · Manter meu contato atualizado

**Requisito:** [RF-09](../03-requisitos/requisitos-funcionais.md#rf-09--edição-dos-dados-da-conta) Edição dos dados da conta · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-TUT-10](../04-prototipo/wireframes/tutor/10-t-dados2-dados-atualizados.png), [T-TUT-20](../04-prototipo/wireframes/tutor/20-t-dados-edit-editar-meus-dados.png)

**Como** tutora que trocou de telefone, **quero** atualizar meu contato no perfil, **para** que o cuidador consiga falar comigo no dia do serviço.

```gherkin
Dado   que abro a edição do meu perfil
Quando altero o telefone e confirmo com a senha atual
Então  o novo contato passa a valer nas minhas conversas

Dado   que informo a senha atual errada
Quando tento salvar
Então  a alteração é recusada
E      o contato anterior continua valendo
```

### US-107 · Ser avisada quando meu novo e-mail já está em uso

**Requisito:** [RF-09](../03-requisitos/requisitos-funcionais.md#rf-09--edição-dos-dados-da-conta) Edição dos dados da conta · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-TUT-20](../04-prototipo/wireframes/tutor/20-t-dados-edit-editar-meus-dados.png)

**Como** tutora que tentou usar o e-mail do marido, **quero** saber que o e-mail informado já pertence a outra conta, **para** escolher outro contato em vez de ficar tentando salvar.

```gherkin
Dado   um e-mail já vinculado a outra conta
Quando tento salvá-lo no meu perfil
Então  a alteração é recusada
E      vejo que aquele contato já está em uso

Dado   um e-mail livre
Quando o salvo com a senha atual
Então  a alteração é aplicada
```

### US-108 · Colocar uma foto que me identifique

**Requisito:** [RF-10](../03-requisitos/requisitos-funcionais.md#rf-10--foto-de-perfil) Foto de perfil · **Situação:** Ativo · **Prioridade:** Desejável · **Tamanho:** P · **Telas:** [T-TUT-08](../04-prototipo/wireframes/tutor/08-t-foto-foto-de-perfil-avatar.png)

**Como** cuidadora que recebe tutores em casa, **quero** colocar uma foto minha no perfil, **para** que o tutor me reconheça na hora de entregar o pet.

```gherkin
Dado   que escolho uma foto da galeria
Quando confirmo a troca
Então  a nova foto passa a aparecer no meu perfil e nas conversas

Dado   que o arquivo escolhido não é uma imagem válida
Quando tento enviá-lo
Então  a troca é recusada
E      a foto anterior é mantida
```

### US-109 · Remover minha foto sem colocar outra

**Requisito:** [RF-10](../03-requisitos/requisitos-funcionais.md#rf-10--foto-de-perfil) Foto de perfil · **Situação:** Ativo · **Prioridade:** Desejável · **Tamanho:** P · **Telas:** [T-TUT-08](../04-prototipo/wireframes/tutor/08-t-foto-foto-de-perfil-avatar.png)

**Como** cuidador que não quer mais expor o rosto, **quero** remover minha foto e voltar à imagem padrão, **para** manter a conta ativa sem foto pessoal.

```gherkin
Dado   que tenho foto no perfil
Quando escolho removê-la
Então  meu perfil volta a exibir a imagem padrão

Dado   que removi a foto
Quando um tutor me encontra na busca
Então  vê a imagem padrão, e não um espaço vazio
```

### US-110 · Trocar minha senha por segurança

**Requisito:** [RF-11](../03-requisitos/requisitos-funcionais.md#rf-11--troca-de-senha) Troca de senha · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-TUT-13](../04-prototipo/wireframes/tutor/13-t-senha1-trocar-senha-verificar-e-mail.png), [T-TUT-14](../04-prototipo/wireframes/tutor/14-t-senha2-senha-alterada-com-sucesso.png)

**Como** tutor que compartilhou a senha com alguém,\

### US-111 · Ser avisado se a nova senha é fraca demais

**Requisito:** [RF-11](../03-requisitos/requisitos-funcionais.md#rf-11--troca-de-senha) Troca de senha · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P

**Como** tutor que sempre usa a mesma senha curta, **quero** receber o aviso quando a senha não atende ao mínimo exigido, **para** não deixar minha conta fácil de invadir.

```gherkin
Dado   que informo uma senha abaixo do mínimo exigido
Quando tento salvar
Então  a troca é recusada
E      vejo qual critério não foi atendido

Dado   uma senha que atende aos critérios
Quando confirmo a troca
Então  a nova senha passa a valer
```

### US-112 · Encerrar minha conta e sair da plataforma

**Requisito:** [RF-12](../03-requisitos/requisitos-funcionais.md#rf-12--exclusão-de-conta) Exclusão de conta · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** M · **Telas:** [T-TUT-18](../04-prototipo/wireframes/tutor/18-t-excl1-confirmar-exclusao-de-conta.png), [T-TUT-19](../04-prototipo/wireframes/tutor/19-t-excl2-conta-excluida-com-sucesso.png)

**Como** cuidador que parou de atender, **quero** excluir minha conta de forma definitiva, com confirmação, **para** não continuar recebendo solicitações de um serviço que não presto mais.

```gherkin
Dado   que escolho excluir minha conta
Quando confirmo explicitamente a exclusão
Então  minha conta deixa de ser acessível
E      deixo de aparecer nas buscas dos tutores

Dado   que tenho um serviço confirmado em andamento
Quando tento excluir a conta
Então  a exclusão é recusada
E      sou orientado a concluir ou cancelar o serviço antes
```

### US-113 · Entender o que perco ao excluir a conta

**Requisito:** [RF-12](../03-requisitos/requisitos-funcionais.md#rf-12--exclusão-de-conta) Exclusão de conta · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-TUT-18](../04-prototipo/wireframes/tutor/18-t-excl1-confirmar-exclusao-de-conta.png)

**Como** cuidadora pensando em sair da plataforma, **quero** ver o que será apagado antes de confirmar, **para** decidir com clareza em vez de descobrir depois que perdi as avaliações.

```gherkin
Dado   que escolho excluir minha conta
Quando a tela de confirmação aparece
Então  vejo que avaliações e histórico serão perdidos

Dado   que desisto na tela de confirmação
Quando volto atrás
Então  minha conta permanece intacta
```

### US-114 · Informar meu endereço de referência

**Requisito:** [RF-13](../03-requisitos/requisitos-funcionais.md#rf-13--endereço-de-referência) Endereço de referência · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** M · **Telas:** [T-TUT-11](../04-prototipo/wireframes/tutor/11-t-end-editar-endereco-de-referencia.png)

**Como** cuidador de um bairro afastado, **quero** informar meu endereço de referência, **para** aparecer para os tutores da minha região mesmo sem ativar a localização.

```gherkin
Dado   que informo meu endereço de referência
Quando um tutor da mesma região faz uma busca
Então  apareço nos resultados com a distância aproximada

Dado   um tutor sem serviço confirmado comigo
Quando ele abre meu perfil
Então  vê apenas o bairro, e não a rua e o número
```

### US-115 · Ajustar meu endereço quando eu mudo de bairro

**Requisito:** [RF-13](../03-requisitos/requisitos-funcionais.md#rf-13--endereço-de-referência) Endereço de referência · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-TUT-11](../04-prototipo/wireframes/tutor/11-t-end-editar-endereco-de-referencia.png)

**Como** tutor que se mudou dentro da cidade, **quero** atualizar meu endereço de referência, **para** voltar a encontrar cuidadores realmente perto de onde moro agora.

```gherkin
Dado   que atualizo meu endereço de referência
Quando faço uma nova busca
Então  os resultados usam o endereço novo

Dado   um endereço que o sistema não consegue localizar
Quando tento salvar
Então  a alteração é recusada
E      sou orientado a revisar os dados
```

## Meus Pets

### US-070 · Cadastrar meu pet

**Requisito:** [RF-14](../03-requisitos/requisitos-funcionais.md#rf-14--cadastro-de-pet) Cadastro de pet · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M · **Telas:** [T-TUT-23](../04-prototipo/wireframes/tutor/23-p03-cadastrar-pet-passo-1-foto-e-nome.png), [T-TUT-24](../04-prototipo/wireframes/tutor/24-p04-cadastrar-pet-passo-2-idade-e-especie.png), [T-TUT-25](../04-prototipo/wireframes/tutor/25-p05-cadastrar-pet-passo-3-raca-e-porte.png), [T-TUT-26](../04-prototipo/wireframes/tutor/26-p06-cadastrar-pet-passo-4-temperamento.png), [T-TUT-27](../04-prototipo/wireframes/tutor/27-p07-cadastrar-pet-passo-5-alergias.png), [T-TUT-28](../04-prototipo/wireframes/tutor/28-p08-cadastrar-pet-passo-6-medicacoes.png), [T-TUT-29](../04-prototipo/wireframes/tutor/29-p09-cadastrar-pet-passo-7-revisao.png)

**Como** tutor de um cão idoso que toma remédio, **quero** cadastrar alergias, medicações e temperamento do meu pet, **para** que o cuidador saiba como cuidar dele sem depender da minha memória na entrega.

```gherkin
Dado   que estou cadastrando meu pet
Quando informo nome, espécie, porte, idade e a medicação de uso diário
Então  o pet é salvo e aparece na minha lista
E      essas informações acompanham as solicitações que eu enviar

Dado   que deixo um campo obrigatório em branco
Quando tento salvar
Então  o pet não é cadastrado
E      o campo pendente é indicado, mantendo o que já preenchi
```

### US-071 · Cadastrar meu primeiro pet para poder buscar

**Requisito:** [RF-14](../03-requisitos/requisitos-funcionais.md#rf-14--cadastro-de-pet) Cadastro de pet · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** P · **Telas:** [T-TUT-23](../04-prototipo/wireframes/tutor/23-p03-cadastrar-pet-passo-1-foto-e-nome.png), [T-TUT-30](../04-prototipo/wireframes/tutor/30-p10-pet-cadastrado-com-sucesso.png)

**Como** tutora que acabou de criar a conta, **quero** ser levada ao cadastro do pet antes de buscar cuidadores, **para** não descobrir só no fim da busca que faltava cadastrar o animal.

```gherkin
Dado   uma conta de Tutor sem nenhum pet
Quando tento abrir a busca de cuidadores
Então  sou levada ao cadastro do pet
E      a busca fica indisponível até haver ao menos um pet

Dado   que concluo o cadastro do primeiro pet
Quando volto à busca
Então  a busca fica disponível com o pet já selecionado
```

### US-072 · Ver a lista dos meus pets

**Requisito:** [RF-15](../03-requisitos/requisitos-funcionais.md#rf-15--listagem-de-pets) Listagem de pets · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-TUT-21](../04-prototipo/wireframes/tutor/21-p01-meus-pets-lista.png)

**Como** tutora com três gatos, **quero** ver meus pets lado a lado na mesma tela, **para** escolher rapidamente qual deles precisa de cuidado nesta semana.

```gherkin
Dado   que tenho três pets cadastrados
Quando abro a área "Meus pets"
Então  vejo os três em cards, dois por linha

Dado   que ainda não cadastrei nenhum pet
Quando abro a área "Meus pets"
Então  vejo a orientação para cadastrar o primeiro
E      não vejo uma lista vazia sem explicação
```

### US-073 · Distinguir meus pets rapidamente no card

**Requisito:** [RF-15](../03-requisitos/requisitos-funcionais.md#rf-15--listagem-de-pets) Listagem de pets · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-TUT-21](../04-prototipo/wireframes/tutor/21-p01-meus-pets-lista.png)

**Como** tutora com dois gatos parecidos, **quero** ver foto, nome e espécie em cada card, **para** escolher o pet certo sem abrir um por um.

```gherkin
Dado   a grade com meus pets
Quando ela é exibida
Então  cada card mostra foto, nome e espécie

Dado   um pet cadastrado sem foto
Quando o card é exibido
Então  aparece a imagem padrão da espécie
```

### US-074 · Conferir os dados do pet sem perder o contexto

**Requisito:** [RF-16](../03-requisitos/requisitos-funcionais.md#rf-16--detalhes-do-pet) Detalhes do pet · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-TUT-22](../04-prototipo/wireframes/tutor/22-p02-detalhes-do-pet.png)

**Como** tutor que está preenchendo uma solicitação, **quero** abrir os detalhes do pet em um painel sobre a tela atual, **para** conferir alergias e medicação sem sair do que estou fazendo.

```gherkin
Dado   a grade com meus pets
Quando toco no card de um deles
Então  o painel de detalhes abre sobre a tela, com o fundo visível

Dado   o painel aberto
Quando o fecho
Então  volto exatamente para onde estava, sem recarregar a lista
```

### US-075 · Ver alergias e medicação em destaque no detalhe

**Requisito:** [RF-16](../03-requisitos/requisitos-funcionais.md#rf-16--detalhes-do-pet) Detalhes do pet · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-TUT-22](../04-prototipo/wireframes/tutor/22-p02-detalhes-do-pet.png)

**Como** tutor entregando o pet ao cuidador, **quero** que as informações críticas apareçam primeiro no painel, **para** conferir o essencial em segundos, na porta de casa.

```gherkin
Dado   um pet com alergia e medicação cadastradas
Quando abro o painel de detalhes
Então  alergias e medicação aparecem antes dos demais dados

Dado   um pet sem restrições cadastradas
Quando abro o painel
Então  vejo a indicação de que não há restrições registradas
```

### US-076 · Editar os dados do meu pet

**Requisito:** [RF-17](../03-requisitos/requisitos-funcionais.md#rf-17--edição-de-pet) Edição de pet · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-TUT-31](../04-prototipo/wireframes/tutor/31-p11-editar-pet-passo-1.png), [T-TUT-32](../04-prototipo/wireframes/tutor/32-p11-rev-editar-pet-revisao.png)

**Como** tutora cujo gato começou tratamento novo, **quero** atualizar os dados do meu pet a qualquer momento, **para** que a informação passada ao cuidador continue confiável.

```gherkin
Dado   um pet meu já cadastrado
Quando altero as necessidades médicas dele
Então  a alteração passa a valer nas próximas solicitações

Dado   um serviço já confirmado para esse pet
Quando altero um dado que conflita com os filtros do cuidador
Então  o cuidador é avisado da mudança
E      o serviço não é cancelado automaticamente
```

### US-077 · Saber quando alterei os dados pela última vez

**Requisito:** [RF-17](../03-requisitos/requisitos-funcionais.md#rf-17--edição-de-pet) Edição de pet · **Situação:** Ativo · **Prioridade:** Desejável · **Tamanho:** P · **Telas:** [T-TUT-33](../04-prototipo/wireframes/tutor/33-p12-pet-atualizado-com-sucesso.png)

**Como** tutora que não lembra se atualizou o peso do cão, **quero** ver a data da última alteração do perfil do pet, **para** confiar que a informação passada ao cuidador está atual.

```gherkin
Dado   um pet que editei na semana passada
Quando abro o perfil dele
Então  vejo a data da última alteração

Dado   um pet nunca editado desde o cadastro
Quando abro o perfil
Então  vejo a data do cadastro como referência
```

### US-078 · Tirar da lista um pet que não é mais meu

**Requisito:** [RF-18](../03-requisitos/requisitos-funcionais.md#rf-18--remoção-de-pet) Remoção de pet · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:**  · **Telas:** [T-TUT-37](../04-prototipo/wireframes/tutor/37-p15-pet-removido-da-lista.png)



### US-079 · Confirmar a remoção antes de perder o cadastro

**Requisito:** [RF-18](../03-requisitos/requisitos-funcionais.md#rf-18--remoção-de-pet) Remoção de pet · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-TUT-36](../04-prototipo/wireframes/tutor/36-p14-confirmar-remocao-de-cadastro.png)

**Como** tutor que quase apagou o pet errado, **quero** ter uma confirmação que mostre qual pet será removido, **para** não apagar por engano o animal errado.

```gherkin
Dado   que escolho remover um pet
Quando a confirmação aparece
Então  vejo o nome e a foto do pet que será removido

Dado   que confirmo a remoção
Quando ela é concluída
Então  o pet deixa de aparecer na lista
```

### US-080 · Declarar o óbito do meu pet

**Requisito:** [RF-19](../03-requisitos/requisitos-funcionais.md#rf-19--óbito-do-pet) Óbito do pet · **Situação:** Ativo · **Prioridade:** Desejável · **Tamanho:** M · **Telas:** [T-TUT-38](../04-prototipo/wireframes/tutor/38-p16-declarar-obito-confirmacao.png), [T-TUT-39](../04-prototipo/wireframes/tutor/39-p17-memorial-do-pet-obito-declarado.png)

**Como** tutora cujo cão faleceu, **quero** declarar o óbito e manter o perfil arquivado, **para** preservar a memória dele sem continuar recebendo sugestões de agendamento.

```gherkin
Dado   que escolho remover um pet
Quando indico que o motivo é o falecimento
Então  o perfil é arquivado em vez de excluído
E      vejo uma mensagem de acolhimento, e não uma confirmação seca

Dado   um pet arquivado por óbito
Quando abro a tela de nova solicitação
Então  ele não aparece entre os pets selecionáveis
E      continuo conseguindo consultá-lo no histórico
```

### US-081 · Consultar o perfil arquivado quando quiser

**Requisito:** [RF-19](../03-requisitos/requisitos-funcionais.md#rf-19--óbito-do-pet) Óbito do pet · **Situação:** Ativo · **Prioridade:** Desejável · **Tamanho:** P · **Telas:** [T-TUT-39](../04-prototipo/wireframes/tutor/39-p17-memorial-do-pet-obito-declarado.png)

**Como** tutora que gosta de rever as fotos do cão, **quero** acessar o perfil arquivado pelo histórico, **para** guardar a lembrança dele sem que apareça como pet ativo.

```gherkin
Dado   um pet arquivado por óbito
Quando abro o histórico de pets
Então  vejo o perfil dele marcado como arquivado

Dado   um pet arquivado
Quando abro a lista de pets ativos
Então  ele não aparece
```

## Descoberta

### US-116 · Encontrar quem atende nas datas da minha viagem

**Requisito:** [RF-20](../03-requisitos/requisitos-funcionais.md#rf-20--busca-por-período) Busca por período · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M · **Telas:** [T-TUT-42](../04-prototipo/wireframes/tutor/42-b01-periodo-da-busca.png)

**Como** tutor que viaja a trabalho na próxima semana, **quero** buscar cuidadores informando o período exato, **para** falar só com quem realmente pode atender nas minhas datas.

```gherkin
Dado   que informo o período de 10/09 a 15/09
Quando faço a busca
Então  vejo apenas cuidadores disponíveis em todo o período

Dado   que informo um período cujo início já passou
Quando tento buscar
Então  a busca não é realizada
E      sou orientado a corrigir as datas
```

### US-117 · Buscar sem saber a data exata do retorno

**Requisito:** [RF-20](../03-requisitos/requisitos-funcionais.md#rf-20--busca-por-período) Busca por período · **Situação:** Ativo · **Prioridade:** Desejável · **Tamanho:** M · **Telas:** [T-TUT-42](../04-prototipo/wireframes/tutor/42-b01-periodo-da-busca.png)

**Como** tutor com viagem de volta ainda indefinida, **quero** buscar informando só a data de início e uma duração estimada, **para** começar a procurar cuidador antes de fechar a passagem de volta.

```gherkin
Dado   que informo a data de início e a duração estimada
Quando faço a busca
Então  vejo cuidadores disponíveis para o período calculado

Dado   que não informo nem a data de início
Quando tento buscar
Então  a busca não é realizada
E      sou orientado a informar ao menos o início
```

### US-118 · Ver os cuidadores ordenados por proximidade

**Requisito:** [RF-21](../03-requisitos/requisitos-funcionais.md#rf-21--ordenação-por-proximidade) Ordenação por proximidade · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M · **Telas:** [T-TUT-43](../04-prototipo/wireframes/tutor/43-b02-localizacao-atual.png), [T-TUT-46](../04-prototipo/wireframes/tutor/46-b03-cuidadores-disponiveis.png)

**Como** tutora sem carro para levar o pet longe, **quero** ver primeiro os cuidadores mais próximos, **para** conseguir levar e buscar meu pet a pé.

```gherkin
Dado   que autorizo o acesso à localização
Quando os resultados são exibidos
Então  eles aparecem ordenados do mais próximo ao mais distante
E      cada item mostra a distância aproximada

Dado   que nego o acesso à localização
Quando faço a busca
Então  a ordenação usa meu endereço de referência
E      vejo qual referência está sendo usada
```

### US-119 · Definir até onde estou disposto a ir

**Requisito:** [RF-21](../03-requisitos/requisitos-funcionais.md#rf-21--ordenação-por-proximidade) Ordenação por proximidade · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** M · **Telas:** [T-TUT-48](../04-prototipo/wireframes/tutor/48-b04-buscar-por-raio.png)

**Como** tutora que só considera o próprio bairro, **quero** limitar o raio da busca, **para** não perder tempo com cuidadores longe demais.

```gherkin
Dado   que defino o raio de busca em 2 km
Quando faço a busca
Então  vejo apenas cuidadores dentro desse raio

Dado   que nenhum cuidador está dentro do raio escolhido
Quando a busca termina
Então  vejo a sugestão de ampliar o raio
```

### US-120 · Ver só quem pode receber o meu pet

**Requisito:** [RF-22](../03-requisitos/requisitos-funcionais.md#rf-22--filtro-de-compatibilidade) Filtro de compatibilidade · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M · **Telas:** [T-TUT-49](../04-prototipo/wireframes/tutor/49-b05-filtros-de-compatibilidade.png), [T-TUT-50](../04-prototipo/wireframes/tutor/50-b06-resultados-compativeis.png)

**Como** tutora de uma calopsita, **quero** que a busca mostre apenas cuidadores compatíveis com meu pet, **para** não perder tempo conversando com quem vai recusar depois.

```gherkin
Dado   que seleciono minha calopsita na busca
Quando os resultados são exibidos
Então  vejo apenas cuidadores que atendem aves

Dado   que nenhum cuidador da região atende a espécie
Quando faço a busca
Então  vejo qual restrição bloqueou o resultado
E      a sugestão de ampliar o período ou a distância
```

### US-121 · Trocar de pet sem refazer a busca

**Requisito:** [RF-22](../03-requisitos/requisitos-funcionais.md#rf-22--filtro-de-compatibilidade) Filtro de compatibilidade · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-TUT-56](../04-prototipo/wireframes/tutor/56-b-pick-pet-selecionar-pet-na-busca.png)

**Como** tutora com um cão e um gato, **quero** trocar o pet selecionado e ver os resultados atualizarem, **para** comparar quem atende cada um dos meus animais.

```gherkin
Dado   uma busca feita para o meu cão
Quando troco a seleção para o meu gato
Então  a lista é recalculada com os cuidadores compatíveis com o gato

Dado   que seleciono dois pets ao mesmo tempo
Quando a busca é feita
Então  vejo apenas quem aceita os dois juntos
```

### US-122 · Comparar opções sem abrir cada perfil

**Requisito:** [RF-23](../03-requisitos/requisitos-funcionais.md#rf-23--dados-do-resultado-da-busca) Dados do resultado da busca · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-TUT-46](../04-prototipo/wireframes/tutor/46-b03-cuidadores-disponiveis.png)

**Como** tutor com pouco tempo para decidir, **quero** ver foto, distância, preço e selo já na lista, **para** restringir a três ou quatro candidatos antes de entrar em detalhes.

```gherkin
Dado   uma busca com oito cuidadores compatíveis
Quando vejo a lista
Então  cada item traz foto, nome, distância, preço e selo quando houver

Dado   um cuidador que não definiu preço
Quando ele aparece na lista
Então  o preço é exibido como "a combinar"
E      o item continua acessível normalmente
```

### US-123 · Saber se o cuidador costuma responder

**Requisito:** [RF-23](../03-requisitos/requisitos-funcionais.md#rf-23--dados-do-resultado-da-busca) Dados do resultado da busca · **Situação:** Ativo · **Prioridade:** Desejável · **Tamanho:** P

**Como** tutor com pouco tempo até a viagem, **quero** ver na lista alguma indicação de atividade recente do cuidador, **para** evitar escrever para quem não abre o app há semanas.

```gherkin
Dado   uma lista de resultados
Quando ela é exibida
Então  cada item indica se o cuidador esteve ativo recentemente

Dado   um cuidador sem atividade no período considerado
Quando ele aparece na lista
Então  não recebe a indicação de ativo
```

### US-124 · Abrir o perfil completo do cuidador

**Requisito:** [RF-24](../03-requisitos/requisitos-funcionais.md#rf-24--perfil-público-do-cuidador) Perfil público do cuidador · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** M · **Telas:** [T-TUT-51](../04-prototipo/wireframes/tutor/51-b07-perfil-completo-priya-r.png)

**Como** tutora que nunca contratou esse serviço, **quero** ler as avaliações e as restrições no perfil completo, **para** decidir com segurança em quem confiar meu pet.

```gherkin
Dado   um cuidador na lista de resultados
Quando abro o perfil completo
Então  vejo avaliações, preço, disponibilidade e restrições de aceite

Dado   que não tenho serviço confirmado com ele
Quando abro o perfil
Então  não vejo o endereço exato
E      vejo apenas a região aproximada e a distância
```

### US-125 · Ler os comentários, não só a nota

**Requisito:** [RF-24](../03-requisitos/requisitos-funcionais.md#rf-24--perfil-público-do-cuidador) Perfil público do cuidador · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-TUT-54](../04-prototipo/wireframes/tutor/54-b09-todas-as-avaliacoes.png)

**Como** tutora que desconfia de nota alta sem contexto, **quero** ler os comentários deixados por outros tutores, **para** entender o que exatamente agradou ou incomodou quem já contratou.

```gherkin
Dado   um cuidador com avaliações comentadas
Quando abro o perfil dele
Então  vejo os comentários com a nota de cada um

Dado   um cuidador cujas avaliações não têm comentário
Quando abro o perfil
Então  vejo apenas as notas, sem área vazia de comentários
```

### US-132 · Buscar mesmo sem liberar minha localização

**Requisito:** [RNF-03](../03-requisitos/requisitos-nao-funcionais.md#rnf-03--geolocalização) Geolocalização · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M · **Telas:** [T-TUT-45](../04-prototipo/wireframes/tutor/45-b02c-permissao-de-localizacao-negada.png)

**Como** tutora que não gosta de compartilhar localização, **quero** que a busca use meu endereço de referência quando eu negar o acesso, **para** encontrar cuidadores perto sem abrir mão da minha privacidade.

```gherkin
Dado   que autorizo o acesso à localização
Quando faço a busca
Então  os resultados são ordenados pela minha posição atual

Dado   que nego o acesso à localização
Quando faço a busca
Então  os resultados usam meu endereço de referência
E      vejo qual referência está sendo usada
```

### US-133 · Ajustar minha referência quando estou fora de casa

**Requisito:** [RNF-03](../03-requisitos/requisitos-nao-funcionais.md#rnf-03--geolocalização) Geolocalização · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** M · **Telas:** [T-TUT-44](../04-prototipo/wireframes/tutor/44-b02b-escolher-endereco-de-referencia.png)

**Como** tutor que está no trabalho ao fazer a busca, **quero** escolher entre minha posição atual e meu endereço cadastrado, **para** encontrar cuidadores perto de casa, e não perto do escritório.

```gherkin
Dado   que estou longe de casa ao buscar
Quando escolho usar meu endereço cadastrado
Então  os resultados são calculados a partir dele

Dado   que escolho usar minha posição atual
Quando a busca é feita
Então  os resultados usam onde estou agora
```

## Oferta de Serviço

### US-015 · Definir meu valor por hora ou diária

**Requisito:** [RF-25](../03-requisitos/requisitos-funcionais.md#rf-25--valor-do-serviço) Valor do serviço · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-CUI-11](../04-prototipo/wireframes/cuidador/11-co01-meus-precos.png)

**Como** cuidador que perde tempo respondendo quem acha caro, **quero** informar meu valor por diária no perfil, **para** receber contato de quem já sabe quanto vou cobrar.

```gherkin
Dado   que informo o valor de diária no meu perfil
Quando um tutor me encontra na busca
Então  o valor aparece junto ao meu nome no resultado

Dado   que deixo o valor em branco
Quando apareço nos resultados
Então  o preço é exibido como "a combinar"
E      meu perfil continua acessível normalmente
```

### US-016 · Diferenciar preço por tipo de serviço

**Requisito:** [RF-25](../03-requisitos/requisitos-funcionais.md#rf-25--valor-do-serviço) Valor do serviço · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** M · **Telas:** [T-CUI-11](../04-prototipo/wireframes/cuidador/11-co01-meus-precos.png)

**Como** cuidador que cobra menos por passeio que por hospedagem, **quero** definir um valor para cada tipo de serviço que ofereço, **para** não precisar renegociar preço em toda conversa.

```gherkin
Dado   que defino valores distintos para passeio e hospedagem
Quando um tutor busca passeio
Então  vê o valor de passeio no meu resultado

Dado   um tipo de serviço sem valor definido
Quando apareço na busca daquele tipo
Então  o preço é exibido como "a combinar"
```

### US-017 · Publicar minha disponibilidade da semana

**Requisito:** [RF-26](../03-requisitos/requisitos-funcionais.md#rf-26--dias-de-atendimento) Dias de atendimento · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M · **Telas:** [T-CUI-12](../04-prototipo/wireframes/cuidador/12-co02-agenda-semanal.png)

**Como** cuidadora que atende só de manhã, em dias úteis, **quero** marcar os dias em que posso receber animais, **para** receber pedidos apenas quando realmente consigo atender.

```gherkin
Dado   que configuro atendimento de segunda a sexta
Quando salvo minha agenda
Então  passo a aparecer nas buscas para esses dias
E      não apareço em buscas de fim de semana

Dado   que não marco nenhum dia
Quando salvo o perfil
Então  sou avisado de que não aparecerei nas buscas
E      o perfil fica salvo, porém sem visibilidade
```

### US-018 · Repetir a mesma agenda toda semana

**Requisito:** [RF-26](../03-requisitos/requisitos-funcionais.md#rf-26--dias-de-atendimento) Dias de atendimento · **Situação:** Ativo · **Prioridade:** Desejável · **Tamanho:** M · **Telas:** [T-CUI-12](../04-prototipo/wireframes/cuidador/12-co02-agenda-semanal.png)

**Como** cuidadora com rotina fixa, **quero** salvar minha disponibilidade como padrão semanal, **para** não remarcar os mesmos dias toda segunda-feira.

```gherkin
Dado   que marco segunda a sexta como disponibilidade padrão
Quando a semana vira
Então  a disponibilidade se mantém sem eu remarcar

Dado   uma semana específica em que não posso atender
Quando removo a disponibilidade só daquela semana
Então  o padrão das demais semanas permanece
```

### US-019 · Limitar quantos animais recebo por vez

**Requisito:** [RF-27](../03-requisitos/requisitos-funcionais.md#rf-27--filtros-de-aceite) Filtros de aceite · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M · **Telas:** [T-CUI-16](../04-prototipo/wireframes/cuidador/16-co05-filtros-de-aceite.png)

**Como** cuidador que atende em apartamento, **quero** definir o número máximo de animais simultâneos e se aceito pets medicados, **para** manter a qualidade do cuidado dentro do que minha casa comporta.

```gherkin
Dado   que defino o limite de dois animais simultâneos
Quando já tenho dois serviços confirmados para o mesmo período
Então  deixo de aparecer nas buscas para esse período

Dado   que não aceito animais em uso de medicação
Quando um tutor tenta solicitar para um pet medicado
Então  o envio é bloqueado
E      o tutor vê qual restrição não foi atendida
```

### US-020 · Revisar meus filtros quando recuso muitos pedidos

**Requisito:** [RF-27](../03-requisitos/requisitos-funcionais.md#rf-27--filtros-de-aceite) Filtros de aceite · **Situação:** Ativo · **Prioridade:** Desejável · **Tamanho:** M · **Telas:** [T-CUI-16](../04-prototipo/wireframes/cuidador/16-co05-filtros-de-aceite.png)

**Como** cuidador que recusa quase tudo que chega, **quero** ver quais filtros estão bloqueando mais solicitações, **para** ajustar minhas restrições em vez de continuar recusando.

```gherkin
Dado   que vários tutores foram bloqueados pelos meus filtros
Quando abro a configuração de aceite
Então  vejo quais restrições mais bloquearam pedidos

Dado   que amplio uma restrição
Quando salvo a configuração
Então  passo a aparecer para os tutores antes bloqueados
```

### US-021 · Editar as configurações do meu perfil

**Requisito:** [RF-30](../03-requisitos/requisitos-funcionais.md#rf-30--edição-do-perfil-do-cuidador) Edição do perfil do cuidador · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** M · **Telas:** [T-CUI-10](../04-prototipo/wireframes/cuidador/10-c04-meu-perfil-e-oferta-cuidador.png)

**Como** cuidador que precisou viajar, **quero** remover dias da minha disponibilidade sem apagar o perfil, **para** não receber pedidos para um período em que não estarei.

```gherkin
Dado   uma semana livre na minha agenda
Quando removo a disponibilidade desses dias
Então  deixo de aparecer nas buscas para o período

Dado   um período com serviço já confirmado
Quando tento remover a disponibilidade desses dias
Então  a alteração é recusada
E      vejo quais compromissos impedem a mudança
```

### US-022 · Desativar meu perfil temporariamente

**Requisito:** [RF-30](../03-requisitos/requisitos-funcionais.md#rf-30--edição-do-perfil-do-cuidador) Edição do perfil do cuidador · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** M · **Telas:** [T-CUI-17](../04-prototipo/wireframes/cuidador/17-co07-pausar-meu-perfil.png)

**Como** cuidador de férias por um mês, **quero** desativar meu perfil sem excluir a conta, **para** parar de receber pedidos e voltar depois sem recomeçar.

```gherkin
Dado   que desativo meu perfil
Quando um tutor faz uma busca
Então  meu perfil não aparece nos resultados

Dado   um serviço já confirmado no período
Quando tento desativar o perfil
Então  a desativação é recusada até a conclusão do serviço
```

### US-023 · Aceitar apenas os animais que sei cuidar

**Requisito:** [RF-31](../03-requisitos/requisitos-funcionais.md#rf-31--espécies-atendidas) Espécies atendidas · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M · **Telas:** [T-CUI-15](../04-prototipo/wireframes/cuidador/15-co04-especies-que-atendo.png)

**Como** cuidadora que só tem experiência com gatos, **quero** declarar as espécies que aceito, **para** não receber pedidos de animais que eu não saberia atender com segurança.

```gherkin
Dado   que configuro aceite apenas para gatos
Quando um tutor de cachorro busca cuidadores na minha região
Então  meu perfil não aparece nos resultados

Dado   um tutor de coelho procurando cuidador
Quando nenhum cuidador da região atende a espécie
Então  ele vê a explicação de qual restrição bloqueou o resultado
```

### US-024 · Descrever minha experiência com espécies incomuns

**Requisito:** [RF-31](../03-requisitos/requisitos-funcionais.md#rf-31--espécies-atendidas) Espécies atendidas · **Situação:** Ativo · **Prioridade:** Desejável · **Tamanho:** P · **Telas:** [T-CUI-15](../04-prototipo/wireframes/cuidador/15-co04-especies-que-atendo.png)

**Como** cuidadora que já cuidou de coelhos e furões, **quero** descrever minha experiência com cada espécie que atendo, **para** dar segurança a tutores de animais menos comuns.

```gherkin
Dado   que indico atender coelhos
Quando descrevo minha experiência com a espécie
Então  a descrição aparece no meu perfil público

Dado   uma espécie indicada sem descrição
Quando meu perfil é exibido
Então  a espécie aparece na lista, sem texto adicional
```

### US-025 · Oferecer passeio por hora e hospedagem por semana

**Requisito:** [RF-32](../03-requisitos/requisitos-funcionais.md#rf-32--granularidade-da-disponibilidade) Granularidade da disponibilidade · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M · **Telas:** [T-CUI-13](../04-prototipo/wireframes/cuidador/13-co03-granularidade-por-servico.png)

**Como** cuidador que faz passeios curtos e também hospeda, **quero** definir disponibilidade em horas para passeio e em semanas para hospedagem, **para** não receber pedido de hospedagem em um horário que reservei só para passear.

```gherkin
Dado   que configuro passeios das 6h às 8h e hospedagem por semana
Quando um tutor busca passeio para as 7h
Então  meu perfil aparece nos resultados

Dado   que um tutor busca hospedagem para essa mesma manhã
Quando os resultados são exibidos
Então  meu perfil não aparece para hospedagem nesse período
```

### US-026 · Bloquear horários pontuais no meu dia

**Requisito:** [RF-32](../03-requisitos/requisitos-funcionais.md#rf-32--granularidade-da-disponibilidade) Granularidade da disponibilidade · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** M · **Telas:** [T-CUI-14](../04-prototipo/wireframes/cuidador/14-co03b-bloqueios-dentro-do-dia.png)

**Como** cuidador que estuda à tarde, **quero** bloquear faixas específicas dentro dos dias disponíveis, **para** não receber pedido de passeio no horário da aula.

```gherkin
Dado   que bloqueio das 13h às 18h nas terças
Quando um tutor busca passeio às 15h de terça
Então  meu perfil não aparece

Dado   o mesmo tutor buscando às 9h de terça
Quando a busca é feita
Então  meu perfil aparece normalmente
```

## Negociação

### US-027 · Pedir exatamente o serviço que preciso

**Requisito:** [RF-33](../03-requisitos/requisitos-funcionais.md#rf-33--tipos-de-serviço) Tipos de serviço · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M · **Telas:** [T-TUT-40](../04-prototipo/wireframes/tutor/40-b00-escolher-tipo-de-servico.png)

**Como** tutor que só precisa de alguém para passear com o cão, **quero** escolher o tipo de serviço ao solicitar, **para** não contratar hospedagem quando só quero um passeio diário.

```gherkin
Dado   que converso com um cuidador que oferece passeio e hospedagem
Quando envio a solicitação escolhendo "passeio"
Então  a solicitação registra o tipo escolhido
E      o cuidador vê o tipo na agenda dele

Dado   um cuidador que só oferece hospedagem
Quando tento solicitar passeio
Então  o tipo não aparece como opção para esse cuidador
```

### US-028 · Entender o que cada tipo de serviço inclui

**Requisito:** [RF-33](../03-requisitos/requisitos-funcionais.md#rf-33--tipos-de-serviço) Tipos de serviço · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-TUT-41](../04-prototipo/wireframes/tutor/41-b00b-o-que-cada-servico-inclui.png)

**Como** tutor que nunca contratou petsitter, **quero** ver a descrição do que cada tipo de serviço cobre, **para** escolher o serviço certo em vez de adivinhar pelo nome.

```gherkin
Dado   a tela de escolha do tipo de serviço
Quando abro a descrição de "hospedagem"
Então  vejo o que está incluído nesse tipo

Dado   um cuidador que não oferece aquele tipo
Quando abro a conversa com ele
Então  o tipo não aparece entre as opções
```

### US-029 · Saber o custo total antes de confirmar

**Requisito:** [RF-34](../03-requisitos/requisitos-funcionais.md#rf-34--taxa-de-busca-e-entrega) Taxa de busca e entrega · **Situação:** Adaptado (ADR-002) · **Prioridade:** Importante · **Tamanho:** M · **Telas:** [T-TUT-76](../04-prototipo/wireframes/tutor/76-sv08t-tutor-confirmado-combinar-no-chat.png), [T-TUT-77](../04-prototipo/wireframes/tutor/77-sv09t-tutor-nova-taxa-busca-entrega.png)

**Como** tutor que não pode levar o pet até o cuidador, **quero** ver a taxa de busca/entrega somada ao valor do serviço, **para** não ser surpreendido com um valor diferente do que combinei.

```gherkin
Dado   uma solicitação com busca/entrega do pet
Quando o cuidador informa a taxa adicional
Então  vejo o valor do serviço e a taxa somados na tela de confirmação

Dado   que a taxa é alterada após a minha confirmação
Quando a alteração é enviada
Então  ela não é aplicada automaticamente
E      preciso confirmar novamente o novo valor
```

### US-030 · Recusar a busca/entrega e levar eu mesmo

**Requisito:** [RF-34](../03-requisitos/requisitos-funcionais.md#rf-34--taxa-de-busca-e-entrega) Taxa de busca e entrega · **Situação:** Adaptado (ADR-002) · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-TUT-78](../04-prototipo/wireframes/tutor/78-sv10t-tutor-sem-busca-e-entrega.png)

**Como** tutor que quer economizar a taxa, **quero** optar por levar e buscar o pet por conta própria, **para** pagar apenas pelo serviço principal.

```gherkin
Dado   uma solicitação com busca/entrega disponível
Quando escolho levar o pet eu mesmo
Então  a taxa adicional não é somada ao valor

Dado   que mudo de ideia antes de confirmar
Quando ativo a busca/entrega
Então  a taxa volta a compor o valor total
```

### US-039 · Conversar com o cuidador pelo chat interno

**Requisito:** [RF-35](../03-requisitos/requisitos-funcionais.md#rf-35--chat-interno) Chat interno · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M · **Telas:** [T-TUT-58](../04-prototipo/wireframes/tutor/58-ch01-chat-com-marina-rocha.png), [T-CUI-07](../04-prototipo/wireframes/cuidador/07-ch-c01-chat-com-joao-pedro-cuidador.png)

**Como** tutor inseguro em deixar o cachorro com um desconhecido, **quero** conversar com o cuidador dentro da plataforma, **para** avaliar se há confiança e alinhar a rotina do meu pet.

```gherkin
Dado   que abro o perfil de um cuidador
Quando inicio a conversa e envio uma mensagem
Então  a mensagem aparece para o cuidador sem recarregar a tela
E      a conversa passa a constar na lista dos dois

Dado   que fico sem conexão ao enviar
Quando a conexão retorna
Então  vejo quais mensagens não foram entregues
E      posso reenviá-las sem digitar de novo
```

### US-040 · Conversar sem expor meu telefone pessoal

**Requisito:** [RF-35](../03-requisitos/requisitos-funcionais.md#rf-35--chat-interno) Chat interno · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** P · **Telas:** [T-TUT-58](../04-prototipo/wireframes/tutor/58-ch01-chat-com-marina-rocha.png)

**Como** cuidadora que atende vários tutores, **quero** responder pelas mensagens da plataforma, **para** manter o combinado registrado sem dar meu número para desconhecidos.

```gherkin
Dado   uma conversa iniciada por um tutor
Quando respondo pelo chat da plataforma
Então  ele recebe a resposta sem ter acesso ao meu telefone

Dado   um tutor banido da plataforma
Quando ele tenta escrever na conversa antiga
Então  o envio é bloqueado
E      o histórico anterior continua visível para mim
```

### US-041 · Encontrar uma conversa antiga

**Requisito:** [RF-35](../03-requisitos/requisitos-funcionais.md#rf-35--chat-interno) Chat interno · **Situação:** Ativo · **Prioridade:** Desejável · **Tamanho:** P · **Telas:** [T-TUT-03](../04-prototipo/wireframes/tutor/03-t03-mensagens-conversas-tutor.png), [T-CUI-06](../04-prototipo/wireframes/cuidador/06-c03-mensagens-conversas-cuidador.png)

**Como** tutor que quer rechamar o cuidador do ano passado, **quero** buscar entre minhas conversas anteriores, **para** retomar com quem já conhece meu pet, sem começar do zero.

```gherkin
Dado   várias conversas na minha lista
Quando busco pelo nome do cuidador
Então  vejo as conversas correspondentes

Dado   um cuidador que excluiu a conta
Quando abro a conversa antiga
Então  vejo o histórico
E      o campo de envio fica indisponível
```

### US-042 · Solicitar hospedagem para o período da viagem

**Requisito:** [RF-36](../03-requisitos/requisitos-funcionais.md#rf-36--envio-da-solicitação) Envio da solicitação · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M · **Telas:** [T-TUT-61](../04-prototipo/wireframes/tutor/61-req01-solicitar-servico.png), [T-TUT-65](../04-prototipo/wireframes/tutor/65-req04-solicitacao-enviada-no-chat.png)

**Como** tutor que vai viajar por cinco dias, **quero** enviar uma solicitação com as datas e o pet escolhido, **para** deixar o combinado registrado, em vez de acertar por mensagem solta.

```gherkin
Dado   que converso com um cuidador compatível com meu cão
Quando envio a solicitação de 10/09 a 15/09
Então  a solicitação é criada com status "Pendente"
E      aparece para os dois com o tipo de serviço e o período

Dado   que informo um período cujo início já passou
Quando tento enviar
Então  o envio é recusado
E      sou orientado a corrigir as datas
```

### US-043 · Rever o que estou pedindo antes de enviar

**Requisito:** [RF-36](../03-requisitos/requisitos-funcionais.md#rf-36--envio-da-solicitação) Envio da solicitação · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-TUT-64](../04-prototipo/wireframes/tutor/64-req03-revisar-solicitacao.png), [T-TUT-68](../04-prototipo/wireframes/tutor/68-req-edit-corrigir-solicitacao.png)

**Como** tutora que já mandou pedido com data errada, **quero** revisar tipo, pet e período antes de confirmar o envio, **para** não enviar uma solicitação errada e ter que cancelar depois.

```gherkin
Dado   os dados preenchidos da solicitação
Quando avanço para o envio
Então  vejo um resumo com tipo, pet e período

Dado   que identifico um erro no resumo
Quando volto para corrigir
Então  os dados são mantidos para edição
```

### US-044 · Decidir sobre cada pedido que recebo

**Requisito:** [RF-37](../03-requisitos/requisitos-funcionais.md#rf-37--aceite-ou-recusa-da-solicitação) Aceite ou recusa da solicitação · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M · **Telas:** [T-CUI-27](../04-prototipo/wireframes/cuidador/27-sv01c-cuidador-pedido-pendente.png), [T-CUI-28](../04-prototipo/wireframes/cuidador/28-req-recusar-recusar-com-motivo.png)

**Como** cuidadora que já tem outros animais hospedados, **quero** aceitar ou recusar cada solicitação vendo as datas e o perfil do pet, **para** não assumir mais serviços do que consigo atender bem.

```gherkin
Dado   uma solicitação "Pendente" para um período livre
Quando aceito a solicitação
Então  ela passa a "Aceita", com data/hora e autor registrados
E      o tutor é notificado e vê o próximo passo

Dado   uma solicitação que não posso atender
Quando recuso informando o motivo
Então  ela passa a "Recusada" com o motivo registrado
E      o período volta a ficar livre na minha agenda
```

### US-045 · Responder rápido sem perder o pedido de vista

**Requisito:** [RF-37](../03-requisitos/requisitos-funcionais.md#rf-37--aceite-ou-recusa-da-solicitação) Aceite ou recusa da solicitação · **Situação:** Ativo · **Prioridade:** Desejável · **Tamanho:** P · **Telas:** [T-CUI-27](../04-prototipo/wireframes/cuidador/27-sv01c-cuidador-pedido-pendente.png)

**Como** cuidador que recebe pedidos durante o trabalho, **quero** aceitar ou recusar direto da notificação, **para** responder no intervalo, sem procurar o pedido depois.

```gherkin
Dado   uma notificação de nova solicitação
Quando aceito por ela
Então  a solicitação passa a "Aceita" sem eu abrir o app inteiro

Dado   uma solicitação já cancelada pelo tutor
Quando tento responder pela notificação
Então  vejo que ela não está mais disponível
```

### US-046 · Saber antes se meu pet será aceito

**Requisito:** [RF-38](../03-requisitos/requisitos-funcionais.md#rf-38--indicação-de-compatibilidade) Indicação de compatibilidade · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M · **Telas:** [T-TUT-62](../04-prototipo/wireframes/tutor/62-req02-pet-incompativel.png)

**Como** tutor de um cão que precisa de medicação, **quero** ver na solicitação se meu pet atende às restrições do cuidador, **para** não perder tempo com um pedido que será recusado.

```gherkin
Dado   um cuidador compatível com meu pet
Quando preencho a solicitação
Então  vejo a indicação de que o pet é compatível

Dado   um cuidador que não aceita animais medicados
Quando tento enviar a solicitação
Então  o envio é bloqueado
E      vejo qual restrição não foi atendida
```

### US-047 · Entender exatamente o que impede meu pedido

**Requisito:** [RF-38](../03-requisitos/requisitos-funcionais.md#rf-38--indicação-de-compatibilidade) Indicação de compatibilidade · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-TUT-63](../04-prototipo/wireframes/tutor/63-req02b-detalhe-da-restricao.png)

**Como** tutora de um cão grande e medicado, **quero** ver qual das restrições bloqueou minha solicitação, **para** saber se procuro outro cuidador ou ajusto o cadastro do pet.

```gherkin
Dado   um cuidador que aceita porte grande mas não medicação
Quando tento solicitar
Então  vejo que a restrição de medicação foi a bloqueadora

Dado   que o cuidador amplia essa restrição depois
Quando tento novamente
Então  a solicitação é enviada normalmente
```

### US-048 · Cancelar quando meus planos mudam

**Requisito:** [RF-39](../03-requisitos/requisitos-funcionais.md#rf-39--cancelamento-da-solicitação) Cancelamento da solicitação · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-TUT-66](../04-prototipo/wireframes/tutor/66-req-cancel-cancelar-solicitacao.png)

**Como** tutor cuja viagem foi adiada, **quero** cancelar a solicitação enquanto ela não foi confirmada, **para** liberar a agenda do cuidador em vez de sumir da conversa.

```gherkin
Dado   uma solicitação minha com status "Pendente"
Quando cancelo a solicitação
Então  ela passa a "Cancelada", com data/hora registrada
E      o período volta a ficar livre para o cuidador

Dado   uma solicitação já "Confirmada" pelas duas partes
Quando tento cancelar pelo mesmo caminho
Então  o cancelamento direto é recusado
E      sou orientado a tratar a desistência pelo chat
```

### US-049 · Explicar por que estou cancelando

**Requisito:** [RF-39](../03-requisitos/requisitos-funcionais.md#rf-39--cancelamento-da-solicitação) Cancelamento da solicitação · **Situação:** Ativo · **Prioridade:** Desejável · **Tamanho:** P · **Telas:** [T-TUT-66](../04-prototipo/wireframes/tutor/66-req-cancel-cancelar-solicitacao.png)

**Como** tutor que precisa cancelar por motivo de saúde, **quero** informar o motivo ao cancelar, **para** não parecer que sumi sem explicação e queimar meu nome.

```gherkin
Dado   uma solicitação pendente minha
Quando cancelo informando o motivo
Então  o motivo fica visível ao cuidador

Dado   que cancelo sem informar motivo
Quando o cancelamento é registrado
Então  ele é concluído com o motivo em branco
```

### US-050 · Saber o que cada parte assume antes do serviço

**Requisito:** [RF-40](../03-requisitos/requisitos-funcionais.md#rf-40--aceite-dos-termos) Aceite dos termos · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M · **Telas:** [T-TUT-73](../04-prototipo/wireframes/tutor/73-sv06t-tutor-termos-leitura-incompleta.png), [T-TUT-74](../04-prototipo/wireframes/tutor/74-term-ok-termos-lidos-ate-o-fim.png), [T-CUI-31](../04-prototipo/wireframes/cuidador/31-sv06c-cuidador-termos-leitura-incompleta.png)

**Como** tutora que nunca deixou o pet com outra pessoa, **quero** ler e aceitar os termos de responsabilidade antes do serviço, **para** ter clareza sobre o que é responsabilidade minha e o que é do cuidador.

```gherkin
Dado   uma solicitação aceita pelo cuidador
Quando registro meu aceite dos termos
Então  meu aceite fica gravado com data e hora
E      vejo que falta o aceite da outra parte

Dado   que não li os termos até o fim
Quando tento registrar o aceite
Então  o aceite não é registrado
E      sou levado ao ponto do documento que falta ler
```

### US-051 · Consultar os termos depois de aceitos

**Requisito:** [RF-40](../03-requisitos/requisitos-funcionais.md#rf-40--aceite-dos-termos) Aceite dos termos · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-TUT-75](../04-prototipo/wireframes/tutor/75-sv07t-tutor-termos-aceitos-consulta.png), [T-TUT-86](../04-prototipo/wireframes/tutor/86-term-full-texto-completo-dos-termos-aceitos.png), [T-CUI-32](../04-prototipo/wireframes/cuidador/32-sv07c-cuidador-termos-aceitos-consulta.png)

**Como** cuidadora em dúvida sobre o que assinou, **quero** reabrir os termos que aceitei, **para** conferir minha responsabilidade quando surge um problema.

```gherkin
Dado   um serviço com termos aceitos
Quando abro os detalhes do serviço
Então  consigo reabrir o texto dos termos aceitos

Dado   os termos exibidos
Quando confiro o rodapé
Então  vejo a data e a hora do meu aceite
```

### US-052 · Não me deslocar por um combinado que não fechou

**Requisito:** [RF-41](../03-requisitos/requisitos-funcionais.md#rf-41--confirmação-do-serviço) Confirmação do serviço · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M · **Telas:** [T-TUT-76](../04-prototipo/wireframes/tutor/76-sv08t-tutor-confirmado-combinar-no-chat.png), [T-CUI-33](../04-prototipo/wireframes/cuidador/33-sv08c-cuidador-confirmado-combinar-no-chat.png)

**Como** cuidador que atende em bairro distante, **quero** que o serviço só fique confirmado com o aceite das duas partes, **para** não organizar minha semana em torno de algo que o tutor ainda não fechou.

```gherkin
Dado   uma solicitação com apenas o meu aceite
Quando consulto o status
Então  ela continua como "Aceita", e não "Confirmado"
E      não aparece como agendada na minha tela inicial

Dado   que o tutor registra o aceite dele
Quando o segundo aceite é concluído
Então  a solicitação passa a "Confirmado"
E      aparece na minha agenda do período combinado
```

### US-053 · Saber o que falta para confirmar

**Requisito:** [RF-41](../03-requisitos/requisitos-funcionais.md#rf-41--confirmação-do-serviço) Confirmação do serviço · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-TUT-72](../04-prototipo/wireframes/tutor/72-sv04t-tutor-aceita-falta-seu-aceite.png), [T-CUI-30](../04-prototipo/wireframes/cuidador/30-sv05c-cuidador-aceita-falta-seu-aceite.png)

**Como** tutor esperando há dois dias, **quero** ver qual das partes ainda não aceitou os termos, **para** cobrar a pessoa certa em vez de esperar sem saber.

```gherkin
Dado   um serviço com apenas o aceite do cuidador
Quando abro os detalhes
Então  vejo que falta o meu aceite

Dado   que registro meu aceite
Quando a confirmação é concluída
Então  o serviço passa a "Confirmado"
```

### US-054 · Ver a tela de confirmação do serviço

**Requisito:** [RF-42](../03-requisitos/requisitos-funcionais.md#rf-42--tela-de-confirmação) Tela de confirmação · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-TUT-76](../04-prototipo/wireframes/tutor/76-sv08t-tutor-confirmado-combinar-no-chat.png), [T-CUI-33](../04-prototipo/wireframes/cuidador/33-sv08c-cuidador-confirmado-combinar-no-chat.png)

**Como** tutor que já teve mal-entendido sobre preço, **quero** ver uma tela com tipo de serviço, período e valor após a confirmação, **para** não depender da memória de ninguém sobre o que foi combinado.

```gherkin
Dado   uma solicitação confirmada pelas duas partes
Quando a confirmação é concluída
Então  vejo a tela com tipo de serviço, período e valor

Dado   uma solicitação com busca/entrega do pet
Quando a tela de confirmação é exibida
Então  o valor do serviço e a taxa adicional aparecem somados
E      sou levado ao pagamento na plataforma
```

### US-055 · Guardar os dados do combinado

**Requisito:** [RF-42](../03-requisitos/requisitos-funcionais.md#rf-42--tela-de-confirmação) Tela de confirmação · **Situação:** Ativo · **Prioridade:** Desejável · **Tamanho:** P · **Telas:** [T-TUT-85](../04-prototipo/wireframes/tutor/85-share-res-resumo-compartilhavel.png)

**Como** tutora que precisa se organizar para a viagem, **quero** salvar ou compartilhar o resumo da confirmação, **para** ter o combinado à mão mesmo sem abrir o app.

```gherkin
Dado   uma tela de confirmação exibida
Quando escolho compartilhar o resumo
Então  o conteúdo é gerado com tipo, período e valor

Dado   um serviço ainda não confirmado
Quando tento compartilhar o resumo
Então  a opção não está disponível
```

### US-134 · Receber as mensagens em tempo real

**Requisito:** [RNF-04](../03-requisitos/requisitos-nao-funcionais.md#rnf-04--chat-em-tempo-real) Chat em tempo real · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** M · **Telas:** [T-TUT-67](../04-prototipo/wireframes/tutor/67-ch-offline-chat-sem-conexao-excecao.png)

**Como** tutor negociando o horário de um passeio, **quero** receber as mensagens assim que forem enviadas, **para** fechar o combinado na hora, sem ficar recarregando a conversa.

```gherkin
Dado   uma conversa aberta com o cuidador
Quando ele envia uma mensagem
Então  ela aparece na minha tela sem que eu recarregue

Dado   que perdi a conexão durante a conversa
Quando a conexão é restabelecida
Então  as mensagens do período aparecem na ordem correta
```

### US-135 · Saber se a outra pessoa recebeu

**Requisito:** [RNF-04](../03-requisitos/requisitos-nao-funcionais.md#rnf-04--chat-em-tempo-real) Chat em tempo real · **Situação:** Ativo · **Prioridade:** Desejável · **Tamanho:** P

**Como** tutora esperando resposta urgente, **quero** ver se minha mensagem foi entregue, **para** saber se espero ou ligo para outro cuidador.

```gherkin
Dado   uma mensagem enviada
Quando ela chega ao destinatário
Então  vejo a indicação de entregue

Dado   que estou sem conexão
Quando envio uma mensagem
Então  ela fica marcada como não enviada
```

## Confiança

### US-035 · Solicitar o selo anexando minha comprovação

**Requisito:** [RF-28](../03-requisitos/requisitos-funcionais.md#rf-28--solicitação-do-selo) Solicitação do selo · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** M · **Telas:** [T-CUI-19](../04-prototipo/wireframes/cuidador/19-selo01-solicitar-selo-sem-anexo.png), [T-CUI-20](../04-prototipo/wireframes/cuidador/20-selo02-solicitar-selo-com-anexo.png)

**Como** cuidadora com curso técnico em veterinária, **quero** anexar meu certificado e solicitar o selo, **para** me diferenciar de quem cuida sem formação.

```gherkin
Dado   que abro a solicitação do selo
Quando anexo o comprovante e envio
Então  meu pedido fica com status "Em análise"
E      o selo não aparece no meu perfil enquanto isso

Dado   que meu comprovante é recusado na análise
Quando consulto o status
Então  vejo o motivo da recusa
E      posso enviar um novo comprovante
```

### US-036 · Acompanhar a análise do meu comprovante

**Requisito:** [RF-28](../03-requisitos/requisitos-funcionais.md#rf-28--solicitação-do-selo) Solicitação do selo · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-CUI-21](../04-prototipo/wireframes/cuidador/21-selo03-solicitacao-enviada.png), [T-CUI-22](../04-prototipo/wireframes/cuidador/22-selo04-acompanhar-analise-do-selo.png), [T-CUI-24](../04-prototipo/wireframes/cuidador/24-selo06-selo-nao-aprovado.png), [T-CUI-26](../04-prototipo/wireframes/cuidador/26-selo-motivo-motivo-detalhado-da-recusa.png)

**Como** cuidadora que enviou o certificado há dias, **quero** acompanhar em que etapa está a análise, **para** saber se preciso providenciar outro documento.

```gherkin
Dado   um comprovante enviado
Quando abro a área do selo
Então  vejo o status atual da análise

Dado   uma análise concluída
Quando abro a área do selo
Então  vejo o resultado e a data da decisão
```

### US-037 · Identificar quem tem preparo comprovado

**Requisito:** [RF-29](../03-requisitos/requisitos-funcionais.md#rf-29--exibição-do-selo) Exibição do selo · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-TUT-47](../04-prototipo/wireframes/tutor/47-b03-selo-resultados-com-selo-certificado.png), [T-TUT-52](../04-prototipo/wireframes/tutor/52-b07b-perfil-com-selo-marina-rocha.png), [T-CUI-23](../04-prototipo/wireframes/cuidador/23-selo05-selo-aprovado.png)

**Como** tutor de um pet que toma medicação diária, **quero** reconhecer nos resultados quem tem o selo, **para** priorizar cuidadores com formação para um pet que exige cuidado técnico.

```gherkin
Dado   uma busca com cuidadores com e sem selo
Quando vejo a lista de resultados
Então  o selo aparece junto ao nome de quem o possui

Dado   um cuidador com pedido ainda em análise
Quando abro o perfil dele
Então  nenhum selo é exibido
E      o perfil não indica que existe pedido em andamento
```

### US-038 · Entender o que o selo significa

**Requisito:** [RF-29](../03-requisitos/requisitos-funcionais.md#rf-29--exibição-do-selo) Exibição do selo · **Situação:** Ativo · **Prioridade:** Desejável · **Tamanho:** P · **Telas:** [T-TUT-53](../04-prototipo/wireframes/tutor/53-b08-explicacao-do-selo-profissional.png)

**Como** tutor que viu o selo pela primeira vez, **quero** ver a explicação do que o selo garante, **para** não confundir selo com garantia de nota alta.

```gherkin
Dado   um cuidador com selo na lista
Quando toco no selo
Então  vejo a explicação do que ele comprova

Dado   a explicação aberta
Quando a fecho
Então  volto à lista sem perder minha busca
```

### US-082 · Avaliar o cuidador após o serviço

**Requisito:** [RF-43](../03-requisitos/requisitos-funcionais.md#rf-43--avaliação-do-cuidador) Avaliação do cuidador · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M · **Telas:** [T-TUT-82](../04-prototipo/wireframes/tutor/82-av01-avaliar-o-cuidador.png)

**Como** tutor que acabou de buscar o cachorro, **quero** dar uma nota e escrever um comentário sobre o serviço, **para** ajudar outros tutores do bairro a escolherem bem.

```gherkin
Dado   um serviço meu com status "Concluído"
Quando registro a nota e o comentário e confirmo
Então  a avaliação fica vinculada ao cuidador
E      a nota média do perfil dele é recalculada

Dado   um serviço que já avaliei
Quando tento avaliar novamente
Então  vejo a avaliação já registrada, sem opção de reenviar
```

### US-083 · Avaliar sem escrever comentário

**Requisito:** [RF-43](../03-requisitos/requisitos-funcionais.md#rf-43--avaliação-do-cuidador) Avaliação do cuidador · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-TUT-83](../04-prototipo/wireframes/tutor/83-av02-avaliacao-enviada.png)

**Como** tutor com pressa após buscar o pet, **quero** registrar só a nota, sem texto, **para** contribuir com a reputação mesmo sem tempo de escrever.

```gherkin
Dado   um serviço concluído
Quando registro apenas a nota
Então  a avaliação é aceita sem comentário

Dado   que tento enviar sem nota nem comentário
Quando confirmo
Então  o envio é recusado
```

### US-084 · Avaliar como foi lidar com o tutor e o pet

**Requisito:** [RF-44](../03-requisitos/requisitos-funcionais.md#rf-44--avaliação-do-tutor-e-do-pet) Avaliação do tutor e do pet · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M · **Telas:** [T-CUI-38](../04-prototipo/wireframes/cuidador/38-av03-avaliar-o-tutor-passo-1-de-2-rf-44.png)

**Como** cuidadora que recebeu um cão mais agitado do que o descrito, **quero** avaliar o tutor e o comportamento do pet, **para** que outros cuidadores saibam o que esperar antes de aceitar.

```gherkin
Dado   um serviço concluído
Quando avalio o tutor e o comportamento do pet
Então  a avaliação fica vinculada ao tutor
E      passa a ser visível aos cuidadores que receberem solicitações dele

Dado   um tutor com várias avaliações baixas
Quando ele envia uma nova solicitação
Então  ele não é bloqueado automaticamente
E      eu vejo o histórico e decido se aceito ou recuso
```

### US-085 · Avaliar o pet separado do tutor

**Requisito:** [RF-44](../03-requisitos/requisitos-funcionais.md#rf-44--avaliação-do-tutor-e-do-pet) Avaliação do tutor e do pet · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-CUI-39](../04-prototipo/wireframes/cuidador/39-av04-avaliar-o-pet-passo-2-de-2-rf-44-45.png)

**Como** cuidador que gostou do tutor mas não do animal, **quero** dar notas distintas ao tutor e ao comportamento do pet, **para** ser justo com quem cumpriu o combinado.

```gherkin
Dado   um serviço concluído
Quando avalio tutor e pet com notas diferentes
Então  as duas avaliações ficam registradas separadamente

Dado   que avalio só o tutor
Quando envio
Então  a avaliação do pet fica em branco, sem bloquear o envio
```

### US-086 · Sinalizar problemas objetivos com o tutor

**Requisito:** [RF-45](../03-requisitos/requisitos-funcionais.md#rf-45--categorias-de-avaliação) Categorias de avaliação · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-CUI-38](../04-prototipo/wireframes/cuidador/38-av03-avaliar-o-tutor-passo-1-de-2-rf-44.png)

**Como** cuidadora que esperou três horas além do combinado, **quero** marcar categorias como “atrasou” em vez de escrever um texto longo, **para** registrar o problema de forma comparável entre atendimentos.

```gherkin
Dado   um serviço concluído com atraso na retirada
Quando avalio marcando "atrasou"
Então  a categoria fica registrada junto da avaliação

Dado   que marco a categoria "outro"
Quando tento enviar sem descrever o motivo
Então  o envio é recusado
E      sou orientado a descrever o que aconteceu
```

### US-087 · Marcar mais de um problema no mesmo atendimento

**Requisito:** [RF-45](../03-requisitos/requisitos-funcionais.md#rf-45--categorias-de-avaliação) Categorias de avaliação · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-CUI-38](../04-prototipo/wireframes/cuidador/38-av03-avaliar-o-tutor-passo-1-de-2-rf-44.png)

**Como** cuidadora que teve atraso e falta de aviso, **quero** selecionar mais de uma categoria na mesma avaliação, **para** registrar tudo que aconteceu, sem escolher só um problema.

```gherkin
Dado   um atendimento com atraso e falta de aviso
Quando marco as duas categorias
Então  ambas ficam registradas na avaliação

Dado   que não marco nenhuma categoria
Quando envio uma nota baixa
Então  sou solicitada a indicar ao menos uma categoria
```

### US-088 · Julgar se a reputação é consistente

**Requisito:** [RF-46](../03-requisitos/requisitos-funcionais.md#rf-46--reputação-do-cuidador) Reputação do cuidador · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-TUT-51](../04-prototipo/wireframes/tutor/51-b07-perfil-completo-priya-r.png)

**Como** tutora escolhendo entre dois cuidadores, **quero** ver a nota média junto com o número de avaliações, **para** saber se a nota alta vem de muitos serviços ou de um caso isolado.

```gherkin
Dado   um cuidador com quinze avaliações
Quando abro o perfil dele
Então  vejo a nota média e a quantidade que a compõe

Dado   um cuidador sem nenhuma avaliação
Quando abro o perfil dele
Então  vejo a indicação de que ele é novo na plataforma
E      não vejo nota zero
```

### US-089 · Ver como a nota evoluiu

**Requisito:** [RF-46](../03-requisitos/requisitos-funcionais.md#rf-46--reputação-do-cuidador) Reputação do cuidador · **Situação:** Ativo · **Prioridade:** Desejável · **Tamanho:** P · **Telas:** [T-TUT-54](../04-prototipo/wireframes/tutor/54-b09-todas-as-avaliacoes.png)

**Como** tutora comparando um cuidador experiente com um novo, **quero** ver se as avaliações recentes seguem o padrão das antigas, **para** perceber se a qualidade caiu ou melhorou com o tempo.

```gherkin
Dado   um cuidador com avaliações ao longo de meses
Quando abro a reputação dele
Então  vejo as avaliações em ordem cronológica

Dado   um cuidador com menos de três avaliações
Quando abro a reputação
Então  vejo o aviso de que a amostra ainda é pequena
```

### US-090 · Contar ao tutor como o pet passou

**Requisito:** [RF-47](../03-requisitos/requisitos-funcionais.md#rf-47--retorno-sobre-o-pet) Retorno sobre o pet · **Situação:** Ativo · **Prioridade:** Desejável · **Tamanho:** P · **Telas:** [T-CUI-36](../04-prototipo/wireframes/cuidador/36-ret01-enviar-retorno-sobre-o-rex.png)

**Como** cuidador que hospedou um cão ansioso, **quero** registrar um retorno sobre alimentação, comportamento e medicação, **para** tranquilizar o tutor e mostrar o cuidado que tive.

```gherkin
Dado   um serviço que acabo de encerrar
Quando registro o retorno sobre o pet e envio
Então  o tutor recebe o retorno junto com o encerramento

Dado   que escolho não enviar retorno
Quando encerro o serviço
Então  o serviço é concluído normalmente
E      o campo de retorno fica vazio, sem bloquear o encerramento
```

### US-091 · Enviar foto junto com o retorno

**Requisito:** [RF-47](../03-requisitos/requisitos-funcionais.md#rf-47--retorno-sobre-o-pet) Retorno sobre o pet · **Situação:** Ativo · **Prioridade:** Desejável · **Tamanho:** P · **Telas:** [T-CUI-36](../04-prototipo/wireframes/cuidador/36-ret01-enviar-retorno-sobre-o-rex.png)

**Como** cuidador que quer mostrar o pet bem, **quero** anexar uma foto ao retorno sobre o pet, **para** tranquilizar o tutor com evidência, não só texto.

```gherkin
Dado   que escrevo o retorno do serviço
Quando anexo uma foto do pet
Então  o tutor recebe texto e foto juntos

Dado   um arquivo que não é imagem
Quando tento anexá-lo
Então  o anexo é recusado, e o texto é mantido
```

## Acompanhamento

### US-092 · Ver meus pets e solicitações na tela inicial

**Requisito:** [RF-48](../03-requisitos/requisitos-funcionais.md#rf-48--tela-inicial-do-tutor) Tela inicial do tutor · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M · **Telas:** [T-TUT-01](../04-prototipo/wireframes/tutor/01-t01-inicio-tutor.png)

**Como** tutor com dois pedidos em aberto, **quero** ver na tela inicial meus pets e o status de cada solicitação, **para** saber de imediato o que já está confirmado e o que depende de resposta.

```gherkin
Dado   que tenho uma solicitação pendente e outra confirmada
Quando abro a tela inicial
Então  vejo as duas com seus status e datas
E      vejo meus pets cadastrados na mesma tela

Dado   que ainda não fiz nenhuma solicitação
Quando abro a tela inicial
Então  vejo a orientação para buscar um cuidador
E      não vejo uma área vazia sem explicação
```

### US-093 · Ver primeiro o que exige ação minha

**Requisito:** [RF-48](../03-requisitos/requisitos-funcionais.md#rf-48--tela-inicial-do-tutor) Tela inicial do tutor · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** M · **Telas:** [T-TUT-02](../04-prototipo/wireframes/tutor/02-t02-agenda-meus-pedidos-tutor.png)

**Como** tutor com vários serviços em andamento, **quero** que a tela inicial destaque o que depende de mim, **para** não deixar passar um aceite ou pagamento pendente.

```gherkin
Dado   um serviço aguardando meu aceite dos termos
Quando abro a tela inicial
Então  ele aparece destacado como pendência minha

Dado   nenhum item pendente
Quando abro a tela inicial
Então  vejo a lista normal, sem área de pendências
```

### US-094 · Ver minha agenda do dia

**Requisito:** [RF-49](../03-requisitos/requisitos-funcionais.md#rf-49--agenda-do-cuidador) Agenda do cuidador · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M · **Telas:** [T-CUI-01](../04-prototipo/wireframes/cuidador/01-c01-home-cuidador-agenda-de-hoje.png)

**Como** cuidadora que atende quatro animais por semana, **quero** que minha tela inicial mostre a agenda do dia, **para** não perder um horário de buscar ou entregar um pet.

```gherkin
Dado   que tenho dois serviços confirmados para hoje
Quando abro a tela inicial
Então  vejo os dois com horário, pet e tipo de serviço

Dado   um dia sem nenhum compromisso
Quando abro a agenda desse dia
Então  vejo a indicação de dia livre
E      não vejo uma tela de erro
```

### US-095 · Navegar entre os dias da agenda

**Requisito:** [RF-49](../03-requisitos/requisitos-funcionais.md#rf-49--agenda-do-cuidador) Agenda do cuidador · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** P · **Telas:** [T-CUI-02](../04-prototipo/wireframes/cuidador/02-c02-minha-agenda-mes-completo.png), [T-CUI-03](../04-prototipo/wireframes/cuidador/03-c02b-escolher-mes-e-ano.png), [T-CUI-04](../04-prototipo/wireframes/cuidador/04-c02c-outro-mes-outubro.png)

**Como** cuidadora planejando a semana, **quero** avançar e voltar entre os dias da minha agenda, **para** me organizar para os compromissos dos próximos dias.

```gherkin
Dado   a agenda do dia atual
Quando avanço para o dia seguinte
Então  vejo os compromissos daquele dia

Dado   um dia anterior já concluído
Quando o abro
Então  vejo os serviços realizados, marcados como concluídos
```

### US-096 · Não perder uma resposta importante

**Requisito:** [RF-50](../03-requisitos/requisitos-funcionais.md#rf-50--notificações) Notificações · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** M · **Telas:** [T-TUT-05](../04-prototipo/wireframes/tutor/05-t-notif-central-de-notificacoes-tutor.png), [T-CUI-09](../04-prototipo/wireframes/cuidador/09-c-notif-notificacoes-do-cuidador.png)

**Como** tutor esperando a confirmação de uma viagem, **quero** ser avisado quando o cuidador aceitar ou recusar, **para** não precisar abrir o app o tempo todo para conferir.

```gherkin
Dado   uma solicitação minha pendente
Quando o cuidador aceita
Então  recebo a notificação do aceite
E      ao tocar nela sou levado à solicitação

Dado   que desativei as notificações no aparelho
Quando o cuidador responde
Então  o aviso aparece dentro do aplicativo
E      a solicitação aparece destacada na tela inicial
```

### US-097 · Escolher sobre o que quero ser avisado

**Requisito:** [RF-50](../03-requisitos/requisitos-funcionais.md#rf-50--notificações) Notificações · **Situação:** Ativo · **Prioridade:** Desejável · **Tamanho:** M · **Telas:** [T-TUT-06](../04-prototipo/wireframes/tutor/06-t-notif-pref-preferencias-de-notificacao.png), [T-TUT-07](../04-prototipo/wireframes/tutor/07-t-notif-ess-aviso-essencial.png)

**Como** cuidador incomodado com excesso de aviso, **quero** escolher quais notificações quero receber, **para** continuar sabendo do essencial sem ser interrompido o tempo todo.

```gherkin
Dado   a configuração de notificações
Quando desativo os avisos de avaliação recebida
Então  deixo de receber esse tipo de notificação

Dado   um aceite ou recusa de solicitação
Quando ele ocorre
Então  a notificação é enviada mesmo assim, por ser essencial
```

## Conformidade

### US-126 · Denunciar uma conduta que coloca animais em risco

**Requisito:** [RF-51](../03-requisitos/requisitos-funcionais.md#rf-51--denúncia-de-usuário) Denúncia de usuário · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M · **Telas:** [T-TUT-88](../04-prototipo/wireframes/tutor/88-sec02-motivo-da-denuncia.png), [T-TUT-90](../04-prototipo/wireframes/tutor/90-sec04-denuncia-enviada-protocolo.png)

**Como** tutora que recebeu ameaças pelo chat, **quero** denunciar o usuário pelo próprio chat, informando o motivo, **para** que a plataforma avalie o caso e proteja outros tutores do bairro.

```gherkin
Dado   uma conversa com conduta inadequada
Quando denuncio o usuário informando o motivo
Então  a denúncia é registrada para análise
E      o denunciado não é notificado

Dado   que tento denunciar sem informar o motivo
Quando envio a denúncia
Então  o envio é recusado
E      sou orientada a descrever o que aconteceu
```

### US-127 · Anexar evidência à denúncia

**Requisito:** [RF-51](../03-requisitos/requisitos-funcionais.md#rf-51--denúncia-de-usuário) Denúncia de usuário · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** M · **Telas:** [T-TUT-89](../04-prototipo/wireframes/tutor/89-sec03-anexar-evidencias.png)

**Como** tutora que recebeu mensagens agressivas, **quero** anexar print ou indicar as mensagens denunciadas, **para** que a análise tenha o que examinar, e não só a minha palavra.

```gherkin
Dado   uma conversa com mensagens ofensivas
Quando denuncio indicando as mensagens
Então  elas ficam anexadas à denúncia

Dado   uma denúncia já enviada
Quando tento editá-la
Então  a edição é recusada
E      posso registrar uma nova denúncia complementar
```

### US-128 · Manter fora quem coloca animais em risco

**Requisito:** [RF-52](../03-requisitos/requisitos-funcionais.md#rf-52--bloqueio-de-usuário) Bloqueio de usuário · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M · **Telas:** [T-TUT-96](../04-prototipo/wireframes/tutor/96-blk03-conta-bloqueada.png)

**Como** responsável pela plataforma, **quero** bloquear contas com denúncias graves e impedir o retorno pelo CPF, **para** manter a comunidade segura para os animais e para os tutores.

```gherkin
Dado   um usuário com denúncia grave confirmada
Quando o bloqueio é aplicado
Então  a conta deixa de enviar mensagens e de receber solicitações

Dado   o CPF dessa conta bloqueada
Quando a pessoa tenta criar nova conta
Então  o cadastro é recusado
E      a tentativa fica registrada para consulta
```

### US-129 · Saber o que acontece com meus serviços em andamento

**Requisito:** [RF-52](../03-requisitos/requisitos-funcionais.md#rf-52--bloqueio-de-usuário) Bloqueio de usuário · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M · **Telas:** [T-TUT-94](../04-prototipo/wireframes/tutor/94-blk01-aviso-cuidador-bloqueado.png), [T-TUT-95](../04-prototipo/wireframes/tutor/95-blk02-encaminhamento-e-seguranca.png)

**Como** tutor cujo cuidador foi bloqueado, **quero** ser avisado e orientado quando a outra parte é bloqueada, **para** não descobrir na véspera que meu pet ficou sem quem cuidasse.

```gherkin
Dado   um serviço confirmado com um cuidador que é bloqueado
Quando o bloqueio é aplicado
Então  sou notificado e orientado sobre os próximos passos

Dado   um pagamento retido nesse serviço
Quando o bloqueio ocorre
Então  o valor não é repassado
E      vejo o encaminhamento previsto para o meu caso
```

### US-130 · Revelar meu endereço só a quem vai buscar meu pet

**Requisito:** [RF-53](../03-requisitos/requisitos-funcionais.md#rf-53--proteção-de-dados-sensíveis) Proteção de dados sensíveis · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M · **Telas:** [T-TUT-91](../04-prototipo/wireframes/tutor/91-sec-addr01-perfil-tutor-endereco-oculto.png), [T-TUT-92](../04-prototipo/wireframes/tutor/92-sec-addr-exc-excecao-endereco-oculto.png), [T-TUT-93](../04-prototipo/wireframes/tutor/93-sec-addr02-endereco-liberado-log.png)

**Como** tutora que mora sozinha, **quero** que meu endereço completo apareça apenas para o cuidador com serviço confirmado, **para** conversar com vários cuidadores sem entregar onde eu moro para desconhecidos.

```gherkin
Dado   um cuidador com quem apenas conversei pelo chat
Quando ele abre meu perfil
Então  ele vê somente o bairro e a distância aproximada

Dado   um cuidador com serviço confirmado comigo
Quando ele abre os dados do serviço
Então  vê o endereço completo para busca e entrega
E      esse acesso fica registrado com data e hora
```

### US-131 · Consultar quem acessou meus dados

**Requisito:** [RF-53](../03-requisitos/requisitos-funcionais.md#rf-53--proteção-de-dados-sensíveis) Proteção de dados sensíveis · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** M · **Telas:** [T-TUT-12](../04-prototipo/wireframes/tutor/12-t-acessos-quem-acessou-meu-endereco.png), [T-TUT-93](../04-prototipo/wireframes/tutor/93-sec-addr02-endereco-liberado-log.png)

**Como** tutora preocupada com privacidade, **quero** ver quem acessou meu endereço e quando, **para** confiar que meus dados não circulam além de quem cuidou do meu pet.

```gherkin
Dado   dois serviços concluídos nos últimos meses
Quando abro os acessos aos meus dados
Então  vejo quem acessou, o serviço que autorizou e a data

Dado   que nunca tive serviço confirmado
Quando abro a lista de acessos
Então  vejo que não houve nenhum acesso, sem tela de erro
```

### US-102 · Ter meus dados sensíveis protegidos

**Requisito:** [RNF-05](../03-requisitos/requisitos-nao-funcionais.md#rnf-05--privacidade-e-lgpd) Privacidade e LGPD · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M

**Como** tutor preocupado com vazamento de dados, **quero** que meus dados sensíveis fiquem criptografados e só apareçam a quem tem serviço confirmado, **para** usar a plataforma sem expor CPF e endereço a estranhos.

```gherkin
Dado   qualquer perfil da plataforma
Quando outro usuário o visualiza
Então  o CPF não aparece em nenhum campo, nem parcialmente

Dado   um serviço encerrado
Quando o cuidador consulta o histórico do atendimento
Então  o endereço exato volta a ficar oculto
E      permanecem visíveis apenas os dados do serviço prestado
```

### US-103 · Pedir a exclusão dos meus dados

**Requisito:** [RNF-05](../03-requisitos/requisitos-nao-funcionais.md#rnf-05--privacidade-e-lgpd) Privacidade e LGPD · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M

**Como** ex-usuário que saiu da plataforma, **quero** solicitar a exclusão dos meus dados pessoais, **para** exercer o direito que a LGPD me garante.

```gherkin
Dado   que solicito a exclusão dos meus dados
Quando o pedido é registrado
Então  vejo o prazo de atendimento e o que será mantido por obrigação legal

Dado   um serviço em andamento
Quando solicito a exclusão
Então  o pedido fica pendente até a conclusão do serviço
```

### US-068 · Ter meu cartão tratado com segurança

**Requisito:** [RNF-06](../03-requisitos/requisitos-nao-funcionais.md#rnf-06--segurança-de-pagamento) Segurança de pagamento · **Situação:** Fora do escopo (ADR-002) · **Prioridade:** Essencial · **Tamanho:** M

**Como** tutora que evita cadastrar cartão em app pequeno, **quero** que a plataforma não guarde os dados do meu cartão, **para** limitar o estrago caso a plataforma sofra um vazamento.

```gherkin
Dado   que cadastrei um cartão na plataforma
Quando consulto meus dados de pagamento
Então  vejo apenas bandeira e últimos dígitos

Dado   um pagamento concluído
Quando os registros do sistema são inspecionados
Então  não há número completo, CVV nem validade armazenados
E      apenas o token do provedor é encontrado
```

### US-069 · Pagar sem digitar o cartão de novo

**Requisito:** [RNF-06](../03-requisitos/requisitos-nao-funcionais.md#rnf-06--segurança-de-pagamento) Segurança de pagamento · **Situação:** Fora do escopo (ADR-002) · **Prioridade:** Importante · **Tamanho:** P

**Como** tutora que contrata todo mês, **quero** usar o cartão salvo sem redigitar os dados, **para** pagar rápido sem que o app precise guardar meu número.

```gherkin
Dado   um cartão já tokenizado
Quando escolho pagar com ele
Então  a cobrança é feita sem eu digitar os dados

Dado   um token recusado pelo provedor
Quando a cobrança falha
Então  sou orientada a cadastrar a forma novamente
```

## Pagamentos

### US-031 · Cadastrar minha forma de pagamento

**Requisito:** [RF-54](../03-requisitos/requisitos-funcionais.md#rf-54--forma-de-pagamento-do-tutor) Forma de pagamento do tutor · **Situação:** Fora do escopo (ADR-002) · **Prioridade:** Essencial · **Tamanho:** M

**Como** tutora que viaja com frequência, **quero** cadastrar meu cartão uma vez, **para** não digitar tudo de novo a cada serviço contratado.

```gherkin
Dado   que estou na área de formas de pagamento
Quando cadastro um cartão pela API de pagamento
Então  a forma fica salva, exibindo apenas bandeira e últimos dígitos
E      posso selecioná-la ao pagar um serviço

Dado   um cartão recusado pelo provedor no cadastro
Quando a validação retorna
Então  a forma não é salva
E      vejo o motivo informado pelo provedor
```

### US-032 · Trocar a forma de pagamento padrão

**Requisito:** [RF-54](../03-requisitos/requisitos-funcionais.md#rf-54--forma-de-pagamento-do-tutor) Forma de pagamento do tutor · **Situação:** Fora do escopo (ADR-002) · **Prioridade:** Importante · **Tamanho:** P

**Como** tutor com dois cartões, **quero** definir qual forma vem selecionada por padrão, **para** não errar o cartão na pressa de fechar um serviço.

```gherkin
Dado   duas formas cadastradas
Quando defino uma como preferencial
Então  ela vem selecionada nos próximos pagamentos

Dado   uma forma com pagamento em processamento
Quando tento removê-la
Então  a remoção é recusada até a conclusão
```

### US-056 · Pagar o serviço pela plataforma

**Requisito:** [RF-55](../03-requisitos/requisitos-funcionais.md#rf-55--pagamento-do-serviço) Pagamento do serviço · **Situação:** Fora do escopo (ADR-002) · **Prioridade:** Essencial · **Tamanho:** M

**Como** tutor que já foi enganado em uma negociação online, **quero** pagar pela plataforma e ter o valor retido até o serviço acontecer, **para** não perder o dinheiro se o cuidador desistir na véspera.

```gherkin
Dado   um serviço confirmado pelas duas partes
Quando efetuo o pagamento com minha forma cadastrada
Então  o pagamento é registrado como "Pago — em retenção"
E      o cuidador vê que o valor está garantido

Dado   um pagamento recusado pelo provedor
Quando a resposta retorna
Então  o serviço permanece confirmado, porém com pagamento pendente
E      vejo o motivo da recusa e posso tentar outra forma
```

### US-057 · Saber que o valor está garantido antes de receber o pet

**Requisito:** [RF-55](../03-requisitos/requisitos-funcionais.md#rf-55--pagamento-do-serviço) Pagamento do serviço · **Situação:** Fora do escopo (ADR-002) · **Prioridade:** Essencial · **Tamanho:** M

**Como** cuidadora que já ficou sem receber, **quero** ver que o tutor já pagou e o valor está retido, **para** receber o animal com a certeza de que serei paga ao final.

```gherkin
Dado   um serviço meu com pagamento em retenção
Quando abro os dados do serviço
Então  vejo o valor retido e a data prevista de liberação

Dado   um serviço confirmado sem pagamento concluído
Quando chega o dia do atendimento
Então  vejo o alerta de pagamento pendente
E      posso decidir se prossigo ou aciono o suporte
```

### US-058 · Receber o repasse ao concluir o serviço

**Requisito:** [RF-56](../03-requisitos/requisitos-funcionais.md#rf-56--repasse-ao-cuidador) Repasse ao cuidador · **Situação:** Fora do escopo (ADR-002) · **Prioridade:** Essencial · **Tamanho:** M

**Como** cuidador que não quer cobrar ninguém, **quero** que o valor retido seja repassado quando eu concluir o serviço, **para** não precisar ficar lembrando o tutor de pagar.

```gherkin
Dado   um serviço concluído sem disputa
Quando a conclusão é registrada pelas duas partes
Então  o repasse é solicitado à API de pagamento
E      vejo o valor e a previsão de recebimento

Dado   um serviço com disputa aberta pelo tutor
Quando a conclusão é registrada
Então  o repasse fica suspenso
E      vejo o motivo da suspensão e o que fazer em seguida
```

### US-059 · Entender quanto foi descontado do meu valor

**Requisito:** [RF-56](../03-requisitos/requisitos-funcionais.md#rf-56--repasse-ao-cuidador) Repasse ao cuidador · **Situação:** Fora do escopo (ADR-002) · **Prioridade:** Importante · **Tamanho:** P

**Como** cuidadora conferindo o que recebeu, **quero** ver o valor bruto, as taxas e o líquido do repasse, **para** saber exatamente quanto a plataforma reteve.

```gherkin
Dado   um repasse concluído
Quando abro o detalhe dele
Então  vejo valor bruto, taxas descontadas e valor líquido

Dado   um repasse ainda em processamento
Quando abro o detalhe
Então  vejo os valores previstos e o status atual
```

### US-060 · Acessar o comprovante da transação

**Requisito:** [RF-57](../03-requisitos/requisitos-funcionais.md#rf-57--comprovante-de-transação) Comprovante de transação · **Situação:** Fora do escopo (ADR-002) · **Prioridade:** Importante · **Tamanho:** M

**Como** tutor que precisa organizar seus gastos, **quero** acessar o comprovante de cada pagamento, **para** comprovar o que paguei se houver qualquer divergência depois.

```gherkin
Dado   um pagamento concluído
Quando abro o comprovante do serviço
Então  vejo serviço, período, valor, taxas e identificador da transação

Dado   um pagamento ainda em processamento
Quando tento abrir o comprovante
Então  vejo que ele ficará disponível após a confirmação do provedor
```

### US-061 · Compartilhar o comprovante

**Requisito:** [RF-57](../03-requisitos/requisitos-funcionais.md#rf-57--comprovante-de-transação) Comprovante de transação · **Situação:** Fora do escopo (ADR-002) · **Prioridade:** Desejável · **Tamanho:** P

**Como** tutor que divide o custo com a família, **quero** enviar o comprovante para fora do aplicativo, **para** acertar as contas com quem dividiu a despesa.

```gherkin
Dado   um comprovante disponível
Quando escolho compartilhá-lo
Então  o arquivo é gerado com os dados da transação

Dado   um pagamento estornado
Quando abro o comprovante
Então  ele aparece marcado como estornado
```

### US-062 · Receber o estorno do serviço cancelado

**Requisito:** [RF-58](../03-requisitos/requisitos-funcionais.md#rf-58--estorno) Estorno · **Situação:** Fora do escopo (ADR-002) · **Prioridade:** Essencial · **Tamanho:** M

**Como** tutora cujo cuidador desistiu na véspera, **quero** ter o valor estornado quando o serviço é cancelado, **para** não ficar no prejuízo por uma desistência que não foi minha.

```gherkin
Dado   um serviço pago e cancelado antes da execução
Quando o cancelamento é registrado
Então  o estorno é solicitado à API de pagamento
E      acompanho o status do estorno na tela do serviço

Dado   um serviço já concluído
Quando tento solicitar estorno pelo mesmo caminho
Então  a solicitação é recusada
E      sou orientada a abrir uma disputa sobre o serviço
```

### US-063 · Acompanhar até o dinheiro voltar

**Requisito:** [RF-58](../03-requisitos/requisitos-funcionais.md#rf-58--estorno) Estorno · **Situação:** Fora do escopo (ADR-002) · **Prioridade:** Importante · **Tamanho:** P

**Como** tutora que teve o serviço cancelado, **quero** acompanhar o status do estorno até a conclusão, **para** saber quando o valor volta, sem ficar ligando para o banco.

```gherkin
Dado   um estorno solicitado
Quando abro o serviço cancelado
Então  vejo o status e a previsão informada pelo provedor

Dado   um estorno recusado pelo provedor
Quando o status é atualizado
Então  vejo o motivo e o caminho para abrir uma disputa
```

### US-064 · Cobrar por um dano causado durante a hospedagem

**Requisito:** [RF-59](../03-requisitos/requisitos-funcionais.md#rf-59--cobrança-extra) Cobrança extra · **Situação:** Fora do escopo (ADR-002) · **Prioridade:** Importante · **Tamanho:** M

**Como** cuidadora cujo sofá foi danificado pelo animal, **quero** registrar uma cobrança extra com descrição e valor, **para** ser ressarcida com respaldo do termo aceito, em vez de discutir por mensagem.

```gherkin
Dado   um serviço concluído com dano registrado
Quando lanço a cobrança extra com descrição e valor
Então  o tutor recebe a solicitação para aceitar ou recusar

Dado   que o tutor recusa a cobrança extra
Quando a recusa é registrada
Então  a cobrança não é processada
E      uma disputa é aberta para análise
```

### US-065 · Contestar uma cobrança que considero indevida

**Requisito:** [RF-59](../03-requisitos/requisitos-funcionais.md#rf-59--cobrança-extra) Cobrança extra · **Situação:** Fora do escopo (ADR-002) · **Prioridade:** Essencial · **Tamanho:** M

**Como** tutor cobrado por um dano que não reconhece, **quero** recusar a cobrança extra explicando o motivo, **para** não pagar por algo que meu pet não causou.

```gherkin
Dado   uma cobrança extra recebida
Quando a recuso informando o motivo
Então  ela não é processada
E      uma disputa é aberta com o meu relato

Dado   que aceito a cobrança extra
Quando confirmo
Então  o valor entra na liquidação do serviço
```

### US-066 · Consultar meu histórico financeiro

**Requisito:** [RF-60](../03-requisitos/requisitos-funcionais.md#rf-60--histórico-financeiro) Histórico financeiro · **Situação:** Fora do escopo (ADR-002) · **Prioridade:** Importante · **Tamanho:** M

**Como** cuidadora que usa a renda para complementar o orçamento, **quero** consultar meus recebimentos por período, **para** saber quanto entrou sem anotar em caderno.

```gherkin
Dado   que recebi três repasses neste mês
Quando filtro o histórico pelo mês atual
Então  vejo os três com valor, taxa descontada e data

Dado   um período sem nenhuma movimentação
Quando aplico o filtro
Então  vejo a indicação de que não houve movimentação no período
E      não vejo uma tela de erro
```

### US-067 · Exportar meu histórico financeiro

**Requisito:** [RF-60](../03-requisitos/requisitos-funcionais.md#rf-60--histórico-financeiro) Histórico financeiro · **Situação:** Fora do escopo (ADR-002) · **Prioridade:** Desejável · **Tamanho:** P

**Como** cuidadora que declara a renda, **quero** exportar meus recebimentos do período, **para** organizar minha declaração sem recopiar tudo à mão.

```gherkin
Dado   um período com movimentações
Quando exporto o histórico
Então  o arquivo traz data, serviço, valor bruto, taxa e líquido

Dado   um período sem movimentação
Quando tento exportar
Então  sou avisada de que não há dados no período
```

### US-033 · Cadastrar meus dados de recebimento

**Requisito:** [RF-61](../03-requisitos/requisitos-funcionais.md#rf-61--dados-de-recebimento) Dados de recebimento · **Situação:** Fora do escopo (ADR-002) · **Prioridade:** Essencial · **Tamanho:** M

**Como** cuidador que começou a atender esta semana, **quero** informar minha chave Pix para recebimento, **para** receber o valor dos serviços sem depender de combinar transferência com cada tutor.

```gherkin
Dado   que informo minha chave Pix na área de recebimento
Quando os dados são validados pelo provedor
Então  meu cadastro de recebimento fica ativo
E      passo a poder ter solicitações confirmadas

Dado   que ainda não cadastrei dados de recebimento
Quando um tutor tenta confirmar um serviço comigo
Então  a confirmação é bloqueada
E      vejo o aviso do que preciso cadastrar
```

### US-034 · Corrigir meus dados de recebimento

**Requisito:** [RF-61](../03-requisitos/requisitos-funcionais.md#rf-61--dados-de-recebimento) Dados de recebimento · **Situação:** Fora do escopo (ADR-002) · **Prioridade:** Essencial · **Tamanho:** M

**Como** cuidador que trocou de banco, **quero** atualizar minha chave de recebimento, **para** continuar recebendo sem perder os serviços já agendados.

```gherkin
Dado   que atualizo minha chave de recebimento
Quando os novos dados são validados
Então  os próximos repasses usam a chave nova

Dado   um repasse que falhou por dado inválido
Quando corrijo os dados
Então  posso solicitar nova tentativa do repasse
```

## Experiência

### US-098 · Usar a plataforma pelo celular

**Requisito:** [RNF-01](../03-requisitos/requisitos-nao-funcionais.md#rnf-01--usabilidade-mobile-first) Usabilidade mobile-first · **Situação:** Ativo · **Prioridade:** Essencial · **Tamanho:** M

**Como** tutora que descobriu a viagem em cima da hora, **quero** usar a plataforma pelo celular sem cortes nem rolagem lateral, **para** resolver o cuidado do meu pet de onde eu estiver.

```gherkin
Dado   um celular com tela de 360px de largura
Quando abro a busca de cuidadores
Então  todo o conteúdo cabe na largura, sem rolagem horizontal
E      consigo tocar nos botões sem ampliar a tela

Dado   uma conexão instável
Quando a lista está carregando
Então  vejo o indicador de carregamento
E      não vejo uma tela em branco sem explicação
```

### US-099 · Usar o app com uma mão só

**Requisito:** [RNF-01](../03-requisitos/requisitos-nao-funcionais.md#rnf-01--usabilidade-mobile-first) Usabilidade mobile-first · **Situação:** Ativo · **Prioridade:** Importante · **Tamanho:** M

**Como** tutora segurando a coleira do cão, **quero** alcançar as ações principais sem as duas mãos, **para** conseguir usar o app na rua, com o animal junto.

```gherkin
Dado   qualquer tela principal em um celular
Quando ela é exibida
Então  as ações principais ficam ao alcance do polegar

Dado   uma tela com formulário longo
Quando o teclado abre
Então  o campo em edição continua visível
```

### US-100 · Ler as telas com contraste adequado

**Requisito:** [RNF-02](../03-requisitos/requisitos-nao-funcionais.md#rnf-02--identidade-visual) Identidade visual · **Situação:** Ativo · **Prioridade:** Desejável · **Tamanho:** P

**Como** tutor que usa o celular na rua, **quero** que os textos tenham contraste suficiente com o fundo, **para** conseguir ler o horário do serviço sem procurar sombra.

```gherkin
Dado   qualquer tela principal do sistema
Quando o contraste entre texto e fundo é medido
Então  o resultado é de no mínimo 4,5:1

Dado   um elemento apenas decorativo
Quando ele não transmite informação
Então  ele não precisa atender ao contraste mínimo
```

### US-101 · Reconhecer a plataforma pela aparência

**Requisito:** [RNF-02](../03-requisitos/requisitos-nao-funcionais.md#rnf-02--identidade-visual) Identidade visual · **Situação:** Ativo · **Prioridade:** Desejável · **Tamanho:** P

**Como** tutor que usa vários apps parecidos, **quero** que todas as telas sigam a mesma identidade, **para** não ficar em dúvida se ainda estou no app certo.

```gherkin
Dado   a navegação entre telas do sistema
Quando percorro cadastro, busca e chat
Então  a paleta e a tipografia se mantêm

Dado   uma tela de erro ou de estado vazio
Quando ela é exibida
Então  segue a mesma identidade das demais
```
