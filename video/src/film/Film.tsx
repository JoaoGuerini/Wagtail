import { CameraMotionBlur } from '@remotion/motion-blur';
import React from 'react';
import { AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame } from 'remotion';
import { musicTrack, musicVolume, sfxEnabled, soundEffectFiles } from '../audio';
import { SceneClockProvider } from '../motion/SceneClock';
import { soundEffectCues } from '../sfx';
import { palette } from '../theme';
import {
  sceneOrder,
  sceneWindow,
  transitionAfter,
  transitionBefore,
  transitions,
  type SceneId,
  type TransitionSpec,
} from '../timeline';
import { circleClip, ColorBands, DeviceBackPlate, RadialLeadRing } from '../transitions/Overlays';
import { FilmGrain, Vignette } from '../ui/Atmosphere';
import { sceneComponents, sceneBackgrounds, extraBlurWindows } from './registry';
import { curves, ease } from '../motion/easing';

const isRadial = (transition?: TransitionSpec) =>
  transition?.kind === 'radial-center' || transition?.kind === 'radial-from-point';

const radialOrigin = (transition: TransitionSpec) => transition.origin ?? { x: 0.5, y: 0.5 };

const cutFrameAfter = (id: SceneId) => {
  const window = sceneWindow(id);
  return window.start + window.durationInFrames;
};

const SceneSlot: React.FC<{ id: SceneId }> = ({ id }) => {
  const window = sceneWindow(id);
  const before = transitionBefore(id);
  const after = transitionAfter(id);
  const leadIn = isRadial(before) && before ? Math.ceil(before.durationInFrames / 2) : 0;
  const tail = isRadial(after) && after ? Math.ceil(after.durationInFrames / 2) : 0;
  const Scene = sceneComponents[id];
  return (
    <Sequence from={window.start - leadIn} durationInFrames={window.durationInFrames + leadIn + tail} name={id}>
      <RadialReveal transition={isRadial(before) ? before : undefined} leadIn={leadIn}>
        <SceneClockProvider leadInFrames={leadIn} durationInFrames={window.durationInFrames}>
          <Scene />
        </SceneClockProvider>
      </RadialReveal>
    </Sequence>
  );
};

const RadialReveal: React.FC<{ transition?: TransitionSpec; leadIn: number; children: React.ReactNode }> = ({
  transition,
  leadIn,
  children,
}) => {
  const frame = useCurrentFrame();
  if (!transition) {
    return <>{children}</>;
  }
  const progress = ease(frame, 4, transition.durationInFrames, curves.entrance);
  if (frame >= transition.durationInFrames || leadIn === 0) {
    return <>{children}</>;
  }
  return (
    <AbsoluteFill>
      <RadialLeadRing
        frame={frame}
        durationInFrames={transition.durationInFrames}
        color={transition.color ?? palette.lavender}
        origin={radialOrigin(transition)}
      />
      <AbsoluteFill style={{ clipPath: circleClip(progress, radialOrigin(transition)) }}>{children}</AbsoluteFill>
    </AbsoluteFill>
  );
};

const TransitionOverlay: React.FC<{ transition: TransitionSpec }> = ({ transition }) => {
  const cut = cutFrameAfter(transition.after);
  const half = Math.ceil(transition.durationInFrames / 2);
  const nextId = sceneOrder[sceneOrder.indexOf(transition.after) + 1];
  return (
    <Sequence from={cut - half} durationInFrames={transition.durationInFrames + 8} name={`transition-${transition.kind}`}>
      <OverlayBody transition={transition} nextBackground={sceneBackgrounds[nextId]} />
    </Sequence>
  );
};

const OverlayBody: React.FC<{ transition: TransitionSpec; nextBackground: string }> = ({ transition, nextBackground }) => {
  const frame = useCurrentFrame();
  const duration = transition.durationInFrames;
  switch (transition.kind) {
    case 'bands-up':
      return <ColorBands frame={frame} durationInFrames={duration} direction="up" colors={transition.colors} />;
    case 'bands-down':
      return <ColorBands frame={frame} durationInFrames={duration} direction="down" colors={transition.colors ?? [palette.mist, palette.lavender, palette.plum]} />;
    case 'bands-diagonal':
      return <ColorBands frame={frame} durationInFrames={duration} direction="diagonal" colors={transition.colors ?? [palette.lavender, palette.mist, palette.plum]} />;
    case 'phone-back-fill':
      return <DeviceBackPlate frame={frame} durationInFrames={duration} targetColor={nextBackground} />;
    default:
      return null;
  }
};

const blurWindows = [
  ...transitions.map((transition) => {
    const cut = cutFrameAfter(transition.after);
    const half = Math.ceil(transition.durationInFrames / 2);
    return { from: cut - half - 2, to: cut + half + 2 };
  }),
  ...extraBlurWindows,
];

const MotionBlurWhenFast: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const frame = useCurrentFrame();
  const isFast = blurWindows.some((window) => frame >= window.from && frame <= window.to);
  if (!isFast) {
    return <>{children}</>;
  }
  return (
    <CameraMotionBlur shutterAngle={200} samples={6}>
      {children}
    </CameraMotionBlur>
  );
};

const Soundtrack: React.FC = () => (
  <>
    {musicTrack ? <Audio src={staticFile(musicTrack)} volume={musicVolume} /> : null}
    {sfxEnabled
      ? soundEffectCues.map((cue, index) => (
          <Sequence key={`${cue.kind}-${index}`} from={cue.frame} durationInFrames={90} name={`sfx-${cue.kind}`}>
            <Audio src={staticFile(soundEffectFiles[cue.kind])} volume={cue.volume} />
          </Sequence>
        ))
      : null}
  </>
);

export const FilmContent: React.FC = () => (
  <AbsoluteFill style={{ background: palette.plum }}>
    {sceneOrder.map((id) => (
      <SceneSlot key={id} id={id} />
    ))}
    {transitions.map((transition) => (
      <TransitionOverlay key={`${transition.after}-${transition.kind}`} transition={transition} />
    ))}
  </AbsoluteFill>
);

export const Film: React.FC = () => (
  <AbsoluteFill>
    <MotionBlurWhenFast>
      <FilmContent />
    </MotionBlurWhenFast>
    <Vignette />
    <FilmGrain />
    <Soundtrack />
  </AbsoluteFill>
);
