import { seconds } from './timeline';

export type SoundEffectKind = 'tap' | 'pop' | 'whoosh' | 'whoosh-low' | 'impact';

export type SoundEffectCue = {
  kind: SoundEffectKind;
  frame: number;
  volume: number;
};

const cue = (kind: SoundEffectKind, atSeconds: number, volume = 0.8): SoundEffectCue => ({
  kind,
  frame: seconds(atSeconds),
  volume,
});

export const soundEffectCues: SoundEffectCue[] = [
  cue('whoosh-low', 1.75, 0.9),
  cue('whoosh-low', 3.7),
  cue('pop', 5.5, 0.5),
  cue('pop', 6.25, 0.5),
  cue('tap', 7.75, 0.7),
  cue('whoosh', 8.6),
  cue('tap', 10.5, 0.7),
  cue('whoosh', 12.6),
  cue('pop', 14.0, 0.6),
  cue('whoosh', 16.6),
  cue('pop', 18.5, 0.6),
  cue('tap', 19.5, 0.7),
  cue('whoosh', 20.7, 0.6),
  cue('tap', 23.75, 0.7),
  cue('whoosh', 24.0, 0.5),
  cue('pop', 24.4, 0.6),
  cue('whoosh-low', 25.6, 0.9),
  cue('pop', 27.0, 0.45),
  cue('pop', 27.25, 0.45),
  cue('pop', 27.5, 0.45),
  cue('pop', 27.75, 0.45),
  cue('pop', 28.5, 0.5),
  cue('whoosh', 29.7, 0.7),
  cue('pop', 30.75, 0.5),
  cue('tap', 32.5, 0.7),
  cue('whoosh', 33.7, 0.6),
  cue('tap', 36.0, 0.7),
  cue('pop', 36.5, 0.6),
  cue('whoosh', 38.6, 0.8),
  cue('tap', 40.5, 0.7),
  cue('whoosh', 41.0, 0.5),
  cue('pop', 41.75, 0.5),
  cue('pop', 42.25, 0.5),
  cue('whoosh', 43.7, 0.7),
  cue('pop', 45.0, 0.45),
  cue('pop', 45.5, 0.5),
  cue('pop', 46.0, 0.55),
  cue('pop', 46.5, 0.6),
  cue('tap', 47.75, 0.7),
  cue('whoosh', 48.6, 0.8),
  cue('impact', 49.5, 0.9),
];
