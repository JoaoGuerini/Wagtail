import React from 'react';
import { Img, staticFile } from 'remotion';
import { phoneGeometry, radii } from '../theme';
import { depthStack, Lift } from './Lift';

export type ScreenRect = { x: number; y: number; width: number; height: number };

export const FlatScreen: React.FC<{ src: string; children?: React.ReactNode }> = ({ src, children }) => (
  <div
    style={{
      position: 'absolute',
      inset: 0,
      width: phoneGeometry.screenWidth,
      height: phoneGeometry.screenHeight,
      ...depthStack,
    }}
  >
    <Img
      src={staticFile(src)}
      style={{
        position: 'absolute',
        left: 0,
        top: 0,
        width: phoneGeometry.screenWidth,
        height: phoneGeometry.screenHeight,
        borderRadius: radii.screen,
      }}
    />
    {children}
  </div>
);

export const ScreenCrop: React.FC<{ src: string; rect: ScreenRect; radius?: number; style?: React.CSSProperties }> = ({
  src,
  rect,
  radius = 0,
  style,
}) => (
  <div
    style={{
      position: 'relative',
      width: rect.width,
      height: rect.height,
      borderRadius: radius,
      overflow: 'hidden',
      ...style,
    }}
  >
    <Img
      src={staticFile(src)}
      style={{
        position: 'absolute',
        left: -rect.x,
        top: -rect.y,
        width: phoneGeometry.screenWidth,
        height: phoneGeometry.screenHeight,
        maxWidth: 'none',
      }}
    />
  </div>
);

export const LiftedRegion: React.FC<{
  src: string;
  rect: ScreenRect;
  z: number;
  radius?: number;
  socketColor?: string;
  scale?: number;
  rotateY?: number;
  translateY?: number;
}> = ({ src, rect, z, radius = 0, socketColor, scale = 1, rotateY = 0, translateY = 0 }) => (
  <>
    {socketColor && z > 0.5 ? (
      <div
        style={{
          position: 'absolute',
          left: rect.x,
          top: rect.y,
          width: rect.width,
          height: rect.height,
          borderRadius: radius,
          background: socketColor,
          boxShadow: 'inset 0 2px 8px rgba(38,10,70,0.10)',
          transform: 'translateZ(0.5px)',
        }}
      />
    ) : null}
    <Lift
      z={z + 1}
      radius={radius}
      scale={scale}
      rotateY={rotateY}
      style={{ position: 'absolute', left: rect.x, top: rect.y + translateY, width: rect.width, height: rect.height }}
    >
      <ScreenCrop src={src} rect={rect} radius={radius} />
    </Lift>
  </>
);
