# Guia de uso

Fábrica de Software I · Milestone 3 (Final) · Protótipo

Fluxos principais do Wagtail narrados em passos, com as telas do protótipo. Base: caminho feliz do fluxo padrão no Figma.

## Tutor: do cadastro à avaliação

1. Abra o Wagtail, veja as boas-vindas e escolha **Sou tutor**. ([T-PUB-01](wireframes/pub/01-boas-vindas.png), [T-PUB-02](wireframes/pub/02-escolha-do-perfil.png))
2. Crie a conta com nome, telefone, senha e CPF, e confirme o tipo de conta. ([T-PUB-03](wireframes/pub/03-criar-conta-dados.png), [T-PUB-04](wireframes/pub/04-criar-conta-cpf.png), [T-PUB-05](wireframes/pub/05-tipo-de-conta.png), [T-PUB-06](wireframes/pub/06-conta-criada.png))
3. Cadastre o primeiro pet: foto, nome, espécie, porte, idade, temperamento, alergias e medicações. Sem pet não dá para buscar. ([T-TUT-05](wireframes/tutor/05-meus-pets.png), [T-TUT-06](wireframes/tutor/06-cadastrar-pet.png), [T-TUT-07](wireframes/tutor/07-ficha-do-pet.png))
4. No início, toque em buscar e defina o período (de/até). ([T-TUT-01](wireframes/tutor/01-inicio-do-tutor.png), [T-TUT-02](wireframes/tutor/02-definir-periodo.png))
5. Veja os cuidadores compatíveis por perto, com distância, preço, nota e selo, e abra o perfil completo. ([T-TUT-03](wireframes/tutor/03-cuidadores-por-perto.png), [T-TUT-04](wireframes/tutor/04-perfil-do-cuidador.png))
6. Converse pelo chat para combinar os detalhes (o telefone pessoal não aparece). ([T-TUT-09](wireframes/tutor/09-chat.png))
7. Monte a solicitação (tipo de serviço, período, pets e quem leva o pet), revise o resumo e envie. Se algum pet não for compatível, o envio é barrado com o motivo. ([T-TUT-10](wireframes/tutor/10-montar-solicitacao.png), [T-TUT-11](wireframes/tutor/11-revisar-solicitacao.png))
8. Quando o cuidador aceitar, leia o termo de serviço até o fim e aceite. O serviço fica confirmado depois do aceite das duas partes. ([T-TUT-13](wireframes/tutor/13-ler-termos.png), [T-TUT-14](wireframes/tutor/14-servico-confirmado.png))
9. Combine o pagamento direto com o cuidador pelo chat. O Wagtail não processa pagamentos ([ADR-002](../adr/ADR-002-pagamento-fora-da-plataforma.md)).
10. Depois do serviço concluído, avalie o cuidador com nota de 1 a 5, marcadores e comentário opcional. ([T-TUT-15](wireframes/tutor/15-avaliar-cuidador.png))

**Outros caminhos do tutor**

* Entrar com telefone ou e-mail; recuperar a senha. ([T-PUB-07](wireframes/pub/07-entrar.png), [T-PUB-08](wireframes/pub/08-esqueci-a-senha.png), [T-PUB-09](wireframes/pub/09-nova-senha.png))
* Cancelar um pedido ainda não confirmado, informando o motivo. ([T-TUT-12](wireframes/tutor/12-cancelar-pedido.png))
* Declarar o óbito de um pet: o perfil é arquivado e sai das buscas. ([T-TUT-08](wireframes/tutor/08-declarar-obito.png))
* Denunciar um usuário pelo chat ou pelo perfil. ([T-TUT-16](wireframes/tutor/16-denunciar-usuario.png))
* Cadastro recusado quando o CPF está impedido. ([T-PUB-10](wireframes/pub/10-cpf-impedido.png))

## Cuidador: da configuração à avaliação

1. Crie a conta escolhendo **Sou cuidador**. ([T-PUB-02](wireframes/pub/02-escolha-do-perfil.png), [T-PUB-05](wireframes/pub/05-tipo-de-conta.png))
2. Configure o perfil de oferta: preços por serviço, espécies que atende e filtros de aceite (porte, medicação, número de animais). ([T-CUI-03](wireframes/cuidador/03-meus-precos.png), [T-CUI-04](wireframes/cuidador/04-especies-que-atendo.png), [T-CUI-05](wireframes/cuidador/05-filtros-de-aceite.png))
3. Publique a agenda da semana. ([T-CUI-02](wireframes/cuidador/02-agenda-da-semana.png))
4. Acompanhe a agenda de hoje no início; os pedidos novos chegam por notificação e pelo chat. ([T-CUI-01](wireframes/cuidador/01-inicio-agenda-de-hoje.png))
5. Abra o pedido recebido, confira pets, período e valor, e aceite. Para recusar, escolha o motivo. ([T-CUI-07](wireframes/cuidador/07-pedido-recebido.png), [T-CUI-08](wireframes/cuidador/08-recusar-com-motivo.png))
6. Leia e aceite o termo de serviço, como o tutor. O serviço fica confirmado com os dois aceites.
7. Receba o pet, realize o serviço e devolva. Se quiser, envie o retorno sobre alimentação, comportamento e medicação (RF-47; sem tela exportada).
8. Avalie o tutor e cada pet. Para a categoria "Outro", descreva o problema. ([T-CUI-09](wireframes/cuidador/09-avaliar-tutor-e-pet.png))

**Outros caminhos do cuidador**

* Pausar o perfil até uma data, para sumir da busca. ([T-CUI-06](wireframes/cuidador/06-pausar-perfil.png))
* Pedir o selo de profissional anexando o comprovante (RF-28; tela planejada TP-021 no Figma).
