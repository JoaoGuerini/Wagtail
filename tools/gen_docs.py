"""Gera os documentos Markdown e CSV de docs/ a partir de wdata.py, gitlab.json e schema.json.

Uso (de dentro de tools/):  python -I gen_docs.py ../docs
Os SVG ficam com diagrams.py (UML e modelo lógico) e gen_figs.py (demais figuras).
"""
import os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wdata as w
import gen_metrics as gm
from docs_common import *
from docs_uc import UC_SPECS, UC_OLD_TO_NEW, PAY_NOTE
from telas_ml3 import SEM_RF_MOTIVO, TP_TELAS, TP_SITUACAO
import docs_design as DD
from docs_text import GLOSSARIO, ADRS, OCL_RULES, SWEBOK

OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..", "docs"))
S = os.path.dirname(os.path.abspath(__file__))
WRITTEN = []


def wr(rel, text):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8", newline="\n").write(text.rstrip("\n") + "\n")
    WRITTEN.append(rel)


REQS = w.REQS
RF = [c for c in sorted(REQS, key=w.rnum) if c.startswith("RF-")]
RNF = [c for c in sorted(REQS, key=w.rnum) if c.startswith("RNF-")]
USS = w.USS
US = {u["code"]: u for u in USS}
TEL = {t[0]: t for t in w.TELAS}
M1 = gm.rows_for(lambda i: i["milestone"] == "Milestone 1")
S1 = gm.stats(M1)
S2, S3 = gm.S2, gm.S3


STATUS_CICLOS = [
    ("badge_requests", "Cuidador envia o comprovante (`under_review`); a equipe aprova (`approved`, o selo passa a aparecer) ou recusa (`rejected`, com `decision_detail`)."),
    ("reports", "Usuário registra a denúncia (`under_review`); a equipe acolhe (`upheld`, podendo gerar `account_blocks` e `banned_cpfs`) ou arquiva (`dismissed`)."),
    ("disputes", "Contestação aberta (`open`), em análise pela equipe (`under_review`) e encerrada por decisão ou acordo (`resolved_for_*`, `settled`) ou cancelada. Sem RF nem tela no fluxo final (lacuna L-06)."),
    ("users", "Conta criada (`active`), bloqueada pela moderação (`blocked`, via `account_blocks`) ou encerrada por exclusão LGPD (`deleted`, via `data_deletion_requests`)."),
    ("data_deletion_requests", "Pedido de exclusão aberto (`pending`), concluído depois do tratamento (`completed`) ou cancelado pelo usuário (`cancelled`)."),
]


def status_enum(table):
    t = next(x for x in w.SCHEMA["tables"] if x["name"] == table)
    col = next(c for c in t["columns"] if c["name"] == "status")
    return re.findall(r"'([^']+)'", col["type"])


def origem(rf):
    return "GitLab (Milestone 2)" if rf in ORIGEM_GITLAB else "PM Canvas (Milestone 1)"


def label(req, prefix):
    return next((l.split("::")[1] for l in req["labels"] if l.startswith(prefix + "::")), "—")


def ucs_of_req(code):
    return [u[0] for u in w.UCS if code in u[3]]


def link_uc(uc, base=""):
    return f"[{uc}]({base}05-modelagem/casos-de-uso.md#{anchor(uc + ' · ' + uc_name(uc))})"


def link_us(code, base=""):
    u = US[code]
    return f"[{code}]({base}03-requisitos/historias-de-usuario.md#{anchor(code + ' · ' + u['title'])})"


def link_rf(code, base=""):
    f = "requisitos-funcionais.md" if code.startswith("RF-") else "requisitos-nao-funcionais.md"
    return f"[{code}]({base}03-requisitos/{f}#{anchor(code + ' · ' + REQS[code]['name'])})"


def link_tela(t, base=""):
    return f"[{t}]({base}04-prototipo/wireframes/{TEL[t][1]})"


def dias(x):
    return "—" if x is None else f"{x:.1f}".replace(".", ",")


# ====================================================================== docs/README.md
def readme():
    L = [head("Documentação do Wagtail · Petsitter de Bairro", "Milestone 3 (Final)", "Índice da documentação")]
    L.append("Plataforma que liga tutores de pets a cuidadores do bairro: hospedagem, passeio e busca/entrega, com chat, "
             "termo de serviço aceito pelos dois lados e avaliação nos dois sentidos.\n")
    L.append(f"**Equipe:** {', '.join(n for n, _, _ in TEAM)} · **Cliente:** Matheus · **Curso:** Fábrica de Software I, IFRO Campus Vilhena, 2026/2\n")
    L.append(f"**Links:** [Protótipo no Figma]({FIGMA}) · [PM Canvas]({CANVAS}) · [Board Kanban no GitLab]({BOARD})\n")
    L.append("## Como esta pasta está organizada\n")
    L.append(table(["Pasta", "Conteúdo", "Milestone"], [
        ["[01-visao](01-visao/README.md)", "Visão do produto, pedido do cliente (RFP), PM Canvas e glossário", "M1"],
        ["[02-processo](02-processo/README.md)", "Kanban, fluxo do processo, processo atual (BPMN as-is) e métricas", "M1 a M3"],
        ["[03-requisitos](03-requisitos/README.md)", "Requisitos funcionais e não funcionais, regras de negócio, histórias de usuário e backlog", "M1"],
        ["[04-prototipo](04-prototipo/README.md)", "Wireframes, site map, modelos IFML e guia de uso", "M2"],
        ["[05-modelagem](05-modelagem/README.md)", "Diagramas UML, especificação dos casos de uso e restrições OCL", "M3"],
        ["[06-banco-de-dados](06-banco-de-dados/README.md)", "Script MySQL, dicionário de dados, modelos conceitual e lógico", "M3"],
        ["[07-rastreabilidade](07-rastreabilidade/README.md)", "Matriz RF → UC → US → tabelas → telas → diagramas, lacunas e malha", "M3"],
        ["[08-qualidade](08-qualidade/README.md)", "Monitorias e retrospectivas", "M1 a M3"],
        ["[09-entregas](09-entregas/README.md)", "Checklist e situação de cada milestone", "M1 a M3"],
        ["[adr](adr/README.md)", "Registros de decisão (banco e produto)", "M2 e M3"],
        ["[templates](templates/README.md)", "Modelos de issue e de documento", "—"],
    ]))
    L.append("\nTambém nesta pasta: [CHANGELOG.md](CHANGELOG.md) (histórico das versões) e [CONTRIBUTING.md](CONTRIBUTING.md) (como contribuir).\n")
    L.append("## Atores\n")
    L.append(table(["ID", "Ator", "No banco", "Descrição"], [[a[0], f"**{a[1]}**", f"`{a[2]}`" if a[2] != "—" else "—", a[3] + "."] for a in w.ACTORS]))
    L.append("\n## Catálogo de casos de uso\n")
    L.append("UC-01 a UC-08 vêm do PM Canvas, UC-09 a UC-11 são de pagamento (fora do banco v5, pendência P1) e UC-12 a UC-17 "
             "foram acrescentados na Milestone 3 para cobrir requisitos que não tinham caso de uso. A especificação de cada um está em "
             "[05-modelagem/casos-de-uso.md](05-modelagem/casos-de-uso.md).\n")
    L.append(table(["ID", "Caso de uso", "Atores", "Requisitos", "Origem"],
                   [[link_uc(u[0]), u[1], actor_names(u[2]), rfs_of_range(u[3]), u[4]] for u in w.UCS]))
    L.append("\n## Convenções de IDs\n")
    L.append("Os mesmos IDs aparecem em todos os documentos, no board e no Figma.\n")
    L.append(table(["Prefixo", "O que identifica", "Exemplo", "Onde está a lista"], [
        ["ACT-NN", "Ator", "ACT-01 Tutor", "[Atores](#atores)"],
        ["UC-NN", "Caso de uso", "UC-03 Solicitar serviço via chat", "[05-modelagem/casos-de-uso.md](05-modelagem/casos-de-uso.md)"],
        ["RF-NN", "Requisito funcional", "RF-36 Envio da solicitação", "[03-requisitos/requisitos-funcionais.md](03-requisitos/requisitos-funcionais.md)"],
        ["RNF-NN", "Requisito não funcional", "RNF-05 Privacidade e LGPD", "[03-requisitos/requisitos-nao-funcionais.md](03-requisitos/requisitos-nao-funcionais.md)"],
        ["RNNN", "Regra de negócio (numeração do PM Canvas, sem hífen)", "RN04 Restrição de capacidade e saúde", "[03-requisitos/requisitos-funcionais.md](03-requisitos/requisitos-funcionais.md#regras-de-negócio)"],
        ["US-NNN", "História de usuário (duas por requisito)", "US-042", "[03-requisitos/historias-de-usuario.md](03-requisitos/historias-de-usuario.md)"],
        ["T-PUB-NN, T-TUT-NN, T-CUI-NN", "Tela da página ML3 - FLUXO - SD do Figma (público, tutor, cuidador), com o código do Figma ao lado", f"{w.TELA_DO_CODIGO['REQ01'][0]} · REQ01 Solicitar serviço", "[04-prototipo/wireframes](04-prototipo/wireframes/README.md)"],
        ["PT-NN, TP-NNN", "Fluxo e tela de protótipo planejados na M2 (cards do board)", "PT-06, TP-026", "[04-prototipo/README.md](04-prototipo/README.md)"],
        ["DC-NN, DI-NNN", "Card guarda-chuva e item de trabalho da M3", "DC-01, DI-005", "[03-requisitos/backlog.md](03-requisitos/backlog.md)"],
        ["ADR-NNN", "Registro de decisão", "ADR-002 Pagamento fora da plataforma", "[adr](adr/README.md)"],
        ["P1 a P5", "Pendência de consistência entre requisitos e banco", "P1 Pagamento", "[07-rastreabilidade/lacunas.md](07-rastreabilidade/lacunas.md)"],
        ["L-NN", "Lacuna de rastreabilidade", "L-01", "[07-rastreabilidade/lacunas.md](07-rastreabilidade/lacunas.md)"],
    ]))
    L.append("\nCada documento abre com o título e a linha \"Fábrica de Software I · Milestone · assunto\".\n")
    L.append("## Divergências conhecidas\n")
    L.append("Pontos em que as fontes do projeto não batem. Estão registrados para decisão do grupo, sem correção silenciosa.\n")
    L.append(table(["Divergência", "Situação", "Detalhes"], [
        [f"Documentação montada com 35 telas de páginas antigas do Figma; a fonte atual é a página ML3 - FLUXO - SD ({len(w.TELAS)} telas, sem pagamento)", "Corrigido em 01/12/2026", "[conferencia-ml3.md](04-prototipo/conferencia-ml3.md)"],
        ["RF-54 a RF-61 e RNF-06 (pagamento) ainda constam como ativos no board e no PM Canvas; banco e protótipo final já não têm pagamento", "Pendência P1, ADR-002", "[lacunas.md](07-rastreabilidade/lacunas.md)"],
        ["Contas separadas (RN07 antiga) ou uma conta por CPF com dois papéis", "Decidido: uma conta por CPF (ADR-001, P2 encerrada); texto da tela A04 corrigido no Figma", "[lacunas.md](07-rastreabilidade/lacunas.md)"],
        ["Rótulos de RF das seções 02 e 04 da página ML3 - FLUXO - SD não batem com as telas", "Corrigido no Figma em 01/12/2026", "[conferencia-ml3.md](04-prototipo/conferencia-ml3.md)"],
        ["Numeração antiga dos casos de uso (UC01 a UC21) nos rascunhos da M3", "Diagramas refeitos com UC-01 a UC-17", "[divergencias-m2.md](05-modelagem/ocl/divergencias-m2.md)"],
        ["Cards DC-01 e DI-001 a DI-004 citam o banco v2 (63 tabelas, 116 FKs, 23 triggers); o repositório tem a v5 (54, 99, 21)", "Contagens da v5 valem; os 21 triggers e os 26 índices da v5 consolidam DI-004 e DI-005 (L-08 encerrada); arquivos das versões v2 e v3 não estão no repositório", "[divergencias-m2.md](05-modelagem/ocl/divergencias-m2.md)"],
        ["Métricas da M2: painel do FSLab (lead time de 10,7 dias) e export das issues (cards criados e fechados em lote em 12 e 13/10)", "As duas leituras estão registradas", "[metricas](02-processo/metricas/README.md)"],
        ["RF-43 aparece duas vezes no PM Canvas", "Pendência P5", "[lacunas.md](07-rastreabilidade/lacunas.md)"],
        ["O export JSON das issues (`tools/gitlab.json`) não traz DC-02 e DI-006 a DI-010, que aparecem no catálogo dos painéis; DI-015 não existe e DI-019 (nota do cliente) foi removido", "Incluídos no backlog, sem datas (fora das métricas)", "[backlog.md](03-requisitos/backlog.md#cards-da-milestone-3)"],
        ["Dados de exemplo das telas: o tutor do Rex aparece como João Pedro (C03, CH_C01) e como Carlos (RET01, C01); o perfil da Marina Rocha mostra \"São Paulo, SP\", mas o projeto é de Vilhena", "Corrigido no Figma em 01/12/2026", "[conferencia-ml3.md](04-prototipo/conferencia-ml3.md)"],
        ["Rascunho dos cards DI-012 e DI-019 citava \"Daniele\" como cliente; o cliente é o Matheus", "Corrigir no card", "[backlog.md](03-requisitos/backlog.md#cards-da-milestone-3)"],
        ["O board é lido desde 22/06/2026 (criação do projeto no GitLab); as aulas e o PM Canvas começam em 21/07/2026", "As duas datas estão registradas", "[metricas](02-processo/metricas/README.md)"],
        ["Nome do integrante aparece como \"Erick\" nos materiais da M1 e como \"Erik Vinicius\" no Figma e no GitLab (`erik-beatto`)", "A documentação usa Erik Vinícius", "[09-entregas](09-entregas/README.md)"],
    ]))
    L.append("\n## Como os arquivos são gerados\n")
    L.append("Tabelas, matrizes e diagramas saem dos scripts de [`tools/`](../tools/README.md), a partir do export do board "
             "(`gitlab.json`) e do script do banco (`schema.json`). Para refazer tudo: `cd tools && sh build_docs.sh`.")
    wr("README.md", "\n".join(L))


def changelog():
    L = [head("Histórico de versões", "Milestone 3 (Final)", "CHANGELOG"),
         "Mudanças relevantes da documentação e dos artefatos, da mais nova para a mais antiga.\n"]
    L.append("## 2026-12-01 · Correções no Figma (ML3 - FLUXO - SD)\n")
    L += ["* Tela A04 fala em dois papéis na mesma conta; rótulos de RF das seções 02 e 04 corrigidos; tutor do Rex é Carlos em todas as telas; Marina Rocha e o endereço de referência em Vilhena (RO).",
          "* As capturas em `04-prototipo/wireframes/` são de antes dessas correções; exportar de novo as telas A04, B02, B02b, B02c, B06, B07b, B_EMPTY, C03 e CH_C01 quando possível.\n"]
    L.append("## 2026-12-01 · Decisões finais da revisão da Milestone 3\n")
    L += ["* P2 encerrada: vale uma conta por CPF com os dois papéis (ADR-001). RN07, RF-02, US-003 e US-004 reescritos com a troca de papel na mesma conta.",
          "* P3 encerrada: a taxa de busca e entrega entra no total do serviço, sem coluna nova (RF-34).",
          "* L-06 e L-10 encerradas: `disputes`, `dispute_entries` e outras tabelas sem RF ficam como suporte operacional (UC-17, SUP01); `pet_review_tags` ligada ao RF-45.",
          "* L-08 encerrada: triggers e índices da v5 consolidam DI-004 e DI-005, sem benchmark medido.\n"]
    L.append("## 2026-12-01 · Ajustes da revisão da PR da Milestone 3\n")
    L += ["* RF-34 passa para o épico Negociação e para o UC-08, com texto sem cobrança na plataforma; RNF-05 sem menção a dados financeiros nem ao RNF-06.",
          "* Casos de uso de pagamento (UC-09 a UC-11) saem dos diagramas; `casos-de-uso-pagamento.svg` removido. Mapeamentos das 31 telas de pagamento removidos de `telas_ml3.py`.",
          "* Guia de uso alinhado à conta única por CPF (ADR-001) e sem \"repasse\" no título do cuidador; sequência de criar conta termina na tela A08; estado `confirmed → cancelled` sem política inexistente.",
          "* PM Canvas (`.md` e `.svg`) com RNF-01 a RNF-05 ativos. Registro de verificações das monitorias, diagrama de classes para impressão e ciclos de status de outras 5 entidades trazidos da `_v01_guerini`.",
          "* Removidos `PROXIMOS-PASSOS.md` (notas internas) e o `LICENSE` vazio.\n"]
    L.append("## 2026-12-01 · Conteúdo da branch _v01_guerini incorporado\n")
    L += ["* Design Thinking: personas, mapas de empatia, mapa de experiência e jornadas, com as telas do protótipo final.",
          "* Características dos requisitos (IEEE 830), catálogo dos cards TP-001 a TP-080 ligados às telas finais e cards DC-02 e DI-006 a DI-010 no backlog.",
          "* Métricas apresentadas nos slides da M1 e da M2, IFML e site map da M2 exportados do Figma e versão interativa do PM Canvas.",
          "* RF-54 a RF-61, RNF-06 e as histórias deles marcados como fora do escopo (ADR-002); RF-34 marcado como adaptado.\n"]
    L.append("## 2026-12-01 · Protótipo conferido com a página ML3 - FLUXO - SD\n")
    L += [f"* As {len(w.TELAS)} telas da página ML3 - FLUXO - SD (fluxo final, sem pagamento) substituem as 35 telas exportadas de páginas antigas; os IDs T-* foram refeitos.",
          "* Requisitos, histórias, casos de uso, matriz, site map, IFML e guia de uso regenerados com as telas novas.",
          "* Divergências registradas: texto de contas separadas na tela A04 (P2) e rótulos de RF das seções 02 e 04 no Figma.\n"]
    L.append("## 2026-12-01 · Documentação reorganizada em `docs/`\n")
    L += ["* Toda a documentação passa a seguir a estrutura de pastas `docs/01-visao` a `docs/09-entregas`, com `adr/` e `templates/`.",
          "* Diagramas de casos de uso refeitos com o catálogo do grupo (UC-01 a UC-17); a numeração antiga (UC01 a UC21) foi aposentada.",
          "* Novos artefatos: RFP reconstruído, glossário, BPMN do processo atual, fluxo do processo, gráfico de métricas, site map, "
          "modelos IFML, modelo conceitual, restrições OCL, matriz e malha de rastreabilidade, lacunas, ADRs e checklists de entrega.",
          "* Requisitos e histórias de usuário passam a ser gerados do export do board, com os critérios de aceite em Gherkin.",
          "* Saem as pastas antigas `MODELAGEM/`, `img/`, `arquivos/`, `banco_de_dados/`, `PROTOTIPO/`, `REQUISITOS/` e o `projeto.md`; o conteúdo foi distribuído nas pastas novas.\n"]
    L.append("## 2026-11-30 · Índices do banco e wireframes\n")
    L += ["* Seção de índices de performance do banco v5 (26 índices compostos) e índices de cada tabela no dicionário de dados.",
          "* 35 telas do fluxo padrão exportadas do Figma para `04-prototipo/wireframes` (T-PUB, T-TUT, T-CUI).",
          "* Projeto renomeado de HERA para WAGTAIL.\n"]
    L.append("## Milestone 3 (Final) · banco v5 e UML\n")
    L += ["* Banco `petssiter` v5 (MySQL 8.0+): 54 tabelas, 99 chaves estrangeiras e 21 triggers.",
          "* Saem `service_fee_changes` e `extra_charges`, porque o pagamento passou a ser combinado fora da plataforma (P1).",
          "* Diagramas de classes, modelo lógico, sequência, atividades e estados gerados a partir do banco.",
          "* Casos de uso UC-12 a UC-17 acrescentados ao catálogo do grupo para cobrir requisitos que não tinham caso de uso.\n"]
    L.append("## Milestone 2 · 20/10/2026\n")
    L += ["* 16 fluxos de protótipo (PT-01 a PT-16) e 80 telas planejadas (TP-001 a TP-080) no Figma.",
          "* Site map, primeira versão do banco (56 tabelas e 104 chaves estrangeiras) e slides da apresentação.",
          "* RF-34 e RF-54 a RF-61 incluídos no board.\n"]
    L.append("## Milestone 1 · 15/09/2026\n")
    L += ["* PM Canvas publicado, RF-01 a RF-53, RNF-01 a RNF-06, regras de negócio e 135 histórias de usuário com critérios de aceite.",
          "* Board Kanban montado no GitLab com as colunas `workflow::Opened`, `workflow::Doing` e `workflow::Closed`."]
    wr("CHANGELOG.md", "\n".join(L))


def contributing():
    L = [head("Como contribuir", "Milestone 3 (Final)", "Regras do repositório"),
         "Regras combinadas pela equipe para manter a documentação consistente.\n",
         "## Fluxo de trabalho\n",
         "1. Abra ou pegue um card no [board]({}) e mova para `workflow::Doing` só quando começar (limite de 1 card em Doing por pessoa; cards `DC` guarda-chuva não contam).".format(BOARD),
         "2. Trabalhe em uma branch própria e faça commits pequenos.",
         "3. Peça a revisão de outro integrante antes de fechar o card.",
         "4. Mova para `workflow::Closed` só com o checklist de Definition of Done completo.\n",
         "## Commits\n",
         "* Mensagem em português, no imperativo e com até 72 caracteres no título (ex.: \"Documenta índices de performance do banco v5\").",
         "* No corpo, explique o que mudou e por quê. Cite os IDs afetados (RF-xx, UC-xx, DI-xxx).\n",
         "## Documentos\n",
         "* Todo arquivo novo abre com o título e a linha \"Fábrica de Software I · Milestone N · assunto\".",
         "* Use sempre os IDs fixos (ACT, UC, RF, RNF, RN, US, T-PUB/T-TUT/T-CUI). A lista está no [índice](README.md#convenções-de-ids).",
         "* Não renumere requisitos, histórias ou casos de uso. Se um item sair do escopo, marque como fora do escopo e registre no [CHANGELOG](CHANGELOG.md).",
         "* Toda decisão que muda o banco ou o produto vira um ADR em [adr/](adr/README.md).",
         "* Datas e números só entram com fonte (board, script do banco, slides). O que não tem fonte fica como \"a preencher\".\n",
         "## Arquivos gerados\n",
         "Tabelas de requisitos, histórias, matriz, métricas e diagramas são gerados pelos scripts de `tools/`. "
         "Para mudar um deles, altere a fonte (`gitlab.json`, `schema.json` ou os catálogos de `tools/wdata.py`) e rode:\n",
         "```bash\ncd tools\nsh build_docs.sh\n```\n",
         "O banco é editado no script [schema.sql](06-banco-de-dados/schema.sql). Depois de mudar o script, rode `python -I parse_sql.py ../docs/06-banco-de-dados/schema.sql schema.json` antes do `build_docs.sh`."]
    wr("CONTRIBUTING.md", "\n".join(L))


# ====================================================================== 01-visao
def visao():
    L = [head("Visão do produto", "Milestone 1", "Visão"),
         "## Problema\n",
         "Quem precisa viajar ou passar o dia fora depende de indicação informal no grupo do bairro para encontrar alguém que cuide do pet. "
         "Não dá para comparar avaliações, ver quem está livre no dia, saber se a pessoa aceita aquele animal nem registrar o que foi combinado. "
         "O processo atual está desenhado em [02-processo/bpmn](../02-processo/bpmn/processo-as-is.svg).\n",
         "## Proposta\n",
         "O Wagtail liga o **tutor** a **cuidadores** da vizinhança, do primeiro contato ao fim do serviço. O tutor cadastra os pets com perfil de saúde "
         "e temperamento, busca cuidadores compatíveis perto de casa, combina pelo chat e envia uma solicitação formal. O cuidador configura o que oferece "
         "(preço, agenda, espécies, portes e filtros de aceite), aceita ou recusa os pedidos e, ao fim, as duas partes se avaliam.\n",
         "## Para quem\n",
         table(["Ator", "O que precisa"], [[f"**{a[1]}** ({a[0]})", a[3] + "."] for a in w.ACTORS]),
         "\n## Objetivo (SMART)\n",
         "Entregar até 08/12/2026 o protótipo do sistema que permita ao tutor cadastrar pets e solicitar serviços.\n",
         "## Benefícios esperados\n",
         "* Busca rápida por cuidadores capacitados, para os tutores.",
         "* Visibilidade e renda extra para os cuidadores.",
         "* Mais segurança na combinação: termo de responsabilidade, CPF obrigatório, avaliação nos dois sentidos e selo de profissional.\n",
         "## Escopo\n",
         table(["Dentro do escopo da Fábrica de Software I", "Fora do escopo"], [
             ["Elicitação e análise: requisitos, histórias de usuário, regras de negócio", "Código da aplicação (não há implementação nesta fase)"],
             ["Protótipo navegável no Figma (telas mobile 393×852)", "Pagamento pela plataforma: combinado direto no chat (ADR-002)"],
             ["Modelo de dados completo (MySQL 8, v5) e diagramas UML", "Decisão final entre app nativo e site responsivo (ADR-008)"],
             ["Processo Kanban e métricas no GitLab", "Integrações reais de e-mail, SMS e geolocalização"],
         ]),
         "\n## Restrições e premissas\n",
         "* Prazo limitado ao calendário da disciplina (21/07 a 08/12/2026, 21 encontros às terças).",
         "* Orçamento fixo de **R$ 12.613,20**: 4 pessoas × 150 h × R$ 20,00/h = R$ 12.000,00, mais 6 meses de ferramenta de IA (US$ 20,00/mês) = R$ 613,20.",
         "* O cliente (Matheus) está disponível para validar decisões; há demanda real de tutores e cuidadores em Vilhena.",
         "* Os usuários têm smartphone com navegador atualizado e GPS.\n",
         "## Sistemas similares\n",
         "DogHero, PetBacker, hotéis para pets, creches e clínicas com hospedagem, e grupos de WhatsApp e Facebook do bairro (gratuitos, mas sem avaliação nem respaldo).\n",
         "## Nesta pasta\n",
         table(["Arquivo", "Conteúdo"], [
             ["[rfp.md](rfp.md)", "Pedido do cliente reconstruído a partir do PM Canvas"],
             ["[pm-canvas.md](pm-canvas.md) · [pm-canvas.svg](pm-canvas.svg) · [pm-canvas.html](pm-canvas.html) · [pm-canvas.png](pm-canvas.png)", "Project Model Canvas da Milestone 1 (resumo, diagrama, página interativa e captura)"],
             ["[glossario.md](glossario.md)", "Termos do domínio com o nome usado no banco v5"],
         ])]
    wr("01-visao/README.md", "\n".join(L))

    by_epic = {}
    for rf in RF:
        by_epic.setdefault(REQS[rf]["epico"], []).append(rf)
    R = [head("Pedido do cliente (RFP)", "Milestone 1", "Visão"),
         f"> Documento reconstruído pela equipe a partir do [PM Canvas]({CANVAS}) e das reuniões com o cliente registradas nos requisitos do board. "
         "Não é um documento escrito pelo cliente. Onde o requisito diz \"a validar\", a validação com o cliente ainda não foi registrada.\n",
         "**Cliente:** Matheus · **Equipe:** " + ", ".join(n for n, _, _ in TEAM) + " · **Data de referência:** Milestone 1 (15/09/2026)\n",
         "## 1. Contexto\n",
         "Em Vilhena, quem precisa deixar o pet com alguém recorre a conhecidos ou a grupos do bairro. A combinação é informal: "
         "não há avaliação de quem cuida, filtro de compatibilidade com o animal nem registro do que foi combinado.\n",
         "## 2. O que o cliente pede\n",
         "Uma plataforma com perfis separados de **Tutor** e **Cuidador**, para os serviços de **hospedagem**, **passeio** e **busca/entrega** do pet, "
         "em que o tutor encontre um cuidador compatível perto de casa, combine pelo chat, formalize a solicitação com um termo aceito pelos dois lados "
         "e avalie o serviço ao final.\n",
         "## 3. Funcionalidades esperadas (por épico)\n"]
    rows = []
    for ep in EPIC_ORDER:
        if ep in by_epic:
            rs = by_epic[ep]
            rows.append([ep, ", ".join(REQS[r]["name"] for r in rs[:6]) + (" e outros" if len(rs) > 6 else ""), rfs_of_range(rs) if len(rs) < 3 else ", ".join(rs)])
    R.append(table(["Épico", "O que cobre", "Requisitos"], rows))
    R += ["\nRequisitos de qualidade pedidos: uso pelo navegador do celular (RNF-01), interface limpa com cores por papel (RNF-02), busca por geolocalização (RNF-03), "
          "chat em tempo real (RNF-04) e proteção de dados conforme a LGPD (RNF-05). A segurança de pagamento (RNF-06) saiu do escopo com a ADR-002.\n",
          "## 4. Regras que o cliente definiu\n",
          table(["Regra", "Descrição"], [[r[0], f"**{r[1]}.** {r[2]}"] for r in RNS]),
          "\n## 5. Restrições\n",
          "* **Prazo:** protótipo até 08/12/2026; avaliação da Fábrica em 15/12/2026.",
          "* **Orçamento:** R$ 12.613,20 (equipe e ferramenta de IA).",
          "* **Formato:** em aberto entre app nativo e site responsivo (sugestão da mentoria); o protótipo é mobile.\n",
          "## 6. Entregas combinadas\n",
          table(["Entrega", "Data", "Conteúdo"], [["E1 · Milestone 1", "15/09/2026", "PM Canvas, requisitos e métricas"],
                                                 ["E2 · Milestone 2", "20/10/2026", "Wireframes, protótipos e site map no Figma"],
                                                 ["E3 · Milestone 3 (Final)", "08/12/2026", "Modelagem do banco de dados e documentação do projeto"]]),
          "\n## 7. Como o cliente aceita cada entrega\n",
          "Validação nas apresentações de milestone, com a nota do cliente registrada em cada uma (ver [09-entregas](../09-entregas/README.md)).\n",
          "## 8. Mudanças depois do pedido original\n",
          "* RF-34 e RF-54 a RF-61 (taxa de busca e entrega e pagamento) entraram no board durante a Milestone 2.",
          "* Nos slides da Milestone 2 o pagamento passou a ser combinado direto no chat, fora da plataforma ([ADR-002](../adr/ADR-002-pagamento-fora-da-plataforma.md)); o protótipo final e o banco v5 seguem essa decisão. Os RF de pagamento precisam ser marcados como fora do escopo (P1)."]
    wr("01-visao/rfp.md", "\n".join(R))

    C = [head("PM Canvas", "Milestone 1", "Visão"),
         f"Project Model Canvas elaborado na Milestone 1 e publicado em [fspet-kappa.vercel.app]({CANVAS}).\n",
         "![PM Canvas do Wagtail](pm-canvas.svg)\n",
         "Versão publicada: [pm-canvas.png](pm-canvas.png) (captura) e [pm-canvas.html](pm-canvas.html) (página interativa da M1, como foi entregue).\n",
         "## Por quê\n",
         "**Justificativa**\n",
         "* Tutores não têm com quem deixar o pet ao viajar ou trabalhar.",
         "* A combinação atual é informal (conhecidos, grupos de bairro).",
         "* Não há avaliação, filtro de compatibilidade nem termo de responsabilidade.\n",
         "**Objetivo SMART:** entregar até 08/12/2026 o protótipo do sistema que permita ao tutor cadastrar pets e solicitar serviços.\n",
         "**Benefícios**\n",
         "* Facilidade e agilidade na busca por profissionais capacitados, para os tutores.",
         "* Visibilidade e renda extra para os cuidadores.",
         "* Segurança: termos, CPF, avaliação mútua e selo profissional.\n",
         "## O quê\n",
         "**Produto:** plataforma com perfis separados de Tutor e Cuidador. Serviços: hospedagem, passeio e busca/entrega. Formato em aberto: app nativo ou site responsivo.\n",
         f"**Requisitos:** RF-01 a RF-53 e RNF-01 a RNF-05 (lista completa em [03-requisitos](../03-requisitos/README.md)). RNF-06 (segurança de pagamento) saiu do escopo pela [ADR-002](../adr/ADR-002-pagamento-fora-da-plataforma.md).\n",
         "## Quem\n",
         "**Stakeholders e fatores externos:** cliente (Matheus), orientação da disciplina, usuários finais (tutores e cuidadores de Vilhena) e o próximo grupo que pode herdar o projeto. "
         "Concorrentes: DogHero, PetBacker, hotéis para pets e grupos informais.\n",
         "**Equipe:** " + ", ".join(n for n, _, _ in TEAM) + ", todos atuando na elicitação de requisitos, na modelagem de dados e nos wireframes.\n",
         "## Como\n",
         "**Premissas:** cliente disponível para validar decisões, demanda real em Vilhena e usuários com smartphone, navegador atualizado e GPS.\n",
         "**Grupos de entregas:** E1 (15/09): PM Canvas, requisitos e métricas · E2 (20/10): wireframes, protótipos e site map no Figma · E3 (08/12): modelagem do banco de dados.\n",
         "**Restrições:** prazo limitado ao calendário da disciplina e orçamento fixo de R$ 12.613,20.\n",
         "## Quando e quanto\n",
         "**Riscos:** complexidade do chat em tempo real, banimento por CPF contornado com documento de terceiro, perda de contexto na troca de grupo e exposição de dados sensíveis (LGPD).\n",
         "**Linha do tempo:** 21 encontros às terças, de 4 h cada.\n",
         "**Custos:** R$ 12.000,00 de equipe (4 pessoas × 150 h × R$ 20,00/h) e R$ 613,20 de ferramenta de IA (6 meses a US$ 20,00). Total: R$ 12.613,20.\n",
         "## Como os riscos foram tratados\n",
         table(["Risco", "Tratamento no modelo de dados"], [
             ["Chat em tempo real", "Mensagens com `client_message_id` único por remetente, para não duplicar no reenvio (RNF-04)"],
             ["Banimento contornado", "Hash único do CPF, lista `banned_cpfs` e registro de tentativas em `banned_cpf_attempts` (RN05, RN08)"],
             ["Exposição de dados sensíveis", "Colunas `*_encrypted` e log imutável de acesso ao endereço em `address_access_logs` (RNF-05)"],
             ["Perda de contexto na troca de grupo", "Documentação em `docs/` com IDs fixos e rastreabilidade (esta pasta)"],
         ])]
    wr("01-visao/pm-canvas.md", "\n".join(C))

    G = [head("Glossário", "Milestone 3 (Final)", "Visão"),
         "Termos do domínio do Wagtail. Quando o termo tem correspondente no banco v5, a coluna \"No banco\" traz o nome atual da tabela ou coluna.\n"]
    rows = sorted(GLOSSARIO, key=lambda x: x[0].lower())
    G.append(table(["Termo", "Definição", "Contexto no Wagtail", "No banco"], [[f"**{t}**", d, c, b] for t, d, c, b in rows]))
    wr("01-visao/glossario.md", "\n".join(G))


# ====================================================================== 02-processo
def processo():
    labels = {}
    for i in w.ISSUES:
        for l in i["labels"]:
            labels[l] = labels.get(l, 0) + 1
    fam = [("RF-xx · nome", "Requisito funcional ou não funcional (RNF-xx)", "Milestone 1", sum(1 for i in w.ISSUES if re.match(r"RN?F-\d+ ·", i["title"]))),
           ("RF-xx/US-yyy · título", "História de usuário ligada ao requisito", "Milestone 1", sum(1 for i in w.ISSUES if re.search(r"US-\d+", i["title"]))),
           ("PT-xx · fluxo", "Fluxo de protótipo (agrupa 5 telas)", "Milestone 2", len(PTS)),
           ("TP-xxx · tela", "Tela de protótipo", "Milestone 2", len(TPS)),
           ("DC-xx · entrega", "Card guarda-chuva de uma entrega (não conta no WIP)", "Milestone 3", sum(1 for i in w.ISSUES if i["title"].startswith("DC-"))),
           ("DI-xxx · item", "Item de trabalho de uma entrega", "Milestone 3", sum(1 for i in w.ISSUES if i["title"].startswith("DI-")))]
    L = [head("Processo de desenvolvimento", "Milestones 1 a 3", "Processo"),
         f"A equipe usa **Kanban** no [board do GitLab]({BOARD}). O protótipo é feito no Figma, o banco no MySQL Workbench e a documentação em Markdown neste repositório.\n",
         "![Fluxo do processo](fluxo-processo.svg)\n",
         "## Quadro\n",
         table(["Coluna (label)", "Significa", "Regra"], [
             ["`workflow::Opened`", "Card aberto, ainda não iniciado", "Todo card nasce aqui, com prioridade e tamanho"],
             ["`workflow::Doing`", "Trabalho em andamento", "Limite de 1 card por pessoa (WIP 1). Cards `DC` guarda-chuva não contam"],
             ["`workflow::Closed`", "Concluído", "Só com o checklist de Definition of Done completo e revisão de outro integrante"],
         ]),
         "\n## Tipos de card\n",
         table(["Formato do título", "O que é", "Usado em", "Cards no board"], [list(f) for f in fam]),
         "\n## Prioridade e tamanho\n",
         table(["Label", "Uso", "Cards"], [[f"`{k}`", v, labels.get(k, 0)] for k, v in [
             ("prio::P1", "Essencial"), ("prio::P2", "Importante"), ("prio::P3", "Desejável"),
             ("size::XS", "Muito pequeno"), ("size::S", "Pequeno"), ("size::M", "Médio"), ("size::L", "Grande")]]),
         "\nA label de prioridade corresponde sempre à prioridade escrita na issue (P1 = Essencial, P2 = Importante, P3 = Desejável).",
         "\nTodos os cards têm `type::Documentation`, porque o escopo da disciplina é análise e documentação.\n",
         "## Definition of Done\n",
         "Checklist comum aos cards (copiado dos templates em [templates/](../templates/README.md)):\n",
         "* Entregável publicado no repositório ou no Figma, com link no card.",
         "* Requisito de origem identificado e rastreável.",
         "* Ao menos um cenário de exceção nos critérios de aceite (histórias e telas).",
         "* Labels de prioridade e tamanho aplicadas.",
         "* Revisado por outro integrante do grupo.\n",
         "## Cadência\n",
         "* 21 encontros às terças, de 4 h cada, de 21/07 a 08/12/2026.",
         "* Cada milestone tem um card de entrega aberto a partir do template do GitLab, uma monitoria e uma apresentação (ver [09-entregas](../09-entregas/README.md)).\n",
         "## Nesta pasta\n",
         table(["Arquivo", "Conteúdo"], [
             ["[fluxo-processo.svg](fluxo-processo.svg)", "Como um card anda no quadro, da abertura à entrega"],
             ["[bpmn/processo-as-is.bpmn](bpmn/processo-as-is.bpmn) · [.svg](bpmn/processo-as-is.svg)", "Processo atual (antes do Wagtail): combinação informal em grupo de bairro, em BPMN 2.0"],
             ["[metricas/](metricas/README.md)", "Lead time, cycle time, throughput, WIP e retrabalho de cada milestone, com os CSV exportados do board"],
         ])]
    wr("02-processo/README.md", "\n".join(L))
    wr("02-processo/bpmn/README.md", "\n".join([
        head("Processo atual (as-is)", "Milestone 1", "Processo"),
        "Como tutores de Vilhena encontram alguém para cuidar do pet hoje, sem o Wagtail. O modelo está em BPMN 2.0: "
        "[processo-as-is.bpmn](processo-as-is.bpmn) abre no [bpmn.io](https://demo.bpmn.io/) ou no Camunda Modeler.\n",
        "![Processo as-is](processo-as-is.svg)\n",
        "## Problemas que o modelo mostra\n",
        table(["Ponto do processo", "Problema", "Como o Wagtail resolve"], [
            ["Postar pedido no grupo", "Depende de quem está no grupo e de quem viu a mensagem", "Busca por período e raio (RF-20, RF-21)"],
            ["Indicações de conhecidos", "Sem avaliação nem histórico de quem cuida", "Reputação e avaliações (RF-43, RF-46)"],
            ["Conversa no privado", "Telefone pessoal exposto; nada fica registrado", "Chat interno (RF-35, US-040)"],
            ["Saber se aceita o animal", "Descoberto só na conversa", "Filtros de aceite e compatibilidade (RF-22, RF-27, RN04)"],
            ["Combinar verbalmente", "Sem termo de responsabilidade em caso de incidente", "Termo aceito pelos dois lados (RF-40, RN02)"],
            ["Pagar", "Combinado à parte", "Continua combinado no chat, com os valores de referência registrados no serviço (ADR-002)"],
        ])]))

    # métricas
    wr("02-processo/metricas/export-gitlab-m2.csv", gm.to_csv(gm.M2))
    wr("02-processo/metricas/export-gitlab-m3.csv", gm.to_csv(gm.M3))
    total = len(w.ISSUES)
    closed = sum(1 for i in w.ISSUES if "workflow::Closed" in i["labels"])
    doing = sum(1 for i in w.ISSUES if "workflow::Doing" in i["labels"])
    opened = sum(1 for i in w.ISSUES if "workflow::Opened" in i["labels"])
    pp = []
    for n, u, _ in TEAM:
        mine = [i for i in w.ISSUES if i["assignee"] == u]
        pp.append([f"{n} (`{u}`)", len(mine), sum(1 for i in mine if "workflow::Closed" in i["labels"])])
    reopen3 = [r for r in gm.M3 if r["_reopen"]]
    M = [head("Métricas do processo", "Milestones 1 a 3", "Processo"),
         "Métricas do Kanban calculadas a partir do export das issues do board (`tools/gitlab.json`, eventos de label de 30/11/2026) "
         "com o script [`tools/gen_metrics.py`](../../../tools/gen_metrics.py).\n",
         "![Métricas do Kanban](kanban-metricas.svg)\n",
         "## Definições\n",
         table(["Métrica", "Como é calculada"], [
             ["Lead time", "Da criação do card até a última entrada em `workflow::Closed`"],
             ["Cycle time", "Da primeira entrada em `workflow::Doing` até a última entrada em `workflow::Closed`"],
             ["Throughput", "Cards fechados por semana no período"],
             ["WIP", "Cards em `workflow::Doing` ao mesmo tempo (pico diário)"],
             ["Retrabalho", "Cards que entraram em `workflow::Doing` mais de uma vez"],
         ]),
         "\n## Números apresentados nos slides\n",
         "Os slides de cada milestone usaram a leitura das colunas do board e o painel FSLab da disciplina. Esses são os números oficiais das apresentações; "
         "as tabelas mais abaixo recalculam as métricas a partir do export das issues.\n",
         table(["Métrica", "Milestone 1", "Milestone 2", "Milestone 3"], [
             ["Período", "Board lido desde 22/06/2026 (203 issues)", "15/09 a 20/10/2026", "27/10 a 08/12/2026 (monitoria em 01/12)"],
             ["Throughput", "196 issues entregues", "147 entregas", "11 entregas"],
             ["Lead time (média, criação até Closed)", "15,8 dias", "10,7 dias", "15,1 dias"],
             ["Lead time no FSLab", "Mediana de 10 dias (p50 9,9 · p85 10,9), 72 issues de 09/07 a 08/09", "—", "—"],
             ["Cycle time (mediana, FSLab)", "1 h", "Menos de 1 h", "—"],
             ["WIP", "0", "6 (todas com o Erik, há 0,7 dia)", "3 (João 2, Mariana 1; idade média de 24 dias)"],
             ["Retrabalho (FSLab)", "1% voltou ao quadro", "—", "—"],
             ["Entregas por pessoa (issues · peso)", "Erik 52 · 121; Amara 51 · 110; Mariana 48 · 104; João 45 · 78", "Amara 59 · 145; João 56 · 150; Mariana 26 · 74; Erik 6 · 18", "Amara 6 · 18; Mariana 3 · 9; João 2 · 6"],
         ], [":---", ":---", ":---", ":---"]),
         "\nO painel FSQA da M1 marcou só 1 entrega porque conta o fechamento da issue, e a equipe registrava o andamento movendo os cards entre colunas. "
         "Na M2 o cycle time ficou abaixo de 1 h porque as labels de conclusão foram aplicadas em lote no fim.\n",
         "![Slide de métricas da Milestone 1](slides-m1.png)\n",
         "![Painéis FSQA e FSLab da Milestone 1](paineis-m1.png)\n",
         "![Slide de métricas da Milestone 2](slides-m2.png)\n",
         f"\n## Board completo\n",
         f"{total} issues no export JSON: {closed} em `workflow::Closed`, {doing} em Doing e {opened} em Opened ({round(100 * closed / total)}% concluídas). "
         "O catálogo dos painéis tem 319 cards ativos: o export não traz DC-02 e DI-006 a DI-010 (ver [backlog](../../03-requisitos/backlog.md#cards-da-milestone-3)) "
         "e inclui um card antigo de rascunho, \"[RF] Cadastro e edição de pets\" (#2), que ficou em Opened.\n",
         table(["Responsável", "Issues", "Concluídas"], pp, [":---", ":---:", ":---:"]),
         "\n## Comparativo das milestones\n",
         table(["Métrica", "Milestone 1", "Milestone 2", "Milestone 3"], [
             ["Cards no período", S1["total"], S2["total"], S3["total"]],
             ["Concluídos", S1["fechadas"], S2["fechadas"], S3["fechadas"]],
             ["Lead time (média · mediana, dias)", f"{dias(S1['lead'][0])} · {dias(S1['lead'][1])}", f"{dias(S2['lead'][0])} · {dias(S2['lead'][1])}", f"{dias(S3['lead'][0])} · {dias(S3['lead'][1])}"],
             ["Cycle time (média · mediana, dias)", f"{dias(S1['cycle'][0])} · {dias(S1['cycle'][1])}", f"{dias(S2['cycle'][0])} · {dias(S2['cycle'][1])}", f"{dias(S3['cycle'][0])} · {dias(S3['cycle'][1])}"],
             ["Throughput (cards por semana)", dias(S1["vazao"]), dias(S2["vazao"]), dias(S3["vazao"])],
             ["WIP (pico diário)", S1["wip_pico"], S2["wip_pico"], S3["wip_pico"]],
             ["Retrabalho (voltou para Doing)", S1["retrabalho"], S2["retrabalho"], S3["retrabalho"]],
             ["Período dos cards", " a ".join(S1["periodo"]), " a ".join(S2["periodo"]), " a ".join(S3["periodo"])],
         ], [":---", ":---:", ":---:", ":---:"]),
         "\n## Leitura\n",
         f"* **Milestone 1:** {S1['total']} cards de requisitos e histórias. O cycle time mediano de {dias(S1['cycle'][1])} dia indica que a maior parte dos cards foi para Doing perto do fechamento. "
         f"{S1['retrabalho']} cards entraram em Doing mais de uma vez.",
         f"* **Milestone 2:** os {S2['total']} cards de protótipo (PT e TP) foram criados e fechados em lote em 12 e 13/10, depois que as telas já estavam no Figma. "
         "Por isso o export mostra lead time e cycle time abaixo de 1 dia, que não refletem o tempo real de trabalho. "
         "Os números apresentados nos slides vieram do painel do FSLab: throughput de 147 entregas, lead time médio de 10,7 dias, WIP de 6 no dia da apresentação e cycle time mediano abaixo de 1 hora.",
         f"* **Milestone 3:** os cards `DC` e `DI` foram movidos para Doing quando o trabalho começou. O cycle time médio de {dias(S3['cycle'][0])} dias reflete o trabalho real. "
         f"O pico de WIP ({S3['wip_pico']}) passa do limite de 1 card por pessoa e mostra entregas fechadas em paralelo perto do prazo."
         + (f" O retrabalho registrado ({len(reopen3)}) é o card {', '.join(r['titulo'].split(' - ')[0] for r in reopen3)}, movido duas vezes para Doing com cerca de um minuto de diferença." if reopen3 else ""),
         "\n## Throughput semanal da Milestone 3\n",
         "Tabela com os mesmos números do gráfico:\n"]
    weeks = sorted(S3["semanas"])
    allw = []
    if weeks:
        y0, w0 = map(int, weeks[0].split("-S")); y1, w1 = map(int, weeks[-1].split("-S"))
        allw = [f"{y0}-S{n:02d}" for n in range(w0, w1 + 1)]
    M.append(table(["Semana (ISO)", "Cards fechados"], [[k, S3["semanas"].get(k, 0)] for k in allw], [":---", ":---:"]))
    M += ["\n## Arquivos\n",
          table(["Arquivo", "Conteúdo"], [
              ["[export-gitlab-m2.csv](export-gitlab-m2.csv)", f"{S2['total']} cards da Milestone 2 (PT e TP)"],
              ["[export-gitlab-m3.csv](export-gitlab-m3.csv)", f"{S3['total']} cards da Milestone 3 (DC e DI) que vieram no export"],
              ["[slides-m1.png](slides-m1.png), [paineis-m1.png](paineis-m1.png), [slides-m2.png](slides-m2.png)", "Slides de métricas apresentados na M1 e na M2 (exportados do Figma)"],
          ]),
          "\nColunas dos CSV: `id` (número da issue), `titulo`, `label` (prioridade e tamanho), `criado`, `iniciado` (primeira entrada em Doing), `fechado` (última entrada em Closed) e `responsavel`."]
    wr("02-processo/metricas/README.md", "\n".join(M))


# ====================================================================== 03-requisitos
def requisitos():
    by_epic = {}
    for rf in RF:
        by_epic.setdefault(REQS[rf]["epico"], []).append(rf)
    L = [head("Requisitos", "Milestone 1", "Requisitos"),
         "A especificação segue as recomendações da IEEE Std 830-1998. Os requisitos estão registrados como issues no board "
         f"(RF-01 a RF-61 e RNF-01 a RNF-06), cada um com duas histórias de usuário.\n",
         table(["Item", "Quantidade", "Arquivo"], [
             ["Requisitos funcionais", f"{len(RF)} (RF-01 a RF-53 do PM Canvas; RF-34 e RF-54 a RF-61 do board na M2)", "[requisitos-funcionais.md](requisitos-funcionais.md)"],
             ["Regras de negócio", f"{len(RNS)} (RN02, RN04 a RN08 e RN11)", "[requisitos-funcionais.md](requisitos-funcionais.md#regras-de-negócio)"],
             ["Requisitos não funcionais", f"{len(RNF)}", "[requisitos-nao-funcionais.md](requisitos-nao-funcionais.md)"],
             ["Histórias de usuário", f"{len(USS)}, com critérios de aceite em Gherkin", "[historias-de-usuario.md](historias-de-usuario.md)"],
             ["Backlog (prioridade e tamanho)", "Requisitos, histórias e cards da M3", "[backlog.md](backlog.md)"],
             ["Características dos requisitos", "Critérios da IEEE 830 e onde cada um é atendido", "[caracteristicas-requisitos.md](caracteristicas-requisitos.md)"],
             ["Personas", "2 (tutor e cuidadora)", "[personas/](personas/README.md)"],
             ["Mapas de empatia", "2 (tutor e cuidador)", "[mapa-de-empatia/](mapa-de-empatia/README.md)"],
             ["Mapa de experiência", "5 fases do serviço", "[mapa-de-experiencia/](mapa-de-experiencia/README.md)"],
             ["Jornadas dos usuários", "Tutor e cuidador", "[jornadas-dos-usuarios/](jornadas-dos-usuarios/README.md)"],
         ]),
         f"\n**Escopo:** {len([r for r in RF if r not in FORA_ESCOPO])} RF e {len([r for r in RNF if r not in FORA_ESCOPO])} RNF ativos. "
         "RF-54 a RF-61 e RNF-06 (pagamento) estão fora do escopo pela [ADR-002](../adr/ADR-002-pagamento-fora-da-plataforma.md), "
         "e o RF-34 foi adaptado: a taxa de busca e entrega é só um valor de referência. Eles continuam listados para manter a numeração do board.\n",
         "\n## Minimundo\n",
         "Uma plataforma conecta tutores de pets a cuidadores do mesmo bairro. Cada pessoa tem uma conta com CPF, telefone e, opcionalmente, e-mail, e atua como tutor, "
         "como cuidador ou nos dois papéis. O endereço de referência guarda bairro, cidade e coordenadas abertos para a busca, e rua, número, complemento e CEP criptografados.\n",
         "O tutor cadastra seus pets com espécie, porte, data de nascimento, alergias, medicações e temperamento. O cuidador informa os serviços que oferece "
         "(hospedagem, passeio, visita, busca e entrega), com preço por hora ou diária, as espécies e portes que aceita, quantos animais recebe por vez, se aceita pets medicados, "
         "a disponibilidade semanal e os períodos em que não atende. Pode pedir o selo de profissional enviando um comprovante, que é analisado pela equipe.\n",
         "O tutor busca cuidadores compatíveis por período e raio, conversa pelo chat e envia uma solicitação formal com os pets e o período. Se algum pet não atende aos filtros "
         "do cuidador, a tentativa é registrada e o pedido não sai. O cuidador aceita ou recusa. Depois do aceite, tutor e cuidador aceitam o termo de serviço vigente e o serviço fica "
         "confirmado. O cuidador recebe o pet, realiza o serviço e devolve o pet, podendo enviar um retorno sobre alimentação, comportamento e medicação. Ao fim, o tutor avalia o "
         "cuidador e o cuidador avalia o tutor e cada pet, com nota de 1 a 5 e marcadores.\n",
         "Qualquer usuário pode denunciar outro. A equipe analisa a denúncia e pode bloquear a conta e banir o CPF. Disputas sobre um serviço são mediadas pela equipe. "
         "As notificações avisam sobre mensagens, solicitações e avaliações, e as essenciais não podem ser desligadas.\n",
         "## Requisitos por épico\n",
         table(["Épico", "Requisitos funcionais", "Histórias", "Casos de uso"],
               [[ep, ", ".join(by_epic[ep]), sum(len(w.US_OF_REQ.get(r, [])) for r in by_epic[ep]),
                 ", ".join(sorted({u for r in by_epic[ep] for u in ucs_of_req(r)}))] for ep in EPIC_ORDER if ep in by_epic]),
         "\n## Rastreabilidade dos requisitos\n",
         "Cada célula marca o caso de uso que realiza o requisito; as colunas da direita contam histórias, telas exportadas e tabelas do banco. "
         "A matriz completa, com IDs, está em [07-rastreabilidade/matriz.md](../07-rastreabilidade/matriz.md).\n",
         "![Rastreabilidade dos requisitos](rastreabilidade-requisitos.svg)\n",
         "## Pendências com o banco de dados\n",
         table(["ID", "Pendência", "Requisitos", "Situação"], [[p[0], p[1], p[2], p[5]] for p in PENDENCIAS]),
         "\nDetalhes e decisão esperada em [07-rastreabilidade/lacunas.md](../07-rastreabilidade/lacunas.md)."]
    wr("03-requisitos/README.md", "\n".join(L))

    # ---- RF
    F = [head("Requisitos funcionais", "Milestone 1", "Requisitos"),
         "RF-01 a RF-53 estão no PM Canvas (Milestone 1). RF-34 e RF-54 a RF-61 foram incluídos no board durante a Milestone 2. "
         "Os dados de cada requisito (descrição, prioridade, origem, épico e como se prova) vêm da issue correspondente no board.\n",
         "## Resumo\n"]
    rows = []
    for rf in RF:
        r = REQS[rf]
        rows.append([f"[{rf}](#{anchor(rf + ' · ' + r['name'])})", r["name"], situacao_req(rf), r["epico"], r["prio"], ", ".join(ucs_of_req(rf)) or "—",
                     ", ".join(w.US_OF_REQ.get(rf, [])), ", ".join(w.TELAS_OF_RF.get(rf, [])) or "—", ", ".join(TP_OF_RF.get(rf, [])) or "—"])
    F.append(table(["ID", "Nome", "Situação", "Épico", "Prioridade", "UC", "Histórias", "Telas (ML3)", "Telas planejadas (M2)"], rows))
    F.append("\n## Detalhamento\n")
    for rf in RF:
        r = REQS[rf]
        F.append(f"### {rf} · {r['name']}\n")
        F.append(r["desc"] + "\n")
        tabs = w.TABLES_OF_RF.get(rf, [])
        F.append(table(["Campo", "Valor"], [
            ["Situação", ADAPTADO.get(rf, situacao_req(rf))],
            ["Tipo · prioridade", f"{r['tipo']} · {r['prio']} (`{label(r, 'prio')}`, tamanho `{label(r, 'size')}`)"],
            ["Origem", f"{origem(rf)} · {r['origem']}"],
            ["Épico", r["epico"]],
            ["Casos de uso", ", ".join(link_uc(u, "../") for u in ucs_of_req(rf)) or "—"],
            ["Histórias", ", ".join(link_us(u, "../") for u in w.US_OF_REQ.get(rf, []))],
            ["Telas", ", ".join(link_tela(t, "../") for t in w.TELAS_OF_RF.get(rf, [])) or "—"],
            ["Tabelas do banco", ", ".join(f"`{t}`" for t in tabs) if tabs else "Nenhuma: fora do escopo (ADR-002)"],
            ["Como se prova", r["prova"] or "—"],
        ]))
        F.append("")
    F.append("## Regras de negócio\n")
    F.append("Numeração original do PM Canvas, que tem saltos (RN02, RN04 a RN08 e RN11).\n")
    F.append(table(["ID", "Regra", "Requisitos", "Onde o banco garante"], [[f"**{r[0]}**", f"**{r[1]}.** {r[2]}", ", ".join(r[4]), r[3]] for r in RNS]))
    wr("03-requisitos/requisitos-funcionais.md", "\n".join(F))

    # ---- RNF
    N = [head("Requisitos não funcionais", "Milestone 1", "Requisitos"),
         "Requisitos de qualidade do Wagtail. Os dados vêm das issues RNF-01 a RNF-06 do board.\n",
         table(["ID", "Nome", "Situação", "Épico", "Prioridade", "Histórias"], [[f"[{c}](#{anchor(c + ' · ' + REQS[c]['name'])})", REQS[c]["name"], situacao_req(c), REQS[c]["epico"], REQS[c]["prio"],
                                                                     ", ".join(w.US_OF_REQ.get(c, []))] for c in RNF]), ""]
    notas = {"RNF-01": "O protótipo foi desenhado em telas de 393×852. A decisão entre app nativo e site responsivo segue em aberto ([ADR-008](../adr/ADR-008-site-responsivo-ou-app-nativo.md)).",
             "RNF-02": "O protótipo usa roxo para o papel de tutor e verde para o de cuidador.",
             "RNF-03": "O banco guarda latitude e longitude em `user_addresses` com índice composto para a busca por raio; o raio padrão fica em `platform_settings`.",
             "RNF-04": "O índice único `messages (conversation_id, sender_id, client_message_id)` impede mensagem duplicada quando o aparelho reenvia.",
             "RNF-05": "CPF, endereço exato e texto do chat ficam em colunas `*_encrypted`; quem viu o endereço fica em `address_access_logs`, que não aceita UPDATE nem DELETE.",
             "RNF-06": "Fora do escopo: o pagamento é combinado no chat (ADR-002). Sem tabelas no banco v5 nem telas no protótipo final (P1)."}
    for c in RNF:
        r = REQS[c]
        N.append(f"## {c} · {r['name']}\n")
        N.append(r["desc"] + "\n")
        N.append(table(["Campo", "Valor"], [
            ["Tipo · prioridade", f"{r['tipo']} · {r['prio']}"], ["Origem", r["origem"]], ["Épico", r["epico"]],
            ["Histórias", ", ".join(link_us(u, "../") for u in w.US_OF_REQ.get(c, []))],
            ["Protótipo (M2)", ", ".join(p["code"] for p in PTS if c in p["rfs"]) or "—"],
            ["Telas (ML3)", ", ".join(link_tela(t, "../") for t in w.TELAS_OF_RF.get(c, [])) or "—"],
            ["Como se prova", r["prova"] or "—"], ["Situação no modelo", notas[c]]]))
        N.append("")
    wr("03-requisitos/requisitos-nao-funcionais.md", "\n".join(N))

    # ---- US
    H = [head("Histórias de usuário", "Milestone 1", "Requisitos"),
         f"São {len(USS)} histórias, duas por requisito (RF-35 tem três), registradas no board no formato \"RF-xx/US-yyy · título\". "
         "Cada história segue o formato \"Como [perfil], quero [ação], para [benefício]\" e tem critérios de aceite em Gherkin (Dado / Quando / Então), "
         "com ao menos um cenário de exceção.\n",
         "## Índice\n",
         f"As histórias de RF-54 a RF-61 e RNF-06 ({sum(1 for u in USS if u['req'] in FORA_ESCOPO)}) estão fora do escopo pela ADR-002 e ficam listadas para manter a numeração do board.\n",
         table(["ID", "História", "Requisito", "Situação", "Prioridade", "Tamanho"],
               [[f"[{u['code']}](#{anchor(u['code'] + ' · ' + u['title'])})", u["title"], u["req"], situacao_req(u["req"]), u["prio"], u["tam"]] for u in USS]), ""]
    order = {}
    for ep in EPIC_ORDER:
        for c in sorted(REQS, key=lambda x: (x.startswith("RNF"), w.rnum(x))):
            if REQS[c]["epico"] == ep:
                order.setdefault(ep, []).append(c)
    for ep, reqs in order.items():
        H.append(f"## {ep}\n")
        for c in reqs:
            for code in w.US_OF_REQ.get(c, []):
                u = US[code]
                telas = [t[0] for t in w.TELAS if code in t[4]]
                H.append(f"### {code} · {u['title']}\n")
                H.append(f"**Requisito:** {link_rf(c, '../')} {REQS[c]['name']} · **Situação:** {situacao_req(c)} · **Prioridade:** {u['prio']} · **Tamanho:** {u['tam']}"
                         + (f" · **Telas:** {', '.join(link_tela(t, '../') for t in telas)}" if telas else "") + "\n")
                H.append(u["story"] + "\n")
                if u["gherkin"]:
                    H.append("```gherkin\n" + u["gherkin"] + "\n```\n")
    wr("03-requisitos/historias-de-usuario.md", "\n".join(H))

    # ---- backlog
    def lab(i, p):
        return next((l.split("::")[1] for l in i["labels"] if l.startswith(p + "::")), "—")
    def cnt(items, p):
        c = {}
        for i in items:
            c[lab(i, p)] = c.get(lab(i, p), 0) + 1
        return c
    reqi = [i for i in w.ISSUES if re.match(r"RN?F-\d+ ·", i["title"])]
    usi = [i for i in w.ISSUES if re.search(r"US-\d+", i["title"])]
    m3 = sorted([i for i in w.ISSUES if re.match(r"D[CI]-\d+", i["title"])], key=lambda i: i["title"])
    prios = ["P1", "P2", "P3"]
    sizes = ["XS", "S", "M", "L"]
    B = [head("Backlog", "Milestones 1 a 3", "Requisitos"),
         "Prioridade (`prio::`) e tamanho (`size::`) de cada item, como estão nas labels do board. "
         "A prioridade escrita na issue (Essencial, Importante, Desejável) aparece ao lado para conferência.\n",
         "## Resumo\n",
         table(["Itens", "Total"] + [f"prio::{p}" for p in prios] + [f"size::{s}" for s in sizes],
               [[n, len(it)] + [cnt(it, "prio").get(p, 0) for p in prios] + [cnt(it, "size").get(s, 0) for s in sizes]
                for n, it in (("Requisitos (RF e RNF)", reqi), ("Histórias de usuário", usi), ("Cards da M3 (DC e DI)", m3))],
               [":---"] + [":---:"] * 9),
         "\n## Requisitos\n",
         table(["ID", "Nome", "Escopo", "Prioridade (label)", "Prioridade (issue)", "Tamanho", "Coluna no board", "Milestone"],
               [[c, REQS[c]["name"], situacao_req(c), label(REQS[c], "prio"), REQS[c]["prio"], label(REQS[c], "size"), label(REQS[c], "workflow"), REQS[c]["milestone"] or "—"]
                for c in sorted(REQS, key=lambda x: (x.startswith("RNF"), w.rnum(x)))]),
         "\n## Cards da Milestone 3\n",
         "Cards `DC` são guarda-chuvas (não contam no WIP); cards `DI` são os itens de trabalho.\n",
         table(["Card", "Responsável", "Prioridade", "Tamanho", "Coluna no board", "Onde está nesta documentação"],
               sorted([[i["title"], NAME_OF.get(i["assignee"], i["assignee"] or "—"), lab(i, "prio"), lab(i, "size"), lab(i, "workflow"),
                        f"[{M3_ONDE[i['title'].split(' ·')[0]]}](../{M3_ONDE[i['title'].split(' ·')[0]]})"] for i in m3]
                      + [[f"{c} · {n}", NAME_OF[u], pr, sz, "— (fora do export)", f"[{onde}](../{onde})"] for c, n, u, pr, sz, onde in M3_EXTRA],
                      key=lambda r: (r[0][:2], r[0][:6]))),
         "\n**Fontes:** os cards com coluna vieram do export JSON das issues (`tools/gitlab.json`). DC-02 e DI-006 a DI-010 não vieram nesse export e foram tirados do "
         "catálogo dos painéis do GitLab (export em HTML); por isso não têm coluna nem datas e não entram nas métricas. DI-015 não existe na numeração e DI-019 "
         "(nota do cliente) foi removido do board. O rascunho dos cards DI-012 e DI-019 citava \"Daniele\" como cliente; o cliente do projeto é o Matheus.\n",
         "## Histórias de usuário\n",
         table(["ID", "Título", "Requisito", "Prioridade (label)", "Tamanho", "Situação"],
               [[u["code"], u["title"], u["req"], next((l.split('::')[1] for l in u["labels"] if l.startswith('prio::')), '—'),
                 next((l.split('::')[1] for l in u["labels"] if l.startswith('size::')), '—'), next((l.split('::')[1] for l in u["labels"] if l.startswith('workflow::')), '—')] for u in USS])]
    wr("03-requisitos/backlog.md", "\n".join(B))




# ====================================================================== 04-prototipo
def figma_node(node):
    return f"{FIGMA}?node-id={node.replace(':', '-')}"


PERFIS = [("pub", "Público (visitante)", "T-PUB"), ("tutor", "Tutor", "T-TUT"), ("cuidador", "Cuidador", "T-CUI")]


def tel(code, base=""):
    """Link para a tela pelo código do Figma: [T-TUT-41 · B01](wireframes/...)."""
    t = w.TELA_DO_CODIGO[code]
    return f"[{t[0]} · {code}]({base}wireframes/{t[1]})"


def prototipo():
    import json
    conf = json.load(open(os.path.join(S, "conferencia_ml3.json"), encoding="utf-8"))
    secs = w.SECOES
    perfil_nome = {k: n for k, n, _ in PERFIS}
    L = [head("Protótipo", "Milestone 3 (Final)", "Protótipo"),
         f"Protótipo navegável no Figma: [Wagtail — Petsitter Flow]({FIGMA}). A fonte das telas é a página "
         f"[ML3 - FLUXO - SD]({figma_node('2787:363')}), o fluxo final sem pagamento, com {len(w.TELAS)} telas em {len(secs)} seções.\n",
         "* Telas mobile de 393×852.",
         "* Roxo identifica o papel de **tutor** e verde o de **cuidador** (RNF-02).",
         "* Cada tela tem um código no Figma (A01, B07, SV08t…) e um ID fixo na documentação (T-PUB-NN, T-TUT-NN, T-CUI-NN).\n",
         "## Seções da página ML3 - FLUXO - SD\n",
         table(["Seção", "Nome", "Telas", "Requisitos (rótulo no Figma)", "Figma"],
               [[n, nome, qt, sub.split(" · ")[0], f"[abrir]({figma_node(nid)})"] for n, nome, sub, nid, qt in secs], [":---:", ":---", ":---:", ":---", ":---"]),
         "\nOs rótulos de requisitos das seções foram copiados do Figma. Os RF de cada tela, conferidos tela a tela, estão em "
         "[wireframes/README.md](wireframes/README.md); as diferenças entre os rótulos e o conteúdo estão em [conferencia-ml3.md](conferencia-ml3.md).\n",
         "## Telas por perfil\n",
         table(["Perfil", "Telas", "Pasta"], [[n, sum(1 for t in w.TELAS if t[0].startswith(p)), f"[wireframes/{k}](wireframes/{k}/README.md)"] for k, n, p in PERFIS]),
         "\n## Outras páginas do arquivo\n",
         table(["Página", "Uso"], [
             [f"[ML3 - FLUXO]({figma_node('2725:4')}) e [ML3 - FLUXO - BACKUP]({figma_node('2775:363')})", "Versão anterior do fluxo, com pagamento pela plataforma (31 telas a mais). Não é a fonte das telas"],
             [f"[FLUXO COMPLETO · PADRÃO]({figma_node('963:131')}), [com divisórias]({figma_node('1156:4')}) e [TODAS AQUI]({figma_node('1510:2')})", "Versões anteriores do fluxo (até a M2). Não são mais a fonte das telas"],
             ["Site Map · Fluxo principal e Site Map · Modelo do professor", "Rascunhos do mapa do site na M2 (ainda com pagamento). O mapa apresentado está em [m2/site-map-m2.png](m2/site-map-m2.png)"],
             ["ES-03 de Amara Liz, João Guerini e Mariana Zorzi", "Site map, componentes e um modelo IFML de cada integrante (ver [ifml/](ifml/README.md))"],
             [f"[SLIDES MILESTONE 3]({figma_node('2814:122')}) e SLIDES MILESTONE 2", "Apresentações das entregas"],
         ]),
         "\n## Fluxos planejados na Milestone 2\n",
         "Na M2 cada fluxo (card PT) agrupou cinco telas (cards TP). As telas do fluxo final cobrem esses fluxos e acrescentam estados de exceção. "
         "A ligação de cada card TP com as telas finais está em [catalogo-telas.md](catalogo-telas.md).\n",
         table(["Fluxo", "Nome", "Épico", "Requisitos", "Telas", "Responsável"],
               [[p["code"], p["name"], p["epic"], ", ".join(p["rfs"]), f"{p['tps'][0]} a {p['tps'][-1]}", NAME_OF.get(p["assignee"], p["assignee"])] for p in PTS]),
         "\n## Nesta pasta\n",
         table(["Arquivo", "Conteúdo"], [
             ["[catalogo-telas.md](catalogo-telas.md)", "Cards PT-01 a PT-16 e TP-001 a TP-080 ligados às telas do fluxo final (DI-014)"],
             ["[conferencia-ml3.md](conferencia-ml3.md)", "Conferência da documentação com a página ML3 - FLUXO - SD (01/12/2026)"],
             ["[m2/](m2/site-map-m2.png)", "Material apresentado na M2: [site map](m2/site-map-m2.png), [componentes](m2/componentes.png), [fluxo principal](m2/fluxo-principal.png) e [cadastro do pet em 7 passos](m2/cadastro-pet-7-passos.png)"],
             ["[site-map.md](site-map.md) · [site-map.svg](site-map.svg)", "Mapa de navegação por perfil e seção, com os RF de cada tela"],
             ["[ifml/](ifml/README.md)", "Modelos IFML: os três da M2 (Figma) e dois do fluxo final"],
             ["[wireframes/](wireframes/README.md)", f"As {len(w.TELAS)} telas da ML3, por perfil"],
             ["[guia-de-uso.md](guia-de-uso.md)", "Fluxos principais do tutor e do cuidador narrados em passos (DI-013)"],
         ])]
    wr("04-prototipo/README.md", "\n".join(L))

    # ---- conferência
    items = conf["items"]
    def veredito(o):
        if not o["ml3_code"]:
            return "Não existe mais"
        s = o["similarity"]
        return "Equivalente" if s >= 0.6 else ("Mesma tela, com mudanças" if s >= 0.4 else "Redesenhada")
    cont = {}
    for o in items:
        cont[veredito(o)] = cont.get(veredito(o), 0) + 1
    sem_rf = [t for t in w.TELAS if not t[3]]
    C = [head("Conferência com a página ML3 - FLUXO - SD", "Milestone 3 (Final)", "Protótipo"),
         f"Conferência feita em 01/12/2026 entre a documentação e as telas da página [ML3 - FLUXO - SD]({figma_node('2787:363')}) do Figma, "
         "o fluxo final sem pagamento, lida pelo Figma MCP (estrutura, textos e capturas de cada tela). Os dados ficam em `tools/figma_ml3.json` e `tools/conferencia_ml3.json`.\n",
         "## Resultado\n",
         f"* **A documentação anterior não batia com o fluxo final.** As 35 telas exportadas vinham das páginas antigas (FLUXO COMPLETO · PADRÃO, com divisórias e TODAS AQUI); "
         f"a página ML3 - FLUXO - SD tem {len(w.TELAS)} telas. Das 35: " + ", ".join(f"{v} {k.lower()}" for k, v in sorted(cont.items(), key=lambda x: -x[1])) + ".",
         f"* **Página certa:** a ML3 - FLUXO - SD é a [ML3 - FLUXO]({figma_node('2725:4')}) sem as 31 telas de pagamento, repasse, estorno, cobrança extra, disputa e financeiro. "
         "As telas de confirmação passam a dizer \"Combine o pagamento direto no chat\", de acordo com a ADR-002 e com o banco v5.",
         f"* **Corrigido:** as {len(w.TELAS)} telas foram exportadas para [wireframes/](wireframes/README.md) com novos IDs (T-PUB-01 a T-PUB-{sum(1 for t in w.TELAS if t[0].startswith('T-PUB')):02d}, "
         f"T-TUT-01 a T-TUT-{sum(1 for t in w.TELAS if t[0].startswith('T-TUT')):02d}, T-CUI-01 a T-CUI-{sum(1 for t in w.TELAS if t[0].startswith('T-CUI')):02d}). "
         "Requisitos, histórias, casos de uso, matriz, site map, IFML e guia de uso foram regenerados com elas.",
         "* **Os IDs T-* mudaram.** O ID antigo de cada tela e o equivalente novo estão na tabela abaixo.\n",
         "## Divergências de conteúdo encontradas\n",
         table(["#", "O que o protótipo mostra", "O que a documentação ou o banco diz", "Encaminhamento"], [
             ["1", f"Contas separadas: \"Dá para ter os dois, mas cada um é uma conta separada\" ({tel('A04')})",
              "O banco v5 usa uma conta por CPF com os dois papéis (ADR-001)", "Decidido: vale o banco (P2 encerrada). Texto da A04 corrigido no Figma em 01/12/2026"],
             ["2", f"Taxa de busca e entrega como valor de referência no resumo ({tel('SV08t')}, {tel('SV09t')})", "O banco v5 não tem coluna para a taxa", "Decidido: a taxa entra no total do serviço, sem coluna nova (P3 encerrada)"],
             ["3", "Seção 04 rotulada \"RF-10, RF-11, RF-24, RF-29, RF-33, RF-38\"", "RF-10 e RF-11 são foto de perfil e troca de senha; as telas da seção cobrem RF-20 a RF-24, RF-29, RF-33 e RNF-03",
              "Corrigido no Figma em 01/12/2026 (RF-20 a RF-24, RF-29, RF-33, RNF-03)"],
             ["4", "Seção 02 rotulada \"RF-48, RF-50, RF-53\"", "A seção também cobre a conta (RF-05, RF-08 a RF-13)", "Corrigido no Figma em 01/12/2026"],
             ["5", f"Tela de recusa do pedido ({tel('REQ_RECUSAR')}) na seção do chat do tutor", "A recusa é do cuidador (RF-37)", "Documentada no perfil do cuidador"],
             ["6", f"Central de suporte ({tel('SUP01')})", "Nenhum RF cobre suporte", "Registrada como suporte operacional da mediação (UC-17); L-10 encerrada"],
             ["7", "Disputas", "O banco tem `disputes` e `dispute_entries`, mas não há RF nem tela própria no fluxo final", "Mantidas como suporte operacional da mediação (UC-17, SUP01); L-06 encerrada"],
             ["8", f"Tutor do Rex com dois nomes: João Pedro ({tel('C03')}, {tel('CH_C01')}) e Carlos ({tel('RET01')}, {tel('C01')})", "Dado de exemplo inconsistente entre telas", "Corrigido no Figma em 01/12/2026: Carlos em todas as telas"],
             ["9", f"Perfil da Marina Rocha em \"São Paulo, SP\" ({tel('B07b')})", "O projeto é para Vilhena (RO)", "Corrigido no Figma em 01/12/2026, junto com o endereço de referência das telas de busca"],
         ]),
         "\n## Telas antigas e equivalentes no fluxo final\n",
         "Semelhança: proporção de textos iguais entre a tela antiga e a equivalente (1,00 = mesmos textos).\n",
         table(["ID antigo", "Tela antiga", "Página antiga", "Equivalente na ML3 - FLUXO - SD", "Semelhança", "Situação"],
               [[o["old_id"], o["old_name"], o["old_page"], tel(o["ml3_code"]) if o["ml3_code"] else "— (A04 escolhe o perfil; A08c confirma a conta de cuidador)",
                 f"{o['similarity']:.2f}".replace(".", ",") if o["similarity"] is not None else "—", veredito(o)] for o in items]),
         "\n## Telas sem requisito\n",
         table(["Tela", "Nome", "Assunto"], [[tel(t[6]), t[2], SEM_RF_MOTIVO[t[6]]] for t in sem_rf]),
         "\n## Como refazer a conferência\n",
         "1. Leia a página com `get_metadata` (nó `2787:363`) e salve seções, telas e textos em `tools/figma_ml3.json`.",
         "2. Capture cada seção com `get_screenshot` em escala 1 e rode `python -I export_wireframes.py PASTA ../docs` em `tools/`.",
         "3. Ajuste RF e US das telas novas em `tools/telas_ml3.py` e rode `sh build_docs.sh`."]
    wr("04-prototipo/conferencia-ml3.md", "\n".join(C))

    # ---- site map
    rows = []
    for k, n, p in PERFIS:
        for t in w.TELAS:
            if t[0].startswith(p):
                sec = next(s for s in secs if s[0] == t[7])
                rows.append([n, f"{sec[0]} · {sec[1]}", f"[{t[0]}](wireframes/{t[1]})", t[6], t[2], ", ".join(t[3]) or "—"])
    SM = [head("Site map", "Milestone 3 (Final)", "Protótipo"),
          "Mapa de navegação do Wagtail a partir da página ML3 - FLUXO - SD. A entrada é pública; depois do cadastro o usuário cai no início do papel escolhido. "
          "Tutor e cuidador navegam por uma barra inferior com quatro abas.\n",
          "![Site map](site-map.svg)\n",
          "## Navegação\n",
          table(["Perfil", "Abas da barra inferior", "Telas de entrada"], [
              ["Público", "—", f"{tel('A01')} (boas-vindas) → {tel('A04')} (escolha do perfil) → cadastro em 3 passos; {tel('A09')} para quem já tem conta"],
              ["Tutor", "Início · Agenda · Mensagens · Pets", f"{tel('T01')}, {tel('T02')}, {tel('T03')}, {tel('P01')}"],
              ["Cuidador", "Início · Agenda · Mensagens · Perfil", f"{tel('C01')}, {tel('C02')}, {tel('C03')}, {tel('C04')}"],
          ]),
          "\n* **Tutor:** do início saem a busca (tipo de serviço → período → localização → resultados → perfil do cuidador → chat → solicitação), "
          "os pets (lista → cadastro em 7 passos → ficha → edição, remoção ou óbito) e cada serviço, que segue as cinco etapas da seção 06 "
          "(pedido, termos, confirmação com pagamento combinado no chat, execução e conclusão com avaliação). Conta, notificações e privacidade ficam na seção 02.",
          "* **Cuidador:** do início (agenda de hoje) saem a agenda mensal, as mensagens, o perfil de oferta (preços de referência, agenda semanal, granularidade, espécies, filtros, "
          "pausa) e o selo (seção 08). Cada pedido segue o ciclo da seção 07: responder, aceitar os termos, executar, enviar o retorno sobre o pet e avaliar.",
          "* **Comum:** denúncia, bloqueio, endereço protegido e suporte (seção 09) abrem a partir do chat e do perfil.\n",
          "## Site map apresentado na Milestone 2\n",
          "Versão dos slides da M2 (exportada do Figma). O mapa acima é o do fluxo final.\n",
          "![Site map da Milestone 2](m2/site-map-m2.png)\n",
          "## Perfil → seção → tela\n",
          table(["Perfil", "Seção", "Tela", "Código no Figma", "Nome", "Requisitos"], rows)]
    wr("04-prototipo/site-map.md", "\n".join(SM))

    # ---- IFML
    IF = [head("Modelos IFML", "Milestone 3 (Final)", "Protótipo"),
          "Modelos de interação no padrão IFML (Interaction Flow Modeling Language, OMG) para os dois fluxos centrais do Wagtail. "
          "Cada contêiner de tela corresponde a uma tela da página ML3 - FLUXO - SD.\n",
          "## Notação\n",
          table(["Elemento", "Desenho", "Significa"], [
              ["ViewContainer", "Retângulo com título", "Tela ou janela"],
              ["ViewComponent", "Retângulo interno com estereótipo «List», «Details» ou «Form»", "Bloco de conteúdo da tela"],
              ["Event", "Círculo pequeno na borda", "Ação do usuário (toque em botão ou item)"],
              ["NavigationFlow", "Seta contínua", "Leva para outra tela"],
              ["Action", "Hexágono", "Processamento no sistema (grava, valida, notifica)"],
              ["DataFlow", "Seta tracejada", "Passagem de parâmetro (ex.: o cuidador escolhido)"],
          ]),
          "\n## 1. Tutor solicita serviço\n",
          "Da busca ao envio da solicitação (UC-02 e UC-03; RF-20 a RF-24, RF-33, RF-35, RF-36, RF-38).\n",
          "![IFML: tutor solicita serviço](ifml-tutor-solicitar-servico.svg)\n",
          f"Telas: {tel('B01', '../')} → {tel('B06', '../')} → {tel('B07', '../')} → {tel('CH01', '../')} → {tel('REQ01', '../')} → {tel('REQ03', '../')}. "
          f"A ação \"Verificar compatibilidade\" barra o envio de pet incompatível (RN04), mostra o motivo ({tel('REQ02', '../')}) e registra a tentativa; "
          f"a ação \"Criar solicitação\" grava o serviço como pendente e manda o cartão no chat ({tel('REQ04', '../')}).\n",
          "## 2. Cuidador responde ao pedido\n",
          "Da agenda à resposta (UC-06; RF-37, RF-49).\n",
          "![IFML: cuidador responde pedido](ifml-cuidador-responder-pedido.svg)\n",
          f"Telas: {tel('C01', '../')} → {tel('SV01c', '../')} → (aceitar) {tel('SV05c', '../')}, ou {tel('REQ_RECUSAR', '../')} (recusar com motivo) → {tel('SV02c', '../')}. "
          "As ações \"Aceitar pedido\" e \"Recusar pedido\" mudam o status do serviço e notificam o tutor.\n",
          "## Modelos IFML da Milestone 2 (Figma)\n",
          "Cada integrante modelou um trecho do protótipo na atividade ES-03, nas páginas individuais do Figma. As imagens são exportações dessas páginas.\n",
          table(["Integrante", "Trecho", "Telas equivalentes no fluxo final", "Figma"], [
              ["Amara Liz", "Cuidadores por perto → Solicitação do serviço", f"{tel('B06', '../')} → {tel('REQ01', '../')}", f"[ES-03 · Amara Liz]({figma_node('1219:127')})"],
              ["João Guerini", "Cadastro do pet → Meus pets", f"{tel('P09', '../')} → {tel('P01', '../')}", f"[ES-03 · João Guerini]({figma_node('1279:35')})"],
              ["Mariana Zorzi", "Escolher endereço de referência → Editar endereço", f"{tel('B02b', '../')} → {tel('T_END', '../')}", f"[ES-03 · Mariana Zorzi]({figma_node('1235:37')})"],
          ]),
          "\n![IFML da M2: busca e solicitação (Amara Liz)](ifml-m2-amara-busca-solicitacao.png)\n",
          "![IFML da M2: cadastro do pet (João Guerini)](ifml-m2-joao-cadastro-pet.png)\n",
          "![IFML da M2: endereço de referência (Mariana Zorzi)](ifml-m2-mariana-endereco.png)\n",
          "No modelo da Mariana, o componente da tela \"Escolher referência\" está rotulado como «List» Lista de pedidos, mas mostra endereços; o rótulo certo seria Lista de endereços."]
    wr("04-prototipo/ifml/README.md", "\n".join(IF))

    # ---- catálogo dos cards PT/TP
    TPI = {}
    for i in w.ISSUES:
        if re.match(r"TP-\d+ ·", i["title"]):
            TPI[i["title"].split(" ·")[0]] = i
    CT = [head("Catálogo de telas por card", "Milestone 3 (Final)", "Protótipo"),
          "Cada card de tela da Milestone 2 (TP-001 a TP-080, agrupados nos fluxos PT-01 a PT-16) ligado às telas que o atendem no fluxo final "
          f"(página [ML3 - FLUXO - SD]({figma_node('2787:363')})). Os títulos, os requisitos e os responsáveis vêm dos cards do board.\n",
          table(["Situação", "Cards"], [
              ["Atendido no fluxo final", sum(1 for k, v in TP_TELAS.items() if v and k not in TP_SITUACAO)],
              ["Adaptado", sum(1 for k in TP_SITUACAO if TP_SITUACAO[k].startswith("Adaptado"))],
              ["Padrão visual (sem tela própria)", sum(1 for k in TP_SITUACAO if TP_SITUACAO[k].startswith("Padrão"))],
              ["Fora do escopo (pagamento, ADR-002)", sum(1 for k in TP_SITUACAO if TP_SITUACAO[k].startswith("Fora"))],
          ], [":---", ":---:"]), ""]
    for pt in PTS:
        CT.append(f"## {pt['code']} · {pt['name']}\n")
        CT.append(f"**Épico:** {pt['epic']} · **Requisitos:** {', '.join(pt['rfs'])} · **Responsável:** {NAME_OF.get(pt['assignee'], pt['assignee'])}\n")
        rows = []
        for tp in pt["tps"]:
            info = TPS[tp]
            telas = ", ".join(tel(c) for c in TP_TELAS[tp]) or "—"
            rows.append([tp, info["name"], info["rf"], telas, TP_SITUACAO.get(tp, "Atendido")])
        CT.append(table(["Card", "Tela planejada", "Requisito", "Telas no fluxo final", "Situação"], rows))
        CT.append("")
    wr("04-prototipo/catalogo-telas.md", "\n".join(CT))

    # ---- wireframes
    WI = [head("Wireframes", "Milestone 3 (Final)", "Protótipo"),
          f"{len(w.TELAS)} telas da página ML3 - FLUXO - SD do Figma, exportadas em 393×852, com ID fixo por perfil. Fotos e textos são de exemplo.\n",
          table(["ID", "Código no Figma", "Tela", "Requisitos", "Histórias", "Figma"],
                [[f"[{t[0]}]({t[1]})", t[6], t[2], ", ".join(t[3]) or "—", ", ".join(t[4]) or "—", f"[nó {t[5]}]({figma_node(t[5])})"] for t in w.TELAS])]
    wr("04-prototipo/wireframes/README.md", "\n".join(WI))
    for k, n, p in PERFIS:
        ts = [t for t in w.TELAS if t[0].startswith(p)]
        P = [head(f"Wireframes · {n}", "Milestone 3 (Final)", "Protótipo"), f"{len(ts)} telas da página ML3 - FLUXO - SD. Voltar ao [índice dos wireframes](../README.md).\n"]
        cur = None
        for t in ts:
            if t[7] != cur:
                cur = t[7]
                sec = next(s for s in secs if s[0] == cur)
                P.append(f"## Seção {sec[0]} · {sec[1]}\n")
            P.append(f"### {t[0]} · {t[6]} · {t[2]}\n")
            P.append(f"**Requisitos:** {', '.join(t[3]) or '—'} · **Histórias:** {', '.join(t[4]) or '—'} · [abrir no Figma]({figma_node(t[5])})\n")
            P.append(f'<img src="{os.path.basename(t[1])}" alt="{t[0]} {t[2]}" width="260">\n')
        wr(f"04-prototipo/wireframes/{k}/README.md", "\n".join(P))

    def step(txt, codes):
        return f"{txt} " + ("(" + ", ".join(tel(c) for c in codes) + ")" if codes else "")
    G = [head("Guia de uso", "Milestone 3 (Final)", "Protótipo"),
         "Fluxos principais do Wagtail narrados em passos, com as telas da página ML3 - FLUXO - SD do Figma.\n",
         "## Tutor: do cadastro à avaliação\n",
         "1. " + step("Abra o Wagtail, passe pelas boas-vindas e escolha começar como tutor. Tutor e cuidador são papéis da mesma conta (uma por CPF, ADR-001); o papel de cuidador pode ser ativado depois.", ["A01", "A02", "A03", "A04"]),
         "2. " + step("Crie a conta em três passos: dados, CPF e senha.", ["A05", "A06", "A07", "A08"]),
         "3. " + step("Cadastre o pet em sete passos: foto e nome, idade e espécie, raça e porte, temperamento, alergias, medicações e revisão.", ["P01", "P03", "P09", "P10"]),
         "4. " + step("No início, toque em buscar: escolha o tipo de serviço, o período e a localização (atual ou endereço de referência).", ["T01", "B00", "B01", "B02"]),
         "5. " + step("Veja os cuidadores compatíveis por perto, com distância, preço, nota e selo; filtre e abra o perfil completo e as avaliações.", ["B03", "B05", "B06", "B07", "B09"]),
         "6. " + step("Converse pelo chat; o telefone pessoal não aparece.", ["CH01"]),
         "7. " + step("Monte a solicitação e revise antes de enviar. Se algum pet não for compatível, o envio é barrado com o motivo.", ["REQ01", "REQ02", "REQ03", "REQ04"]),
         "8. " + step("Acompanhe o pedido. Quando o cuidador aceitar, leia o termo de serviço até o fim e aceite; o serviço fica confirmado com os dois aceites.", ["SV01t", "SV04t", "TERM_OK", "SV08t"]),
         "9. Combine o pagamento direto com o cuidador pelo chat. O resumo mostra os valores de referência; o Wagtail não processa pagamentos ([ADR-002](../adr/ADR-002-pagamento-fora-da-plataforma.md)).",
         "10. " + step("Acompanhe o serviço em andamento e confirme a conclusão.", ["SV13t", "SV14t"]),
         "11. " + step("Avalie o cuidador com nota de 1 a 5, marcadores e comentário opcional.", ["SV15t", "AV01", "AV02"]),
         "\n**Outros caminhos do tutor**\n",
         "* " + step("Entrar com telefone ou e-mail; recuperar a senha.", ["A09", "A10", "A12"]),
         "* " + step("Cancelar um pedido ainda não confirmado, informando o motivo.", ["REQ_CANCEL", "SV03t"]),
         "* " + step("Editar o pet (o cuidador recebe um aviso no chat), removê-lo ou declarar o óbito.", ["P11", "P12_CHAT", "P13", "P17"]),
         "* " + step("Denunciar ou bloquear um usuário pelo chat.", ["SEC01", "SEC02", "SEC_BLK"]),
         "* " + step("Gerenciar a conta: dados, foto, endereço, senha, aparelhos conectados, notificações e exclusão.", ["T_CONTA", "T_END", "T_DEV1", "T_NOTIF_PREF", "T_EXCL1"]),
         "* " + step("Cadastro recusado quando o CPF está impedido.", ["BLK05"]),
         "\n## Cuidador: da configuração à avaliação\n",
         "1. " + step("Crie a conta escolhendo começar como cuidador.", ["A04", "A08c"]),
         "2. " + step("Configure o perfil de oferta: preços de referência, agenda semanal, granularidade por serviço, espécies e filtros de aceite.", ["C04", "CO01", "CO02", "CO03", "CO04", "CO05"]),
         "3. " + step("Acompanhe a agenda de hoje e a do mês.", ["C01", "C02"]),
         "4. " + step("Responda ao pedido pendente: aceite ou recuse com motivo.", ["SV01c", "REQ_RECUSAR"]),
         "5. " + step("Leia e aceite o termo de serviço; com os dois aceites o serviço fica confirmado e o pagamento é combinado no chat.", ["SV05c", "SV07c", "SV08c"]),
         "6. " + step("Realize o serviço e envie o retorno sobre o pet (alimentação, comportamento, medicação e foto).", ["SV13c", "RET01"]),
         "7. " + step("Avalie o tutor e o pet; para a categoria \"Outro\", descreva o problema.", ["SV15c", "AV03", "AV04", "AV05", "SV16c"]),
         "\n**Outros caminhos do cuidador**\n",
         "* " + step("Pausar o perfil até uma data, para sumir da busca.", ["CO07"]),
         "* " + step("Pedir o selo de profissional anexando o comprovante e acompanhar a análise.", ["SELO01", "SELO02", "SELO04", "SELO05"]),
         "\n> Pagamento, repasse, estorno, cobrança extra e histórico financeiro ficaram fora do escopo (ADR-002) e não têm telas no protótipo final."]
    wr("04-prototipo/guia-de-uso.md", "\n".join(G))


# ====================================================================== 05-modelagem
def modelagem():
    L = [head("Modelagem UML", "Milestone 3 (Final)", "Modelagem"),
         "Diagramas no estilo do Astah, em SVG (vetorial). Classes, sequência, atividades e estados partem do banco v5; os casos de uso seguem o catálogo do grupo (UC-01 a UC-17). "
         "Todos são gerados por [`tools/diagrams.py`](../../tools/diagrams.py).\n",
         "## Casos de uso\n",
         "Especificação de cada caso em [casos-de-uso.md](casos-de-uso.md).\n",
         "![Visão geral dos casos de uso](casos-de-uso.svg)\n",
         table(["Diagrama", "Casos de uso"], [
             ["[casos-de-uso.svg](casos-de-uso.svg)", "Visão geral, UC-01 a UC-17 (UC-09 a UC-11 ficam fora: pagamento fora do escopo, ADR-002)"],
             ["[casos-de-uso-conta-e-pets.svg](casos-de-uso-conta-e-pets.svg)", "UC-12, UC-13, UC-01"],
             ["[casos-de-uso-busca-e-contratacao.svg](casos-de-uso-busca-e-contratacao.svg)", "UC-02, UC-03, UC-05, UC-06, UC-08, UC-14"],
             ["[casos-de-uso-pos-servico-e-moderacao.svg](casos-de-uso-pos-servico-e-moderacao.svg)", "UC-04, UC-07, UC-15, UC-16, UC-17"],
         ]),
         "\n## Classes\n",
         "Classes de domínio derivadas do banco v5, uma figura por área. Os atributos usam os nomes das colunas; as chaves estrangeiras viraram associações com multiplicidade (`1`, `0..1`, `*`). "
         "Classes de outras áreas aparecem só com o nome, à esquerda.\n",
         table(["Área", "Diagrama"], [[AREA_TITLE[k], f"[classes-{k}.svg](classes-{k}.svg)"] for k, _, _ in AREAS]),
         "\nVersão consolidada para impressão e banca, com as 54 classes nos 6 domínios: [diagrama-uml-classes.html](diagrama-uml-classes.html) "
         "e [diagrama-uml-classes.pdf](diagrama-uml-classes.pdf) (feitos à mão na branch `_v01_guerini`, fora do `build_docs.sh`).\n",
         "\n## Sequência\n",
         table(["Cenário", "Casos de uso", "Requisitos", "Diagrama"], [
             ["Criar conta com CPF", "UC-12", "RF-01, RF-02, RF-07", "[seq-criar-conta.svg](seq-criar-conta.svg)"],
             ["Solicitar serviço pelo chat", "UC-03", "RF-36, RF-38", "[seq-solicitar-servico.svg](seq-solicitar-servico.svg)"],
             ["Aceitar solicitação e confirmar serviço", "UC-06, UC-08", "RF-37, RF-40 a RF-42", "[seq-confirmar-servico.svg](seq-confirmar-servico.svg)"],
         ]),
         "\n![Sequência: solicitar serviço](seq-solicitar-servico.svg)\n",
         "## Atividades e estados\n",
         table(["Diagrama", "Raias ou objeto", "Arquivo"], [
             ["Ciclo do serviço, da busca à avaliação", "Tutor, Sistema e Cuidador", "[ativ-ciclo-do-servico.svg](ativ-ciclo-do-servico.svg)"],
             ["Denúncia e bloqueio de conta", "Usuário, Sistema e Equipe da plataforma", "[ativ-denuncia.svg](ativ-denuncia.svg)"],
             ["Estados do serviço", "`services.status` (cada transição gravada em `service_status_history` por trigger)", "[estado-servico.svg](estado-servico.svg)"],
         ]),
         "\n![Estados do serviço](estado-servico.svg)\n",
         "### Outras entidades com ciclo de status\n",
         "Valores lidos das colunas `status` do [schema.sql](../06-banco-de-dados/schema.sql) (tabela trazida da branch `_v01_guerini`).\n",
         table(["Entidade", "Valores de `status`", "Ciclo resumido"], [
             [f"`{t}`", ", ".join(f"`{v}`" for v in status_enum(t)), ciclo] for t, ciclo in STATUS_CICLOS]),
         "",
         "## Restrições\n",
         "As regras que o diagrama de classes não mostra estão em OCL em [ocl/README.md](ocl/README.md). "
         "As mudanças de modelo desde a Milestone 2 estão em [ocl/divergencias-m2.md](ocl/divergencias-m2.md)."]
    wr("05-modelagem/README.md", "\n".join(L))

    C = [head("Casos de uso", "Milestone 3 (Final)", "Modelagem"),
         "Catálogo do grupo: UC-01 a UC-08 do PM Canvas, UC-09 a UC-11 de pagamento (fora do banco v5) e UC-12 a UC-17 acrescentados na Milestone 3. "
         "Diagramas em [casos-de-uso.svg](casos-de-uso.svg) e nos diagramas por área.\n",
         table(["ID", "Caso de uso", "Atores", "Requisitos", "Origem"],
               [[f"[{u[0]}](#{anchor(u[0] + ' · ' + u[1])})", u[1], actor_names(u[2]), rfs_of_range(u[3]), u[4]] for u in w.UCS]), ""]
    for u in w.UCS:
        code, name, act, rfs, orig = u
        sp = UC_SPECS[code]
        C.append(f"## {code} · {name}\n")
        telas = sorted({t for rf in rfs for t in w.TELAS_OF_RF.get(rf, [])}, key=lambda x: (x[:5], x))
        rows = [[f"*Atores:* {actor_names(act)}"], [f"*Requisitos:* {', '.join(rfs)}"]]
        if sp.get("pay"):
            rows.append([f"*Situação:* {PAY_NOTE}"])
            C.append(table([f"{code} · {name}"], rows))
            C.append("")
            continue
        rows += [[f"*Pré-condições:* {sp['pre']}"], [f"*Pós-condições:* {sp['pos']}"], ["*FLUXO PRINCIPAL:*"]]
        rows += [[f"{i}. {s}"] for i, s in enumerate(sp["main"], 1)]
        if sp["alt"]:
            rows.append(["*FLUXOS ALTERNATIVOS / EXCEÇÕES:*"])
            for t, ss in sp["alt"]:
                rows.append([f"*{t}:*"])
                rows += [[f"{i}. {s}"] for i, s in enumerate(ss, 1)]
        C.append(table([f"{code} · {name}"], rows))
        C.append("")
        C.append(f"**Telas:** {', '.join(f'[{t}](../04-prototipo/wireframes/{TEL[t][1]})' for t in telas) or '—'} · "
                 f"**Diagramas:** {', '.join(f'[{d}]({d})' for d in diagrams_of_uc(code)) or '— (fora do escopo, ADR-002)'} · "
                 f"**Tabelas:** {', '.join(f'`{t}`' for t in tables_of_uc(code)) or '—'}\n")
    wr("05-modelagem/casos-de-uso.md", "\n".join(C))

    O = [head("Restrições OCL", "Milestone 3 (Final)", "Modelagem"),
         "Regras do domínio que o diagrama de classes não mostra, escritas em OCL (Object Constraint Language) sobre as classes de [05-modelagem](../README.md). "
         "A coluna \"Onde é garantida\" diz se o banco v5 impõe a regra (trigger ou índice único) ou se ela depende da aplicação. "
         "O banco v5 não usa `CHECK`: as regras de valor ficam em triggers e ENUMs.\n",
         table(["ID", "Regra", "Onde é garantida", "Requisitos"], [[r[0], r[2], r[4], r[5]] for r in OCL_RULES]), ""]
    for r in OCL_RULES:
        O.append(f"## {r[0]} · {r[1]}\n")
        O.append(r[2] + "\n")
        O.append("```ocl\n" + r[3] + "\n```\n")
        O.append(f"**Onde é garantida:** {r[4]} · **Requisitos:** {r[5]}\n")
    O += ["## Regras que dependem só da aplicação\n",
          "OCL-08, OCL-09, OCL-10 e OCL-16 não têm garantia no banco v5. Ficam como candidatas a trigger ou `CHECK` numa próxima versão do script, "
          "ou como testes obrigatórios na implementação (critérios de aceite das histórias US-046, US-047, US-052 e US-053)."]
    wr("05-modelagem/ocl/README.md", "\n".join(O))

    D = [head("Divergências desde a Milestone 2", "Milestone 3 (Final)", "Modelagem"),
         "O que mudou no modelo entre a entrega da Milestone 2 e a versão atual (banco v5 e catálogo UC-01 a UC-17), e o que ainda não bate entre as fontes.\n",
         "## Banco de dados\n",
         table(["Item", "Milestone 2", "Agora (v5)", "Observação"], [
             ["Tabelas", "56", "54", "Saíram `service_fee_changes` e `extra_charges` (pagamento fora da plataforma, ADR-002)"],
             ["Chaves estrangeiras", "104", "99", "Efeito das tabelas removidas"],
             ["Triggers", "—", "21", "Imutabilidade, termo certo, papel de cuidador, avaliações, notificações essenciais, histórico e chat"],
             ["Índices compostos", "—", "26", "Documentados em [06-banco-de-dados](../../06-banco-de-dados/README.md#índices-de-performance)"],
         ]),
         "\n**Contagens citadas nos cards da M3.** DC-01 e DI-001 a DI-004 falam do script `petssiter_v2.sql` com 63 tabelas, 116 chaves estrangeiras e 23 triggers, "
         "e dos ajustes I-01 a I-21 do arquivo `alteracoes-banco-v2.md`. DI-005 cita os ajustes P-01 a P-06 de `alteracoes-banco-v3-performance.md`. "
         "Nenhum desses arquivos esteve no repositório; o script versionado é a v5 ([schema.sql](../../06-banco-de-dados/schema.sql)) e as contagens dela são as que valem. "
         "Os 21 triggers e os 26 índices da v5, documentados no [README do banco](../../06-banco-de-dados/README.md), consolidam as entregas de DI-004 e DI-005 (L-08 encerrada).\n",
         "## Casos de uso\n",
         "Os diagramas feitos no início da M3 usaram a numeração UC01 a UC21. Pela [ADR-009](../../adr/ADR-009-catalogo-de-casos-de-uso.md), vale o catálogo do grupo:\n",
         table(["Antigo", "Nome antigo", "Agora"], [[a, b, c] for a, b, c in UC_OLD_TO_NEW]),
         "\n## Regras do modelo\n",
         table(["Regra", "Na M2", "Agora", "Pendência"], [
             ["Contas de tutor e cuidador", "Separadas (RN07)", "Uma conta por CPF com dois papéis (`user_roles`, `active_role`)", "ADR-001 (P2 encerrada)"],
             ["Pagamento", "Pela plataforma (RF-54 a RF-61)", "Combinado no chat; sem tabelas", "P1, ADR-002"],
             ["Taxa de busca e entrega", "Valor próprio (RF-34)", "Só `pickup_mode` e o total do serviço", "P3 encerrada: a taxa entra no total"],
             ["Política de cancelamento", "Prevista (RF-39)", "Só quem cancelou, quando e o motivo", "P4"],
             ["Aceites e log de endereço", "Tabelas comuns", "Imutáveis por trigger (OCL-07)", "ADR-004"],
             ["Nota das avaliações", "Validada na aplicação", "Validada por trigger (OCL-01)", "—"],
         ]),
         "\n## Protótipo\n",
         f"Na M2 foram planejadas 80 telas (TP-001 a TP-080). A fonte atual é a página ML3 - FLUXO - SD, com {len(w.TELAS)} telas (T-*), sem pagamento: "
         "as telas de pagamento, repasse, estorno, cobrança extra e disputa da página ML3 - FLUXO saíram, de acordo com a ADR-002."]
    wr("05-modelagem/ocl/divergencias-m2.md", "\n".join(D))


# ====================================================================== 06-banco-de-dados
def banco():
    import json, subprocess
    sch = json.load(open(os.path.join(S, "schema.json"), encoding="utf-8"))
    T = {t["name"]: t for t in sch["tables"]}
    nt, nf, ntr = len(T), sum(len(t["fks"]) for t in T.values()), len(sch["triggers"])
    nc = sum(len(t["columns"]) for t in T.values())
    legacy = os.path.join(S, "..", "arquivos", "petssiter_v5.sql")  # fonte antiga, antes da reorganização
    if os.path.exists(legacy):
        os.makedirs(os.path.join(OUT, "06-banco-de-dados"), exist_ok=True)
        shutil.copyfile(legacy, os.path.join(OUT, "06-banco-de-dados", "schema.sql"))
    WRITTEN.append("06-banco-de-dados/schema.sql")
    subprocess.run([sys.executable, "-I", os.path.join(S, "gen_dict.py"), os.path.join(S, "schema.json"),
                    os.path.join(OUT, "06-banco-de-dados", "dicionario-de-dados.md")], check=True, stdout=subprocess.DEVNULL)
    WRITTEN.append("06-banco-de-dados/dicionario-de-dados.md")
    L = [head("Banco de dados", "Milestone 3 (Final)", "Banco de dados"),
         f"Banco `petssiter`, MySQL 8.0+ (InnoDB, `utf8mb4`), versão **v5**: **{nt} tabelas, {nc} colunas, {nf} chaves estrangeiras e {ntr} triggers**.\n",
         table(["Arquivo", "Conteúdo"], [
             ["[schema.sql](schema.sql)", "Script de criação (cria o schema do zero: `DROP SCHEMA IF EXISTS`)"],
             ["[dicionario-de-dados.md](dicionario-de-dados.md)", "Todas as tabelas com tipo, nulidade, padrão, chaves, índices e descrição de cada coluna"],
             ["[modelo-conceitual.svg](modelo-conceitual.svg)", "Entidades e relacionamentos principais, sem atributos"],
             ["[modelo-logico.svg](modelo-logico.svg)", "Modelo lógico completo (só chaves)"],
             ["modelo-logico-*.svg", "Modelo lógico de cada área, com todas as colunas"],
         ]),
         "\nPara criar o banco: `mysql -u root -p < schema.sql`.\n",
         "## Modelo conceitual\n",
         "![Modelo conceitual](modelo-conceitual.svg)\n",
         "## Modelo lógico\n",
         "Notação de engenharia de informação (pé de galinha), no estilo do Astah.\n",
         "![Modelo lógico completo](modelo-logico.svg)\n",
         table(["Área", "Tabelas", "Diagrama"], [[title, len(tabs), f"[modelo-logico-{k}.svg](modelo-logico-{k}.svg)"] for k, title, tabs in AREAS]),
         "\n## Triggers\n",
         table(["Grupo", "Triggers", "O que garantem"], [
             ["Registros imutáveis", 6, "`service_term_acceptances`, `user_term_acceptances` e `address_access_logs` não aceitam UPDATE nem DELETE (prova do aceite e LGPD)."],
             ["Aceite do termo certo", 2, "O aceite do cadastro precisa ser de termos de uso, e o aceite do serviço precisa ser do termo de serviço."],
             ["Papel de cuidador", 2, "Só quem tem o papel `caregiver` pode ter perfil de cuidador."],
             ["Avaliações", 6, "Nota de 1 a 5 e marcador do escopo certo (cuidador, tutor ou pet). O marcador \"Outro\" exige texto."],
             ["Notificações essenciais", 2, "Notificação essencial não pode ser desligada."],
             ["Histórico e chat", 3, "Grava cada mudança de status do serviço e atualiza a data da última mensagem da conversa."],
         ], [":---", ":---:", ":---"]),
         "\nA lista completa, trigger por trigger, está no fim do [dicionário de dados](dicionario-de-dados.md#triggers). As regras em OCL estão em [05-modelagem/ocl](../05-modelagem/ocl/README.md).\n",
         "## Índices de performance\n",
         f"Além das chaves primárias, das chaves únicas e dos índices que o MySQL cria para cada chave estrangeira, o banco v5 tem **{len(IDX)} índices compostos** para as consultas "
         "mais frequentes das telas. A coluna de filtro vem primeiro, e a de data ou ordenação vem por último, para a consulta aproveitar o índice também no `ORDER BY`.\n",
         table(["Tabela", "Índice (colunas)", "Consulta que atende"], [[f"`{t}`", f"({c})", u] for t, c, u in IDX]),
         "\nÍndices únicos que também protegem regras de negócio:\n",
         "* `messages (conversation_id, sender_id, client_message_id)`: impede mensagem duplicada quando o aparelho reenvia (RNF-04).",
         "* `conversations (tutor_id, caregiver_id)`: uma conversa por par tutor–cuidador.",
         "* `service_term_acceptances (service_id, party)`: um aceite do termo por parte em cada serviço (RN02).",
         "* `caregiver_reviews (service_id)`, `tutor_reviews (service_id)` e `pet_reviews (service_id, pet_id)`: uma avaliação por serviço (e por pet).",
         "* `users (cpf_hash)`: um cadastro por CPF (RN08).\n",
         "Os índices `caregiver_profiles (user_id, role)` e `users (id, active_role)` sustentam as chaves estrangeiras compostas que garantem o papel do usuário.\n",
         "## Pendências\n",
         "* **DI-004 e DI-005:** `alteracoes-banco-v2.md` e `alteracoes-banco-v3-performance.md` nunca estiveram no repositório. As seções [Triggers](#triggers) (21) e "
         "[Índices de performance](#índices-de-performance) (26) acima consolidam essas entregas para a v5 (L-08 encerrada). Não houve medição de tempo antes e depois (ver retrospectiva SWEBOK). "
         "Ficam para decidir: guardar o UUID como `BINARY(16)` em vez de `CHAR(36)` ([ADR-007](../adr/ADR-007-uuid-char36.md)) e manter a nota média do cuidador já calculada em uma coluna (`rating_avg`).",
         "* **P1 e P4:** pagamento fora do escopo e política de cancelamento seguem abertas. P2 (uma conta por CPF) e P3 (taxa no total do serviço) foram encerradas mantendo o banco como está "
         "(ver [lacunas](../07-rastreabilidade/lacunas.md))."]
    wr("06-banco-de-dados/README.md", "\n".join(L))


# ====================================================================== 07-rastreabilidade
def rastreabilidade():
    sch_tables = [t for _, _, tabs in AREAS for t in tabs]
    used = {t for v in w.TABLES_OF_RF.values() for t in v}
    L = [head("Rastreabilidade", "Milestone 3 (Final)", "Rastreabilidade"),
         "Liga cada requisito ao caso de uso que o realiza, às histórias, às telas, às tabelas do banco e aos diagramas. "
         "Os catálogos ficam em [`tools/wdata.py`](../../tools/wdata.py) e os documentos são gerados a partir deles.\n",
         "```text\nACT (ator) → UC (caso de uso) → RF/RNF (requisito) → US (história) → T-* (tela) → tabela do banco → diagrama UML\n```\n",
         "![Malha de rastreabilidade](malha-rastreabilidade.svg)\n",
         table(["Arquivo", "Conteúdo"], [
             ["[matriz.md](matriz.md)", "Matriz completa RF/RNF → UC, US, telas, tabelas e diagramas; e o índice inverso por caso de uso"],
             ["[lacunas.md](lacunas.md)", "O que não está coberto (requisito sem tabela ou sem tela, tabela sem requisito etc.) e as pendências P1 a P5"],
             ["[malha-rastreabilidade.svg](malha-rastreabilidade.svg)", "Visão gráfica: atores, casos de uso, áreas do banco, telas e diagramas"],
         ]),
         "\n## Cobertura\n",
         table(["Ligação", "Cobertos", "Total"], [
             ["RF com caso de uso", sum(1 for r in RF if ucs_of_req(r)), len(RF)],
             ["RF com histórias", sum(1 for r in RF if w.US_OF_REQ.get(r)), len(RF)],
             ["RF ativos com tabela no banco v5", sum(1 for r in RF if w.TABLES_OF_RF.get(r) and r not in FORA_ESCOPO), sum(1 for r in RF if r not in FORA_ESCOPO)],
             ["RF com tela no protótipo (T-*)", sum(1 for r in RF if w.TELAS_OF_RF.get(r)), len(RF)],
             ["RF com tela planejada na M2 (TP)", sum(1 for r in RF if TP_OF_RF.get(r)), len(RF)],
             ["Tabelas citadas por algum RF", sum(1 for t in sch_tables if t in used), len(sch_tables)],
             ["Casos de uso com diagrama de sequência", sum(1 for u in w.UCS if u[0] in w.SEQ_OF_UC), len(w.UCS)],
         ], [":---", ":---:", ":---:"])]
    wr("07-rastreabilidade/README.md", "\n".join(L))

    def diags_rf(rf):
        d = []
        for u in ucs_of_req(rf):
            for x in diagrams_of_uc(u):
                if x not in d and x != "casos-de-uso.svg":
                    d.append(x)
        for t in w.TABLES_OF_RF.get(rf, []):
            c = f"classes-{AREA_OF_TABLE[t]}.svg"
            if c not in d:
                d.append(c)
        return d
    M = [head("Matriz de rastreabilidade", "Milestone 3 (Final)", "Rastreabilidade"),
         "Uma linha por requisito. Diagramas ficam em [05-modelagem](../05-modelagem/README.md); telas em [04-prototipo/wireframes](../04-prototipo/wireframes/README.md); "
         "tabelas no [dicionário de dados](../06-banco-de-dados/dicionario-de-dados.md).\n",
         "## Requisito → artefatos\n"]
    rows = []
    for c in RF + RNF:
        tabs = w.TABLES_OF_RF.get(c, [])
        rows.append([f"**{c}**", REQS[c]["name"], ", ".join(ucs_of_req(c)) or "—", ", ".join(w.US_OF_REQ.get(c, [])) or "—",
                     ", ".join(w.TELAS_OF_RF.get(c, [])) or "—", ", ".join(TP_OF_RF.get(c, [])) or "—",
                     ", ".join(f"`{t}`" for t in tabs) if tabs else ("—" if c.startswith("RNF") else "**sem tabela (P1)**"),
                     ", ".join(diags_rf(c)) or "—"])
    M.append(table(["Requisito", "Nome", "UC", "Histórias", "Telas", "Telas M2 (TP)", "Tabelas", "Diagramas"], rows))
    M.append("\n## Caso de uso → artefatos\n")
    rows = []
    for u in w.UCS:
        rfs = u[3]
        us = [x for r in rfs for x in w.US_OF_REQ.get(r, [])]
        telas = sorted({t for r in rfs for t in w.TELAS_OF_RF.get(r, [])})
        rows.append([f"**{u[0]}**", u[1], actor_names(u[2]), rfs_of_range(rfs), len(us), ", ".join(telas) or "—", len(tables_of_uc(u[0])),
                     ", ".join(d for d in diagrams_of_uc(u[0]) if d != "casos-de-uso.svg")])
    M.append(table(["UC", "Nome", "Atores", "Requisitos", "Histórias", "Telas", "Tabelas", "Diagramas"], rows))
    M.append("\n## Regra de negócio → artefatos\n")
    M.append(table(["Regra", "Requisitos", "Tabelas e triggers", "Restrição OCL"],
                   [[r[0] + " " + r[1], ", ".join(r[4]), r[3], ", ".join(o[0] for o in OCL_RULES if r[0] in o[5]) or "—"] for r in RNS]))
    wr("07-rastreabilidade/matriz.md", "\n".join(M))

    sem_tela = [r for r in RF if not w.TELAS_OF_RF.get(r)]
    sem_tp = [r for r in RF if not TP_OF_RF.get(r)]
    sem_seq = [u[0] for u in w.UCS if u[0] not in w.SEQ_OF_UC and u[0] not in PAYMENT_UCS_SET]
    uc_sem_tela = [u[0] for u in w.UCS if not any(w.TELAS_OF_RF.get(r) for r in u[3])]
    tab_sem_rf = [t for t in sch_tables if t not in used]
    us_sem_tela = [u["code"] for u in USS if not any(u["code"] in t[4] for t in w.TELAS)]
    Lc = [head("Lacunas de rastreabilidade", "Milestone 3 (Final)", "Rastreabilidade"),
          "Lista gerada a partir da matriz: o que falta ligar e o que precisa de decisão. Cada lacuna tem um ID L-NN.\n",
          "## Lacunas\n",
          table(["ID", "Lacuna", "Itens", "Encaminhamento"], [
              ["L-01", "Requisito sem tabela no banco v5 (todos fora do escopo)", ", ".join(r for r in RF if not w.TABLES_OF_RF.get(r)), "Marcar como fora do escopo no board e no PM Canvas (P1, ADR-002)"],
              ["L-02", f"Requisito sem tela na ML3 ({len(sem_tela)})", ", ".join(sem_tela) or "—", "Desenhar no Figma ou registrar como fora do escopo"],
              ["L-03", f"Requisito sem tela planejada na M2 ({len(sem_tp)})", ", ".join(sem_tp) or "—", "Conferir no Figma (página TODAS AQUI)"],
              ["L-04", f"Caso de uso sem diagrama de sequência ({len(sem_seq)})", ", ".join(sem_seq), "Prioridade sugerida: UC-02 (busca) e UC-17 (moderação)"],
              ["L-05", f"Caso de uso sem tela exportada ({len(uc_sem_tela)})", ", ".join(uc_sem_tela) or "—", "UC de pagamento ficam fora (P1); os demais dependem de L-02"],
              ["L-06", f"Tabela do banco que nenhum RF cita ({len(tab_sem_rf)})", ", ".join(f"`{t}`" for t in tab_sem_rf) or "—",
               "**Encerrada.** " + ("Todas registradas como suporte operacional (ver abaixo)" if all(t in SUP_OP for t in tab_sem_rf) else "Faltam: " + ", ".join(t for t in tab_sem_rf if t not in SUP_OP))],
              ["L-10", "Tela do protótipo sem requisito", ", ".join(f"{t[0]} ({t[6]})" for t in w.TELAS if not t[3]), "**Encerrada.** SUP01 é a entrada da mediação operacional (UC-17, `disputes`), sem RF próprio"],
              ["L-07", f"História sem tela exportada ({len(us_sem_tela)} de {len(USS)})", "ver matriz", "Mesma ação de L-02"],
              ["L-08", "Artefato citado em card e ausente no repositório", "`alteracoes-banco-v2.md` (DI-004), `alteracoes-banco-v3-performance.md` (DI-005)",
               "**Encerrada.** Os arquivos nunca estiveram no repositório; os 21 triggers e 26 índices da v5 no [README do banco](../06-banco-de-dados/README.md) consolidam as entregas. Sem benchmark medido"],
              ["L-09", "Monitorias, autoavaliação e nota do cliente sem registro", "[monitorias.md](../08-qualidade/monitorias.md), [09-entregas](../09-entregas/README.md)", "Preencher com as datas e notas reais"],
          ]),
          "\n## Tabelas de suporte operacional\n",
          "Tabelas sem RF próprio que ficam no banco v5 para a operação da plataforma (decisão da equipe em 01/12/2026, sem mudar o `schema.sql`).\n",
          table(["Tabela", "Uso", "Ligada a"], [[f"`{t}`", u, l] for t, u, l in SUPORTE_OPERACIONAL]),
          "\n## Pendências de consistência com o banco\n",
          "Pontos em que requisitos e banco v5 não diziam a mesma coisa. P2 e P3 foram decididas pela equipe em 01/12/2026 mantendo o banco; P1, P4 e P5 seguem abertas.\n",
          table(["ID", "Pendência", "Requisitos", "O que o banco v5 faz", "Decisão", "Situação"], [list(p) for p in PENDENCIAS])]
    wr("07-rastreabilidade/lacunas.md", "\n".join(Lc))


PAYMENT_UCS_SET = set(w.PAYMENT_UCS)
SUP_OP = {t for t, _, _ in SUPORTE_OPERACIONAL}


# ====================================================================== 08-qualidade
def qualidade():
    L = [head("Qualidade", "Milestones 1 a 3", "Qualidade"),
         table(["Arquivo", "Conteúdo"], [
             ["[monitorias.md](monitorias.md)", "Registro das monitorias de cada milestone (orientações recebidas e o que virou card)"],
             ["[retrospectiva-swebok.md](retrospectiva-swebok.md)", "O que a equipe praticou em cada área de conhecimento do SWEBOK"],
             ["[retrospectiva-final.md](retrospectiva-final.md)", "Balanço do semestre: métricas, dificuldades, aprendizados e o que manter"],
         ]),
         "\nPráticas de qualidade usadas no projeto: revisão por outro integrante antes de fechar cada card, critérios de aceite com cenário de exceção, "
         "regras críticas garantidas por trigger no banco e rastreabilidade de ponta a ponta ([07-rastreabilidade](../07-rastreabilidade/README.md))."]
    wr("08-qualidade/README.md", "\n".join(L))

    Mo = [head("Monitorias", "Milestones 1 a 3", "Qualidade"),
          "Registro das monitorias previstas nos templates de milestone do GitLab. O que não está no export do board nem nos registros da equipe "
          "fica como _a preencher_; nada aqui foi inventado.\n",
          table(["Milestone", "Semana prevista", "Data", "Participantes", "Orientações recebidas", "O que virou card"], [
              ["Milestone 1", "5ª semana", "_a preencher_", "_a preencher_", "Priorização e padronização do board (ver registro abaixo)", "_a preencher_"],
              ["Milestone 2", "10ª semana", "_a preencher_", "_a preencher_", "Alinhar Figma e banco; tirar o pagamento (ver registro abaixo)", "_a preencher_"],
              ["Milestone 3 (Final)", "16ª semana", "_a preencher_", "_a preencher_", "_a preencher_", "_a preencher_"],
          ]),
          "\n## Registro de verificações\n",
          "Verificações de qualidade feitas no fechamento de cada milestone (trazidas da branch `_v01_guerini`). Uma linha nova por medição; os registros anteriores não são apagados.\n",
          table(["Data", "Verificação", "Resultado observado", "Encaminhamento"], [
              ["15/09/2026", "Revisão de fechamento da Milestone 1",
               "PM Canvas, RFP, requisitos iniciais, histórias e métricas entregues (196 entregas no board, lead time médio de 15,8 dias). Pendências de priorização e padronização do board.",
               "Atualizar todo dia as labels `workflow::` e manter a rastreabilidade RF → US → card."],
              ["20/10/2026", "Revisão de fechamento da Milestone 2",
               "Wireframes, site map, UML e EER entregues (147 entregas, lead time médio de 10,7 dias). Telas do Figma e banco evoluindo em paralelo; EER visual ainda com 56 tabelas.",
               "Consolidar a página única ML3 - FLUXO - SD no Figma e alinhar o banco à saída do pagamento ([ADR-002](../adr/ADR-002-pagamento-fora-da-plataforma.md))."],
              ["01/12/2026", "Auditoria estrutural da Milestone 3 (`schema.sql` × dicionário × UML × documentação)",
               f"`schema.sql` com {len(w.SCHEMA['tables'])} tabelas e {len(w.SCHEMA['triggers'])} triggers, sem tabelas financeiras; dicionário e classes alinhados ao script.",
               "Lacunas em [lacunas.md](../07-rastreabilidade/lacunas.md) e divergências em [divergencias-m2.md](../05-modelagem/ocl/divergencias-m2.md)."],
              ["_a preencher_", "Monitoria presencial da Milestone 3 com a orientação da disciplina", "_a preencher_ (parecer e ajustes pedidos)",
               "Registrar antes do fechamento de [milestone-3.md](../09-entregas/milestone-3.md)."],
          ]),
          "\n## Orientações já registradas em outros artefatos\n",
          table(["Orientação", "Onde está registrada", "Encaminhamento"], [
              ["Avaliar app nativo em vez de site responsivo", "Origem do RNF-01 (\"conflito com sugestão da mentoria\")", "Decisão em aberto ([ADR-008](../adr/ADR-008-site-responsivo-ou-app-nativo.md))"],
              ["Conferir o template da milestone antes de abrir os cards", "Dificuldades da M2 (documentação listava entregas diferentes)", "Cards da M3 abertos a partir do template"],
          ]),
          "\n## Como registrar\n",
          "Depois de cada monitoria, preencha a linha da milestone e abra um card para cada orientação que gerar trabalho, citando a monitoria na descrição."]
    wr("08-qualidade/monitorias.md", "\n".join(Mo))

    Sw = [head("Retrospectiva pelo SWEBOK", "Milestone 3 (Final)", "Qualidade"),
          "Balanço do projeto pelas áreas de conhecimento do SWEBOK (Guide to the Software Engineering Body of Knowledge, IEEE). "
          "Para cada área: o que a equipe praticou, onde está a evidência e o que melhorar.\n",
          table(["Área de conhecimento", "O que fizemos", "Evidência", "O que melhorar"], [list(s) for s in SWEBOK])]
    wr("08-qualidade/retrospectiva-swebok.md", "\n".join(Sw))

    Rf = [head("Retrospectiva final", "Milestone 3 (Final)", "Qualidade"),
          "Balanço do semestre a partir das métricas do board e das dificuldades registradas nas entregas. As seções de autoavaliação e nota do cliente "
          "são preenchidas pela equipe na apresentação final.\n",
          "## Números do semestre\n",
          table(["Métrica", "Milestone 1", "Milestone 2", "Milestone 3"], [
              ["Cards", S1["total"], S2["total"], S3["total"]],
              ["Lead time médio (dias)", dias(S1["lead"][0]), dias(S2["lead"][0]) + " (lote)", dias(S3["lead"][0])],
              ["Cycle time médio (dias)", dias(S1["cycle"][0]), dias(S2["cycle"][0]) + " (lote)", dias(S3["cycle"][0])],
              ["Pico de WIP", S1["wip_pico"], S2["wip_pico"], S3["wip_pico"]],
          ], [":---", ":---:", ":---:", ":---:"]),
          "\nDetalhes e definições em [02-processo/metricas](../02-processo/metricas/README.md).\n",
          "## Dificuldades e aprendizados\n",
          table(["Dificuldade", "Aprendizado"], [
              ["A documentação da matéria listava entregas diferentes para o Milestone 2", "Conferir o template da milestone no GitLab antes de abrir os cards"],
              ["Banco e telas evoluíram em paralelo e divergiram", "Conferir cada tela contra o banco antes de fechar o modelo"],
              ["Telas copiadas em várias páginas do Figma, cada uma numa versão", "Ter uma página de fluxo padrão como fonte única das telas"],
              ["Mudança de escopo (ex.: pagamento fora da plataforma) não voltou para os RF", "Mudança de escopo precisa voltar para o RF e para o board"],
              ["O banco passou por cinco versões até a v5", "Registrar cada ajuste (triggers, índices, tabelas removidas) no card da versão"],
              ["Cards da M2 registrados em lote depois do trabalho", "Mover o card para Doing quando o trabalho começa; só assim o cycle time mede algo"],
              ["Numeração de casos de uso diferente entre catálogo e diagramas", "Uma fonte única de IDs (tools/wdata.py) e documentos gerados a partir dela"],
          ]),
          "\n## O que manter\n",
          "* Critérios de aceite em Gherkin com cenário de exceção em toda história e tela.",
          "* Regras críticas garantidas no banco (triggers e índices únicos), não só na aplicação.",
          "* Revisão por outro integrante antes de fechar o card.\n",
          "## O que mudar num próximo semestre\n",
          "* Registrar as monitorias e as horas trabalhadas no dia em que acontecem.",
          "* Versionar no repositório cada versão do banco junto com o arquivo de alterações.",
          "* Respeitar o WIP de 1 card por pessoa também perto do prazo.\n",
          "## Autoavaliação 360°\n",
          "Preencher coletivamente (modelo em [templates/autoavaliacao-360.md](../templates/autoavaliacao-360.md)).\n",
          table(["Integrante", "Contribuição", "Observações"], [[n, "_a preencher_", "_a preencher_"] for n, _, _ in TEAM]),
          "\n## Nota do cliente\n",
          "_A preencher com a nota e o comentário do cliente na apresentação final._"]
    wr("08-qualidade/retrospectiva-final.md", "\n".join(Rf))


# ====================================================================== 09-entregas
def entregas():
    E = [head("Entregas", "Milestones 1 a 3", "Entregas"),
         "Um arquivo por milestone, com o checklist do template do GitLab e onde está cada item nesta documentação.\n",
         table(["Milestone", "Período", "Entrega", "Conteúdo planejado", "Situação", "Arquivo"],
               [[m[0], m[1], m[2], m[3], m[4], f"[milestone-{i}.md](milestone-{i}.md)"] for i, m in enumerate(MILESTONES, 1)]),
         "\nAvaliação da Fábrica: 15/12/2026."]
    wr("09-entregas/README.md", "\n".join(E))
    equipe = table(["Integrante", "Usuário", "Frentes no board"], [[n, f"`{u}`", f] for n, u, f in TEAM])
    desc = ("O Wagtail liga tutores de pets a cuidadores do bairro, do primeiro contato ao fim do serviço: cadastro dos pets, busca por proximidade e compatibilidade, "
            "chat, solicitação formal, termo de serviço aceito pelos dois lados e avaliação nos dois sentidos. Visão completa em [01-visao](../01-visao/README.md).")
    met = {1: S1, 2: S2, 3: S3}

    def metricas(n):
        s = met[n]
        out = [table(["Métrica", "Valor"], [
            ["Cards no período", s["total"]], ["Concluídos", s["fechadas"]],
            ["Cycle time (média · mediana)", f"{dias(s['cycle'][0])} · {dias(s['cycle'][1])} dias"],
            ["Lead time (média · mediana)", f"{dias(s['lead'][0])} · {dias(s['lead'][1])} dias"],
            ["Throughput", f"{dias(s['vazao'])} cards por semana"], ["WIP (pico diário)", s["wip_pico"]],
            ["Rework rate", f"{s['retrabalho']} de {s['total']} cards voltaram para Doing ({round(100 * s['retrabalho'] / s['total'])}%)"]])]
        if n == 1:
            out.append("\nNúmeros apresentados nos slides (leitura das colunas do board e painel FSLab): throughput de 196 issues, lead time médio de 15,8 dias, "
                       "cycle time mediano de 1 h, WIP 0 e 1% de retrabalho. Entregas por pessoa: Erik Vinícius 52, Amara Liz 51, Mariana Zorzi 48 e João Guerini 45.")
        if n == 2:
            out.append("\nNúmeros apresentados nos slides (painel do FSLab): throughput de 147 entregas, lead time médio de 10,7 dias, WIP de 6 no dia da apresentação e "
                       "cycle time mediano abaixo de 1 hora. Entregas por pessoa: Amara Liz 59, João Guerini 56, Mariana Zorzi 26 e Erik Vinícius 6. "
                       "O export mostra que os 96 cards de protótipo foram criados e fechados em lote em 12 e 13/10.")
        if n == 3:
            out.append("\nNúmeros apresentados nos slides (painel do FSLab, 27/10 a 08/12/2026): throughput de 11 entregas, lead time médio de 15,1 dias "
                       "e WIP de 3 (João 2, Mariana 1; idade média de 24 dias). Entregas por pessoa: Amara Liz 6, Mariana Zorzi 3 e João Guerini 2.")
        out.append("\nFonte e definições: [02-processo/metricas](../02-processo/metricas/README.md).")
        return "\n".join(out)

    items = {
        1: [("PM Canvas", 5, True, "[01-visao/pm-canvas.md](../01-visao/pm-canvas.md)"),
            ("Requisitos", 20, True, "[03-requisitos](../03-requisitos/README.md)"),
            ("Wireframes", 25, None, "Planejados para a E2 no PM Canvas; entregues na Milestone 2 ([04-prototipo](../04-prototipo/README.md))"),
            ("Site Map", 5, None, "Planejado para a E2; entregue na Milestone 2 ([site-map.md](../04-prototipo/site-map.md))"),
            ("Métricas do Processo", 20, True, "[02-processo/metricas](../02-processo/metricas/README.md)"),
            ("Apresentação", 15, True, "Apresentação da Milestone 1"),
            ("Auto-avaliação", 5, False, "_a preencher_"), ("Nota do Cliente", 5, False, "_a preencher_")],
        2: [("Modelagem do Banco de Dados", 15, True, "Primeira versão (56 tabelas); versão atual em [06-banco-de-dados](../06-banco-de-dados/README.md)"),
            ("Diagramas UML", 20, None, "Feitos na Milestone 3 ([05-modelagem](../05-modelagem/README.md))"),
            ("Protótipos", 25, True, "[04-prototipo](../04-prototipo/README.md): PT-01 a PT-16 e TP-001 a TP-080 no Figma ([catálogo](../04-prototipo/catalogo-telas.md)), "
             "IFML ([ifml](../04-prototipo/ifml/README.md)) e Design Thinking: [personas](../03-requisitos/personas/README.md), [mapas de empatia](../03-requisitos/mapa-de-empatia/README.md), "
             "[jornadas](../03-requisitos/jornadas-dos-usuarios/README.md) e [mapa de experiência](../03-requisitos/mapa-de-experiencia/README.md)"),
            ("Métricas do Processo", 15, True, "[02-processo/metricas](../02-processo/metricas/README.md)"),
            ("Apresentação", 15, True, "Página SLIDES MILESTONE 2 do Figma"),
            ("Auto-avaliação", 5, False, "_a preencher_"), ("Nota do Cliente", 5, False, "_a preencher_")],
        3: [("Modelagem do Banco de Dados", 10, True, "[06-banco-de-dados](../06-banco-de-dados/README.md): script v5, dicionário, modelos conceitual e lógico (DC-01)"),
            ("Diagramas UML", 20, True, "[05-modelagem](../05-modelagem/README.md): casos de uso, classes, sequência, atividades, estados e OCL (DC-02, DI-006 a DI-010)"),
            ("Processos", 5, True, "[02-processo](../02-processo/README.md): fluxo do processo e BPMN as-is"),
            ("Documentação do Projeto", 40, True, "Esta pasta `docs/` (índice em [README.md](../README.md)); requisitos (DI-012) e guia de uso (DI-013)"),
            ("Apresentação", 15, False, "Página SLIDES MILESTONE 3 do Figma (DI-018 em andamento)"),
            ("Auto-avaliação", 5, False, "_a preencher_ ([retrospectiva-final.md](../08-qualidade/retrospectiva-final.md#autoavaliação-360))"),
            ("Nota do Cliente", 5, False, "_a preencher_")],
    }
    dif = {1: [("Prioridade e origem de vários requisitos ficaram \"a validar\" com o cliente", "Registrar a validação na própria issue")],
           2: [("A documentação da matéria listava entregas diferentes para o Milestone 2", "Conferir o template da milestone no GitLab antes de abrir os cards"),
               ("Telas copiadas em várias páginas do Figma, cada uma numa versão", "Ter uma página de fluxo padrão como fonte única das telas"),
               ("Mudança de escopo (pagamento fora da plataforma) não voltou para os RF", "Mudança de escopo precisa voltar para o RF e para o board")],
           3: [("Banco e telas evoluíram em paralelo e divergiram", "Conferir cada tela contra o banco antes de fechar o modelo"),
               ("O banco passou por cinco versões até a v5", "Registrar cada ajuste no card da versão"),
               ("Numeração de casos de uso diferente entre catálogo e diagramas", "Uma fonte única de IDs e documentos gerados a partir dela")]}
    tpl = w.GL["templates"]
    for n, (name, per, data, plan, sit) in enumerate(MILESTONES, 1):
        tk = [k for k in tpl if k.startswith(name.split(" (")[0]) and "Autoavalia" not in k][0]
        cab = tpl[tk].split("\n")[0].replace("## ", "")
        mark = {True: "[x]", False: "[ ]", None: "[ ]"}
        D = [head(f"Entrega · {name}", name, "Entregas"),
             f"**Período:** {per} · **Entrega:** {data} · **Situação:** {sit}  ",
             f"**Template do GitLab:** {cab}\n",
             f"**Conteúdo planejado (PM Canvas):** {plan}.\n",
             "## Checklist de entrega\n",
             "\n".join(f"- {mark[ok]} {it} ({pts} pts): {onde}" for it, pts, ok, onde in items[n]),
             ("\nItens sem marcação e sem \"a preencher\" foram entregues em outra milestone, conforme o plano do PM Canvas.\n"
              if any(ok is None for _, _, ok, _ in items[n]) else ""),
             "## Descrição do produto\n", desc + "\n",
             "## Equipe\n", equipe + "\n",
             "## Métricas do processo (Kanban)\n", metricas(n) + "\n",
             "## Dificuldades encontradas e aprendizagem com o processo\n",
             table(["Dificuldade", "Aprendizagem"], [list(x) for x in dif[n]])]
        wr(f"09-entregas/milestone-{n}.md", "\n".join(D))


# ====================================================================== adr/ e templates/
def adr():
    A = [head("Registros de decisão (ADR)", "Milestones 2 e 3", "Decisões"),
         "Cada decisão que muda o banco ou o produto tem um registro curto: contexto, decisão e consequências. Modelo em [templates/adr.md](../templates/adr.md).\n",
         table(["ID", "Decisão", "Status", "Quando"], [[f"[{a['id']}]({a['id']}-{a['slug']}.md)", a["titulo"], a["status"], a["quando"]] for a in ADRS])]
    wr("adr/README.md", "\n".join(A))
    for a in ADRS:
        D = [f"# {a['id']} · {a['titulo']}\n", f"Fábrica de Software I · {a['quando']} · Decisões\n",
             f"**Status:** {a['status']}  ", f"**Rastreabilidade:** {a['refs']}\n",
             "## Contexto\n", a["contexto"] + "\n", "## Decisão\n", a["decisao"] + "\n",
             "## Consequências\n", "\n".join("* " + c for c in a["consequencias"])]
        wr(f"adr/{a['id']}-{a['slug']}.md", "\n".join(D))


def templates():
    tpl = w.GL["templates"]
    files = [("milestone-1.md", "Milestone 1.md"), ("milestone-2.md", "Milestone 2.md"), ("milestone-3.md", "Milestone 3 (Final).md"), ("autoavaliacao-360.md", "Autoavaliação 360.md")]
    for f, k in files:
        wr(f"templates/{f}", tpl[k])
    wr("templates/requisito.md", """## RF-NN — Nome do requisito

Descrição do que o sistema deve fazer, em uma ou duas frases, do ponto de vista do usuário.

### Caso de uso relacionado

UC-NN — Nome do caso de uso

**Tipo:** Funcional **Prioridade:** Essencial | Importante | Desejável **Origem:** reunião NN com o cliente **Épico:** Nome do épico

### Como se prova

Passos objetivos para conferir o requisito no protótipo ou no banco.

## Histórias deste requisito

- [ ] **US-NNN · Título da história**
- [ ] **US-NNN · Título da história**

## Critérios de aceite

- Requisito com ID, tipo, prioridade e origem registrados
- Todas as histórias vinculadas criadas e concluídas
- Revisado por outro integrante do grupo

/label ~"workflow::Opened" ~"type::Documentation"
""")
    wr("templates/historia-de-usuario.md", """## US-NNN — Título da história

**Como** [perfil], **quero** [ação], **para** [benefício].

**Requisito de origem:** RF-NN **Prioridade:** Essencial | Importante | Desejável **Tamanho:** XS | S | M | L

### Critérios de aceite

```gherkin
Dado   [contexto]
Quando [ação]
Então  [resultado esperado]

Dado   [contexto de exceção]
Quando [ação]
Então  [como o sistema reage]
```

### Checklist (Definition of Done)

- [ ] Requisito de origem identificado e rastreável (RF-NN)
- [ ] Ao menos um cenário de exceção nos critérios de aceite
- [ ] Prioridade definida com o cliente
- [ ] Label de tipo e tamanho aplicada na issue
- [ ] Revisada por outro integrante do grupo

/label ~"workflow::Opened" ~"type::Documentation"
""")
    wr("templates/tela-prototipo.md", """## TP-NNN — Nome da tela

**Tela(s) do protótipo:** descrição curta dos elementos da tela
**Requisito de origem:** RF-NN
**Work item pai:** PT-NN · Nome do fluxo
**Prioridade:** Importante
**Tamanho:** M

### Critérios de aceite

```gherkin
Dado   [contexto]
Quando [ação na tela]
Então  [o que a tela mostra]
```

### Checklist (Definition of Done)
- [ ] Tela(s) existem no Figma, na página FLUXO COMPLETO · PADRÃO
- [ ] Estado de exceção do cenário acima está desenhado
- [ ] Fluxo navegável (botões levam à próxima tela)
- [ ] Requisito de origem identificado e rastreável (RF-NN)
- [ ] Exportada para docs/04-prototipo/wireframes com ID T-<perfil>-NN
- [ ] Revisada por outro integrante do grupo
""")
    wr("templates/item-de-trabalho.md", """## DI-NNN — Nome do item

**Entregável:** o que fica pronto e onde (caminho em docs/ ou página do Figma)
**Critério de avaliação:** item do checklist da milestone (pontos)
**Work item pai:** DC-NN

### Critérios de aceite

```gherkin
Dado   [situação de partida]
Quando [produzo o entregável]
Então  [como se confere que está pronto]
```

### Checklist (Definition of Done)

- [ ] Entregável publicado no repositório (caminho em docs/)
- [ ] IDs fixos usados (RF, UC, US, T-*)
- [ ] Link adicionado no índice docs/README.md
- [ ] Revisado por outro integrante do grupo

> Card DC (guarda-chuva) não conta no limite de WIP. Vai para Doing quando a primeira filha começar e fecha quando todas as filhas estiverem em workflow::Closed.
""")
    wr("templates/adr.md", """# ADR-NNN · Título da decisão

Fábrica de Software I · Milestone N · Decisões

**Status:** Proposta | Aceita | Substituída por ADR-NNN | Em aberto
**Rastreabilidade:** RF-NN, RN-NN, UC-NN, PN

## Contexto

O problema e as forças em jogo (requisitos, restrições, prazos).

## Decisão

O que foi decidido, em uma ou duas frases, citando tabelas, telas ou documentos afetados.

## Consequências

* O que fica mais fácil.
* O que fica mais difícil ou pendente.
""")
    wr("templates/caso-de-uso.md", """## UC-NN · Nome do caso de uso

| UC-NN · Nome do caso de uso |
|:---|
| *Atores:* ACT-NN |
| *Requisitos:* RF-NN, RF-NN |
| *Pré-condições:* |
| *Pós-condições:* |
| *FLUXO PRINCIPAL:* |
| 1. |
| 2. |
| *FLUXOS ALTERNATIVOS / EXCEÇÕES:* |
| *A1: nome do desvio:* |
| 1. |

**Telas:** T-XXX-NN · **Diagramas:** arquivo.svg · **Tabelas:** `tabela`
""")
    wr("templates/documento.md", """# Título do documento

Fábrica de Software I · Milestone N · Assunto

Uma ou duas frases dizendo o que o documento traz e de onde vêm os dados.

## Seção

Conteúdo. Use os IDs fixos (ACT, UC, RF, RNF, RN, US, T-*) e links relativos para os outros documentos.
""")
    T_ = [head("Templates", "Milestones 1 a 3", "Modelos"),
          "Modelos de issue do GitLab e de documento usados pela equipe.\n",
          table(["Arquivo", "Uso"], [
              ["[milestone-1.md](milestone-1.md), [milestone-2.md](milestone-2.md), [milestone-3.md](milestone-3.md)", "Card de entrega de cada milestone (cópia dos templates do GitLab)"],
              ["[autoavaliacao-360.md](autoavaliacao-360.md)", "Autoavaliação coletiva ao fim de cada milestone"],
              ["[requisito.md](requisito.md)", "Issue de requisito (RF-NN ou RNF-NN)"],
              ["[historia-de-usuario.md](historia-de-usuario.md)", "Issue de história (RF-NN/US-NNN), com Gherkin"],
              ["[tela-prototipo.md](tela-prototipo.md)", "Issue de tela de protótipo (TP-NNN)"],
              ["[item-de-trabalho.md](item-de-trabalho.md)", "Issue de item de trabalho da M3 (DI-NNN)"],
              ["[caso-de-uso.md](caso-de-uso.md)", "Especificação de caso de uso"],
              ["[adr.md](adr.md)", "Registro de decisão"],
              ["[documento.md](documento.md)", "Cabeçalho padrão de qualquer documento de docs/"],
          ])]
    wr("templates/README.md", "\n".join(T_))




# ====================================================================== Design Thinking (03-requisitos)
def design_thinking():
    def telas(codes, base="../../"):
        return ", ".join(tel(c, base + "04-prototipo/") for c in codes)
    P = [head("Personas", "Milestone 2", "Design Thinking"),
         "Duas personas, uma por perfil, montadas a partir do problema levantado com o cliente (Matheus) e dos usuários de exemplo do protótipo final "
         "(página ML3 - FLUXO - SD). Cada item aponta as telas que atendem a persona.\n"]
    for pe in DD.PERSONAS:
        P.append(f"## {pe['titulo']}: {pe['nome']}\n")
        P.append(f"{pe['perfil']} (telas {telas(pe['telas_perfil'])})\n")
        P.append(table(["", "Descrição", "Telas"], [[f"**{k}**", v, telas(c) or "—"] for k, v, c in pe["itens"]]))
        P.append("")
    P.append("As dores das duas personas aparecem no [processo atual (BPMN as-is)](../../02-processo/bpmn/README.md).")
    wr("03-requisitos/personas/README.md", "\n".join(P))

    E = [head("Mapas de empatia", "Milestone 2", "Design Thinking"),
         "O que tutor e cuidador pensam, ouvem, veem e fazem antes do Wagtail, e o que ganham com ele. As personas estão em [personas](../personas/README.md).\n"]
    for nome, rows in DD.EMPATIA:
        E.append(f"## {nome}\n")
        E.append(table(["Quadrante", "Descrição"], [[f"**{k}**", v] for k, v in rows]))
        E.append("")
    wr("03-requisitos/mapa-de-empatia/README.md", "\n".join(E))

    X = [head("Mapa de experiência", "Milestone 2", "Design Thinking"),
         "Tutor e cuidador nas cinco fases do serviço no Wagtail, com o pagamento combinado no chat (ADR-002). A última coluna traz as telas do protótipo final de cada fase.\n",
         table(["Fase", "Tutor", "Cuidador", "Ponto de atenção", "Como o Wagtail responde", "Telas"],
               [[f"**{f}**", a, b, c, d, telas(cs)] for f, a, b, c, d, cs in DD.EXPERIENCIA])]
    wr("03-requisitos/mapa-de-experiencia/README.md", "\n".join(X))

    J = [head("Jornadas dos usuários", "Milestone 2", "Design Thinking"),
         "Etapas do tutor e do cuidador no fluxo principal do protótipo final, com as telas de cada etapa. O guia de uso narra os mesmos passos em "
         "[04-prototipo/guia-de-uso.md](../../04-prototipo/guia-de-uso.md).\n"]
    for nome, obj, etapas in DD.JORNADAS:
        J.append(f"## {nome}\n")
        J.append(f"**Objetivo:** {obj}\n")
        J.append(table(["Etapa", "O que acontece", "Telas"], [[f"{i}. **{e}**", d, telas(cs)] for i, (e, d, cs) in enumerate(etapas, 1)]))
        J.append("")
    wr("03-requisitos/jornadas-dos-usuarios/README.md", "\n".join(J))

    C = [head("Características dos requisitos", "Milestone 1", "Requisitos"),
         "A especificação segue a IEEE Std 830-1998. Cada requisito funcional (RF), não funcional (RNF) e regra de negócio (RN) deve ter as características abaixo.\n",
         table(["Característica", "Como o Wagtail atende", "Onde conferir"], [[f"**{a}**", b, c] for a, b, c in DD.CARACTERISTICAS])]
    wr("03-requisitos/caracteristicas-requisitos.md", "\n".join(C))


if __name__ == "__main__":
    readme(); changelog(); contributing(); visao(); processo(); requisitos(); prototipo(); modelagem(); banco()
    rastreabilidade(); qualidade(); entregas(); adr(); templates(); design_thinking()
    print(len(WRITTEN), "arquivos gerados em", OUT)
