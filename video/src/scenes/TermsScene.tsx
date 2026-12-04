import React from 'react';
import { AbsoluteFill } from 'remotion';
import { copy } from '../copy';
import { curves, ease, pulse, springAt, springs } from '../motion/easing';
import { useSceneDuration, useSceneFrame } from '../motion/SceneClock';
import { pose } from '../phone/pose';
import { palette, radii, typeScale } from '../theme';
import { beats } from '../timeline';
import { ColorField } from '../ui/Atmosphere';
import { Caption } from '../ui/Caption';
import { FlatScreen, LiftedRegion, type ScreenRect } from '../ui/FlatScreen';
import { circleClip } from '../transitions/Overlays';
import { RoleTag } from '../ui/RoleTag';
import { TapRipple } from '../ui/TapRipple';
import { captionLeft, captionTop, ColorCover, PhoneOnStage, withCameraDrift } from './shared';

const pendingScreen = 'assets/screens/V09-aceite-pendente.png';
const termsScreen = 'assets/screens/V10-termos-lidos.png';
const confirmedScreen = 'assets/screens/V11-confirmado.png';

const marinaAccepted: ScreenRect = { x: 32, y: 315, width: 329, height: 44 };
const tutorPending: ScreenRect = { x: 32, y: 361, width: 329, height: 44 };
const termPassages: ScreenRect[] = [
  { x: 40, y: 195, width: 313, height: 72 },
  { x: 40, y: 281, width: 313, height: 56 },
];
const acceptButton: ScreenRect = { x: 20, y: 740, width: 353, height: 51 };
const confirmedChip: ScreenRect = { x: 40, y: 186, width: 100, height: 24 };

export const TermsScene: React.FC = () => {
  const frame = useSceneFrame();
  const duration = useSceneDuration();
  const readAt = beats(2);
  const tapAt = beats(4);
  const confirmedAt = beats(5);
  const push = ease(frame, 0, duration, curves.glide);
  const phonePose = withCameraDrift(
    pose({ x: 390, y: 150, z: push * 140, scale: 0.95, rotateX: 4, rotateY: -12, rotateZ: -4 }),
    frame,
  );
  const wash = ease(frame, confirmedAt + 4, confirmedAt + beats(1.6), curves.entrance);
  const chipLift = springAt(frame, confirmedAt, springs.pop) * 58 - springAt(frame, beats(7.5), springs.soft) * 40;
  const press = pulse(frame, tapAt - 3, 14);
  const screenContent =
    frame < readAt ? (
      <FlatScreen src={pendingScreen}>
        <LiftedRegion src={pendingScreen} rect={marinaAccepted} z={30 * pulse(frame, beats(0.6), 30)} radius={12} socketColor={palette.mist} />
        <LiftedRegion src={pendingScreen} rect={tutorPending} z={36 * pulse(frame, beats(1.2), 30)} radius={12} socketColor={palette.mist} />
      </FlatScreen>
    ) : frame < confirmedAt ? (
      <FlatScreen src={termsScreen}>
        {termPassages.map((rect, index) => (
          <LiftedRegion key={index} src={termsScreen} rect={rect} z={26 * pulse(frame, beats(2.4 + index * 0.6), 30)} radius={10} socketColor={palette.mist} />
        ))}
        <div
          style={{
            position: 'absolute',
            left: acceptButton.x,
            top: acceptButton.y,
            width: acceptButton.width,
            height: acceptButton.height,
            borderRadius: radii.pill,
            background: palette.plum,
            opacity: 0.18 * press,
            transform: 'translateZ(1px)',
          }}
        />
        <TapRipple x={196} y={765} frame={frame} startFrame={tapAt} />
      </FlatScreen>
    ) : (
      <FlatScreen src={confirmedScreen}>
        <LiftedRegion src={confirmedScreen} rect={confirmedChip} z={Math.max(0, chipLift)} radius={12} socketColor={palette.mist} scale={1 + Math.max(0, chipLift) / 400} />
      </FlatScreen>
    );
  return (
    <AbsoluteFill>
      <ColorField color={palette.mist} />
      {wash > 0 ? (
        <AbsoluteFill style={{ clipPath: circleClip(wash, { x: 0.62, y: 0.43 }) }}>
          <ColorField color={palette.lavender} />
        </AbsoluteFill>
      ) : null}
      <PhoneOnStage pose={phonePose} screen={screenContent} />
      <RoleTag role="tutor" frame={frame} appearAt={beats(0.6)} left={captionLeft} top={captionTop(2, typeScale.caption) - 96} size={26} />
      <RoleTag role="cuidador" frame={frame} appearAt={beats(1.1)} left={captionLeft + 172} top={captionTop(2, typeScale.caption) - 96} size={26} />
      <Caption
        lines={copy.terms}
        frame={frame}
        startFrame={beats(1)}
        wordStaggerInFrames={6}
        lineStaggerInFrames={10}
        left={captionLeft}
        top={captionTop(2, typeScale.caption)}
        color={palette.plum}
      />
      <ColorCover color={palette.mist} opacity={1 - ease(frame, 0, 12, curves.glide)} />
    </AbsoluteFill>
  );
};
