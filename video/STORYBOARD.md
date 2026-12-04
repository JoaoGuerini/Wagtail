# Wagtail · vídeo de lançamento · storyboard

60 fps · grade de 120 BPM: 1 batida = 0,5 s = 30 quadros, 1 compasso = 2 s = 120 quadros. Todo corte cai numa batida; as transições (no máximo 0,8 s = 48 quadros) ficam centradas no corte.

Todas as telas vêm da página **🎬 Video — Motion Ready** do Figma (códigos V00–V14, F01–F04, O01). Legendas em português, no máximo 6 palavras.

## Linguagem visual

* **Paleta:** só os tokens do arquivo. Campos de cor em `#3C0576` (roxo profundo), `#B798F5` (lavanda), `#F4F0FB` (lavanda clara) e `#261C32` (tinta). Amarelo `#FFD85E` só como destaque de uma palavra por legenda. Verde (`#1F3029`, `#94BEA7`, `#F0FFF7`) aparece só quando a tela é do cuidador (F03). Nada de gradiente neon nem brilho.
* **Tipografia:** Caprasimo para títulos e legendas grandes (tracking −2%, entrelinha 0,95); Figtree SemiBold para textos de apoio. Margem segura de 240 px nas laterais e 200 px em cima e embaixo (em 4K). Legendas alinhadas à esquerda numa coluna de 6 de 12.
* **Celular 3D:** corpo arredondado em grafite fosco, borda fina, tela renderizada ao vivo a partir dos componentes React, luz de estúdio suave (key de cima à esquerda, rim fraco à direita), reflexo de vidro sutil e sombra de contato no "chão". O celular quase sempre entra cortado pela borda do quadro e com uma inclinação leve, nunca parado de frente.
* **Profundidade:** elementos da UI saem da tela em Z (até ~120 px na escala da tela) com sombra que cresce e se desfoca com a altura, e voltam com mola.
* **Movimento:** `spring()` com amortecimento alto (sem quicar mais de uma vez); curvas bezier `(0.16, 1, 0.3, 1)` para entradas e `(0.7, 0, 0.84, 0)` para saídas. Câmera sempre derivando devagar (±1,5° e ±2% de escala ao longo da cena). Grão de 3% por cima de tudo.
* **Uma ação principal por momento.** O resto do quadro fica quieto.

## Versão 2 · Tutor e cuidador (atual)

55 s (3300 quadros), 1920×1080, 60 fps. O vídeo explica os dois papéis do app. Uma etiqueta no canto da legenda diz de quem é a tela: **TUTOR** em roxo, **CUIDADOR** em verde. O verde do cuidador (`#5CA47F`, `#3F7A5C`, `#1F3029`, `#F0FFF7`) só aparece no capítulo do cuidador. A versão 1 (58 s, só a jornada do tutor) ficou em `out/wagtail-launch-1080p-v1.mp4`.

| # | Cena | Tempo | Papel | Telas | Legenda | Saída |
|:---|:---|:---|:---|:---|:---|:---|
| 1 | Gancho | 0:00–0:04 | | V00 | Vai viajar. E o Rex? | Bandas verticais |
| 2 | Dois papéis | 0:04–0:09 | os dois | V15 (A04) | Um app, dois papéis. | Radial roxo a partir do cartão "Sou tutor" |
| 3 | Serviço | 0:09–0:13 | Tutor | V01 | Hospedagem, passeio ou visita. | Virada do celular |
| 4 | **Geolocalização** | 0:13–0:17 | Tutor | V16 (B02) | Cuidadores num raio de 5 km. | Radial lavanda a partir do ponto azul |
| 5 | Escolha | 0:17–0:21 | Tutor | V02 | Escolha quem tem selo e nota. | Bandas diagonais |
| 6 | Pedido | 0:21–0:26 | Tutor | V06, V07, V08 | Pedido revisado, enviado no chat. | Traseira do celular, "do outro lado" |
| 7 | Oferta | 0:26–0:30 | Cuidador | C10 (C04) | Define preço, agenda e espécies. | Bandas verdes |
| 8 | Aceite | 0:30–0:34 | Cuidador | C11 (SV01c) | Recebe o pedido e aceita. | Match cut no botão "Aceitar pedido" |
| 9 | Termo | 0:34–0:39 | os dois | V09, V10, V11 | Termo aceito pelos dois lados. | Bandas verticais |
| 10 | Durante a estadia | 0:39–0:44 | os dois | C12 (RET01) + V12 | Ele cuida. Você acompanha. | Push-in na tela do tutor |
| 11 | Avaliação | 0:44–0:49 | os dois | V13a, V13, V14 | Tutor e cuidador se avaliam. | Radial violeta |
| 12 | Encerramento | 0:49–0:55 | | O01 | Cuidar do seu pet virou coisa de vizinho. Em breve. | |

* **Cena 2:** os cartões "Sou tutor" e "Sou cuidador" de A04 sobem da tela com contorno roxo e verde. Ao lado, as etiquetas "TUTOR · tem o pet" e "CUIDADOR · cuida no bairro". Toque em "Sou tutor" abre o capítulo do tutor.
* **Cena 4:** o celular vira e mostra B02. O bloco do mapa sobe da tela, o ponto azul do GPS pulsa em anéis e a câmera entra no mapa até o raio de 5 km encher o lado direito do quadro.
* **Cena 6 → 7:** o celular gira e a traseira enche o quadro, que vira o verde do cuidador: a mesma solicitação, agora do outro lado.
* **Cena 7:** as linhas Espécies, Agenda, Meus preços e Filtros de aceite sobem uma por meia batida; depois "Perfil ativo · aparecendo nas buscas da região".
* **Cena 8:** o selo "Pendente · aguardando você" pulsa, o resumo e o aviso "Dentro dos seus filtros" sobem, toque em "Aceitar pedido".
* **Cena 10:** dois celulares lado a lado. O do cuidador preenche o retorno sobre o Rex e toca em "Enviar Retorno"; o do tutor entra depois e marca "Entrega do pet" e "Hospedagem · Dia 3 de 5".

Os pontos de efeito sonoro em `src/sfx.ts` já estão nos tempos da versão 2.

## Versão 1 · jornada do tutor (arquivada)

O roteiro abaixo é o da primeira versão, guardado como referência.

### Linha do tempo (v1)

| # | Cena | Tempo | Compassos | Telas |
|:---|:---|:---|:---|:---|
| 1 | Gancho | 0:00–0:04 | 1–2 | V00 |
| 2 | Problema → promessa | 0:04–0:10 | 3–5 | V00 (desfocada) |
| 3 | Início → Hospedagem | 0:10–0:14 | 6–7 | V01 |
| 4 | Cuidadores perto | 0:14–0:18 | 8–9 | V02 |
| 5 | Perfil e selo | 0:18–0:22 | 10–11 | V03, V04 |
| 6 | Chat | 0:22–0:27 | 12–14½ | V05 |
| 7 | Solicitação | 0:27–0:32 | 14½–16 | V06, V07, V08 |
| 8 | Termo com duplo aceite | 0:32–0:37 | 17–19½ | V09, V10, V11 |
| 9 | Estadia em andamento | 0:37–0:41 | 19½–21½ | V12 |
| 10 | Avaliação | 0:41–0:46 | 21½–23 | V13a, V13, V14 |
| 11 | Rajada de recursos | 0:46–0:52 | 24–26 | F01, F02, F03, F04 |
| 12 | Encerramento | 0:52–0:58 | 27–29 | O01 |

## Cenas

### 1 · Gancho (0:00–0:04)

* **Fundo:** campo chapado `#3C0576`.
* **Legenda:** "Vai viajar. E o Rex?" em Caprasimo enorme (altura de linha ~360 px), branco, "Rex" em `#FFD85E`. Entra palavra por palavra na batida (0,0 / 0,5 / 1,0 / 1,5 s), cada uma subindo 40 px com desfoque que limpa, centralizada numa linha só.
* **Celular:** em 1,75 s as duas metades da frase ("Vai viajar." | "E o Rex?") se afastam com mola para os lados e o celular cai do fundo no vão (Z −2400 → 0) com rotação X de 35° que assenta em 8°, mola com um único rebote. Mostra V00 (ilustração do bairro e "Cuidar do seu pet virou coisa de vizinho"). Fica cortado pela borda inferior.
* **Interação:** nenhuma; o pager de V00 avança um ponto em 3,0 s.
* **Saída:** bandas verticais (lavanda `#B798F5`, roxo `#5F3D93`, lavanda clara `#F4F0FB`) varrem de baixo para cima com 4 quadros de atraso entre elas, 0,6 s, centradas em 0:04.
* **Som:** whoosh grave em 3,7 s.

### 2 · Problema → promessa (0:04–0:10)

* **Fundo:** `#F4F0FB`; o celular fica atrás, desfocado e escurecido, saindo devagar pela direita.
* **Legenda 1 (4,0–6,5 s):** "Indicação de grupo não mostra avaliação." Tinta `#261C32`, linha a linha, 2 linhas.
* **Legenda 2 (6,5–9,5 s):** "Cuidador do bairro, avaliado e com termo." A linha 1 sai com desfoque para cima enquanto a 2 entra; "avaliado" ganha uma caixa `#B798F5` que cresce atrás da palavra da esquerda para a direita.
* **Profundidade:** em volta da legenda 2 flutuam, em três profundidades, as ilustrações de linha do próprio app (o cachorro com o pino de mapa de A02, a pessoa com balões de conversa de A03 e as casinhas de A01), em traço `#3C0576`, cada uma entrando numa batida e derivando devagar.
* **Saída:** revelação radial em `#B798F5` a partir do centro do quadro (círculo de 0 até cobrir a diagonal, 0,7 s, em 9,65 s), revelando a cena 3 por dentro do círculo.
* **Som:** whoosh em 9,6 s.

### 3 · Início → Hospedagem (0:10–0:14)

* **Fundo:** `#B798F5`.
* **Celular:** entra já em ¾ (rotY −22°, rotX 6°), deriva para −14° ao longo da cena.
* **Interação:** em 11,5 s, toque no cartão "Hospedagem" de `service-chips`: anel de toque, o cartão sai 60 px em Z com sombra e volta em 12,0 s.
* **Legenda (10,5 s):** "Hospedagem, passeio ou visita." à esquerda, palavra por palavra, sincronizada com os três cartões, que ganham um leve pulso na ordem em que as palavras aparecem.
* **Saída:** **virada em Y** do celular (180°, 0,7 s, em 13,65 s): a tela some no meio da virada e o outro lado já mostra V02.
* **Som:** tap em 11,5 s; whoosh em 13,6 s.

### 4 · Cuidadores perto (0:14–0:18)

* **Fundo:** `#F4F0FB`.
* **Celular:** sai da virada de frente e inclina para ¾ à direita (rotY +18°).
* **Interação:** as quatro linhas da lista entram em cascata (3 quadros entre elas). Em 15,5 s a linha de Marina Rocha sobe 120 px em Z com sombra grande; o selo "Certificado" sobe mais 40 px que a linha. A linha flutua uma batida e volta. Toque em 16,5 s.
* **Legenda (14,5 s):** "Cuidadores perto de você."
* **Saída:** **match cut**: a linha de Marina escala até encher o quadro e o fundo lavanda claro dela vira o fundo da cena 5 (0,6 s, em 17,7 s).
* **Som:** pop em 15,5 s; tap em 16,5 s.

### 5 · Perfil e selo (0:18–0:22)

* **Fundo:** `#F4F0FB`.
* **Câmera:** começa dentro da UI em tela cheia (push-in): só o cabeçalho de V03 com "Marina Rocha" e o avatar MR ocupando o quadro. Em 18,5 s recua (pull-out) até o celular aparecer inteiro, de frente, levemente abaixo do centro.
* **Interação:** em 19,5 s o selo "✓ Certificado" sai da tela em Z e gira 8° em Y. Em 20,0 s a folha de V04 sobe com mola, com o escurecimento por trás.
* **Legenda (19,5 s):** "Selo só com formação comprovada."
* **Saída:** inclinação para vista de cima (rotX 0 → 28°) e bandas diagonais (45°) em `#3C0576` e `#B798F5` cruzando da esquerda inferior, 0,6 s, em 21,7 s.
* **Som:** pop em 19,5 s; whoosh suave em 20,0 s.

### 6 · Chat (0:22–0:27)

* **Fundo:** `#3C0576`.
* **Celular:** deitado em 62° (rotX), câmera rasante quase no plano da tela, olhando ao longo do chat em perspectiva forte; endireita devagar até 24° ao longo da cena.
* **Interação:** as mensagens de V05 aparecem uma por batida, cada bolha saindo 50 px em Z ao nascer e assentando. A lista rola para cima a cada nova bolha. A faixa "Pagamento combinado no chat" sobe um pouco mais que as bolhas (é o momento principal). A última mensagem roxa escura fica 0,5 s levantada.
* **Legenda (22,5 s):** "Combine tudo pelo chat." em branco, "chat" em `#FFD85E`.
* **Saída:** **virada do celular como transição**: o celular gira em Y e avança até a traseira (grafite com o símbolo do logo em relevo) encher o quadro; a traseira escurece para `#B798F5` e revela a cena 7 (0,8 s, em 26,6 s).
* **Som:** pop curto em cada mensagem (22,5 / 23,0 / 23,5 / 24,0 / 24,5 / 25,0 s); whoosh em 26,6 s.

### 7 · Solicitação (0:27–0:32)

* **Fundo:** `#B798F5`.
* **Câmera:** push-in em tela cheia na UI de V06 (tipo de serviço e período), corte seco na batida para V07 em 28,5 s.
* **Interação:** em V07 cada linha (Tipo, Pet, Período) se ilumina por uma batida. Toque em "Confirmar e enviar" em 29,5 s: o botão afunda 2 px e solta. Em 30,0 s pull-out para o celular em ¾ esquerda com V08: o cartão "Solicitação de serviço" voa do lugar do botão para o chat e pousa com mola; o selo "Pendente" pulsa uma vez.
* **Legenda (28,0 s):** "Pedido revisado, enviado no chat."
* **Saída:** **match cut**: o cartão de V08 escala até encher o quadro e sua cor `#F4F0FB` vira o fundo da cena 8 (0,6 s, em 31,7 s).
* **Som:** tap em 29,5 s; whoosh curto em 30,0 s; pop em 30,4 s.

### 8 · Termo com duplo aceite (0:32–0:37)

* **Fundo:** `#F4F0FB`, mudando para `#B798F5` com uma lavagem radial quando o serviço é confirmado.
* **Celular:** de frente, pequeno rotZ −4°, com o celular empurrando devagar para a câmera.
* **Interação:** V09: "Marina · Aceitou" aparece marcado; o círculo de "Você" fica pendente. 33,0 s: corte na batida para V10, barra de leitura dos termos enche até o fim e "Li e aceito os termos" recebe o toque em 34,0 s. 34,5 s: corte para V11, o selo "Confirmado" sai em Z e a lavagem radial em `#B798F5` parte dele.
* **Legenda (32,5 s):** "Termo aceito pelos dois lados."
* **Saída:** bandas verticais em três cores com atraso (como no gancho, de cima para baixo), em 36,7 s.
* **Som:** tap em 34,0 s; pop em 34,5 s; whoosh em 36,6 s.

### 9 · Estadia em andamento (0:37–0:41)

* **Fundo:** `#3C0576`.
* **Celular:** pull-out amplo, celular em ¾ direita (rotY +24°), câmera girando devagar ao redor dele (órbita de 10°).
* **Interação:** a linha do tempo de V12 marca "Entrega do pet" ✓ e depois "Hospedagem · Dia 3 de 5" vira ativo, cada um numa batida; os dois itens saem em Z quando marcam.
* **Legenda (37,5 s):** "Acompanhe cada etapa da estadia."
* **Saída:** push-in até a tela encher o quadro (0,6 s, em 40,7 s); o branco da tela é o primeiro quadro da cena 10.
* **Som:** pop em 38,5 e 39,0 s; whoosh em 40,6 s.

### 10 · Avaliação (0:41–0:46)

* **Fundo:** branco da tela, depois `#B798F5`.
* **Câmera:** começa em tela cheia nas estrelas de V13a (estado vazio). 42,0 s: as estrelas enchem uma por batida (42,0 / 42,5 / 43,0 / 43,5 s), cada uma saltando em Z; "Muito bom" aparece. 44,0 s: pull-out até o celular de frente; três chips ligam. 44,5 s: toque em "Enviar avaliação"; corte para V14, o check de "Avaliação enviada!" desenha o traço.
* **Legenda (42,0 s):** "Sua nota ajuda o próximo tutor."
* **Saída:** revelação radial em `#3C0576` a partir do check de V14 (0,7 s, em 45,65 s).
* **Som:** pop por estrela; tap em 44,5 s; whoosh em 45,6 s.

### 11 · Rajada de recursos (0:46–0:52)

* **Fundo:** `#3C0576`.
* **Celular:** no centro, menor, girando devagar em Y (−10° → +10° em 6 s). Ao redor dele flutuam em 3D fragmentos das telas, cada um com sombra própria, em profundidades diferentes.
* **Corte 1 (46,0–48,0 s):** F01 e F02. Os cartões de pet de F01 (fotos reais de Rexinho, Biscuit, Thor e Pipoca) saem da tela e orbitam; as linhas "Alergias" e "Necessidades médicas" de F02 aparecem como plaquinhas. Legenda: "Ficha de saúde de cada pet."
* **Corte 2 (48,0–50,0 s):** F03. A tela vira verde (lado do cuidador); os blocos da agenda de hoje saem em Z. Legenda: "Agenda própria para o cuidador."
* **Corte 3 (50,0–52,0 s):** F04. Os registros "Priya R." e "Marina T." com data e hora saem da tela. Legenda: "Endereço só para serviço confirmado."
* **Entre cortes:** chicote horizontal de 0,3 s com motion blur (o celular gira 90° em Y e troca a tela no meio), sempre na batida.
* **Saída:** a traseira do celular enche o quadro (virada como transição, 0,8 s, em 51,6 s).
* **Som:** whoosh a cada corte (46,0 / 48,0 / 50,0 s); whoosh grave em 51,6 s.

### 12 · Encerramento (0:52–0:58)

* **Fundo:** a traseira vira campo `#3C0576`.
* **Logo:** a versão colorida (O01) monta em duas partes: o símbolo entra girando 20° em Y com mola, as linhas de movimento do símbolo desenham o traço; o nome "Wagtail" sobe em 53,0 s.
* **Slogan (54,0 s):** "Cuidar do seu pet virou coisa de vizinho." (frase do próprio app, V00), branco, palavra por palavra.
* **Chamada (55,5 s):** "Em breve." Figtree SemiBold `#B798F5`. **Texto provisório; depende da sua decisão.**
* **Lavagem final (56,5–58,0 s):** `#B798F5` cobre o quadro a partir do centro e escurece para `#3C0576`; logo e texto ficam por cima até o último quadro.
* **Som:** whoosh em 52,0 s; acorde/impacto em 53,0 s (pista da trilha).

## Transições (resumo)

| Corte | Tempo | Tipo | Duração |
|:---|:---|:---|:---|
| 1 → 2 | 0:04 | Bandas verticais, 3 cores com atraso | 0,6 s |
| 2 → 3 | 0:10 | Revelação radial do centro | 0,7 s |
| 3 → 4 | 0:14 | Virada do celular em Y | 0,7 s |
| 4 → 5 | 0:18 | Match cut: linha de Marina vira o fundo | 0,6 s |
| 5 → 6 | 0:22 | Inclinação + bandas diagonais | 0,6 s |
| 6 → 7 | 0:27 | Virada com a traseira enchendo o quadro | 0,8 s |
| 7 → 8 | 0:32 | Match cut: cartão da solicitação vira o fundo | 0,6 s |
| 8 → 9 | 0:37 | Bandas verticais | 0,6 s |
| 9 → 10 | 0:41 | Push-in até a tela encher o quadro | 0,6 s |
| 10 → 11 | 0:46 | Revelação radial a partir do check | 0,7 s |
| 11 (internos) | 0:48, 0:50 | Chicote com motion blur | 0,3 s |
| 11 → 12 | 0:52 | Traseira do celular enche o quadro | 0,8 s |

Todas usam motion blur e curvas de aceleração; nenhuma é linear.

## Telas reconstruídas em React e telas planas

* **Reconstruídas, camada por camada (6):** V02 lista de cuidadores, V03 + V04 perfil e folha do selo, V05 chat, V08 solicitação no chat, V12 estadia em andamento, V13/V13a avaliação.
* **Texturas PNG a 4x:** V00, V01, V06, V07, V09, V10, V11, V14, F01, F02, F03, F04 e o logo. Toques e destaques sobre elas são camadas por cima, alinhadas às coordenadas do Figma.

## Áudio

* Pasta `audio/` com espaço para `track.mp3` (120 BPM, a primeira batida forte em 0:00).
* Pontos de efeito como dados (`sfx.ts`): tipo (`tap`, `pop`, `whoosh`, `whoosh-low`, `impact`), quadro e volume. Os tempos acima são a lista inicial.

## Referências

Estudadas quadro a quadro (16 quadros de cada vídeo).

| Shot | O que tem | O que levamos | O que não levamos |
|:---|:---|:---|:---|
| Product Demo Video Mobile App · Endorphin Animation Studio (14,5 s) | Campo de cor chapado (lavanda azulada) que vira índigo profundo no segundo capítulo; celular sempre cortado pela borda e inclinado; título branco grande à esquerda com a última palavra em cor de destaque; o campo em foco ganha contorno e sobe; troca de legenda com desfoque; palavras que se afastam para o celular entrar no meio ("made / simple") | Campos chapados com mudança de tom por capítulo, celular cortado, destaque numa palavra, palavras que abrem espaço para o celular (cena 1), elementos que sobem quando em foco (cenas 4, 7, 9) | O verde e o azul deles; a fonte sem serifa genérica |
| Gen UI for AI phone OS launcher · Milkinside (35,6 s) | Celular em pé sobre um piso, luz de estúdio difusa, sombra de contato real, câmera em dolly muito lento, a UI se transforma dentro da tela sem cortes; ritmo calmo | Luz de estúdio suave, piso com sombra de contato, deriva constante da câmera, transformações dentro da tela (cenas 8 e 10) | O vazamento de luz arco-íris e o vidro fosco: fogem da paleta e do "nada de brilho" |
| Mobile App UI Animation Demo · Endorphin (pivot, 11,4 s) | Câmera rasante sobre a UI em perspectiva forte; palavra gigante que cresce até atravessar a câmera; ícones de linha flutuando em profundidade em volta da frase; anel de progresso que se desenha; logo sobre o celular escurecido | Câmera rasante (cena 6), ilustrações de linha em profundidade em volta da frase (cena 2, com as ilustrações do Wagtail), traço que se desenha (check da cena 10 e linhas do logo) | Os ícones deles: no nosso vídeo só entram ilustrações e ícones do arquivo do Figma |
| Figma · ML3 - FLUXO - SD (`2787:363`) | As 159 telas do app | Toda a UI, a ilustração e o logo | Nenhuma tela fora da página "🎬 Video — Motion Ready" |

## Mudanças feitas na construção

* **Cena 5:** a folha do selo (V04) aparece sobre a lista de cuidadores, como no Figma, e não sobre o perfil. O toque no selo do perfil troca a tela por baixo enquanto a folha sobe.
* **Cena 2:** as ilustrações mantêm o traço original (cinza-escuro), sem recolorir.
* **Cena 11:** o primeiro corte usa F02 (ficha do Rexinho com alergias e medicações) com os cartões de F01 flutuando em volta.
* **Cena 12:** o logo só existe em imagem com fundo branco, então o encerramento fica sobre lavanda clara `#F4F0FB` e termina numa lavagem lavanda `#B798F5`, em vez de roxo profundo.
* **Celular 3D:** feito com 3D em CSS sobre a UI em React, em vez de three.js. Assim a tela continua sendo React de verdade e fica nítida nos push-ins de tela cheia em 4K.

## Pendências para a sua aprovação

1. **Chamada final:** "Em breve." é provisório. Pode ser outro texto, um site, um @ ou só logo e slogan.
2. **Rex e Rexinho:** a rajada de recursos mostra a foto do Rexinho (F01) como se fosse o Rex do fluxo. Se não forem o mesmo cachorro, troco a cena 11 por outra composição sem foto.
3. **Ilustrações da cena 2:** preciso copiar A02 e A03 para a página "🎬 Video — Motion Ready" (só copiar, sem mudanças).
