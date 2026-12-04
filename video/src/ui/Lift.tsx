import React from 'react';

export const depthStack: React.CSSProperties = { transformStyle: 'preserve-3d' };

export const liftShadow = (z: number) =>
  z > 0.5
    ? `0 ${(z * 0.3).toFixed(1)}px ${(z * 0.75 + 6).toFixed(1)}px rgba(38, 10, 70, ${Math.min(0.34, 0.08 + z / 380).toFixed(3)})`
    : undefined;

export const Lift: React.FC<{
  z: number;
  radius?: number;
  rotateX?: number;
  rotateY?: number;
  scale?: number;
  withShadow?: boolean;
  style?: React.CSSProperties;
  children: React.ReactNode;
}> = ({ z, radius, rotateX = 0, rotateY = 0, scale = 1, withShadow = true, style, children }) => (
  <div
    style={{
      ...style,
      transformStyle: 'preserve-3d',
      transform: `translateZ(${z}px) rotateX(${rotateX}deg) rotateY(${rotateY}deg) scale(${scale})`,
      borderRadius: radius,
      boxShadow: withShadow ? liftShadow(z) : undefined,
    }}
  >
    {children}
  </div>
);
