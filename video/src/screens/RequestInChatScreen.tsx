import React from 'react';
import { palette, radii } from '../theme';
import { depthStack, Lift } from '../ui/Lift';
import { BackLink, CompactStatusBar, HomeIndicator, revealStyle, ScreenSurface, ScreenTitle, uiText } from './parts';

export const requestCardLayout = { center: { x: 196, y: 448 }, top: 342, height: 214 };

const SummaryLine: React.FC<{ label: string; value: string }> = ({ label, value }) => (
  <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', paddingTop: 7, paddingBottom: 7 }}>
    <span style={uiText(13, 500, palette.violet)}>{label}</span>
    <span style={uiText(13.5, 600, palette.plum)}>{value}</span>
  </div>
);

const ShortBubble: React.FC<{ from: 'tutor' | 'caregiver'; text: string; meta: string }> = ({ from, text, meta }) => {
  const isTutor = from === 'tutor';
  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 4, alignItems: isTutor ? 'flex-end' : 'flex-start' }}>
      <div
        style={{
          maxWidth: 290,
          boxSizing: 'border-box',
          paddingLeft: 16,
          paddingRight: 16,
          paddingTop: 12,
          paddingBottom: 12,
          background: isTutor ? palette.lavender : palette.mist,
          borderTopLeftRadius: radii.bubble,
          borderTopRightRadius: radii.bubble,
          borderBottomLeftRadius: isTutor ? radii.bubble : radii.bubbleTail,
          borderBottomRightRadius: isTutor ? radii.bubbleTail : radii.bubble,
        }}
      >
        <p style={uiText(14, 500, isTutor ? palette.plumDeep : palette.ink)}>{text}</p>
      </div>
      <span style={uiText(11, 500, palette.violet)}>{meta}</span>
    </div>
  );
};

export const RequestInChatScreen: React.FC<{
  card?: { translateY: number; z: number; scale: number; reveal: number };
  pendingPulse?: number;
}> = ({ card = { translateY: 0, z: 0, scale: 1, reveal: 1 }, pendingPulse = 0 }) => (
  <ScreenSurface>
    <CompactStatusBar />
    <BackLink label="Mensagens" />
    <ScreenTitle text="Marina Rocha" />
    <div style={{ display: 'flex', flexDirection: 'column', gap: 10, paddingTop: 18, paddingLeft: 20, paddingRight: 20, ...depthStack }}>
      <p style={uiText(12.5, 500, palette.violet)}>Online agora</p>
      <p style={{ ...uiText(11.5, 600, palette.violet), textAlign: 'center' }}>Hoje, 14:08</p>
      <ShortBubble from="tutor" text="Vou viajar nessa época, topa cuidar do Rex?" meta="14:08" />
      <ShortBubble from="caregiver" text="Topo sim! Manda a solicitação por aqui 😊" meta="14:09" />
      <div style={{ ...revealStyle(card.reveal, 0), ...depthStack }}>
        <Lift
          z={card.z}
          radius={radii.card}
          scale={card.scale}
          style={{
            transform: undefined,
            background: palette.mist,
            borderRadius: radii.card,
            paddingLeft: 20,
            paddingRight: 20,
            paddingTop: 16,
            paddingBottom: 16,
            display: 'flex',
            flexDirection: 'column',
            gap: 4,
            translate: `0px ${card.translateY.toFixed(2)}px`,
          }}
        >
          <div style={{ display: 'flex', alignItems: 'center', gap: 12, paddingBottom: 8 }}>
            <div
              style={{
                width: 36,
                height: 36,
                borderRadius: radii.pill,
                background: palette.lavender,
                display: 'flex',
                alignItems: 'center',
                justifyContent: 'center',
              }}
            >
              <span style={uiText(15, 600, palette.violet)}>↗</span>
            </div>
            <span style={uiText(15, 600, palette.ink)}>Solicitação de serviço</span>
          </div>
          <SummaryLine label="Tipo" value="Hospedagem" />
          <SummaryLine label="Pet" value="Rex" />
          <SummaryLine label="Período" value="10/09 a 15/09" />
          <div style={{ paddingTop: 8, display: 'flex' }}>
            <div
              style={{
                display: 'flex',
                alignItems: 'center',
                gap: 6,
                paddingLeft: 10,
                paddingRight: 12,
                paddingTop: 6,
                paddingBottom: 6,
                borderRadius: radii.pill,
                background: palette.amberSoft,
                transform: `scale(${1 + pendingPulse * 0.12})`,
                transformOrigin: 'left center',
              }}
            >
              <div style={{ width: 7, height: 7, borderRadius: radii.pill, background: palette.amber }} />
              <span style={uiText(12, 600, palette.amberInk)}>Pendente</span>
            </div>
          </div>
        </Lift>
      </div>
    </div>
    <HomeIndicator />
  </ScreenSurface>
);
