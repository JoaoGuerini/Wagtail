# ADR-001 · Uma conta por CPF, com os papéis de tutor e cuidador

Fábrica de Software I · Milestone 3 (banco v5) · Decisões

**Status:** Aceita no banco v5 · em conflito com a RN07 e com o protótipo da M3 (P2)  
**Rastreabilidade:** RN07, RN08, RF-02, US-004, P2

## Contexto

A RN07 diz que tutor e cuidador são fluxos de conta separados: quem é cuidador precisa de outra conta para ser tutor. O protótipo da M3 segue a RN07 (tela A04: "Dá para ter os dois, mas cada um é uma conta separada"). Ao mesmo tempo, a RN08 exige CPF no cadastro para impedir a volta de usuário banido, o que pede um cadastro único por CPF.

## Decisão

O banco usa uma conta por CPF (`users.cpf_hash` único). Os papéis ficam em `user_roles` (tutor, cuidador ou os dois) e o papel em uso fica em `users.active_role`. O perfil de cuidador só existe para quem tem o papel `caregiver` (chave estrangeira composta e trigger).

## Consequências

* O banimento por CPF vale para os dois papéis de uma vez.
* A RN07, a US-004 ("atuar nos dois papéis com contas separadas") e o texto da tela A04 ficam em desacordo com o banco até a decisão do cliente.
* Se a decisão for manter o banco, o texto da A04 e a RN07 precisam falar em troca de papel na mesma conta; se for manter a RN07, o banco precisa aceitar uma conta por papel com o mesmo CPF.
