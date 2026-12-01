# Modelo de Caso de Uso — Wagtail

Fábrica de Software I · Modelagem UML (`UC01`–`UC08`+).

| Campo | Conteúdo |
|---|---|
| ID | `UCNN` (ex.: `UC01`) |
| Nome | Verbo no infinitivo e objeto (ex.: `Cadastrar pet`) |
| Ator principal | `Tutor`, `Cuidador`, `Visitante` ou `Staff` |
| Atores secundários | Sistema, Provedores de e-mail/SMS/push (fora da fronteira) |
| Pré-condições | Estado prévio exigido (ex.: conta ativa, papel `caregiver`, serviço `accepted`) |
| Gatilho | Evento ou ação do usuário que inicia o caso de uso |
| Pós-condições | Estado persistido no banco (`schema.sql`) após sucesso ou falha |

## Fluxo principal

1. O ator executa a ação inicial na tela correspondente (`ML3 - FLUXO - SD`).
2. O sistema valida as regras de negócio (`RN-XX`) e atualiza o estado.
3. O caso de uso é concluído.

## Fluxos alternativos e de exceção

| Passo | Condição | Tratamento esperado |
|---|---|---|
| 2a | Regra violada ou incompatibilidade | Mensagem clara ao usuário e registro em auditoria quando aplicável (ex.: `compat_block_attempts`) |

## Regras de negócio e OCL

* Regras `RN-XX` e invariantes `INV-XX` aplicáveis ([ocl/README.md](../05-modelagem/ocl/README.md)).

## Relacionamentos

* **Requisitos funcionais:** `RF-XX` ([requisitos-funcionais.md](../03-requisitos/requisitos-funcionais.md))
* **Histórias de usuário:** `US-XXX` ([historias-de-usuario.md](../03-requisitos/historias-de-usuario.md))
* **Telas Figma (`ML3 - FLUXO - SD`):** códigos das telas em [04-prototipo/](../04-prototipo/README.md)
* **Tabelas e triggers:** nomes exatos em [06-banco-de-dados/schema.sql](../06-banco-de-dados/schema.sql)

## Veja também

* [Casos de Uso](../05-modelagem/casos-de-uso/README.md)
* [Modelo de História de Usuário](historia-de-usuario.md)
* [Modelo de Requisito](requisito.md)
