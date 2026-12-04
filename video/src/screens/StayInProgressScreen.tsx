import React from 'react';
import { Img, staticFile } from 'remotion';
import { palette, radii } from '../theme';
import { depthStack, Lift } from '../ui/Lift';
import { displayText, uiText } from './parts';

const SummaryRow: React.FC<{ label: string; value: string }> = ({ label, value }) => (
  <div style={{ display: 'flex', gap: 12, alignItems: 'flex-start' }}>
    <span style={{ ...uiText(12.5, 500, palette.iris), whiteSpace: 'nowrap' }}>{label}</span>
    <span style={{ ...uiText(13, 600, palette.plum), flex: 1, textAlign: 'right' }}>{value}</span>
  </div>
);

const EmptyMarker: React.FC = () => (
  <div
    style={{
      width: 20,
      height: 20,
      boxSizing: 'border-box',
      borderRadius: 10,
      background: palette.white,
      border: `2px solid ${palette.lavenderPale}`,
    }}
  />
);

const DoneMarker: React.FC<{ progress: number }> = ({ progress }) => (
  <div style={{ position: 'relative', width: 20, height: 20 }}>
    <div style={{ position: 'absolute', inset: 0, opacity: 1 - Math.min(1, progress * 2) }}>
      <EmptyMarker />
    </div>
    <div
      style={{
        position: 'absolute',
        inset: 0,
        borderRadius: 10,
        background: palette.lavender,
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        transform: `scale(${progress})`,
      }}
    >
      <span style={{ ...uiText(11, 700, palette.white), transform: `scale(${Math.min(1, progress * 1.2)})` }}>✓</span>
    </div>
  </div>
);

const ActiveMarker: React.FC<{ progress: number }> = ({ progress }) => (
  <div style={{ position: 'relative', width: 20, height: 20 }}>
    <div style={{ position: 'absolute', inset: 0, opacity: 1 - Math.min(1, progress * 2) }}>
      <EmptyMarker />
    </div>
    <Img
      src={staticFile('assets/icons/step-active.svg')}
      style={{ position: 'absolute', inset: 0, width: 20, height: 20, opacity: Math.min(1, progress * 1.5), transform: `scale(${0.6 + 0.4 * progress})` }}
    />
  </div>
);

const Step: React.FC<{
  marker: React.ReactNode;
  title: string;
  detail: string;
  muted?: boolean;
  lift?: number;
}> = ({ marker, title, detail, muted = false, lift = 0 }) => (
  <Lift
    z={lift}
    radius={14}
    withShadow={false}
    style={{ display: 'flex', gap: 12, alignItems: 'flex-start', ...depthStack }}
  >
    {marker}
    <div style={{ display: 'flex', flexDirection: 'column', gap: 2, flex: 1 }}>
      <span style={{ ...uiText(13, 600, muted ? palette.iris : palette.plum), whiteSpace: 'nowrap' }}>{title}</span>
      <span style={uiText(11.5, 500, palette.iris)}>{detail}</span>
    </div>
  </Lift>
);

export const StayInProgressScreen: React.FC<{
  deliveryDone?: number;
  boardingActive?: number;
  deliveryLift?: number;
  boardingLift?: number;
}> = ({ deliveryDone = 1, boardingActive = 1, deliveryLift = 0, boardingLift = 0 }) => (
  <div
    style={{
      position: 'absolute',
      left: 0,
      top: 0,
      width: 393,
      height: 852,
      borderRadius: radii.screen,
      background: palette.white,
      display: 'flex',
      flexDirection: 'column',
      ...depthStack,
    }}
  >
    <div style={{ position: 'relative', height: 30, flexShrink: 0, ...uiText(12.5, 600, palette.ink) }}>
      <span style={{ position: 'absolute', left: 24, top: 12 }}>9:41</span>
      <span style={{ position: 'absolute', left: 331, top: 12 }}>Wagtail</span>
    </div>
    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', paddingLeft: 24, paddingRight: 24, paddingTop: 4, paddingBottom: 4 }}>
      <span style={displayText(28)}>‹</span>
      <span style={uiText(13, 600, palette.iris)}>Conversar</span>
    </div>
    <div style={{ display: 'flex', flexDirection: 'column', gap: 4, paddingTop: 4, paddingBottom: 12, paddingLeft: 24, paddingRight: 24 }}>
      <p style={{ ...displayText(26), lineHeight: 1.2 }}>Hospedagem do Rex</p>
      <p style={uiText(13, 400, palette.inkWarm)}>10 a 15 de setembro · com Marina</p>
    </div>
    <div style={{ display: 'flex', flexDirection: 'column', gap: 6, paddingBottom: 12, paddingLeft: 24, paddingRight: 24 }}>
      <p style={{ ...uiText(11, 700, palette.iris), letterSpacing: 0.5 }}>ETAPA 4 DE 5 · EXECUÇÃO</p>
      <div style={{ display: 'flex', gap: 6 }}>
        {[0, 1, 2, 3, 4, 5].map((segment) => (
          <div key={segment} style={{ flex: 1, height: 4, borderRadius: 2, background: segment < 5 ? palette.lavender : palette.mist }} />
        ))}
      </div>
    </div>
    <div style={{ display: 'flex', flexDirection: 'column', gap: 12, paddingLeft: 24, paddingRight: 24, ...depthStack }}>
      <div style={{ background: palette.mist, borderRadius: radii.field, paddingLeft: 16, paddingRight: 16, paddingTop: 14, paddingBottom: 14, display: 'flex', flexDirection: 'column', gap: 8, alignItems: 'flex-start' }}>
        <div style={{ display: 'flex', alignItems: 'center', gap: 6, background: palette.white, borderRadius: radii.pill, paddingLeft: 10, paddingRight: 12, paddingTop: 5, paddingBottom: 5 }}>
          <Img src={staticFile('assets/icons/status-dot.svg')} style={{ width: 8, height: 8 }} />
          <span style={uiText(11.5, 700, palette.plum)}>Em andamento</span>
        </div>
        <p style={{ ...uiText(12.5, 400, palette.inkWarm), lineHeight: 1.4 }}>
          Rex está com a Marina desde 10/09 às 08:00. Devolução prevista em 15/09.
        </p>
      </div>
      <div style={{ background: palette.mist, borderRadius: radii.field, padding: 16, display: 'flex', flexDirection: 'column', gap: 14, ...depthStack }}>
        <p style={{ ...uiText(11, 700, palette.iris), letterSpacing: 0.5 }}>ACOMPANHAMENTO</p>
        <Step marker={<DoneMarker progress={deliveryDone} />} title="Entrega do pet" detail="10/09 às 08:00" lift={deliveryLift} />
        <Step marker={<ActiveMarker progress={boardingActive} />} title="Hospedagem" detail="Dia 3 de 5" lift={boardingLift} />
        <Step marker={<EmptyMarker />} title="Devolução do pet" detail="15/09 às 17:00" muted />
      </div>
      <div style={{ background: palette.mist, borderRadius: radii.field, padding: 16, display: 'flex', flexDirection: 'column', gap: 10 }}>
        <p style={{ ...uiText(11, 700, palette.iris), letterSpacing: 0.5 }}>RESUMO</p>
        <SummaryRow label="Pet" value="Rex · cão dócil, 3 anos" />
        <SummaryRow label="Período" value="10 a 15 de setembro" />
        <SummaryRow label="Busca e entrega" value="Marina busca e devolve" />
      </div>
      <div style={{ background: palette.mist, borderRadius: 16, paddingLeft: 14, paddingRight: 14, paddingTop: 12, paddingBottom: 12, display: 'flex', gap: 12 }}>
        <div style={{ width: 4, borderRadius: 2, background: palette.lavender, alignSelf: 'stretch' }} />
        <div style={{ display: 'flex', flexDirection: 'column', gap: 3, flex: 1 }}>
          <p style={uiText(13, 600, palette.plum)}>Valor de referência</p>
          <p style={{ ...uiText(12, 400, palette.inkWarm), lineHeight: 1.4 }}>R$ 430,00 — pagamento combinado diretamente no chat.</p>
        </div>
      </div>
    </div>
    <div style={{ flex: 1 }} />
    <div style={{ display: 'flex', flexDirection: 'column', gap: 14, paddingTop: 8, paddingBottom: 34, paddingLeft: 24, paddingRight: 24 }}>
      <div style={{ background: palette.lavender, borderRadius: 100, paddingTop: 16, paddingBottom: 16, display: 'flex', justifyContent: 'center' }}>
        <span style={uiText(16, 700, palette.plumDeep)}>Conversar com a Marina</span>
      </div>
      <p style={{ ...uiText(14, 600, palette.iris), textAlign: 'center' }}>Ver termos aceitos</p>
    </div>
    <div style={{ position: 'absolute', left: 130, top: 839, width: 134, height: 5, borderRadius: 100, background: palette.plum }} />
  </div>
);
