# Modelagem UML — Wagtail (Petsitter de Bairro)

Documentação comportamental e estrutural da plataforma **Wagtail**, alinhada ao protótipo final sem processamento de pagamentos no app (`ML3 - FLUXO - SD`) e ao esquema de banco de dados [petssiter.sql](../arquivos/petssiter.sql) (**54 tabelas** e **21 triggers**).

## Artefatos

* [Casos de Uso](CASOS%20DE%20USO/README.md) — Atores (`Tutor` e `Cuidador`), diagrama geral (`UC01` a `UC08`) e especificações detalhadas.
* [Diagrama de Classes](CLASSES/README.md) — Modelo UML completo gerado de `petssiter.sql` (**54 classes**, **99 FKs**, **21 triggers** em 6 domínios) + versões [HTML](../arquivos/diagrama_uml_classes.html) e [PDF](../arquivos/diagrama_uml_classes.pdf).
* [Diagramas de Atividades e Estados](ATIVIDADES/README.md) — Máquina de estados UML de `services.status` e fluxos de atividades entre Tutor, Cuidador e Sistema.
* [Diagramas de Sequência](SEQUENCIA/README.md) — Interações cronológicas dos fluxos críticos (busca compatível, chat/solicitação, aceite de termos e avaliação mútua).
