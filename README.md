# Wagtail — Petsitter de Bairro

Plataforma mobile-first com perfis separados de **Tutor** e **Cuidador** para serviços de hospedagem, passeio, visita e busca/entrega de pets (*Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · 2026/2*).

> **Escopo atual:** O processamento de pagamentos dentro do aplicativo foi removido do escopo — o valor de referência é exibido no resumo da solicitação e o pagamento é combinado diretamente entre tutor e cuidador pelo chat interno.

## Resumo do Projeto

* **Equipe:** Amara Liz, Erik Vinícius, João Guerini e Mariana Zorzi (todos atuando em todo o processo)
* **Cliente:** Matheus
* **Objetivo SMART:** Entregar até 08/12/2026 o protótipo do sistema que permita ao tutor cadastrar pets e solicitar serviços.
* **Protótipo no Figma:** [Wagtail — Petsitter Flow](https://www.figma.com/design/wsRPSWLGJeuN1d69uD3qlr/Wagtail-%E2%80%94-Petsitter-Flow?node-id=2596-4&p=f&t=j2A3aaDMOKEwH0px-0) (fluxo final sem pagamentos: página `ML3 - FLUXO - SD`, 159 telas)
* **Entregas (Milestones):**
  * **15/09 — Milestone 1:** PM Canvas, requisitos e métricas
  * **20/10 — Milestone 2:** wireframes, protótipos, site map, diagramas UML e modelagem do banco
  * **08/12 — Milestone 3:** modelagem final do banco de dados (`petssiter.sql`) e consolidação do protótipo sem pagamentos
  * **15/12:** Avaliação da Fábrica

## Project Model Canvas

![Project Model Canvas](img/pm_canvas.png)

* Versão interativa: [arquivos/pm_canvas.html](arquivos/pm_canvas.html)
* Detalhamento completo: [projeto.md#pm-canvas](projeto.md#pm-canvas)

## Banco de Dados

Esquema **`petssiter`** (MySQL 8+, InnoDB, `utf8mb4`), composto por **54 tabelas** e **21 triggers** (sem tabelas de processamento de pagamentos):

* Script SQL completo: [arquivos/petssiter.sql](arquivos/petssiter.sql)
* Dicionário de dados completo: [banco_de_dados/dicionario_de_dados.md](banco_de_dados/dicionario_de_dados.md)
* Modelo lógico e diagramas por área: [projeto.md#modelo-lógico-do-banco-de-dados](projeto.md#modelo-lógico-do-banco-de-dados)

## Documentação e Artefatos do Repositório

* **Documento principal do projeto:** [projeto.md](projeto.md)
* **Requisitos e Descoberta:** [REQUISITOS/README.md](REQUISITOS/README.md) ([Personas](REQUISITOS/PERSONAS/README.md) · [Mapa de Empatia](REQUISITOS/MAPA%20DE%20EMPATIA/README.md) · [Mapa de Experiência](REQUISITOS/MAPA%20DE%20EXPERI%C3%8ANCIA/README.md) · [Jornadas](REQUISITOS/JORNADAS%20DO%20USUARIOS/README.md))
* **Protótipo e Wireframes:** [PROTOTIPO/README.md](PROTOTIPO/README.md) ([Site Map e Componentes](PROTOTIPO/wireframes/README.MD) · [Telas do Tutor](PROTOTIPO/wireframes/tutor/README.md) · [Telas do Cuidador](PROTOTIPO/wireframes/cuidador/README.md))
* **Modelagem UML:** [MODELAGEM/README.md](MODELAGEM/README.md) ([Casos de Uso](MODELAGEM/CASOS%20DE%20USO/README.md) · [Classes — 54 tabelas / 6 domínios](MODELAGEM/CLASSES/README.md) · [UML PDF](arquivos/diagrama_uml_classes.pdf) · [Estados e Atividades](MODELAGEM/ATIVIDADES/README.md) · [Sequência](MODELAGEM/SEQUENCIA/README.md))
