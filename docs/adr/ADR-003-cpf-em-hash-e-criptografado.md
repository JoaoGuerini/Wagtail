# ADR-003 · CPF guardado como hash único e cópia criptografada

Fábrica de Software I · Milestone 2 · Decisões

**Status:** Aceita  
**Rastreabilidade:** RN05, RN08, RF-07, RNF-05

## Contexto

O CPF é obrigatório (RN08) e é a base do banimento (RN05), mas é dado pessoal sensível (LGPD, RNF-05).

## Decisão

`users.cpf_hash` (único) identifica o CPF sem expô-lo; `users.cpf_encrypted` guarda a cópia criptografada e `cpf_last_digits` só os últimos dígitos para exibição. A lista de banidos (`banned_cpfs`) e as tentativas (`banned_cpf_attempts`) também usam só o hash.

## Consequências

* Um CPF banido não volta com outra conta.
* Consultas pelo CPF exigem gerar o hash na aplicação.
* O risco de cadastro com CPF de terceiro continua (registrado no PM Canvas).
