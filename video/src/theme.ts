import { loadFont as loadCaprasimo } from '@remotion/google-fonts/Caprasimo';
import { loadFont as loadFigtree } from '@remotion/google-fonts/Figtree';

const caprasimo = loadCaprasimo('normal', { weights: ['400'], subsets: ['latin', 'latin-ext'] });
const figtree = loadFigtree('normal', { weights: ['400', '500', '600', '700', '800'], subsets: ['latin', 'latin-ext'] });

export const fonts = {
  display: `${caprasimo.fontFamily}, serif`,
  ui: `${figtree.fontFamily}, sans-serif`,
} as const;

export const palette = {
  plum: '#3C0576',
  plumDeep: '#30045F',
  violet: '#5F3D93',
  iris: '#8A63C0',
  lavender: '#B798F5',
  lavenderPale: '#E3D9F7',
  mist: '#F4F0FB',
  mistAlt: '#F3EEFA',
  ink: '#261C32',
  inkWarm: '#2A2418',
  inkCool: '#1B222C',
  sun: '#FFD85E',
  white: '#FFFFFF',
  forest: '#1F3029',
  forestDeep: '#182820',
  sage: '#94BEA7',
  mint: '#F0FFF7',
  leaf: '#5CA47F',
  leafInk: '#3F7A5C',
  amberSoft: '#FFF7E8',
  amber: '#EDA93B',
  amberInk: '#7C581A',
  bubbleMeta: '#7C6A96',
  bubbleMetaOnPlum: '#D9C7F2',
  divider: 'rgba(95,61,147,0.25)',
  placeholder: 'rgba(95,61,147,0.7)',
  homeIndicator: 'rgba(60,5,118,0.35)',
  sheetOverlay: 'rgba(20,22,26,0.45)',
} as const;

export const deviceFinish = {
  bezel: '#0C0B10',
  frame: '#2E2C33',
  frameHighlight: '#5A5762',
  frameShadow: '#151419',
  back: '#26242B',
  backSheen: '#34313A',
  island: '#050507',
} as const;

export const radii = {
  pill: 999,
  card: 24,
  field: 20,
  bubble: 20,
  bubbleTail: 6,
  sheet: 32,
  screen: 44,
} as const;

export const canvas = {
  width: 1920,
  height: 1080,
  fps: 60,
  safeX: 120,
  safeY: 100,
} as const;

export const phoneGeometry = {
  screenWidth: 393,
  screenHeight: 852,
  bezel: 13,
  thickness: 26,
  bodyRadius: 58,
  screenRadius: 44,
  edgeSlices: 18,
} as const;

export const typeScale = {
  hookHeadline: 150,
  caption: 84,
  captionLineHeight: 0.98,
  captionTracking: '-0.02em',
  supporting: 34,
} as const;

export const captionColumn = {
  left: canvas.safeX + 40,
  width: 860,
} as const;
