import json, sys, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from domain import AREAS, TABLE_DESC

schema = json.load(open(sys.argv[1], encoding="utf-8"))
out_path = sys.argv[2]
T = {t["name"]: t for t in schema["tables"]}
TRIG = schema["triggers"]

WORDS = {
    "name": "Nome", "email": "E-mail", "phone": "Telefone", "status": "Situação do registro",
    "created_at": "Data e hora de criação do registro", "updated_at": "Data e hora da última alteração",
    "deleted_at": "Data e hora da exclusão lógica (nulo = ativo)", "description": "Descrição",
    "position": "Ordem de exibição na lista", "sort_order": "Ordem de exibição", "active": "Indica se está ativo",
    "is_active": "Indica se está ativo", "code": "Código interno único", "name_pt": "Nome exibido em português",
    "label_pt": "Rótulo exibido em português", "comment": "Comentário livre", "rating": "Nota de 1 a 5",
    "reason": "Motivo", "photo_url": "Endereço (URL) da foto", "ip_address": "Endereço IP de origem",
    "latitude": "Latitude", "longitude": "Longitude", "body": "Texto do conteúdo", "title": "Título",
    "kind": "Tipo do registro", "payload": "Dados complementares em JSON", "file_key": "Chave do arquivo no armazenamento",
    "mime_type": "Tipo do arquivo (PDF, JPEG ou PNG)", "size_bytes": "Tamanho do arquivo em bytes",
    "password_hash": "Hash da senha", "cpf_encrypted": "CPF criptografado", "cpf_hash": "Hash do CPF, usado para impedir duplicidade e banimento",
    "cpf_last_digits": "Últimos dígitos do CPF, para exibição", "role": "Papel", "token": "Token do aparelho",
    "platform": "Sistema do aparelho", "enabled": "Indica se está ligado", "value": "Valor numérico do parâmetro",
    "unit": "Unidade do valor", "key": "Nome do parâmetro", "size": "Porte do animal",
    "weekday": "Dia da semana (1 = domingo ... 7 = sábado)", "start_time": "Horário de início", "end_time": "Horário de término",
    "starts_at": "Início do período", "ends_at": "Fim do período", "start_at": "Início do serviço", "end_at": "Fim do serviço",
    "price_cents": "Preço em centavos", "price_unit": "Unidade de cobrança (hora ou diária)", "granularity": "Granularidade da agenda (hora, dia ou semana)",
    "about": "Texto de apresentação do cuidador", "breed": "Raça", "birth_date": "Data de nascimento",
    "temperament": "Temperamento", "protocol": "Número de protocolo exibido ao usuário", "statement": "Relato inicial",
    "channel": "Canal de envio", "destination": "E-mail ou telefone de destino", "code_hash": "Hash do código enviado",
    "attempts": "Tentativas de validação", "purpose": "Finalidade do código", "scope": "Escopo de uso do marcador",
    "requires_text": "Exige texto livre quando escolhido", "type_code": "Tipo de notificação", "is_essential": "Notificação essencial (não pode ser desligada)",
    "party": "Parte que aceitou (tutor ou cuidador)", "version_label": "Identificação da versão", "is_current": "Versão vigente",
    "neighborhood": "Bairro", "city": "Cidade", "state": "UF", "radius_km": "Raio da busca em km",
    "accepted_at": "Data e hora do aceite", "accepts_medicated_pets": "Aceita pets que tomam medicação",
    "accessed_at": "Data e hora em que o endereço foi visto", "applied_at": "Data e hora em que o bloqueio foi aplicado",
    "attempted_at": "Data e hora da tentativa", "avatar_key": "Avatar ilustrado escolhido no lugar da foto",
    "behavior_notes": "Observações sobre o comportamento do pet", "body_encrypted": "Texto da mensagem (criptografado)",
    "cancellation_origin": "Quem cancelou (tutor, cuidador ou plataforma)", "cancellation_reason": "Motivo do cancelamento em texto livre",
    "cancellation_reason_code": "Motivo do cancelamento (lista fechada)", "cancelled_at": "Data e hora do cancelamento",
    "caregiver_completed_at": "Quando o cuidador marcou o serviço como concluído", "client_message_id": "Identificador gerado no aparelho, evita mensagem duplicada no reenvio",
    "complement_encrypted": "Complemento (criptografado)", "completed_at": "Data e hora da conclusão",
    "confirmed_at": "Data e hora da confirmação (após os dois aceites do termo)", "consumed_at": "Quando o código foi usado",
    "contact_attempted": "E-mail ou telefone usado na tentativa", "daily_start_time": "Horário diário de início (passeio ou visita)",
    "deceased_at": "Data do óbito declarado (perfil arquivado, RF19)", "decided_at": "Data e hora da decisão",
    "decision_detail": "Detalhe da decisão para o cuidador", "decision_due_at": "Prazo para a equipe decidir",
    "decision_summary": "Resumo da decisão", "default_granularity": "Granularidade padrão da agenda",
    "default_search_radius_km": "Raio padrão de busca em km (passos de 0,5)", "delivered_at": "Quando a mensagem foi entregue",
    "device_label": "Nome do aparelho", "document_filename": "Nome original do arquivo enviado",
    "document_key": "Chave do documento no armazenamento", "due_at": "Prazo para concluir o pedido",
    "duration_minutes": "Duração em minutos (passeio ou visita)", "email_verified_at": "Quando o e-mail foi confirmado",
    "experience_description": "Experiência do cuidador com a espécie", "expires_at": "Data e hora de expiração",
    "feeding_notes": "Observações sobre a alimentação", "free_text": "Texto livre (obrigatório no marcador \"Outro\")",
    "from_status": "Status anterior", "handled_at": "Quando a equipe tratou a denúncia",
    "identity_verified_at": "Quando a identidade do cuidador foi verificada", "is_birth_date_estimated": "Data de nascimento estimada (pet adotado)",
    "is_reference": "Endereço usado como referência de localização", "last_active_at": "Último acesso",
    "last_message_at": "Data da última mensagem (atualizada por trigger)", "last_seen_at": "Último uso registrado",
    "lift_reason": "Motivo da liberação", "lifted_at": "Quando o bloqueio foi retirado",
    "location_label": "Local aproximado da sessão", "max_simultaneous_pets": "Máximo de pets ao mesmo tempo",
    "medication_notes": "Observações sobre a medicação", "min_units": "Quantidade mínima de unidades por pedido",
    "notified_at": "Quando o tutor foi avisado", "number_encrypted": "Número (criptografado)",
    "offers_pickup_delivery": "Oferece busca e entrega do pet", "onboarding_completed": "Concluiu as telas de boas-vindas",
    "opened_at": "Data e hora de abertura", "origin": "Origem da disputa", "password_changed_at": "Última troca de senha",
    "pause_ends_at": "Fim da pausa do perfil (perfil oculto até esta data)", "pet_received_at": "Quando o cuidador recebeu o pet",
    "pet_returned_at": "Quando o pet foi devolvido", "pet_snapshot": "Cópia dos dados do pet no momento do pedido (JSON)",
    "phone_verified_at": "Quando o telefone foi confirmado", "pickup_mode": "Quem leva o pet (cuidador busca ou tutor entrega)",
    "postal_code_encrypted": "CEP (criptografado)", "published_at": "Data de publicação", "push_sent_at": "Quando o push foi enviado",
    "read_at": "Quando foi lida", "read_completed_at": "Quando a pessoa terminou de rolar o texto do termo",
    "refresh_token_hash": "Hash do token de renovação da sessão", "refusal_note": "Observação da recusa",
    "refusal_reason_code": "Motivo da recusa (lista fechada)", "refused_at": "Data e hora da recusa",
    "request_origin": "Quem iniciou o pedido (tutor ou cuidador)", "requested_at": "Data e hora do pedido",
    "resolution_notes": "Anotações da decisão", "resolved_at": "Data e hora da decisão", "restrictions": "Filtros que barraram o pedido (JSON)",
    "retained_note": "Dados que precisaram ser mantidos e por quê", "review_started_at": "Quando a análise começou",
    "revoked_at": "Quando a sessão foi encerrada", "sent_at": "Data e hora do envio", "street_encrypted": "Rua (criptografada)",
    "submitted_at": "Data e hora do envio", "to_status": "Novo status", "total_amount_cents": "Valor total combinado, em centavos",
    "tutor_completed_at": "Quando o tutor confirmou a conclusão", "unit_price_cents": "Preço da unidade em centavos",
    "units": "Quantidade de unidades (horas ou diárias)", "user_agent": "Navegador ou app usado",
}

def col_desc(t, c, fkmap):
    n = c["name"]
    if n in fkmap:
        ref = fkmap[n]
        return f"Referência a `{ref}`"
    if n == "id":
        return "Identificador único (UUID)" if c["type"].startswith("CHAR") else "Identificador único (autoincremento)"
    if n in WORDS:
        return WORDS[n]
    if n.endswith("_encrypted"):
        return n[:-10].replace("_", " ").capitalize() + " (criptografado)"
    if n.endswith("_hash"):
        return "Hash de " + n[:-5].replace("_", " ")
    if n.endswith("_cents"):
        return n[:-6].replace("_", " ").capitalize() + " em centavos"
    if n.endswith("_at"):
        return "Data e hora: " + n[:-3].replace("_", " ")
    if n.endswith("_notes"):
        return "Observações: " + n[:-6].replace("_", " ")
    if n.startswith(("is_", "accepts_", "offers_")) or c["type"].startswith("TINYINT(1)"):
        return "Indicador (sim/não): " + n.replace("_", " ")
    return n.replace("_", " ").capitalize()

def key_of(t, n, fkmap):
    k = []
    if n in t["pk"]: k.append("PK")
    if n in fkmap: k.append("FK")
    if any(u == [n] for u in t["uniques"]): k.append("UK")
    elif any(n in u for u in t["uniques"]): k.append("UK*")
    return ", ".join(k) or "—"

def fmt_type(s):
    return s.replace("TINYINT(1)", "BOOLEAN (TINYINT(1))")

L = []
L.append("# Dicionário de dados\n")
L.append("Fábrica de Software I · Milestone 3 (Final) · Banco de dados\n")
L.append("Banco: `petssiter` (MySQL 8.0+, InnoDB, `utf8mb4`). Versão do modelo: **v5**.  ")
L.append("Script de criação: [schema.sql](schema.sql)\n")
nt = len(T); nc = sum(len(t["columns"]) for t in T.values()); nf = sum(len(t["fks"]) for t in T.values())
L.append(f"**Resumo:** {nt} tabelas · {nc} colunas · {nf} chaves estrangeiras · {len(TRIG)} triggers.\n")
L.append("**Legenda**\n")
L.append("* **Nulo:** \"Não\" = `NOT NULL`; \"Sim\" = aceita `NULL`.")
L.append("* **Padrão:** valor `DEFAULT` do SQL. \"—\" = sem valor padrão.")
L.append("* **Chave:** PK = chave primária; FK = chave estrangeira; UK = valor único (`UNIQUE`); UK* = faz parte de um `UNIQUE` composto.")
L.append("* Os identificadores são UUID (`CHAR(36)`, gerados com `uuid()`), exceto nas tabelas de catálogo, que usam `SMALLINT` autoincremento.")
L.append("* Dados sensíveis (CPF, endereço exato, texto do chat) ficam em colunas `*_encrypted` (RNF-05 / LGPD).\n")
L.append("As tabelas estão agrupadas por área do sistema.\n")
L.append("## Sumário\n")
for _, title, tabs in AREAS:
    L.append(f"* **{title}**: " + ", ".join(f"[{x}](#{x})" for x in tabs))
L.append("* [Triggers](#triggers)\n")

for _, title, tabs in AREAS:
    L.append(f"## {title}\n")
    for tn in tabs:
        t = T[tn]
        fkmap = {}
        for f in t["fks"]:
            for c, rc in zip(f["cols"], f["refcols"]):
                fkmap.setdefault(c, f"{f['ref']}.{rc}")
        L.append(f"### {tn}\n")
        L.append(TABLE_DESC[tn] + "\n")
        L.append("| Coluna | Tipo | Nulo | Padrão | Chave | Descrição |")
        L.append("|:---|:---|:---:|:---|:---:|:---|")
        for c in t["columns"]:
            d = c["default"] or "—"
            d = d.replace("(uuid())", "uuid()").replace("'", "")
            if "ON UPDATE" in c["extra"]:
                d += " (atualiza sozinho)"
            L.append(f"| `{c['name']}` | {fmt_type(c['type'])} | {'Sim' if c['null'] else 'Não'} | {d} | {key_of(t, c['name'], fkmap)} | {col_desc(t, c, fkmap)} |")
        extras = []
        if len(t["pk"]) > 1:
            extras.append(f"Chave primária composta: ({', '.join(t['pk'])}).")
        for u in t["uniques"]:
            if len(u) > 1:
                extras.append(f"Único composto: ({', '.join(u)}).")
        for k in t["keys"]:
            extras.append(f"Índice `{k[0]}` ({', '.join(k[1:])}).")
        for f in t["fks"]:
            rule = f["rule"].replace("ON DELETE ", "") or "RESTRICT (padrão)"
            extras.append(f"FK ({', '.join(f['cols'])}) → `{f['ref']}` ({', '.join(f['refcols'])}), ao excluir: {rule}.")
        tg = [g for g in TRIG if g["table"] == tn]
        for g in tg:
            extras.append(f"Trigger `{g['name']}` ({g['timing']} {g['event']}).")
        if extras:
            L.append("")
            L.extend("* " + e for e in extras)
        L.append("")

L.append("## Triggers\n")
L.append("Regras que o banco garante sozinho, mesmo se a aplicação falhar.\n")
L.append("| Trigger | Quando | Tabela | O que faz |")
L.append("|:---|:---|:---|:---|")
for g in TRIG:
    what = g["messages"][0] if g["messages"] else (
        "Atualiza `conversations.last_message_at` com a data da nova mensagem." if g["table"] == "messages"
        else "Grava a mudança de status em `service_status_history`.")
    if g["messages"]:
        what = "Bloqueia a operação: \"" + what + "\""
    L.append(f"| `{g['name']}` | {g['timing']} {g['event']} | `{g['table']}` | {what} |")
L.append("")
open(out_path, "w", encoding="utf-8").write("\n".join(L))
print("ok", len(L), "linhas")
