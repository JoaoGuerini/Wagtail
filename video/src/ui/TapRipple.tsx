import React from 'react';
import { curves, ease } from '../motion/easing';
import { palette } from '../theme';

export const TapRipple: React.FC<{
  x: number;
  y: number;
  frame: number;
  startFrame: number;
  color?: string;
}> = ({ x, y, frame, startFrame, color = palette.plum }) => {
  if (frame < startFrame - 4 || frame > startFrame + 30) {
    return null;
  }
  const press = ease(frame, startFrame - 4, startFrame, curves.entrance) * (1 - ease(frame, startFrame + 6, startFrame + 14, curves.glide));
  const ring = ease(frame, startFrame, startFrame + 26, curves.entrance);
  return (
    <div style={{ position: 'absolute', left: x, top: y, width: 0, height: 0, transform: 'translateZ(2px)' }}>
      <div
        style={{
          position: 'absolute',
          left: -22,
          top: -22,
          width: 44,
          height: 44,
          borderRadius: 22,
          background: color,
          opacity: 0.22 * press,
          transform: `scale(${0.6 + press * 0.4})`,
        }}
      />
      <div
        style={{
          position: 'absolute',
          left: -48,
          top: -48,
          width: 96,
          height: 96,
          borderRadius: 48,
          border: `2px solid ${color}`,
          opacity: 0.4 * (1 - ring) * (ring > 0 ? 1 : 0),
          transform: `scale(${0.25 + ring * 0.75})`,
        }}
      />
    </div>
  );
};
