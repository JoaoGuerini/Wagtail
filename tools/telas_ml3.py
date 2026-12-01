"""Telas da página ML3 - FLUXO do Figma: requisitos e histórias de cada tela.

A lista de telas, a seção, o nó e os textos vêm de figma_ml3.json. Aqui fica só o que o Figma não diz de forma
estruturada: os RF e US que cada tela cobre (lidos do nome da tela, da seção e do conteúdo) e as exceções de perfil.
Quando o nome da tela no Figma já traz o RF ou a US entre parênteses, o valor daqui é o mesmo.
"""

# perfil de cada seção (pasta de wireframes e prefixo do ID T-*)
PERFIL_DA_SECAO = {"01": "pub", "02": "tutor", "03": "tutor", "04": "tutor", "05": "tutor",
                   "06": "tutor", "07": "cuidador", "08": "cuidador", "09": "tutor"}

# telas cujo perfil não é o da seção: código -> (perfil, código da tela depois da qual entra na numeração)
PERFIL_EXCECAO = {
    "REQ_RECUSAR": ("cuidador", "SV01c"),   # recusa feita pelo cuidador, desenhada na seção do chat
    "BLK05": ("pub", "A06_ERR"),            # CPF impedido aparece no cadastro, antes de existir conta
}

# ordem das seções na numeração de cada perfil
ORDEM_SECOES = {"pub": ["01", "09"], "tutor": ["02", "03", "04", "05", "06", "09"], "cuidador": ["08", "07", "05"]}

# código da tela -> (requisitos, histórias)
RF_US = {
    # 01 · Boas-vindas, cadastro e login
    "A01": (["RF-06"], ["US-011"]), "A02": (["RF-06"], ["US-011"]), "A03": (["RF-06"], ["US-011"]),
    "A04": (["RF-02", "RF-06"], ["US-003", "US-004"]), "A05": (["RF-01"], ["US-001"]), "A06": (["RF-07"], ["US-013"]),
    "A07": (["RF-01"], ["US-001"]), "A08": (["RF-01"], ["US-001"]), "A09": (["RF-03"], ["US-005", "US-006"]),
    "A10": (["RF-04"], ["US-007"]), "A11": (["RF-04"], ["US-008"]), "A12": (["RF-04"], ["US-007"]), "A13": (["RF-04"], []),
    "A06_ERR": (["RF-07"], ["US-013"]), "A07_ERR": (["RF-01"], ["US-002"]), "A08c": (["RF-01", "RF-02"], ["US-003"]),
    # 02 · Hubs do tutor, conta, notificações e privacidade
    "T01": (["RF-48"], ["US-092"]), "T02": (["RF-48"], ["US-093"]), "T03": (["RF-35"], ["US-041"]),
    "T_CONTA": (["RF-08"], ["US-104", "US-105"]), "T_NOTIF": (["RF-50"], ["US-096"]), "T_NOTIF_PREF": (["RF-50"], ["US-097"]),
    "T_NOTIF_ESS": (["RF-50"], ["US-097"]), "T_FOTO": (["RF-10"], ["US-108", "US-109"]), "T_DADOS1": (["RF-08"], ["US-104"]),
    "T_DADOS2": (["RF-09"], ["US-106"]), "T_END": (["RF-13"], ["US-114", "US-115"]), "T_PAG_SAVED": (["RF-54", "RNF-06"], ["US-068", "US-069"]),
    "T_PAG_ADD": (["RF-54"], ["US-031"]), "T_ACESSOS": (["RF-53"], ["US-131"]), "T_SENHA1": (["RF-11"], ["US-110"]),
    "T_SENHA2": (["RF-11"], ["US-110"]), "T_DEV1": (["RF-05"], ["US-010"]), "T_DEV2": (["RF-05"], ["US-010"]),
    "T_SAIR": (["RF-05"], ["US-009"]), "T_EXCL1": (["RF-12"], ["US-112", "US-113"]), "T_EXCL2": (["RF-12"], ["US-112"]),
    "T_DADOS_EDIT": (["RF-09"], ["US-106", "US-107"]),
    # 03 · Meus pets
    "P01": (["RF-15"], ["US-072", "US-073"]), "P02": (["RF-16"], ["US-074", "US-075"]), "P03": (["RF-14"], ["US-070", "US-071"]),
    "P04": (["RF-14"], ["US-070"]), "P05": (["RF-14"], ["US-070"]), "P06": (["RF-14"], ["US-070"]), "P07": (["RF-14"], ["US-070"]),
    "P08": (["RF-14"], ["US-070"]), "P09": (["RF-14"], ["US-070"]), "P10": (["RF-14"], ["US-071"]), "P11": (["RF-17"], ["US-076"]),
    "P11_REV": (["RF-17"], ["US-076"]), "P12": (["RF-17"], ["US-077"]), "P12_CHAT": (["RF-17", "RF-35"], []),
    "P13": (["RF-18", "RF-19"], []), "P14": (["RF-18"], ["US-079"]), "P15": (["RF-18"], ["US-078"]),
    "P16": (["RF-19"], ["US-080"]), "P17": (["RF-19"], ["US-080", "US-081"]),
    # 04 · Busca, localização, filtros e perfil do cuidador
    "B00": (["RF-33"], ["US-027"]), "B00b": (["RF-33"], ["US-028"]), "B01": (["RF-20"], ["US-116", "US-117"]),
    "B02": (["RF-21", "RNF-03"], ["US-118"]), "B02b": (["RF-13", "RNF-03"], ["US-133"]), "B02c": (["RNF-03"], ["US-132"]),
    "B03": (["RF-21", "RF-23"], ["US-118", "US-122"]), "B03_SELO": (["RF-23", "RF-29"], ["US-037"]), "B04": (["RF-21"], ["US-119"]),
    "B05": (["RF-22"], ["US-120"]), "B06": (["RF-22", "RF-23"], ["US-120"]), "B07": (["RF-24", "RF-46"], ["US-124", "US-088"]),
    "B07b": (["RF-24", "RF-29"], ["US-037"]), "B08": (["RF-29"], ["US-038"]), "B09": (["RF-24", "RF-46"], ["US-125", "US-089"]),
    "B_EMPTY": (["RF-22"], []), "B_PICK_PET": (["RF-22"], ["US-121"]), "MAP01": (["RF-21", "RNF-03"], []),
    # 05 · Chat interno e solicitação de serviço
    "CH01": (["RF-35"], ["US-039", "US-040"]), "CH02": (["RF-35"], []), "CH03": (["RF-35", "RF-12"], []),
    "REQ01": (["RF-36", "RF-33"], ["US-042"]), "REQ02": (["RF-38"], ["US-046"]), "REQ02b": (["RF-38"], ["US-047"]),
    "REQ03": (["RF-36"], ["US-043"]), "REQ04": (["RF-36"], ["US-042"]), "REQ_CANCEL": (["RF-39"], ["US-048", "US-049"]),
    "REQ_RECUSAR": (["RF-37"], ["US-044"]), "CH_OFFLINE": (["RNF-04"], ["US-134"]), "REQ_EDIT": (["RF-36"], ["US-043"]),
    # 06 · Ciclo de vida do serviço, tutor
    "SV01t": (["RF-36", "RF-48"], []), "SV02t": (["RF-37"], []), "SV03t": (["RF-39"], []),
    "SV04t": (["RF-40", "RF-41"], ["US-053"]), "SV06t": (["RF-40"], ["US-050"]), "TERM_OK": (["RF-40"], ["US-050"]),
    "SV07t": (["RF-40"], ["US-051"]), "SV08t": (["RF-41", "RF-42"], ["US-052", "US-054"]), "SV09t": (["RF-34"], ["US-029"]),
    "SV10t": (["RF-34"], ["US-030"]), "PAY01": (["RF-55"], ["US-056"]), "SV11t": (["RF-55"], []),
    "SV12t": (["RF-55", "RF-57"], ["US-057"]), "SV13t": (["RF-48"], []), "SV14t": (["RF-48"], []), "SV15t": (["RF-43"], []),
    "AV01": (["RF-43"], ["US-082"]), "AV02": (["RF-43"], ["US-083"]), "SV16t": (["RF-43"], []),
    "SV17t": ([], []), "SV18t": (["RF-59"], ["US-065"]), "SV19t": (["RF-59"], []), "COB02": (["RF-59"], ["US-065"]),
    "SV20t": (["RF-59"], ["US-065"]), "SV21t": (["RF-58"], ["US-063"]), "SV22t": (["RF-58"], ["US-062"]),
    "SV24t": (["RF-57"], ["US-060"]), "SV26t": (["RF-57", "RF-58"], ["US-060"]), "COMP_PDF": (["RF-57"], ["US-061"]),
    "SHARE_RES": (["RF-42"], ["US-055"]), "PAY_PIX": (["RF-55"], ["US-056"]), "TERM_FULL": (["RF-40"], ["US-051"]),
    "DISP01": ([], []), "DISP02": ([], []),
    # 07 · Ciclo de vida do serviço, cuidador
    "SV01c": (["RF-37"], ["US-044", "US-045"]), "SV02c": (["RF-37"], []), "SV05c": (["RF-40", "RF-41"], ["US-053"]),
    "SV06c": (["RF-40"], ["US-050"]), "SV07c": (["RF-40"], ["US-051"]), "SV08c": (["RF-41"], ["US-052"]),
    "SV12c": (["RF-55"], ["US-057"]), "SV13c": (["RF-49"], []), "SV14c": (["RF-49"], []), "RET01": (["RF-47"], ["US-090", "US-091"]),
    "SV15c": (["RF-56"], ["US-058"]), "AV03": (["RF-44", "RF-45"], ["US-084", "US-086", "US-087"]), "AV04": (["RF-44", "RF-45"], ["US-085"]),
    "AV05": (["RF-44"], []), "SV16c": (["RF-56"], ["US-059"]), "SV17c": (["RF-56"], []), "COB01": (["RF-59"], ["US-064"]),
    "SV18c": (["RF-59"], ["US-064"]), "SV19c": (["RF-59"], []), "SV20c": (["RF-59"], []), "SV21c": (["RF-39"], []),
    "SV22c": (["RF-58"], []), "SV24c": (["RF-56", "RF-57"], ["US-059"]), "DISP03": ([], []),
    # 08 · Hubs do cuidador, agenda, oferta, selo e financeiro
    "C01": (["RF-49"], ["US-094"]), "C02": (["RF-49"], ["US-095"]), "C02b": (["RF-49"], ["US-095"]), "C02c": (["RF-49"], ["US-095"]),
    "C02d": (["RF-49"], []), "C03": (["RF-35"], ["US-041"]), "CH_C01": (["RF-35"], ["US-039"]), "CH_C02": (["RF-35", "RF-52"], []),
    "C_NOTIF": (["RF-50"], ["US-096"]), "C04": (["RF-30"], ["US-021"]), "CO01": (["RF-25"], ["US-015", "US-016"]),
    "CO02": (["RF-26"], ["US-017", "US-018"]), "CO03": (["RF-32"], ["US-025"]), "CO03b": (["RF-32"], ["US-026"]),
    "CO04": (["RF-31"], ["US-023", "US-024"]), "CO05": (["RF-27"], ["US-019", "US-020"]), "CO06": (["RF-61"], ["US-033", "US-034"]),
    "CO07": (["RF-30"], ["US-022"]), "C_SAIR": (["RF-05"], ["US-009"]), "SELO01": (["RF-28"], ["US-035"]),
    "SELO02": (["RF-28"], ["US-035"]), "SELO03": (["RF-28"], ["US-036"]), "SELO04": (["RF-28"], ["US-036"]),
    "SELO05": (["RF-29"], ["US-037"]), "SELO06": (["RF-28"], ["US-036"]), "FIN01": (["RF-60"], ["US-066"]),
    "FIN02": (["RF-60"], ["US-067"]), "FIN03": (["RF-60"], ["US-067"]), "C02_PEDIDOS": (["RF-49", "RF-37"], []),
    "SELO_MOTIVO": (["RF-28"], ["US-036"]),
    # 09 · Segurança, denúncia, bloqueio e LGPD
    "SEC01": (["RF-51"], []), "SEC02": (["RF-51"], ["US-126"]), "SEC03": (["RF-51"], ["US-127"]), "SEC04": (["RF-51"], ["US-126"]),
    "SEC_ADDR01": (["RF-53"], ["US-130"]), "SEC_ADDR_EXC": (["RF-53"], ["US-130"]), "SEC_ADDR02": (["RF-53"], ["US-130", "US-131"]),
    "BLK01": (["RF-52"], ["US-129"]), "BLK02": (["RF-52", "RF-58"], ["US-129"]), "BLK03": (["RF-52"], ["US-128"]),
    "BLK04": (["RF-52"], []), "BLK05": (["RF-07", "RF-52"], ["US-014"]), "SUP01": ([], []),
    "SEC_BLK": (["RF-51"], []), "SEC_LIST": (["RF-51"], []),
}

# telas sem requisito que as cubra (funcionalidade desenhada sem RF)
SEM_RF_MOTIVO = {"SV17t": "disputa", "DISP01": "disputa", "DISP02": "disputa", "DISP03": "disputa", "SUP01": "suporte"}
