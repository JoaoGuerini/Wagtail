import { palette } from './theme';

export const fps = 60;
export const bpm = 120;
export const framesPerBeat = (fps * 60) / bpm;

export const beats = (count: number) => Math.round(count * framesPerBeat);
export const seconds = (value: number) => Math.round(value * fps);

export type SceneId =
  | 'hook'
  | 'roles'
  | 'home'
  | 'location'
  | 'caregivers'
  | 'request'
  | 'caregiverOffer'
  | 'caregiverRequest'
  | 'terms'
  | 'bothSides'
  | 'rating'
  | 'outro';

export const sceneLengthInBeats: Record<SceneId, number> = {
  hook: 8,
  roles: 10,
  home: 8,
  location: 8,
  caregivers: 8,
  request: 10,
  caregiverOffer: 8,
  caregiverRequest: 8,
  terms: 10,
  bothSides: 10,
  rating: 10,
  outro: 12,
};

export const sceneOrder: SceneId[] = [
  'hook',
  'roles',
  'home',
  'location',
  'caregivers',
  'request',
  'caregiverOffer',
  'caregiverRequest',
  'terms',
  'bothSides',
  'rating',
  'outro',
];

export type TransitionKind =
  | 'bands-up'
  | 'bands-down'
  | 'radial-center'
  | 'radial-from-point'
  | 'bands-diagonal'
  | 'phone-flip'
  | 'match-cut'
  | 'phone-back-fill'
  | 'screen-push';

export type TransitionSpec = {
  after: SceneId;
  kind: TransitionKind;
  durationInFrames: number;
  color?: string;
  colors?: string[];
  origin?: { x: number; y: number };
};

export const transitions: TransitionSpec[] = [
  { after: 'hook', kind: 'bands-up', durationInFrames: seconds(0.6) },
  { after: 'roles', kind: 'radial-from-point', durationInFrames: seconds(0.7), color: palette.plum, origin: { x: 0.7, y: 0.5 } },
  { after: 'home', kind: 'phone-flip', durationInFrames: seconds(0.7) },
  { after: 'location', kind: 'radial-from-point', durationInFrames: seconds(0.7), color: palette.lavender, origin: { x: 0.745, y: 0.5 } },
  { after: 'caregivers', kind: 'bands-diagonal', durationInFrames: seconds(0.6) },
  { after: 'request', kind: 'phone-back-fill', durationInFrames: seconds(0.8) },
  { after: 'caregiverOffer', kind: 'bands-up', durationInFrames: seconds(0.6), colors: [palette.sage, palette.leaf, palette.mint] },
  { after: 'caregiverRequest', kind: 'match-cut', durationInFrames: seconds(0.6) },
  { after: 'terms', kind: 'bands-down', durationInFrames: seconds(0.6) },
  { after: 'bothSides', kind: 'screen-push', durationInFrames: seconds(0.6) },
  { after: 'rating', kind: 'radial-from-point', durationInFrames: seconds(0.7), color: palette.violet, origin: { x: 0.67, y: 0.5 } },
];

export type SceneWindow = {
  id: SceneId;
  start: number;
  durationInFrames: number;
};

export const sceneWindows: SceneWindow[] = sceneOrder.reduce<SceneWindow[]>((windows, id) => {
  const previous = windows[windows.length - 1];
  const start = previous ? previous.start + previous.durationInFrames : 0;
  return [...windows, { id, start, durationInFrames: beats(sceneLengthInBeats[id]) }];
}, []);

export const totalDurationInFrames = sceneWindows.reduce((sum, window) => sum + window.durationInFrames, 0);

export const sceneWindow = (id: SceneId) => {
  const found = sceneWindows.find((window) => window.id === id);
  if (!found) {
    throw new Error(`Unknown scene ${id}`);
  }
  return found;
};

export const transitionAfter = (id: SceneId) => transitions.find((transition) => transition.after === id);

export const transitionBefore = (id: SceneId) => {
  const index = sceneOrder.indexOf(id);
  return index > 0 ? transitionAfter(sceneOrder[index - 1]) : undefined;
};

export const isInsideAnyTransition = (absoluteFrame: number) =>
  transitions.some((transition) => {
    const cut = sceneWindow(transition.after).start + sceneWindow(transition.after).durationInFrames;
    const half = transition.durationInFrames / 2;
    return absoluteFrame >= cut - half && absoluteFrame <= cut + half;
  });
