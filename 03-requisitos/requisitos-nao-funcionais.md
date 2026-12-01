# Requisitos Não Funcionais — Wagtail

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · 2026/2.

Requisitos de qualidade, usabilidade, arquitetura visual, confiabilidade e conformidade com a LGPD definidos para o **Wagtail — Petsitter de Bairro**, com método de verificação e evidências nos artefatos do repositório.

## Catálogo (`RNF-01` a `RNF-05`)

| ID | Categoria | Nome | Descrição | Histórias / Normas |
|---|---|---|---|---|
| **RNF-01** | Usabilidade | **Usabilidade mobile-first** | Interface projetada para smartphones (`393×852`), com alvos de toque adequados, passos guiados para cadastros longos (ex.: 7 passos do pet) e feedback claro de validação e estados vazios. | `US-098`, `US-099` |
| **RNF-02** | Usabilidade / UI | **Identidade visual por papel** | Diferenciação visual inequívoca entre papéis dentro do mesmo aplicativo: **roxo (`#3C0576`)** para Tutor, **verde (`#1F3029`)** para Cuidador e **amarelo/neutros (`#FFD85E`)** para área comum e onboarding. | `US-100`, `US-101` |
| **RNF-03** | Disponibilidade / UX | **Geolocalização resiliente** | A busca por proximidade deve utilizar GPS quando autorizado e aplicar fallback automático para o endereço de referência cadastrado quando a permissão for negada, informando qual referência está ativa. | `US-132`, `US-133` |
| **RNF-04** | Confiabilidade / Dados | **Integridade e auditoria no banco** | Regras críticas (imutabilidade de termos e logs de endereço, faixa de notas 1–5, escopo de tags, bloqueio de desativação de notificações essenciais e histórico automático de status de serviços) devem ser garantidas por chaves e triggers no SGBD MySQL. | `schema.sql` (`21 triggers`, `99 FKs`) |
| **RNF-05** | Segurança / Privacidade | **Privacidade e conformidade LGPD** | Senhas armazenadas em hash; CPF, endereço completo e mensagens criptografados (`BLOB`/`VARBINARY`); registro de aceite de termos com IP e suporte a solicitação de exclusão de dados pessoais. | `US-102`, `US-103`, Lei nº 13.709/2018 |

---

## Métodos de verificação e evidências atuais

| ID | Método de verificação | Evidência no repositório |
|---|---|---|
| **RNF-01** | Inspeção do protótipo no Figma (`ML3 - FLUXO - SD`) e revisão dos wireframes | [04-prototipo/wireframes/README.md](../04-prototipo/wireframes/README.md) · [cadastro_pet_7_passos.png](../img/wireframes/cadastro_pet_7_passos.png) |
| **RNF-02** | Inspeção da paleta de cores e variantes dos 30 componentes | [04-prototipo/README.md](../04-prototipo/README.md) · [componentes.png](../img/wireframes/componentes.png) |
| **RNF-03** | Inspeção do fluxo de busca e fallback de endereço (`B02`, `B02b`, `B02c`) | [04-prototipo/wireframes/tutor/README.md](../04-prototipo/wireframes/tutor/README.md) · [ifml_busca_solicitacao.png](../img/ifml_busca_solicitacao.png) |
| **RNF-04** | Inspeção estática das constraints e das 21 triggers no script SQL | [06-banco-de-dados/schema.sql](../06-banco-de-dados/schema.sql) · [05-modelagem/ocl/README.md](../05-modelagem/ocl/README.md) |
| **RNF-05** | Inspeção de colunas criptografadas, triggers `_no_update`/`_no_delete` e telas `SEC_ADDR*`, `T_ACESSOS`, `T_EXCL1/2` | [06-banco-de-dados/dicionario-de-dados.md](../06-banco-de-dados/dicionario-de-dados.md) · [ADR 0004](../adr/0004-privacidade-lgpd-criptografia-e-auditoria.md) |

## Veja também

* [Requisitos Funcionais](requisitos-funcionais.md)
* [Características dos Requisitos (IEEE 830)](caracteristicas-requisitos.md)
* [Monitorias de Qualidade](../08-qualidade/monitorias.md)
