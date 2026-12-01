# Visão do Produto — Wagtail (Petsitter de Bairro)

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · 2026/2 · Milestone 1.

Esta pasta reúne os artefatos de concepção e visão de produto do **Wagtail**, plataforma mobile-first que conecta tutores a cuidadores de pets na vizinhança (com foco inicial em Vilhena/RO) para serviços de hospedagem, passeio, visita e busca/entrega, com pagamento combinado diretamente no chat interno.

## Documentos desta pasta

| Arquivo | Conteúdo | Status |
|---|---|---|
| [rfp.md](rfp.md) | Pedido do cliente (Matheus), necessidades de negócio (`N01`–`N12`), escopo e critérios de aceitação | Concluído |
| [pm-canvas.md](pm-canvas.md) | Project Model Canvas completo (13 blocos, custos e linha do tempo) | Concluído |
| [pm-canvas.html](pm-canvas.html) | Versão interativa em HTML do PM Canvas | Concluído |
| [glossario.md](glossario.md) | Glossário do domínio alinhado às 54 tabelas de [schema.sql](../06-banco-de-dados/schema.sql) | Concluído |

## Resumo executivo

* **Problema:** tutores que viajam ou passam o dia fora dependem de indicações informais em grupos de WhatsApp e Facebook, sem histórico de avaliações, filtro de compatibilidade com a saúde e o temperamento do pet, controle de agenda nem termo de responsabilidade formal.
* **Solução:** plataforma com perfis separados de **Tutor** (identidade roxa) e **Cuidador** (identidade verde) na mesma conta, cadastro com CPF obrigatório (LGPD), ficha completa do pet, busca geolocalizada compatível, chat interno criptografado, solicitação formal com snapshot do pet, termos de responsabilidade bilaterais imutáveis, retorno estruturado e avaliação mútua.
* **Decisão de escopo vigente:** o processamento financeiro dentro do aplicativo foi removido do escopo (ver [ADR 0001](../adr/0001-remocao-pagamentos-no-aplicativo.md)); o valor de referência é exibido no resumo da solicitação e o pagamento é acertado diretamente pelo chat.

## Veja também

* [Índice geral do repositório](../README.md)
* [Documento consolidado do projeto](../projeto.md)
* [Processo de desenvolvimento](../02-processo/README.md)
* [Requisitos e descoberta](../03-requisitos/README.md)
