# Wagtail · vídeo de lançamento

Vídeo de 55 s, 60 fps, sobre os dois papéis do app (tutor e cuidador), entregue em 1920×1080 (dá para gerar em 3840×2160), feito com Remotion (React + TypeScript) a partir das telas da página **🎬 Video — Motion Ready** do Figma.

* [STORYBOARD.md](STORYBOARD.md): cenas, tempos, movimentos e legendas.
* [FIGMA_CHANGES.md](FIGMA_CHANGES.md): o que foi ajustado no Figma para o vídeo.
* A primeira versão (58 s, só a jornada do tutor) está renderizada em `out/wagtail-launch-1080p-v1.mp4`.

## Rodar

```bash
npm install
npm run studio          # abre o Remotion Studio para ver e ajustar
npm run render:preview  # prévia 960×540 em out/preview.mp4
npm run render:1080p    # final 1920×1080, H.264 20 Mbps, em out/wagtail-launch-1080p.mp4
npm run render:4k       # 3840×2160, H.264 80 Mbps, em out/wagtail-launch-4k.mp4
npm run render:prores   # master ProRes 422 em out/wagtail-launch-4k-master.mov
```

A composição tem 1920×1080. Com `--scale=2` todo o texto e a UI são desenhados em 4K de verdade, sem ampliar imagem. O 4K pede muita memória: nesta máquina (16 GB) use concorrência baixa, como já está no script.

Para gerar quadros soltos e conferir: `node scripts/render-stills.mjs out/stills 0.5 600 1200 1800` (pasta, escala e números dos quadros). `python scripts/contact-sheet.py out/stills out/folha.jpg 3` junta os quadros numa folha.

## Mudar textos

Tudo está em `src/copy.ts`: o gancho, as legendas de cada cena, os nomes e notas das etiquetas de papel, o slogan e a chamada final (`callToAction`, hoje "Em breve."). Cada legenda é uma lista de linhas, e cada linha é uma lista de palavras; `highlightWord` marca a palavra em destaque.

## Mudar cores e fontes

`src/theme.ts` guarda os tokens tirados do Figma: `palette` (cores), `fonts` (Caprasimo e Figtree), `radii`, `typeScale` (tamanho das legendas) e o acabamento do celular (`deviceFinish`, `phoneGeometry`). A cor de fundo de cada cena está em `src/film/registry.ts` (`sceneBackgrounds`) e no `ColorField` de cada arquivo em `src/scenes/`.

## Mudar o tempo

`src/timeline.ts` monta a grade de 120 BPM: 1 batida = 30 quadros = 0,5 s.

* `sceneLengthInBeats`: quantas batidas cada cena dura. A soma dá a duração do vídeo.
* `transitions`: o tipo e a duração de cada transição (no máximo 0,8 s), centrada no corte.
* Dentro de cada cena, os momentos são marcados em batidas com `beats(n)`, por exemplo `beats(3)` para o toque na cena de Hospedagem.

## Áudio

* Coloque a trilha em `public/audio/track.mp3` e mude `musicTrack` em `src/audio.ts` para `'audio/track.mp3'`.
* Os pontos de efeito (toque, pop, whoosh) estão em `src/sfx.ts`, em segundos. Para tocar, coloque os arquivos em `public/audio/sfx/` com os nomes de `src/audio.ts` e ligue `sfxEnabled`.

## Estrutura

| Pasta | Conteúdo |
|:---|:---|
| `src/scenes/` | Uma cena por arquivo |
| `src/screens/` | As telas reconstruídas em React (lista de cuidadores, perfil e selo, chat, solicitação, estadia, avaliação) |
| `src/phone/` | O celular 3D (corpo com espessura, tela, traseira, reflexo e sombra) |
| `src/ui/` | Legenda palavra por palavra, etiqueta de papel (Tutor/Cuidador), toque, elementos que saem da tela, grão |
| `src/transitions/` | Bandas de cor, revelação radial e traseira do celular |
| `src/film/` | Montagem das cenas, transições, motion blur e áudio |
| `public/assets/` | Telas exportadas a 4x, ilustrações, logo e ícones, todos do Figma |
