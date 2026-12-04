import type { SoundEffectKind } from './sfx';

export const musicTrack: string | null = null;
export const musicVolume = 0.9;

export const sfxEnabled = false;

export const soundEffectFiles: Record<SoundEffectKind, string> = {
  tap: 'audio/sfx/tap.wav',
  pop: 'audio/sfx/pop.wav',
  whoosh: 'audio/sfx/whoosh.wav',
  'whoosh-low': 'audio/sfx/whoosh-low.wav',
  impact: 'audio/sfx/impact.wav',
};
