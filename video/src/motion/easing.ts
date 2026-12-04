import { Easing, interpolate, spring, type SpringConfig } from 'remotion';
import { beats, fps } from '../timeline';

export const curves = {
  entrance: Easing.bezier(0.16, 1, 0.3, 1),
  exit: Easing.bezier(0.7, 0, 0.84, 0),
  glide: Easing.bezier(0.65, 0, 0.35, 1),
  whip: Easing.bezier(0.83, 0, 0.17, 1),
  settle: Easing.bezier(0.22, 1, 0.36, 1),
} as const;

export const springs: Record<'soft' | 'settle' | 'snappy' | 'heavy' | 'pop', Partial<SpringConfig>> = {
  soft: { damping: 26, stiffness: 120, mass: 1 },
  settle: { damping: 15, stiffness: 120, mass: 1 },
  snappy: { damping: 22, stiffness: 240, mass: 0.9 },
  heavy: { damping: 18, stiffness: 70, mass: 1.6 },
  pop: { damping: 12, stiffness: 260, mass: 0.7 },
};

export const lerp = (from: number, to: number, amount: number) => from + (to - from) * amount;

export const ease = (
  frame: number,
  startFrame: number,
  endFrame: number,
  curve: (input: number) => number = curves.glide,
) =>
  interpolate(frame, [startFrame, endFrame], [0, 1], {
    easing: curve,
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

export const easeBeats = (
  frame: number,
  startBeat: number,
  endBeat: number,
  curve: (input: number) => number = curves.glide,
) => ease(frame, beats(startBeat), beats(endBeat), curve);

export const springAt = (
  frame: number,
  startFrame: number,
  config: Partial<SpringConfig> = springs.soft,
  durationInFrames?: number,
) => spring({ frame: frame - startFrame, fps, config, durationInFrames });

export const springAtBeat = (frame: number, beat: number, config: Partial<SpringConfig> = springs.soft) =>
  springAt(frame, beats(beat), config);

export const pulse = (frame: number, startFrame: number, lengthInFrames: number) => {
  const local = (frame - startFrame) / lengthInFrames;
  if (local <= 0 || local >= 1) {
    return 0;
  }
  return Math.sin(local * Math.PI);
};

export const gentleDrift = (frame: number, periodInFrames: number, amplitude: number, phase = 0) =>
  Math.sin((frame / periodInFrames) * Math.PI * 2 + phase) * amplitude;
