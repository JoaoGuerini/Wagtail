# Jornadas dos Usuários — Wagtail (Petsitter de Bairro)

As jornadas detalham as etapas percorridas por **Tutor** e **Cuidador** no fluxo principal do **Wagtail** (`ML3 - FLUXO - SD`), destacando pontos de fricção e respostas da plataforma.

## Jornada do Tutor

* **Objetivo:** Encontrar um cuidador próximo e compatível com o pet, combinar o atendimento com respaldo de termos e acompanhar o cuidado até a avaliação.
* **Etapas:**
  1. **Entrada e conta:** Boas-vindas (3 telas), escolha do papel Tutor, cadastro com CPF e aceite dos termos de uso (`user_term_acceptances`).
  2. **Ficha do pet:** Cadastro guiado em 7 passos (foto, nome, idade/espécie, raça/porte, temperamento, alergias e medicações) exibido em **Meus Pets**.
  3. **Busca geolocalizada:** Escolha de modalidade (passeio, visita ou hospedagem), período e localização/raio; visualização de cuidadores ordenados por distância com nota, preço de referência e selo.
  4. **Chat e solicitação:** Conversa interna sem expor telefone pessoal, envio de pedido formal com validação automática de compatibilidade (`RF-38`) e revisão antes de confirmar.
  5. **Termos e confirmação:** Leitura integral e aceite do termo de responsabilidade pelos dois lados; liberação do serviço como `confirmed` e combinação do pagamento diretamente no chat (fora do app).
  6. **Execução e pós-serviço:** Acompanhamento durante o atendimento (`in_progress`), recebimento do retorno sobre o pet (`RF-47`), confirmação de conclusão e avaliação do cuidador (`RF-43`).

## Jornada do Cuidador

* **Objetivo:** Configurar a oferta com autonomia, receber pedidos compatíveis e construir reputação verificada no bairro.
* **Etapas:**
  1. **Entrada e oferta:** Cadastro com CPF e ativação do papel Cuidador (identidade visual verde), definição de serviços/preços (`RF-25`), espécies (`RF-31`), filtros de aceite (`RF-27`), agenda semanal (`RF-26`) e granularidade/bloqueios (`RF-32`).
  2. **Selo profissional:** Envio opcional de documento comprobatório e acompanhamento do status de análise (`RF-28`, `badge_requests`).
  3. **Gestão de pedidos:** Recebimento de notificações e visualização na Home/Agenda (`RF-49`), com opção de aceitar ou recusar informando motivo (`RF-37`).
  4. **Termos e atendimento:** Aceite do termo de responsabilidade, consulta auditada do endereço (`RF-53`), combinação do pagamento direto no chat, recebimento do pet e envio do retorno estruturado (`RF-47`).
  5. **Conclusão e avaliação mútua:** Confirmação do término e avaliação em dois passos: primeiro o tutor (`RF-44`), depois cada pet atendido (`RF-44`, `RF-45`).
