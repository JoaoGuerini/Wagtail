import React from 'react';
import { AbsoluteFill } from 'remotion';
import { gentleDrift } from '../motion/easing';
import { Phone, PhoneShadow } from '../phone/Phone';
import { focusPose, offsetPose, pose, type PhonePose } from '../phone/pose';
import { Stage } from '../phone/Stage';
import { captionColumn, palette, phoneGeometry } from '../theme';

export const screenSize = { width: phoneGeometry.screenWidth, height: phoneGeometry.screenHeight };

export const screenFocus = (point: { x: number; y: number }, scale: number, shift: { x?: number; y?: number } = {}) =>
  offsetPose(focusPose(point, scale, screenSize), { x: shift.x ?? 0, y: shift.y ?? 0 });

export const withCameraDrift = (base: PhonePose, frame: number, amount = 1): PhonePose =>
  offsetPose(base, {
    rotateY: gentleDrift(frame, 420, 1.6 * amount),
    rotateX: gentleDrift(frame, 560, 0.9 * amount, 1.2),
    y: gentleDrift(frame, 500, 6 * amount, 0.4),
  });

export const PhoneOnStage: React.FC<{
  pose: PhonePose;
  screen: React.ReactNode;
  shadowStrength?: number;
  perspective?: number;
  children?: React.ReactNode;
}> = ({ pose: phonePose, screen, shadowStrength = 1, perspective = 2600, children }) => (
  <Stage perspective={perspective}>
    <PhoneShadow pose={phonePose} strength={shadowStrength} />
    <Phone pose={phonePose} screen={screen} />
    {children}
  </Stage>
);

export const ColorCover: React.FC<{ color: string; opacity: number }> = ({ color, opacity }) =>
  opacity <= 0 ? null : <AbsoluteFill style={{ background: color, opacity }} />;

export const captionTop = (lineCount: number, fontSize: number) => 540 - (lineCount * fontSize * 0.98) / 2 - 20;

export const captionLeft = captionColumn.left;

export const inkOn = (background: string) =>
  background === palette.plum || background === palette.forest ? palette.white : palette.plum;
