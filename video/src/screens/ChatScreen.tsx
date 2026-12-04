import React from 'react';
import { palette, radii } from '../theme';
import { depthStack, Lift } from '../ui/Lift';
import { BackLink, CompactStatusBar, displayText, HomeIndicator, InitialsAvatar, revealStyle, ScreenSurface, uiText } from './parts';

type Bubble = { from: 'tutor' | 'caregiver'; text: string; meta: string };

const opening: Bubble[] = [
  { from: 'tutor', text: 'Oi Marina! Vi seu perfil, você cuida de cães que tomam remédio todo dia?', meta: '14:02 ✓✓' },
  { from: 'caregiver', text: 'Oi! Sim, já cuidei de vários pets com medicação contínua 🐾', meta: '14:03' },
  { from: 'tutor', text: 'Perfeito, posso te passar a rotina dele?', meta: 'agora ✓' },
];

export const chatRevealOrder = ['divider', 'tutorAsks', 'caregiverAnswers', 'tutorFollowUp', 'paymentBanner', 'caregiverPrice', 'tutorAgrees'] as const;
export type ChatItem = (typeof chatRevealOrder)[number];

const ChatBubble: React.FC<{ bubble: Bubble; lift: number }> = ({ bubble, lift }) => {
  const isTutor = bubble.from === 'tutor';
  return (
    <div style={{ display: 'flex', flexDirection: 'column', gap: 4, alignItems: isTutor ? 'flex-end' : 'flex-start', ...depthStack }}>
      <Lift
        z={lift}
        radius={radii.bubble}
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
        <p style={uiText(14, 500, isTutor ? palette.plumDeep : palette.ink)}>{bubble.text}</p>
      </Lift>
      <span style={{ ...uiText(11, 500, palette.violet), whiteSpace: 'nowrap' }}>{bubble.meta}</span>
    </div>
  );
};

const itemStyle = (reveal: number): React.CSSProperties => ({
  ...revealStyle(reveal, 18),
  ...depthStack,
});

export const ChatScreen: React.FC<{
  reveal?: Partial<Record<ChatItem, number>>;
  lift?: Partial<Record<ChatItem, number>>;
}> = ({ reveal = {}, lift = {} }) => {
  const shown = (item: ChatItem) => reveal[item] ?? 1;
  const raised = (item: ChatItem) => lift[item] ?? 0;
  return (
    <ScreenSurface>
      <CompactStatusBar />
      <BackLink label="Mensagens" />
      <div style={{ display: 'flex', alignItems: 'center', gap: 12, paddingTop: 20, paddingLeft: 20, paddingRight: 20 }}>
        <InitialsAvatar initials="MR" size={44} fontSize={16} />
        <div style={{ display: 'flex', flexDirection: 'column', gap: 2, flex: 1 }}>
          <p style={displayText(22)}>Marina Rocha</p>
          <p style={uiText(12.5, 500, palette.violet)}>Online agora</p>
        </div>
      </div>
      <div style={{ display: 'flex', flexDirection: 'column', gap: 10, paddingTop: 18, paddingLeft: 20, paddingRight: 20, ...depthStack }}>
        <p style={{ ...uiText(11.5, 600, palette.violet), textAlign: 'center', ...revealStyle(shown('divider'), 6) }}>Hoje, 14:02</p>
        <div style={itemStyle(shown('tutorAsks'))}>
          <ChatBubble bubble={opening[0]} lift={raised('tutorAsks')} />
        </div>
        <div style={itemStyle(shown('caregiverAnswers'))}>
          <ChatBubble bubble={opening[1]} lift={raised('caregiverAnswers')} />
        </div>
        <div style={itemStyle(shown('tutorFollowUp'))}>
          <ChatBubble bubble={opening[2]} lift={raised('tutorFollowUp')} />
        </div>
      </div>
      <div style={{ flex: 1 }} />
      <div style={{ display: 'flex', alignItems: 'center', gap: 10, paddingTop: 16, paddingBottom: 34, paddingLeft: 20, paddingRight: 20 }}>
        <div style={{ flex: 1, background: palette.mist, borderRadius: radii.pill, paddingLeft: 20, paddingRight: 20, paddingTop: 14, paddingBottom: 14 }}>
          <span style={{ ...uiText(14, 500, palette.placeholder), whiteSpace: 'nowrap' }}>Escreva uma mensagem...</span>
        </div>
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
          <span style={uiText(20, 600, palette.plumDeep)}>↑</span>
        </div>
      </div>
      <HomeIndicator />
      <div
        style={{
          position: 'absolute',
          left: 250,
          top: 42,
          paddingLeft: 10,
          paddingRight: 10,
          paddingTop: 6,
          paddingBottom: 6,
          borderRadius: radii.pill,
          background: palette.mist,
          border: `1px solid ${palette.lavender}`,
        }}
      >
        <span style={{ ...uiText(12, 600, palette.plum), whiteSpace: 'nowrap' }}>+ Solicitar</span>
      </div>
      <div
        style={{
          position: 'absolute',
          left: 342,
          top: 42,
          width: 32,
          height: 28,
          borderRadius: radii.pill,
          background: palette.mist,
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
        }}
      >
        <span style={uiText(14, 700, palette.plum)}>⋯</span>
      </div>
      <div style={{ position: 'absolute', left: 20, top: 416, width: 353, ...itemStyle(shown('paymentBanner')) }}>
        <Lift
          z={raised('paymentBanner')}
          radius={12}
          style={{
            background: palette.mistAlt,
            borderRadius: 12,
            paddingLeft: 14,
            paddingRight: 14,
            paddingTop: 10,
            paddingBottom: 10,
            display: 'flex',
            flexDirection: 'column',
            gap: 4,
          }}
        >
          <p style={uiText(12, 600, palette.plum)}>Pagamento combinado no chat</p>
          <p style={uiText(11.5, 400, palette.violet)}>
            A Wagtail não processa pagamentos no app. Combine valor e forma de pagamento diretamente aqui.
          </p>
        </Lift>
      </div>
      <div style={{ position: 'absolute', left: 20, top: 504, width: 280, ...itemStyle(shown('caregiverPrice')) }}>
        <Lift
          z={raised('caregiverPrice')}
          radius={14}
          style={{
            background: palette.mistAlt,
            borderRadius: 14,
            paddingLeft: 14,
            paddingRight: 14,
            paddingTop: 10,
            paddingBottom: 10,
            display: 'flex',
            flexDirection: 'column',
            gap: 4,
          }}
        >
          <p style={uiText(12.5, 400, palette.inkCool)}>
            O valor combinado fica R$ 430,00 (5 diárias + busca). Pode me passar no Pix na entrega do Rex!
          </p>
          <p style={uiText(10.5, 400, palette.bubbleMeta)}>14:22</p>
        </Lift>
      </div>
      <div style={{ position: 'absolute', left: 113, top: 606, width: 260, ...itemStyle(shown('tutorAgrees')) }}>
        <Lift
          z={raised('tutorAgrees')}
          radius={14}
          style={{
            background: palette.plum,
            borderRadius: 14,
            paddingLeft: 14,
            paddingRight: 14,
            paddingTop: 10,
            paddingBottom: 10,
            display: 'flex',
            flexDirection: 'column',
            gap: 4,
          }}
        >
          <p style={uiText(12.5, 400, palette.white)}>Combinado, Marina! Te envio no Pix quando entregar o Rex.</p>
          <p style={uiText(10.5, 400, palette.bubbleMetaOnPlum)}>14:23 ✓✓</p>
        </Lift>
      </div>
    </ScreenSurface>
  );
};
