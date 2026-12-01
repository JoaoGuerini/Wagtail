import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))

g = open('gen_dict.py', encoding='utf-8').read()
a = '''        for f in t["fks"]:
            rule = f["rule"]'''
b = '''        for k in t["keys"]:
            extras.append(f"Índice `{k[0]}` ({', '.join(k[1:])}).")
        for f in t["fks"]:
            rule = f["rule"]'''
assert a in g
g = g.replace(a, b)
open('gen_dict.py', 'w', encoding='utf-8').write(g)

IDX = [
    ("services", "tutor_id, status, start_at", "Tela inicial do tutor: solicitações por status e data (RF-48)"),
    ("services", "caregiver_id, status, start_at", "Agenda do cuidador por dia (RF-49)"),
    ("services", "status, expires_at", "Achar pedidos pendentes que passaram do prazo e marcar como expirados"),
    ("service_status_history", "service_id, created_at", "Linha do tempo de um serviço"),
    ("messages", "conversation_id, sent_at", "Histórico do chat em ordem de envio (RF-35)"),
    ("notifications", "user_id, created_at", "Lista de notificações do usuário, das mais novas para as antigas (RF-50)"),
    ("notifications", "user_id, read_at", "Contador de notificações não lidas"),
    ("caregiver_unavailability", "caregiver_id, starts_at, ends_at", "Conferir se o cuidador está livre no período buscado (RF-20)"),
    ("caregiver_weekly_availability", "caregiver_id, weekday", "Disponibilidade do cuidador em cada dia da semana (RF-26)"),
    ("user_addresses", "latitude, longitude", "Busca de cuidadores por raio (RF-21, RNF-03)"),
    ("user_addresses", "user_id, deleted_at", "Endereço atual do usuário, sem os excluídos"),
    ("pets", "tutor_id, deleted_at", "Meus pets, sem os removidos (RF-15)"),
    ("caregiver_reviews", "caregiver_id, created_at, rating", "Nota média e evolução da reputação do cuidador (RF-46, US-089)"),
    ("tutor_reviews", "tutor_id, created_at, rating", "Reputação do tutor vista pelos cuidadores (RN11)"),
    ("pet_reviews", "caregiver_id, created_at", "Avaliações de pets feitas por um cuidador"),
    ("badge_requests", "caregiver_id, status", "Pedido de selo em análise de um cuidador (RF-28)"),
    ("badge_requests", "status, submitted_at", "Fila de análise de selos da equipe, por ordem de envio"),
    ("reports", "reported_id, status", "Denúncias que procedem contra um usuário, para a política de banimento (RN05)"),
    ("reports", "status, created_at", "Fila de denúncias da equipe, por ordem de chegada"),
    ("account_blocks", "user_id, lifted_at", "Saber se o usuário tem bloqueio ativo (RF-52)"),
    ("disputes", "service_id, status", "Disputa aberta de um serviço"),
    ("address_access_logs", "owner_id, accessed_at", "\"Quem acessou meus dados\", em ordem de data (US-131)"),
    ("data_deletion_requests", "status, due_at", "Pedidos de exclusão de dados pendentes, por prazo (LGPD)"),
    ("user_sessions", "user_id, revoked_at, expires_at", "Sessões ativas, para sair de todos os aparelhos (US-010)"),
    ("verification_codes", "user_id, purpose, consumed_at", "Código de verificação ainda válido para a finalidade"),
    ("search_alerts", "species_id, cancelled_at, notified_at", "Alertas de busca ainda pendentes de aviso, por espécie"),
]
rows = "\n".join(f"| `{t}` | ({c}) | {u} |" for t, c, u in IDX)
sec = f'''## Índices de performance

Além das chaves primárias, das chaves únicas e dos índices que o MySQL cria para cada chave estrangeira, o banco v5 tem **{len(IDX)} índices compostos** para as consultas mais frequentes das telas. A coluna de filtro vem primeiro, e a de data ou ordenação vem por último, para a consulta aproveitar o índice também no `ORDER BY`.

| TABELA | ÍNDICE (COLUNAS) | CONSULTA QUE ATENDE |
|:---|:---|:---|
{rows}

Índices únicos que também protegem regras de negócio:

* `messages (conversation_id, sender_id, client_message_id)`: impede mensagem duplicada quando o aparelho reenvia (RNF-04).
* `conversations (tutor_id, caregiver_id)`: uma conversa por par tutor–cuidador.
* `service_term_acceptances (service_id, party)`: um aceite do termo por parte em cada serviço (RN02).
* `caregiver_reviews (service_id)`, `tutor_reviews (service_id)` e `pet_reviews (service_id, pet_id)`: uma avaliação por serviço (e por pet).
* `users (cpf_hash)`: um cadastro por CPF (RN08).

Os índices `caregiver_profiles (user_id, role)` e `users (id, active_role)` sustentam as chaves estrangeiras compostas que garantem o papel do usuário.

**Pendente (card DI-005):** os ajustes P-01 a P-06 e os tempos medidos antes e depois (em ms) estão no arquivo `alteracoes-banco-v3-performance.md`, que ainda não está no repositório. Ficam para decidir: guardar o UUID como `BINARY(16)` em vez de `CHAR(36)` e manter a nota média do cuidador já calculada em uma coluna (`rating_avg`).

'''
p = open('projeto_tpl.md', encoding='utf-8').read()
anchor = '[ [INÍCIO](#projeto-de-software) ]\n\n\n# Diagrama de Estados'
assert anchor in p
p = p.replace(anchor, sec + anchor)
p = p.replace('  * [TRIGGERS](#triggers)\n', '  * [TRIGGERS](#triggers)\n  * [ÍNDICES DE PERFORMANCE](#índices-de-performance)\n')
open('projeto_tpl.md', 'w', encoding='utf-8').write(p)
print(len(IDX))
