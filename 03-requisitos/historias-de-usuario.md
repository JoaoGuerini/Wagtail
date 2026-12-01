# Histórias de Usuário — Wagtail (Petsitter de Bairro)

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · 2026/2.

Este documento reúne as histórias de usuário ativas e representativas do backlog consolidado do **Wagtail** (mais de 100 histórias ativas após a remoção do épico de pagamentos no app), com critérios de aceitação no formato **Dado / Quando / Então** e vínculo com requisitos, casos de uso e telas do Figma (`ML3 - FLUXO - SD`).

---

## 1. Conta, Acesso e LGPD (`RF-01` a `RF-09`, `RF-50`, `RF-53`)

### US-001 — Criar conta com CPF
* **Requisitos:** `RF-01`, `RF-07`, `RN-01` · **Telas:** `A01`–`A08`
* **História:** Como **visitante**, quero **me cadastrar com nome, contato, CPF válido e senha**, para **acessar a plataforma com segurança**.
* **Critério de aceitação:** Dado um CPF válido não cadastrado e não presente em `banned_cpfs`, quando concluo o cadastro e aceito os termos de uso vigentes, então minha conta é criada com CPF criptografado (`cpf_hash` único) e aceite imutável registrado em `user_term_acceptances`.

### US-002 — Escolher e alternar papéis na mesma conta
* **Requisitos:** `RF-02`, `RN-02`, `RNF-02` · **Telas:** `A04`, `T_CONTA`, `C04`
* **História:** Como **usuário**, quero **habilitar os papéis de Tutor e Cuidador na mesma conta e alternar entre eles**, para **contratar ou prestar serviços sem precisar de duas contas**.
* **Critério de aceitação:** Dado que ativei o papel `caregiver` em `user_roles`, quando alterno o papel ativo (`users.active_role`), então a interface muda entre o tema roxo (Tutor) e verde (Cuidador) mantendo os fluxos separados.

### US-097 — Proteção a notificações essenciais
* **Requisitos:** `RF-50`, `RN-08` · **Telas:** `T_NOTIF_PREF`, `T_NOTIF_ESS`
* **História:** Como **usuário**, quero **ajustar minhas preferências de notificação opcional**, sabendo que **alertas essenciais de segurança e status não podem ser desativados**.
* **Critério de aceitação:** Dado um tipo de notificação marcado com `is_essential = 1`, quando tento desativá-lo nas preferências, então o sistema bloqueia a alteração (garantida por `trg_guard_essential_notifications_*`) e exibe aviso explicativo.

### US-126 a US-131 — Denúncia, bloqueio e auditoria de acesso a endereço
* **Requisitos:** `RF-51`, `RF-52`, `RF-53`, `RN-09`, `RNF-05` · **Telas:** `SEC01`–`SEC04`, `SEC_ADDR01`–`SEC_ADDR02`, `T_ACESSOS`, `BLK01`–`BLK05`
* **História:** Como **usuário**, quero **denunciar condutas graves com evidências, bloquear usuários indesejados e consultar quem acessou meu endereço completo**, para **ter segurança e transparência sobre meus dados**.
* **Critério de aceitação:** Dado um serviço confirmado em que o cuidador visualiza meu endereço, quando consulto a tela de acessos (`T_ACESSOS`), então visualizo o registro imutável gravado em `address_access_logs`.

---

## 2. Meus Pets (`RF-14` a `RF-19` · `UC01`)

### US-071 — Cadastrar pet com saúde e temperamento
* **Requisitos:** `RF-14` · **Caso de uso:** `UC01` · **Telas:** `P03`–`P10`
* **História:** Como **tutor**, quero **registrar meu pet em passos guiados informando espécie, porte, temperamento, alergias e medicações**, para **encontrar cuidadores compatíveis**.
* **Critério de aceitação:** Dado que preenchi os 7 passos da ficha do pet e confirmei na revisão (`P09`), quando salvo o cadastro, então o pet é persistido em `pets`, `pet_temperaments`, `pet_allergies` e `pet_medications` e exibido na grade **Meus Pets** (`P01`).

### US-074 / US-075 — Editar ficha do pet com aviso no chat
* **Requisitos:** `RF-17` · **Caso de uso:** `UC01` · **Telas:** `P11`, `P11_REV`, `P12`, `P12_CHAT`
* **História:** Como **tutor**, quero **atualizar alergias ou medicações do meu pet**, para **manter os cuidados atualizados**.
* **Critério de aceitação:** Dado que meu pet participa de um serviço ativo, quando edito sua ficha, então o sistema envia um aviso automático no chat informando a atualização ao cuidador.

### US-078 / US-079 — Remover pet ou declarar memorial
* **Requisitos:** `RF-18`, `RF-19` · **Caso de uso:** `UC01` · **Telas:** `P13`–`P17`
* **História:** Como **tutor**, quero **remover um pet sem serviços ativos ou declarar seu falecimento em modo memorial**, para **manter minha lista organizada sem perder histórico**.
* **Critério de aceitação:** Dado um pet vinculado a serviço `pending`, `accepted`, `confirmed` ou `in_progress`, quando tento removê-lo, então a exclusão é bloqueada até a conclusão ou cancelamento do serviço.

---

## 3. Busca Geolocalizada e Oferta do Cuidador (`RF-10`, `RF-11`, `RF-20` a `RF-34`, `RF-49` · `UC02`, `UC05`)

### US-132 / US-133 — Buscar sem liberar GPS
* **Requisitos:** `RF-10`, `RF-11`, `RNF-03` · **Caso de uso:** `UC02` · **Telas:** `B02`, `B02b`, `B02c`
* **História:** Como **tutor**, quero **buscar cuidadores mesmo sem conceder permissão de GPS**, para **encontrar opções próximas usando meu endereço de referência**.
* **Critério de aceitação:** Dado que nego a permissão de localização no aparelho, quando realizo uma busca, então o sistema aplica fallback automático para o endereço cadastrado em `user_addresses` e indica visualmente qual referência está ativa.

### US-023 / US-124 / US-125 — Filtrar por compatibilidade e criar alerta de busca
* **Requisitos:** `RF-20` a `RF-24`, `RF-29` · **Caso de uso:** `UC02` · **Telas:** `B03`–`B09`, `B_EMPTY`
* **História:** Como **tutor**, quero **visualizar apenas cuidadores compatíveis com meu pet ordenados por distância, nota, preço de referência e selo**, para **escolher com confiança**.
* **Critério de aceitação:** Dado que nenhum cuidador compatível atende no raio selecionado (`B_EMPTY`), quando opto por ampliar o raio ou criar alerta, então o sistema grava o alerta em `search_alerts`.

### US-015 a US-036 / US-094 — Configurar oferta, agenda, filtros e selo profissional
* **Requisitos:** `RF-25` a `RF-34`, `RF-49`, `RN-06` · **Caso de uso:** `UC05` · **Telas:** `C01`–`C04`, `CO01`–`CO07`, `SELO01`–`SELO06`
* **História:** Como **cuidador**, quero **definir preços de referência, agenda semanal, bloqueios pontuais, espécies/portes aceitos e solicitar selo profissional**, para **receber apenas solicitações compatíveis com minha rotina**.
* **Critério de aceitação:** Dado que enviei comprovação em `badge_requests` e ela foi analisada pela equipe (`staff_users`), quando aprovada, o selo é exibido no meu perfil público e na busca; quando recusada, visualizo o motivo detalhado (`SELO_MOTIVO`).

---

## 4. Chat, Solicitação, Termos, Retorno e Avaliação (`RF-35` a `RF-47` · `UC03`, `UC04`, `UC06`, `UC07`, `UC08`)

### US-039 / US-042 / US-043 — Conversar no chat e solicitar serviço
* **Requisitos:** `RF-35`, `RF-36`, `RN-03`, `RN-10` · **Caso de uso:** `UC03` · **Telas:** `CH01`–`CH03`, `REQ01`, `REQ03`, `REQ04`
* **História:** Como **tutor**, quero **conversar pelo chat interno e enviar uma solicitação formal revisando pet, datas, busca/entrega e valor de referência**, para **contratar sem expor meu telefone pessoal**.
* **Critério de aceitação:** Dado que o pet atende aos filtros do cuidador, quando confirmo a solicitação, então o pedido é criado como `pending` com snapshot JSON em `service_pets.pet_snapshot`, registro inicial em `service_status_history` e aviso de pagamento combinado no chat.

### US-046 / US-047 — Bloqueio de pet incompatível
* **Requisitos:** `RF-38`, `RN-04` · **Caso de uso:** `UC03` · **Telas:** `REQ02`, `REQ02b`
* **História:** Como **tutor**, quero **saber exatamente qual restrição impede meu pedido quando meu pet não é aceito pelo cuidador**, para **não contratar serviço inadequado**.
* **Critério de aceitação:** Dado que o cuidador não aceita pets medicados ou o porte do meu pet, quando tento solicitar, então o envio é bloqueado com explicação da restrição e registro em `compat_block_attempts`.

### US-050 / US-051 — Ler e aceitar termos de responsabilidade
* **Requisitos:** `RF-40` a `RF-42`, `RN-05` · **Caso de uso:** `UC08` · **Telas:** `SV04t`–`SV08t`, `SV05c`–`SV08c`, `TERM_FULL`
* **História:** Como **tutor ou cuidador**, quero **ler integralmente o termo de serviço antes de aceitá-lo e consultá-lo após a confirmação**, para **ter segurança jurídica sobre o atendimento**.
* **Critério de aceitação:** Dado um pedido `accepted`, quando concluo a leitura até o fim (`read_completed_at`) e confirmo o aceite, então o registro imutável é salvo em `service_term_acceptances`; ao completar ambos os lados, o serviço passa para `confirmed` e orienta combinar o pagamento diretamente no chat.

### US-044 / US-045 — Aceitar, recusar e enviar retorno sobre o pet
* **Requisitos:** `RF-37`, `RF-47` · **Caso de uso:** `UC06` · **Telas:** `SV01c`, `SV02c`, `RET01`
* **História:** Como **cuidador**, quero **aceitar ou recusar solicitações com motivo e enviar um relatório com foto sobre o pet durante o atendimento**, para **manter o tutor informado**.
* **Critério de aceitação:** Dado um serviço `in_progress`, quando envio o formulário de retorno (`RET01`), então o relatório é salvo em `service_pet_reports` com alimentação, comportamento, medicação e foto.

### US-052 / US-053 — Avaliação mútua com categorias
* **Requisitos:** `RF-43` a `RF-46`, `RN-07` · **Casos de uso:** `UC04`, `UC07` · **Telas:** `AV01`–`AV05`
* **História:** Como **tutor**, quero **avaliar o cuidador ao fim do serviço**; como **cuidador**, quero **avaliar o tutor e cada pet atendido com nota de 1 a 5 e categorias específicas**.
* **Critério de aceitação:** Dado um serviço `completed`, quando o cuidador seleciona uma tag do escopo `tutor_issue` com `requires_text = 1`, então o sistema exige texto explicativo (`free_text`) antes de concluir a gravação (garantido por `trg_check_tutor_review_tag`).

## Veja também

* [Backlog Priorizado](backlog.md)
* [Requisitos Funcionais](requisitos-funcionais.md)
* [Matriz de Rastreabilidade](../07-rastreabilidade/matriz.md)
