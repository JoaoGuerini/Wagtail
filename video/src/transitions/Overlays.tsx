import React from 'react';
import { AbsoluteFill, interpolateColors } from 'remotion';
import { curves, ease } from '../motion/easing';
import { deviceFinish, palette } from '../theme';

const bandColors = [palette.lavender, palette.violet, palette.mist];

export const ColorBands: React.FC<{
  frame: number;
  durationInFrames: number;
  direction: 'up' | 'down' | 'diagonal';
  colors?: string[];
}> = ({ frame, durationInFrames, direction, colors = bandColors }) => {
  const stagger = 4;
  const half = durationInFrames / 2;
  const lastIndex = colors.length - 1;
  const isDiagonal = direction === 'diagonal';
  const leadingEdge = direction === 'down' ? 'top' : 'bottom';
  const trailingEdge = direction === 'down' ? 'bottom' : 'top';
  return (
    <AbsoluteFill style={{ overflow: 'hidden', pointerEvents: 'none' }}>
      <AbsoluteFill style={{ transform: isDiagonal ? 'rotate(-32deg) scale(2.1)' : undefined }}>
        {colors.map((color, index) => {
          const cover = ease(frame, index * stagger, half, curves.entrance);
          const release = ease(frame, half + (lastIndex - index) * stagger, durationInFrames, curves.exit);
          if (cover <= 0 || release >= 1) {
            return null;
          }
          return (
            <div
              key={color}
              style={{
                position: 'absolute',
                left: 0,
                right: 0,
                [trailingEdge]: `${((1 - cover) * 100).toFixed(3)}%`,
                [leadingEdge]: `${(release * 100).toFixed(3)}%`,
                background: color,
                boxShadow: '0 0 50px rgba(20,6,40,0.16)',
              }}
            />
          );
        })}
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

export const circleClip = (progress: number, origin: { x: number; y: number }) => {
  const farthestX = Math.max(origin.x, 1 - origin.x) * 1920;
  const farthestY = Math.max(origin.y, 1 - origin.y) * 1080;
  const radius = Math.hypot(farthestX, farthestY) * progress;
  return `circle(${radius.toFixed(1)}px at ${(origin.x * 100).toFixed(2)}% ${(origin.y * 100).toFixed(2)}%)`;
};

export const RadialLeadRing: React.FC<{
  frame: number;
  durationInFrames: number;
  color: string;
  origin: { x: number; y: number };
}> = ({ frame, durationInFrames, color, origin }) => {
  const lead = ease(frame, 0, durationInFrames * 0.8, curves.entrance);
  if (lead <= 0 || lead >= 1) {
    return null;
  }
  return <AbsoluteFill style={{ background: color, clipPath: circleClip(lead, origin), pointerEvents: 'none' }} />;
};

export const DeviceBackPlate: React.FC<{
  frame: number;
  durationInFrames: number;
  targetColor: string;
}> = ({ frame, durationInFrames, targetColor }) => {
  const half = durationInFrames / 2;
  const cover = ease(frame, half - 8, half, curves.glide);
  const tint = ease(frame, half, half + 14, curves.glide);
  const release = ease(frame, half + 10, durationInFrames + 6, curves.entrance);
  const opacity = frame < half ? cover : 1 - release;
  if (opacity <= 0) {
    return null;
  }
  const color = interpolateColors(tint, [0, 1], [deviceFinish.back, targetColor]);
  return (
    <AbsoluteFill
      style={{
        background: color,
        opacity,
        clipPath: frame > half ? `circle(${((1 - release) * 120 + 2).toFixed(2)}% at 50% 50%)` : undefined,
        pointerEvents: 'none',
      }}
    />
  );
};
