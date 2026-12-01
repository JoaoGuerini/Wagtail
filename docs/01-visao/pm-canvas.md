# PM Canvas

Fábrica de Software I · Milestone 1 · Visão

Project Model Canvas elaborado na Milestone 1 e publicado em [fspet-kappa.vercel.app](https://fspet-kappa.vercel.app/).

![PM Canvas do Wagtail](pm-canvas.svg)

Versão publicada: [pm-canvas.png](pm-canvas.png) (captura) e [pm-canvas.html](pm-canvas.html) (página interativa da M1, como foi entregue).

## Por quê

**Justificativa**

* Tutores não têm com quem deixar o pet ao viajar ou trabalhar.
* A combinação atual é informal (conhecidos, grupos de bairro).
* Não há avaliação, filtro de compatibilidade nem termo de responsabilidade.

**Objetivo SMART:** entregar até 08/12/2026 o protótipo do sistema que permita ao tutor cadastrar pets e solicitar serviços.

**Benefícios**

* Facilidade e agilidade na busca por profissionais capacitados, para os tutores.
* Visibilidade e renda extra para os cuidadores.
* Segurança: termos, CPF, avaliação mútua e selo profissional.

## O quê

**Produto:** plataforma com perfis separados de Tutor e Cuidador. Serviços: hospedagem, passeio e busca/entrega. Formato em aberto: app nativo ou site responsivo.

**Requisitos:** RF-01 a RF-53 e RNF-01 a RNF-05 (lista completa em [03-requisitos](../03-requisitos/README.md)). RNF-06 (segurança de pagamento) saiu do escopo pela [ADR-002](../adr/ADR-002-pagamento-fora-da-plataforma.md).

## Quem

**Stakeholders e fatores externos:** cliente (Matheus), orientação da disciplina, usuários finais (tutores e cuidadores de Vilhena) e o próximo grupo que pode herdar o projeto. Concorrentes: DogHero, PetBacker, hotéis para pets e grupos informais.

**Equipe:** Amara Liz, Erik Vinícius, João Guerini, Mariana Zorzi, todos atuando na elicitação de requisitos, na modelagem de dados e nos wireframes.

## Como

**Premissas:** cliente disponível para validar decisões, demanda real em Vilhena e usuários com smartphone, navegador atualizado e GPS.

**Grupos de entregas:** E1 (15/09): PM Canvas, requisitos e métricas · E2 (20/10): wireframes, protótipos e site map no Figma · E3 (08/12): modelagem do banco de dados.

**Restrições:** prazo limitado ao calendário da disciplina e orçamento fixo de R$ 12.613,20.

## Quando e quanto

**Riscos:** complexidade do chat em tempo real, banimento por CPF contornado com documento de terceiro, perda de contexto na troca de grupo e exposição de dados sensíveis (LGPD).

**Linha do tempo:** 21 encontros às terças, de 4 h cada.

**Custos:** R$ 12.000,00 de equipe (4 pessoas × 150 h × R$ 20,00/h) e R$ 613,20 de ferramenta de IA (6 meses a US$ 20,00). Total: R$ 12.613,20.

## Como os riscos foram tratados

| Risco | Tratamento no modelo de dados |
|:---|:---|
| Chat em tempo real | Mensagens com `client_message_id` único por remetente, para não duplicar no reenvio (RNF-04) |
| Banimento contornado | Hash único do CPF, lista `banned_cpfs` e registro de tentativas em `banned_cpf_attempts` (RN05, RN08) |
| Exposição de dados sensíveis | Colunas `*_encrypted` e log imutável de acesso ao endereço em `address_access_logs` (RNF-05) |
| Perda de contexto na troca de grupo | Documentação em `docs/` com IDs fixos e rastreabilidade (esta pasta) |
