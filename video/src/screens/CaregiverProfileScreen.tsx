import React from 'react';
import { palette, radii } from '../theme';
import { depthStack, Lift } from '../ui/Lift';
import {
  BackLink,
  CertifiedSeal,
  CompactStatusBar,
  displayText,
  HomeIndicator,
  InitialsAvatar,
  ScreenSurface,
  ScreenTitle,
  uiText,
} from './parts';

export const profileLayout = {
  headerFocus: { x: 150, y: 170 },
  sealCenter: { x: 150, y: 151 },
  requestButtonCenter: { x: 196, y: 719 },
};

const SectionLabel: React.FC<{ text: string }> = ({ text }) => (
  <p style={{ ...uiText(11.5, 600, palette.violet), letterSpacing: 0.69 }}>{text}</p>
);

export const CaregiverProfileScreen: React.FC<{ sealLift?: number; requestPress?: number }> = ({
  sealLift = 0,
  requestPress = 0,
}) => (
  <ScreenSurface>
    <CompactStatusBar />
    <BackLink label="Buscar cuidadores" />
    <ScreenTitle text="Marina Rocha" />
    <div style={{ display: 'flex', flexDirection: 'column', gap: 14, paddingTop: 18, paddingLeft: 20, paddingRight: 20, ...depthStack }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: 16, ...depthStack }}>
        <InitialsAvatar initials="MR" size={72} fontSize={26} />
        <div style={{ display: 'flex', flexDirection: 'column', gap: 8, alignItems: 'flex-start', flex: 1, ...depthStack }}>
          <Lift z={sealLift} radius={radii.pill} rotateY={sealLift > 1 ? -sealLift * 0.11 : 0} scale={1 + sealLift / 900}>
            <CertifiedSeal />
          </Lift>
          <span style={uiText(12.5, 500, palette.violet)}>★ 4.9 · 32 cuidados · Vilhena, RO</span>
        </div>
      </div>
      <SectionLabel text="SOBRE" />
      <div style={{ background: palette.mist, borderRadius: radii.card, paddingLeft: 20, paddingRight: 20, paddingTop: 16, paddingBottom: 16 }}>
        <p style={uiText(14, 500, palette.ink)}>
          Cuidadora com curso técnico em veterinária. Experiência com pets que tomam medicação contínua e cuidados especiais.
        </p>
      </div>
      <SectionLabel text="SERVIÇOS" />
      <div style={{ background: palette.mist, borderRadius: radii.card, paddingLeft: 20, paddingRight: 20, paddingTop: 16, paddingBottom: 16 }}>
        <p style={uiText(14.5, 600, palette.ink)}>Passeio · Visita · Hospedagem</p>
      </div>
    </div>
    <HomeIndicator />
    <div
      style={{
        position: 'absolute',
        left: 20,
        top: 696,
        width: 353,
        height: 46,
        borderRadius: radii.pill,
        background: palette.plum,
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        transform: `scale(${1 - requestPress * 0.03})`,
      }}
    >
      <span style={uiText(15, 600, palette.white)}>Solicitar serviço</span>
    </div>
    <div
      style={{
        position: 'absolute',
        left: 20,
        top: 750,
        width: 353,
        height: 44,
        boxSizing: 'border-box',
        borderRadius: radii.pill,
        background: palette.mist,
        border: `1px solid ${palette.lavender}`,
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
      }}
    >
      <span style={uiText(14, 600, palette.plum)}>Enviar mensagem</span>
    </div>
    <p style={{ ...uiText(13, 600, palette.iris), position: 'absolute', left: 124, top: 804, whiteSpace: 'nowrap' }}>
      Ver todas as avaliações ›
    </p>
  </ScreenSurface>
);

export const SealExplanationSheet: React.FC<{ progress: number }> = ({ progress }) => (
  <div
    style={{
      position: 'absolute',
      left: 0,
      top: 0,
      width: 393,
      height: 852,
      borderRadius: radii.screen,
      overflow: 'hidden',
      transform: 'translateZ(1px)',
    }}
  >
    <div
      style={{
        position: 'absolute',
        left: 0,
        top: 0,
        width: 393,
        height: 852,
        borderRadius: radii.screen,
        background: palette.sheetOverlay,
        opacity: Math.min(1, progress * 1.4),
        transform: 'translateZ(1px)',
      }}
    />
    <div
      style={{
        position: 'absolute',
        left: 0,
        top: 484,
        width: 393,
        boxSizing: 'border-box',
        background: palette.white,
        borderRadius: radii.sheet,
        paddingTop: 24,
        paddingBottom: 34,
        paddingLeft: 20,
        paddingRight: 20,
        display: 'flex',
        flexDirection: 'column',
        alignItems: 'flex-start',
        gap: 12,
        transform: `translateY(${((1 - progress) * 420).toFixed(2)}px) translateZ(2px)`,
      }}
    >
      <div style={{ width: 44, height: 5, borderRadius: radii.pill, background: 'rgba(95,61,147,0.4)' }} />
      <div
        style={{
          width: 48,
          height: 48,
          borderRadius: radii.pill,
          background: palette.lavender,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
        }}
      >
        <span style={uiText(20, 600, palette.violet)}>✓</span>
      </div>
      <p style={displayText(22)}>Selo de Profissional Capacitado</p>
      <p style={uiText(13.5, 500, palette.ink)}>
        Esse selo é exibido só para cuidadores que enviaram um comprovante de formação técnica e tiveram o pedido aprovado pela nossa equipe.
      </p>
      <div style={{ alignSelf: 'stretch', background: palette.mist, borderRadius: radii.field, paddingLeft: 18, paddingRight: 18, paddingTop: 14, paddingBottom: 14 }}>
        <p style={uiText(12.5, 500, palette.ink)}>
          Isso não é uma nota. O selo não substitui as avaliações de outros tutores — ele indica formação comprovada, não qualidade do atendimento.
        </p>
      </div>
      <div
        style={{
          alignSelf: 'stretch',
          background: palette.lavender,
          borderRadius: radii.pill,
          paddingTop: 17,
          paddingBottom: 17,
          display: 'flex',
          justifyContent: 'center',
        }}
      >
        <span style={uiText(14.5, 600, palette.plumDeep)}>Entendi</span>
      </div>
    </div>
  </div>
);
