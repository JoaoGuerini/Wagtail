# Project Model Canvas — Wagtail (Petsitter de Bairro)

Fábrica de Software I · CST em ADS · IFRO Campus Vilhena · 2026/2 · Milestone 1.

O **Project Model Canvas** foi elaborado no Milestone 1 segundo a metodologia de José Finocchio Júnior para consolidar a concepção do **Wagtail** em uma única página.

![PM Canvas do projeto Wagtail (Petsitter)](../img/pm_canvas.png)

* **Versão interativa:** [pm-canvas.html](pm-canvas.html)

---

## 1. Justificativas (*Passado*)

* Tutores não têm com quem deixar o pet ao viajar ou trabalhar.
* A combinação atual é informal (conhecidos, grupos de WhatsApp e Facebook).
* Não há histórico de avaliações, filtro de compatibilidade nem termo de responsabilidade.

## 2. Objetivo SMART

* Entregar até **08/12/2026** o protótipo do sistema que permita ao tutor cadastrar pets e solicitar serviços junto a cuidadores compatíveis do bairro.

## 3. Benefícios (*Futuro*)

* Facilidade e agilidade na busca por profissionais capacitados para os tutores.
* Visibilidade e geração de renda extra para cuidadores locais.
* Segurança operacional e jurídica: termos de responsabilidade, validação por CPF, avaliação mútua e selo profissional.

## 4. Demais blocos do Canvas

| Bloco | Conteúdo consolidado |
|---|---|
| **Produto** | Plataforma mobile-first com fluxos separados de Tutor e Cuidador · Serviços: hospedagem, passeio, visita e busca/entrega · *Formato de implementação em aberto (app nativo ou site responsivo)*. |
| **Requisitos** | Cadastro com CPF obrigatório, em fluxos separados de Tutor e Cuidador (`RF-01`–`RF-07`) · Cadastro de pets com perfil de saúde e temperamento (`RF-14`) · Busca geolocalizada por proximidade filtrada por compatibilidade (`RF-20`–`RF-24`) · Configuração de perfil, agenda e filtros de aceite do cuidador (`RF-25`–`RF-34`) · Chat em tempo real com solicitação formal de serviço (`RF-35`–`RF-39`) · Aceite bilateral de termos antes da confirmação (`RF-40`–`RF-42`) · Avaliação mútua com marcadores e retorno sobre o pet (`RF-43`–`RF-47`) · Denúncia, bloqueio e LGPD (`RF-51`–`RF-53`). |
| **Stakeholders e Fatores Externos** | **Cliente:** Matheus · **Orientação da disciplina:** mentoria e avaliação (IFRO Campus Vilhena) · **Usuários finais:** tutores e cuidadores de Vilhena/RO · **Próximo grupo:** equipe que poderá herdar o projeto. **Concorrentes:** DogHero e PetBacker (nacionais); hotéis para pets, creches e clínicas veterinárias locais; grupos informais de WhatsApp/Facebook. |
| **Equipe** | Amara Liz, Erik Vinícius, João Guerini e Mariana Zorzi — todos atuando em elicitação de requisitos, prototipação, modelagem UML e modelagem de dados. |
| **Premissas** | Cliente (Matheus) disponível para validação contínua · Demanda real de tutores e cuidadores em Vilhena · Usuários finais utilizam smartphone com navegador atualizado e GPS habilitado (ou endereço de referência como fallback). |
| **Riscos** | Complexidade do chat em tempo real · Contorno de banimento por CPF usando documento de terceiro · Perda de contexto em eventual troca de equipe entre fases · Exposição de dados sensíveis (LGPD). |
| **Restrições** | Prazo limitado ao calendário da disciplina (2026/2) · Orçamento fixo de referência de R\$ 12.613,20 para equipe e ferramenta de IA. |
| **Grupo de Entregas** | **E1:** PM Canvas, requisitos e métricas · **E2:** Wireframes, protótipos, Site Map no Figma, UML e modelo inicial de banco · **E3:** Modelagem final do banco de dados (`schema.sql`) e consolidação do protótipo sem pagamentos (`ML3 - FLUXO - SD`). |
| **Linha do Tempo** | *21 encontros · terças · 4h* — **15/09:** Milestone 1 (PM Canvas, requisitos e métricas) · **20/10:** Milestone 2 (wireframes, protótipos, Site Map, UML e banco) · **08/12:** Milestone 3 (modelagem final do banco e protótipo final) · **15/12:** Avaliação da Fábrica. |
| **Custos** | *6 meses · elicitação, prototipação e modelagem · média 6h/semana* — R\$ 3.000,00 por colaborador (4 pessoas: 150h a R\$ 20,00/h = R\$ 12.000,00) + Plano de IA (Claude Pro, 6 meses a US\$ 20,00/mês = R\$ 613,20) · **Total de referência:** R\$ 12.613,20. |

## Veja também

* [Visão do produto](README.md)
* [RFP](rfp.md)
* [Glossário](glossario.md)
* [Entregas por milestone](../09-entregas/milestone-1.md)
