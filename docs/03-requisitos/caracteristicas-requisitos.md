# Características dos requisitos

Fábrica de Software I · Milestone 1 · Requisitos

A especificação segue a IEEE Std 830-1998. Cada requisito funcional (RF), não funcional (RNF) e regra de negócio (RN) deve ter as características abaixo.

| Característica | Como o Wagtail atende | Onde conferir |
|:---|:---|:---|
| **Correto** | Reflete as necessidades levantadas com o cliente (Matheus) e o escopo atual, com o pagamento combinado no chat (ADR-002). | Origem registrada em cada requisito |
| **Não ambíguo** | Tem uma só leitura entre equipe, cliente, protótipo (página ML3 - FLUXO - SD) e banco (`schema.sql`). | Descrição e "como se prova" de cada RF |
| **Completo** | Cobre os fluxos principais, alternativos e de exceção do tutor e do cuidador, além das regras de privacidade (LGPD). | Especificação dos casos de uso UC-01 a UC-17 |
| **Consistente** | Não contradiz telas, diagramas e triggers; quando contradiz, a diferença vira pendência (P1 a P5). | [lacunas.md](../07-rastreabilidade/lacunas.md) |
| **Classificado por prioridade** | Essencial, Importante ou Desejável, com a label `prio::P1`, `P2` ou `P3` no board. | [backlog.md](backlog.md) |
| **Verificável** | Pode ser conferido por critérios de aceite em Gherkin (Dado / Quando / Então). | [historias-de-usuario.md](historias-de-usuario.md) |
| **Modificável e rastreável** | Tem ID fixo (RF-NN, RNF-NN, RNNN) ligado a histórias, casos de uso, telas, tabelas e diagramas. | [matriz.md](../07-rastreabilidade/matriz.md) |
