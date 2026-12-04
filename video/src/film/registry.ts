import type React from 'react';
import { BothSidesScene } from '../scenes/BothSidesScene';
import { CaregiverOfferScene } from '../scenes/CaregiverOfferScene';
import { CaregiverRequestScene } from '../scenes/CaregiverRequestScene';
import { CaregiversScene } from '../scenes/CaregiversScene';
import { HomeScene } from '../scenes/HomeScene';
import { HookScene } from '../scenes/HookScene';
import { LocationScene } from '../scenes/LocationScene';
import { OutroScene } from '../scenes/OutroScene';
import { RatingScene } from '../scenes/RatingScene';
import { RequestScene } from '../scenes/RequestScene';
import { RolesScene } from '../scenes/RolesScene';
import { TermsScene } from '../scenes/TermsScene';
import { palette } from '../theme';
import type { SceneId } from '../timeline';

export const sceneComponents: Record<SceneId, React.FC> = {
  hook: HookScene,
  roles: RolesScene,
  home: HomeScene,
  location: LocationScene,
  caregivers: CaregiversScene,
  request: RequestScene,
  caregiverOffer: CaregiverOfferScene,
  caregiverRequest: CaregiverRequestScene,
  terms: TermsScene,
  bothSides: BothSidesScene,
  rating: RatingScene,
  outro: OutroScene,
};

export const sceneBackgrounds: Record<SceneId, string> = {
  hook: palette.plum,
  roles: palette.mist,
  home: palette.lavender,
  location: palette.plum,
  caregivers: palette.mist,
  request: palette.lavender,
  caregiverOffer: palette.forest,
  caregiverRequest: palette.mint,
  terms: palette.mist,
  bothSides: palette.plum,
  rating: palette.lavender,
  outro: palette.mist,
};

export const extraBlurWindows: { from: number; to: number }[] = [];
