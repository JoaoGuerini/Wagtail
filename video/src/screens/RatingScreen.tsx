import React from 'react';
import { Img, staticFile } from 'remotion';
import { palette, radii } from '../theme';
import { depthStack, Lift } from '../ui/Lift';
import { DeviceStatusBar, displayText, uiText } from './parts';

type Highlight = { label: string; boldLabel: boolean; selectable: boolean };

const highlights: Highlight[] = [
  { label: 'Pontual', boldLabel: true, selectable: true },
  { label: 'Cuidou muito bem', boldLabel: true, selectable: true },
  { label: 'Boa comunicação', boldLabel: false, selectable: false },
  { label: 'Ambiente seguro', boldLabel: false, selectable: false },
  { label: 'Trouxe atualizações', boldLabel: false, selectable: false },
  { label: 'Cobrança justa', boldLabel: true, selectable: true },
];

export const ratingLayout = {
  starsCenter: { x: 196, y: 250 },
  sendButtonCenter: { x: 196, y: 735 },
};

const Star: React.FC<{ fill: number; lift: number }> = ({ fill, lift }) => (
  <Lift z={lift} withShadow={false} scale={1 + lift / 140} style={{ position: 'relative', width: 40, height: 40 }}>
    <Img src={staticFile('assets/icons/star-empty.svg')} style={{ position: 'absolute', inset: 0, width: 40, height: 40, opacity: 1 - fill }} />
    <Img
      src={staticFile('assets/icons/star-filled.svg')}
      style={{
        position: 'absolute',
        inset: 0,
        width: 40,
        height: 40,
        opacity: fill,
        transform: `scale(${0.55 + 0.45 * fill})`,
        filter: lift > 1 ? `drop-shadow(0 ${(lift * 0.25).toFixed(1)}px ${(lift * 0.5).toFixed(1)}px rgba(60,5,118,0.35))` : undefined,
      }}
    />
  </Lift>
);

const HighlightChip: React.FC<{ highlight: Highlight; on: number }> = ({ highlight, on }) => (
  <div
    style={{
      position: 'relative',
      width: 167,
      height: 40,
      borderRadius: 16,
      background: palette.mist,
      overflow: 'hidden',
    }}
  >
    <div style={{ position: 'absolute', inset: 0, background: palette.lavender, opacity: on }} />
    <div style={{ position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', paddingLeft: 12, paddingRight: 12 }}>
      <span style={{ ...uiText(13, highlight.boldLabel ? 700 : 500, palette.plum), whiteSpace: 'nowrap', opacity: 1 - on, position: 'absolute' }}>
        {highlight.label}
      </span>
      <span style={{ ...uiText(13, 700, palette.white), whiteSpace: 'nowrap', opacity: on, position: 'absolute' }}>{highlight.label}</span>
    </div>
  </div>
);

export const RatingScreen: React.FC<{
  starFill?: number[];
  starLift?: number[];
  verdictOpacity?: number;
  chipOn?: number[];
  sendPress?: number;
}> = ({ starFill = [1, 1, 1, 1, 0], starLift = [0, 0, 0, 0, 0], verdictOpacity = 1, chipOn = [1, 1, 0, 0, 0, 1], sendPress = 0 }) => (
  <div
    style={{
      position: 'absolute',
      left: 0,
      top: 0,
      width: 393,
      height: 852,
      borderRadius: radii.screen,
      background: palette.white,
      boxShadow: `inset 0 0 0 1px ${palette.mist}`,
      display: 'flex',
      flexDirection: 'column',
      justifyContent: 'space-between',
      ...depthStack,
    }}
  >
    <div style={{ display: 'flex', flexDirection: 'column', ...depthStack }}>
      <DeviceStatusBar />
      <div style={{ height: 56, display: 'flex', alignItems: 'center', justifyContent: 'space-between', paddingLeft: 24, paddingRight: 24 }}>
        <span style={displayText(28)}>‹</span>
        <span style={uiText(16, 600, palette.iris)}>Marina</span>
      </div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 8, paddingTop: 12, paddingBottom: 20, paddingLeft: 24, paddingRight: 24 }}>
        <div style={{ ...displayText(26), lineHeight: 1.15 }}>
          <p style={{ margin: 0 }}>Como foi com</p>
          <p style={{ margin: 0 }}>a Marina?</p>
        </div>
        <p style={{ ...uiText(13, 400, palette.inkWarm), lineHeight: 1.4 }}>Sua nota ajuda outros tutores a escolher com confiança.</p>
      </div>
      <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10, paddingTop: 12, paddingBottom: 12, ...depthStack }}>
        <div style={{ display: 'flex', gap: 8, ...depthStack }}>
          {starFill.map((fill, index) => (
            <Star key={index} fill={fill} lift={starLift[index] ?? 0} />
          ))}
        </div>
        <p style={{ ...uiText(13, 700, palette.plum), opacity: verdictOpacity }}>Muito bom</p>
      </div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 12, paddingTop: 20, paddingLeft: 24, paddingRight: 24 }}>
        <p style={uiText(11, 800, palette.iris)}>O QUE SE DESTACOU?</p>
        <div style={{ display: 'flex', flexWrap: 'wrap', gap: 10 }}>
          {highlights.map((highlight, index) => (
            <HighlightChip key={highlight.label} highlight={highlight} on={chipOn[index] ?? 0} />
          ))}
        </div>
      </div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 10, paddingTop: 24, paddingLeft: 24, paddingRight: 24 }}>
        <p style={uiText(11, 800, palette.iris)}>COMENTÁRIO (OPCIONAL)</p>
        <div style={{ height: 90, boxSizing: 'border-box', background: palette.mist, borderRadius: radii.field, padding: 16 }}>
          <p style={{ ...uiText(11, 400, palette.iris), lineHeight: 1.4, opacity: 0.6 }}>Conte como foi para a Marina cuidar do Rexinho...</p>
        </div>
      </div>
    </div>
    <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 16, paddingBottom: 8, paddingLeft: 24, paddingRight: 24 }}>
      <div
        style={{
          alignSelf: 'stretch',
          height: 51,
          borderRadius: 100,
          background: palette.lavender,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          transform: `scale(${1 - sendPress * 0.03})`,
          filter: sendPress > 0 ? `brightness(${1 - sendPress * 0.12})` : undefined,
        }}
      >
        <span style={uiText(16, 700, palette.white)}>Enviar avaliação</span>
      </div>
      <p style={{ ...uiText(14, 600, palette.iris), textDecoration: 'underline' }}>Avaliar depois</p>
      <div style={{ height: 34, alignSelf: 'stretch', display: 'flex', alignItems: 'center', justifyContent: 'center' }}>
        <div style={{ width: 134, height: 5, borderRadius: 100, background: palette.plum, opacity: 0.3 }} />
      </div>
    </div>
  </div>
);
