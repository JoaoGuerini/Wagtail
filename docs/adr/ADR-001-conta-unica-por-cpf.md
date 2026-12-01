# ADR-001 · Uma conta por CPF, com os papéis de tutor e cuidador

Fábrica de Software I · Milestone 3 (banco v5) · Decisões

**Status:** Aceita · confirmada pela equipe em 01/12/2026 (P2 encerrada)  
**Rastreabilidade:** RN07, RN08, RF-02, US-004, P2

## Contexto

A RN07 do PM Canvas dizia que tutor e cuidador eram fluxos de conta separados: quem é cuidador precisaria de outra conta para ser tutor. O protótipo da M3 seguiu essa versão da RN07 (tela A04: "Dá para ter os dois, mas cada um é uma conta separada"). Ao mesmo tempo, a RN08 exige CPF no cadastro para impedir a volta de usuário banido, o que pede um cadastro único por CPF.

## Decisão

O banco usa uma conta por CPF (`users.cpf_hash` único). Os papéis ficam em `user_roles` (tutor, cuidador ou os dois) e o papel em uso fica em `users.active_role`. O perfil de cuidador só existe para quem tem o papel `caregiver` (chave estrangeira composta e trigger).

## Consequências

* O banimento por CPF vale para os dois papéis de uma vez.
* Em 01/12/2026 a equipe decidiu manter o modelo do banco: RN07, RF-02, US-003 e US-004 passaram a descrever a troca de papel na mesma conta.
* O texto da tela A04 foi corrigido no Figma em 01/12/2026 ("Dá para ter os dois papéis na mesma conta").
