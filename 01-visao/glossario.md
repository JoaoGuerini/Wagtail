# Glossário do Domínio — Wagtail (Petsitter de Bairro)

Termos oficiais de negócio, interface e modelagem utilizados nos requisitos, protótipo (`ML3 - FLUXO - SD`), diagramas UML e esquema de banco de dados ([schema.sql](../06-banco-de-dados/schema.sql)).

| Termo | Definição no projeto Wagtail | Referência no protótipo / banco |
|---|---|---|
| **Aceite Bilateral de Termos** | Confirmação obrigatória e sequencial da leitura integral do termo de responsabilidade tanto pelo tutor quanto pelo cuidador antes de o serviço passar para `confirmed`. | Telas `SV04t`–`SV07t`, `SV05c`–`SV07c` · `service_term_acceptances` |
| **Avaliação Mútua** | Processo pós-conclusão em que o tutor avalia o cuidador (`caregiver_reviews`) e o cuidador avalia o tutor (`tutor_reviews`) e cada pet atendido (`pet_reviews`), com notas de 1 a 5 e marcadores por escopo. | Telas `AV01`–`AV05` · `review_tags`, `*_reviews` |
| **Bloqueio de Incompatibilidade** | Impedimento automático de envio de solicitação quando o pet viola espécie, porte, medicação ou capacidade máxima configurados pelo cuidador. | Tela `REQ02` · `compat_block_attempts` |
| **Chat Interno** | Canal de mensagens de texto criptografadas e fotos dentro da plataforma, usado para negociação, envio formal de solicitação e acerto direto do pagamento sem expor telefone pessoal. | Telas `CH01`–`CH03`, `CH_C01` · `conversations`, `messages` |
| **CPF Banido** | CPF bloqueado permanentemente por violação grave de conduta; impede novo cadastro e registra novas tentativas de uso. | Tela `BLK05` · `banned_cpfs`, `banned_cpf_attempts` |
| **Cuidador** | Usuário com papel `caregiver` habilitado (identidade visual verde `#1F3029`), responsável por configurar oferta, agenda, filtros de aceite e executar serviços de cuidado animal. | Fluxo `07` e `08` · `user_roles`, `caregiver_profiles` |
| **Disputa** | Contestação formal aberta em relação a um serviço, conduzida com histórico de entradas pela equipe interna (`staff_users`). | `disputes`, `dispute_entries` |
| **Endereço de Referência** | Endereço cadastrado pelo usuário com latitude/longitude usado como fallback na busca geolocalizada quando o GPS está negado ou indisponível. | Tela `B02b`, `T_END` · `user_addresses` |
| **Equipe Interna (Staff)** | Analistas, suporte e administradores da plataforma que aprovam/recusam selos profissionais, moderam denúncias, aplicam bloqueios e mediam disputas. | `staff_users`, `badge_requests`, `reports`, `account_blocks` |
| **Granularidade da Agenda** | Unidade mínima configurada pelo cuidador para cobrança e agendamento de cada serviço (`hour`, `day` ou `week`) e quantidade mínima de unidades. | Tela `CO03` · `caregiver_profiles`, `caregiver_services` |
| **Log Imutável de Endereço** | Registro permanente (sem `UPDATE` ou `DELETE`) de cada visualização do endereço completo após a confirmação do serviço, atendendo à LGPD. | Tela `T_ACESSOS`, `SEC_ADDR02` · `address_access_logs` |
| **Memorial do Pet** | Estado preservado após declaração de óbito (`deceased_at`), mantendo o histórico de serviços e avaliações sem permitir novas contratações com o pet. | Tela `P17` · `pets.deceased_at` |
| **Notificação Essencial** | Alerta crítico de segurança ou mudança de status (`is_essential = 1`) que não pode ser desativado pelo usuário nas preferências. | Tela `T_NOTIF_ESS` · `notification_types`, `notification_preferences` |
| **Pagamento Combinado no Chat** | Regra de negócio vigente (`RN-03`): o Wagtail exibe apenas o valor de referência estimado e não processa transações financeiras; o acerto é feito diretamente no chat entre tutor e cuidador. | Telas `REQ03`, `SV08t`, `SV08c` · `services.total_amount_cents` |
| **Papel Ativo (`active_role`)** | Contexto atual (`tutor` ou `caregiver`) selecionado por um usuário que possui ambos os papéis habilitados na mesma conta, alterando tema de cores e menus. | `users.active_role`, `user_roles` |
| **Pet** | Animal doméstico cadastrado pelo tutor em fluxo guiado de 7 passos com espécie, porte, temperamento, alergias e medicações. | Telas `P01`–`P17` · `pets`, `species`, `pet_*` |
| **Retorno sobre o Pet** | Relatório estruturado enviado pelo cuidador durante ou ao final do serviço contendo observações de alimentação, comportamento, medicação e foto. | Tela `RET01` · `service_pet_reports` |
| **Selo Profissional** | Distintivo de confiança exibido no perfil e na busca do cuidador após envio de comprovação e aprovação pela equipe interna (`badge_requests.status = 'approved'`). | Telas `SELO01`–`SELO06`, `B07b` · `badge_requests` |
| **Serviço** | Contratação formal de cuidado animal (hospedagem, passeio ou visita, com opção de busca/entrega) vinculada a uma conversa e regida por máquina de estados (`pending` até `completed`). | Telas `SV01*`–`SV21*` · `services`, `service_types` |
| **Snapshot do Pet** | Cópia JSON imutável dos dados de saúde, temperamento e identificação do pet gravada no momento da solicitação do serviço (`service_pets.pet_snapshot`). | `service_pets.pet_snapshot` |
| **Termo de Responsabilidade** | Documento versionado por seções (`terms_versions`, `terms_sections`), do tipo `terms_of_use` (cadastro) ou `service` (contratação), cujo aceite é juridicamente imutável. | `terms_versions`, `user_term_acceptances`, `service_term_acceptances` |
| **Tutor** | Usuário com papel `tutor` habilitado (identidade visual roxa `#3C0576`), responsável por cadastrar pets, buscar cuidadores, solicitar serviços e avaliar o atendimento. | Fluxos `02`–`06` · `user_roles`, `pets` |
| **Valor de Referência** | Preço em centavos configurado pelo cuidador por modalidade e unidade (`price_cents` / `price_unit`) usado apenas para estimativa na busca e no resumo da solicitação. | Tela `CO01` · `caregiver_services`, `services` |

## Veja também

* [RFP](rfp.md)
* [Requisitos Funcionais](../03-requisitos/requisitos-funcionais.md)
* [Dicionário de Dados](../06-banco-de-dados/dicionario-de-dados.md)
