import React from 'react';
import { AbsoluteFill } from 'remotion';

export const Stage: React.FC<{
  perspective?: number;
  originX?: string;
  originY?: string;
  style?: React.CSSProperties;
  children: React.ReactNode;
}> = ({ perspective = 2600, originX = '50%', originY = '50%', style, children }) => (
  <AbsoluteFill style={{ perspective, perspectiveOrigin: `${originX} ${originY}`, ...style }}>
    <div
      style={{
        position: 'absolute',
        left: '50%',
        top: '50%',
        width: 0,
        height: 0,
        transformStyle: 'preserve-3d',
      }}
    >
      {children}
    </div>
  </AbsoluteFill>
);
