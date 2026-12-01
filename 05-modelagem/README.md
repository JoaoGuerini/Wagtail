# Modelagem UML — Wagtail (Petsitter de Bairro)

Documentação comportamental e estrutural da plataforma **Wagtail**, alinhada ao protótipo final sem processamento de pagamentos no app (`ML3 - FLUXO - SD`) e ao esquema de banco de dados [schema.sql](../06-banco-de-dados/schema.sql) (**54 tabelas** e **21 triggers**).

## Artefatos

* [Casos de Uso](casos-de-uso/README.md) — Atores (`Tutor` e `Cuidador`), diagrama geral (`UC01` a `UC08`) e especificações detalhadas.
* [Diagrama de Classes](classes/README.md) — Modelo UML completo gerado de `schema.sql` (**54 classes**, **99 FKs**, **21 triggers** em 6 domínios) + versões [HTML](classes/diagrama-uml-classes.html) e [PDF](classes/diagrama-uml-classes.pdf).
* [Diagramas de Atividades](atividades/README.md) — Fluxos de atividades entre Tutor, Cuidador e Sistema.
* [Diagramas de Estados](estados/README.md) — Máquina de estados UML de `services.status` e ciclos de status das entidades de suporte.
* [Diagramas de Sequência](sequencia/README.md) — Interações cronológicas dos fluxos críticos (busca compatível, chat/solicitação, aceite de termos e avaliação mútua).
* [Restrições OCL e Divergências](ocl/README.md) — Invariantes formais em OCL alinhadas às triggers do banco e [divergências M2 → M3](ocl/divergencias-m2.md).
