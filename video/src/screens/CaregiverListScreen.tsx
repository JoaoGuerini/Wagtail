import React from 'react';
import { palette, radii } from '../theme';
import { depthStack, Lift } from '../ui/Lift';
import {
  BackLink,
  CertifiedSeal,
  CompactStatusBar,
  HomeIndicator,
  InitialsAvatar,
  revealStyle,
  ScreenSurface,
  ScreenTitle,
  uiText,
} from './parts';

type Caregiver = { initials: string; name: string; rating: string; certified: boolean };

export const caregivers: Caregiver[] = [
  { initials: 'MR', name: 'Marina Rocha', rating: '★ 4.9 · 32 cuidados', certified: true },
  { initials: 'BA', name: 'Bruno Alves', rating: '★ 4.7 · 15 cuidados', certified: false },
  { initials: 'PS', name: 'Priya Souza', rating: '★ 5.0 · 48 cuidados', certified: true },
  { initials: 'TL', name: 'Tomas Lima', rating: '★ 4.6 · 9 cuidados', certified: false },
];

export const caregiverListLayout = {
  marinaRowCenter: { x: 196, y: 240 },
  sealCenter: { x: 240, y: 232 },
  listBlockTop: 192,
};

const CaregiverRow: React.FC<{ caregiver: Caregiver; sealLift?: number }> = ({ caregiver, sealLift = 0 }) => (
  <div style={{ display: 'flex', alignItems: 'center', gap: 12, paddingTop: 12, paddingBottom: 12, ...depthStack }}>
    <InitialsAvatar initials={caregiver.initials} size={44} fontSize={16} />
    <div style={{ display: 'flex', flexDirection: 'column', gap: 4, flex: 1, minWidth: 1, ...depthStack }}>
      <div style={{ display: 'flex', alignItems: 'center', gap: 8, ...depthStack }}>
        <span style={{ ...uiText(15, 600, palette.ink), whiteSpace: 'nowrap' }}>{caregiver.name}</span>
        {caregiver.certified ? (
          <Lift z={sealLift} radius={radii.pill} rotateY={sealLift > 1 ? -sealLift * 0.08 : 0}>
            <CertifiedSeal />
          </Lift>
        ) : null}
      </div>
      <span style={uiText(12.5, 500, palette.violet)}>{caregiver.rating}</span>
    </div>
  </div>
);

const Divider: React.FC = () => <div style={{ height: 1, background: palette.divider, flexShrink: 0 }} />;

export const CaregiverListScreen: React.FC<{
  rowReveal?: number[];
  marinaLift?: number;
  marinaPress?: number;
  sealLift?: number;
  visibleCount?: number;
}> = ({ rowReveal = [1, 1, 1, 1], marinaLift = 0, marinaPress = 0, sealLift = 0, visibleCount = caregivers.length }) => {
  const liftedSurface = Math.min(1, marinaLift / 30);
  return (
    <ScreenSurface>
      <CompactStatusBar />
      <BackLink label="Voltar" />
      <ScreenTitle text="Buscar cuidadores" />
      <div style={{ display: 'flex', flexDirection: 'column', gap: 14, paddingTop: 18, paddingLeft: 20, paddingRight: 20, ...depthStack }}>
        <div style={{ background: palette.mist, borderRadius: radii.field, paddingLeft: 20, paddingRight: 20, paddingTop: 16, paddingBottom: 16 }}>
          <span style={{ ...uiText(14.5, 500, palette.placeholder), whiteSpace: 'nowrap' }}>Cuidadores perto de você</span>
        </div>
        <div
          style={{
            background: palette.mist,
            borderRadius: radii.card,
            paddingLeft: 20,
            paddingRight: 20,
            paddingTop: 16,
            paddingBottom: 16,
            display: 'flex',
            flexDirection: 'column',
            ...depthStack,
          }}
        >
          {caregivers.slice(0, visibleCount).map((caregiver, index) => {
            const reveal = rowReveal[index] ?? 1;
            const isMarina = index === 0;
            return (
              <React.Fragment key={caregiver.name}>
                {index > 0 ? <Divider /> : null}
                <div style={{ ...revealStyle(reveal), ...depthStack }}>
                  {isMarina ? (
                    <Lift
                      z={marinaLift}
                      radius={18}
                      scale={1 - marinaPress * 0.025}
                      style={{
                        marginLeft: -12,
                        marginRight: -12,
                        paddingLeft: 12,
                        paddingRight: 12,
                        background: `rgba(255,255,255,${(liftedSurface * 0.92).toFixed(3)})`,
                      }}
                    >
                      <CaregiverRow caregiver={caregiver} sealLift={sealLift} />
                    </Lift>
                  ) : (
                    <CaregiverRow caregiver={caregiver} />
                  )}
                </div>
              </React.Fragment>
            );
          })}
        </div>
      </div>
      <HomeIndicator />
    </ScreenSurface>
  );
};
