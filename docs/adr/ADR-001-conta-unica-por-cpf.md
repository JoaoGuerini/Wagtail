# ADR-001 · Uma conta por CPF, com os papéis de tutor e cuidador

Fábrica de Software I · Milestone 3 (banco v5) · Decisões

**Status:** Aceita no banco v5 · aguarda validação com o cliente (P2)  
**Rastreabilidade:** RN07, RN08, RF-02, US-004, P2

## Contexto

A RN07 diz que tutor e cuidador são fluxos de conta separados: quem é cuidador precisa de outra conta para ser tutor. Ao mesmo tempo, a RN08 exige CPF no cadastro para impedir a volta de usuário banido, o que pede um cadastro único por CPF.

## Decisão

O banco usa uma conta por CPF (`users.cpf_hash` único). Os papéis ficam em `user_roles` (tutor, cuidador ou os dois) e o papel em uso fica em `users.active_role`. O perfil de cuidador só existe para quem tem o papel `caregiver` (chave estrangeira composta e trigger).

## Consequências

* O banimento por CPF vale para os dois papéis de uma vez.
* A RN07 e a US-004 ("atuar nos dois papéis com contas separadas") ficam em desacordo com o banco até a decisão do cliente.
* A interface precisa de uma troca de papel na mesma conta.
