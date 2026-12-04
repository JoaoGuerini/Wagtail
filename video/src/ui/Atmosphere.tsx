import React from 'react';
import { AbsoluteFill, Img, random, staticFile, useCurrentFrame } from 'remotion';

export const ColorField: React.FC<{ color: string; style?: React.CSSProperties }> = ({ color, style }) => (
  <AbsoluteFill style={{ background: color, ...style }}>
    <AbsoluteFill
      style={{
        background:
          'radial-gradient(120% 95% at 22% 12%, rgba(255,255,255,0.07) 0%, rgba(255,255,255,0) 55%), radial-gradient(90% 80% at 85% 100%, rgba(20,6,40,0.08) 0%, rgba(20,6,40,0) 60%)',
      }}
    />
  </AbsoluteFill>
);

export const FilmGrain: React.FC<{ opacity?: number }> = ({ opacity = 0.055 }) => {
  const frame = useCurrentFrame();
  const offsetX = Math.floor(random(`grain-x-${frame}`) * 190);
  const offsetY = Math.floor(random(`grain-y-${frame}`) * 190);
  return (
    <AbsoluteFill style={{ pointerEvents: 'none', overflow: 'hidden', mixBlendMode: 'overlay', opacity }}>
      <Img
        src={staticFile('assets/texture/grain.png')}
        style={{ position: 'absolute', left: -offsetX, top: -offsetY, width: 2112, height: 1272 }}
      />
    </AbsoluteFill>
  );
};

export const Vignette: React.FC = () => (
  <AbsoluteFill
    style={{
      pointerEvents: 'none',
      background: 'radial-gradient(140% 120% at 50% 45%, rgba(0,0,0,0) 62%, rgba(16,4,34,0.16) 100%)',
    }}
  />
);
