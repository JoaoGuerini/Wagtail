# Figma changes for the launch video

File: Wagtail — Petsitter Flow (`wsRPSWLGJeuN1d69uD3qlr`)
Page created: **🎬 Video — Motion Ready** (`2994:345`)
Source of every frame: page **ML3 - FLUXO - SD** (`2787:363`). The original pages were not edited.

## Frames copied to the video page

| Code | Source frame | Source id | Copy id | Role in the video |
|:---|:---|:---|:---|:---|
| V00 | A01 · Boas-vindas (1 de 3) | 2787:367 | 2994:347 | Hook (neighborhood illustration, headline) |
| V01 | T01 · Início Tutor | 2787:1754 | 2994:373 | Tutor home, tap "Hospedagem" |
| V02 | B03_SELO · Resultados com selo certificado | 2787:1243 | 2994:454 | Caregiver list, Marina's row lifts |
| V03 | B07b · Perfil com selo · Marina Rocha | 2787:1520 | 2994:512 | Caregiver profile |
| V04 | B08 · Explicação do selo profissional | 2787:1554 | 2994:546 | Seal bottom sheet slides up |
| V05 | CH01 · Chat com Marina Rocha | 2787:3717 | 2994:591 | Chat, messages pop in, payment agreed in chat |
| V06 | REQ01 · Solicitar Serviço | 2787:3833 | 2994:641 | Build the request |
| V07 | REQ03 · Revisar Solicitação | 2787:3955 | 2994:687 | Review, tap "Confirmar e enviar" |
| V08 | REQ04 · Solicitação Enviada no Chat | 2787:3996 | 2994:728 | Request card lands in the chat |
| V09 | SV04t · Aceita, falta seu aceite | 2787:4802 | 2994:769 | Caregiver accepted, tutor still has to accept |
| V10 | TERM_OK · Termos lidos até o fim | 2787:4919 | 2994:834 | Terms read to the end |
| V11 | SV08t · Confirmado, combinar no chat | 2787:4998 | 2994:860 | Confirmed, both accepted |
| V12 | SV13t · Em andamento | 2787:5339 | 2994:930 | Stay in progress, live tracking |
| V13 | AV01 · Avaliar o cuidador | 2787:5533 | 2994:1003 | Rate Marina |
| V14 | AV02 · Avaliação enviada | 2787:5600 | 2994:1088 | Rating sent |
| F01 | P01 · Meus Pets (Lista) | 2787:2776 | 2994:1132 | Feature burst: pet profiles with real photos |
| F02 | P02 · Detalhes do Pet | 2787:2835 | 2994:1191 | Feature burst: allergies and medication |
| F03 | C01 · Home Cuidador · Agenda de Hoje | 2787:7631 | 2994:1296 | Feature burst: the caregiver side (green) |
| F04 | T_ACESSOS · Quem Acessou Meu Endereço | 2787:2459 | 2994:1490 | Feature burst: address privacy log |
| V00b | A02 · O que faz o tutor | 2787:391 | 2996:345 | Line illustration (dog and map pin) floating in scene 2 |
| V00c | A03 · O que faz o cuidador | 2787:417 | 2996:372 | Line illustration (person and chat bubbles) floating in scene 2 |
| O01 | logo · Wagtail colorida | 530:2 | 2994:1523 | Outro logo |
| O02 | logo · Wagtail monocromática | 530:3 | 2994:1524 | Outro logo on color fields |
| V15 | A04 · Escolha do perfil | 2787:443 | 3006:108 | Roles scene: "Sou tutor" and "Sou cuidador" cards lift |
| V16 | B02 · Localização atual | 2787:983 | 3006:136 | Geolocation scene: map with 5 km radius, GPS pulse |
| C10 | C04 · Meu Perfil e Oferta (Cuidador) | 2787:8563 | 3006:209 | Caregiver sets species, schedule, prices, filters |
| C11 | SV01c · Cuidador · Pedido pendente | 2787:6305 | 3006:277 | Caregiver receives Rex's request and accepts |
| C12 | RET01 · Enviar Retorno sobre o Rex | 2787:6855 | 3006:340 | "Ele cuida": caregiver sends the stay report |
| C13 | CO01 · Meus Preços | 2787:8643 | 3006:371 | Copied for reference, not used in the current cut |

## Changes

| Frame | What changed | Why it helps the video |
|:---|:---|:---|
| All copies | Hid 95 prototype-only layers: transparent `hit · …` hotspots and `sim · …` shortcut pills ("Avançar: Iniciar serviço →", "Avançar: Devolução →", "Ver termos ›" on SV08t) | The pills are prototype navigation, not product UI; the hotspots clutter the layer tree and exports |
| V01 T01 | Renamed generic layers: `row`/`m` → `status-bar`, `role-switch`, `card · termo pendente`, `carousel-pager`, `pager-active`, `pager-track`, `section-title · agendar`, `service-chips`, `section-title · favoritos`, `favorites-row`, `illustration · dog` | Each layer can be addressed and animated on its own in the rebuild |
| V13 AV01, V14 AV02 | Renamed `Frame` containers → `content`, `header`, `rating`, `highlight-chips`, `comment-field`, `footer-ctas`, `confirmation`, `confirmation-text`, `status-brand` | Same |
| F01 P01 | Renamed `row`/`m` → `status-bar`, `pet-grid`, `pet-card`, `title`, `subtitle`, `fab · adicionar pet`, `fab-icon` | Same |
| V13 AV01 | Removed 7 hidden legacy duplicates (an old `rating` frame and six `chip-*` frames) sitting under the live component instances | One source of truth per element; the hidden copies made exports and edits ambiguous |
| V09 SV04t, V11 SV08t, V12 SV13t, V13 AV01, V14 AV02 | Status bar text set to Figtree SemiBold 12.5 `#261C32`, matching the rest of the flow (was Caprasimo 14 purple, Caprasimo 12 brown, Figtree Bold 14) | The status bar stays still between screens instead of jumping in font and color at every cut |
| V09 SV04t, V11 SV08t, V12 SV13t | Primary CTA label `#FFFFFF` → `#30045F` on the `#B798F5` button, matching REQ03 and TERM_OK | White on lavender is low contrast and differs from the other screens; at 4K the inconsistency shows |
| V08 REQ04 | Chat divider "Hoje, 14:10" → "Hoje, 14:08" | The divider came after the messages it introduced (14:08 and 14:09) |
| F04 T_ACESSOS | Status bar "Wagtail" text set to auto width (it wrapped to "Wagt / ail") | The 4x export showed the broken word |
| V15, V16, C10–C13 | Hid 32 prototype-only `hit · …` layers | Same as the first batch |
| V13a (new) | Added `AV01 · estado inicial (0 estrelas)`: the same screen with all stars empty (instance overrides), "Muito bom" at 0 opacity and every chip on its `estado=desligado` variant | The start state for the stars-fill and chip-select animation |

## Known issues left alone (need a decision)

| Frame | Issue |
|:---|:---|
| B03 · Cuidadores disponíveis | Priya, Tomas and Alana all use the same woman's photo. Not used in the video: V02 (B03_SELO, initials avatars, includes Marina) replaces it |
| T01 | "Seus favoritos" avatars (Priya, Tomas) are empty squares |
| CH02 · Chat durante o passeio | Photo bubble and avatar are empty, and the chat is about Biscuit with "Mariana Z." in caregiver green, not Rex with Marina. Not used |
| Story names | The pet is "Rex" in the request flow and "Rexinho" in Meus Pets and in the AV01 comment placeholder; the tutor is "Carlos" in the accepted terms and "Amara Liz" / "Liz" in sign-up |
| AV01 | Unselected chips keep a bold label for some items (component variant as designed) |
| B02 · Localização atual | "Outras opções" lists "Meu endereço de referência cadastrado · Rua das Flores, 123" twice (the first row is the GPS-denied prototype shortcut). The video only shows the map block |
