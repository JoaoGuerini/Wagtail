# Características dos Requisitos — Wagtail (Petsitter de Bairro)

A especificação de requisitos do projeto **Wagtail** segue as recomendações da norma **IEEE Std-830-1998**, buscando garantir que cada requisito funcional (`RF`), não funcional (`RNF`) e regra de negócio (`RN`) apresente as seguintes características:

* **Correto:** reflete fielmente as necessidades validadas com o cliente (Matheus) e o escopo atual do aplicativo (sem processamento de pagamentos na plataforma).
* **Não ambíguo:** possui interpretação única entre equipe, cliente, protótipo (`ML3 - FLUXO - SD`) e modelo de dados (`petssiter.sql`).
* **Completo:** cobre os fluxos principais, alternativos e de exceção de Tutor e Cuidador, além das restrições de privacidade e LGPD.
* **Consistente:** não apresenta contradições entre requisitos, telas do Figma, diagramas UML e triggers do banco de dados.
* **Classificado por prioridade:** categorizado em *Essencial*, *Importante* ou *Desejável*.
* **Verificável:** pode ser comprovado objetivamente por critérios de aceite (Dado / Quando / Então) nas histórias de usuário (`US`) e regras de banco.
* **Modificável e rastreável:** cada requisito possui identificador único (`RF-XX`, `RNF-XX`, `RN-XX`) rastreado até histórias de usuário (`US-XXX`), telas do Figma, casos de uso (`UC01`–`UC08`) e tabelas/triggers de `06-banco-de-dados/schema.sql`.
