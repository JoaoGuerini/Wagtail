import React from 'react';
import { AbsoluteFill } from 'remotion';
import { copy } from '../copy';
import { curves, ease, lerp, pulse, springAt, springs } from '../motion/easing';
import { useSceneDuration, useSceneFrame } from '../motion/SceneClock';
import { mixPoses, pose } from '../phone/pose';
import { palette, radii, typeScale } from '../theme';
import { beats } from '../timeline';
import { ColorField } from '../ui/Atmosphere';
import { Caption } from '../ui/Caption';
import { FlatScreen, LiftedRegion, type ScreenRect } from '../ui/FlatScreen';
import { RoleTag } from '../ui/RoleTag';
import { TapRipple } from '../ui/TapRipple';
import { captionLeft, captionTop, ColorCover, PhoneOnStage, screenFocus, withCameraDrift } from './shared';

const screen = 'assets/screens/C11-pedido-cuidador.png';

const pendingChip: ScreenRect = { x: 40, y: 186, width: 187, height: 24 };
const summaryCard: ScreenRect = { x: 24, y: 278, width: 345, height: 123 };
const filtersNote: ScreenRect = { x: 24, y: 560, width: 345, height: 77 };
const acceptButton: ScreenRect = { x: 24, y: 736, width: 345, height: 51 };
const acceptCenter = { x: 196, y: 761 };

export const CaregiverRequestScene: React.FC = () => {
  const frame = useSceneFrame();
  const duration = useSceneDuration();
  const arrival = springAt(frame, 0, springs.heavy);
  const tapAt = beats(5);
  const restingPose = withCameraDrift(
    pose({ x: 390, y: 150, z: lerp(-280, 0, arrival), scale: 0.95, rotateX: 4, rotateY: lerp(20, 12, arrival), rotateZ: lerp(3, 0, arrival) }),
    frame,
  );
  const matchCut = ease(frame, duration - 36, duration, curves.exit);
  const phonePose = mixPoses(restingPose, screenFocus(acceptCenter, 6.5), matchCut);
  const chipLift = Math.max(0, springAt(frame, beats(1.5), springs.pop) - springAt(frame, beats(2.5), springs.soft)) * 50;
  const summaryLift = Math.max(0, springAt(frame, beats(2.5), springs.settle) - springAt(frame, beats(3.5), springs.soft)) * 44;
  const filtersLift = Math.max(0, springAt(frame, beats(3.5), springs.settle) - springAt(frame, beats(4.7), springs.soft)) * 64;
  const buttonLift = springAt(frame, tapAt + 4, springs.pop) * 40;
  const press = pulse(frame, tapAt - 3, 14);
  return (
    <AbsoluteFill>
      <ColorField color={palette.mint} />
      <PhoneOnStage
        pose={phonePose}
        shadowStrength={1 - matchCut}
        screen={
          <FlatScreen src={screen}>
            <LiftedRegion src={screen} rect={pendingChip} z={chipLift} radius={12} socketColor={palette.mint} scale={1 + chipLift / 300} />
            <LiftedRegion src={screen} rect={summaryCard} z={summaryLift} radius={16} socketColor={palette.white} />
            <LiftedRegion src={screen} rect={filtersNote} z={filtersLift} radius={16} socketColor={palette.white} />
            <LiftedRegion src={screen} rect={acceptButton} z={buttonLift} radius={radii.pill} socketColor={palette.white} />
            <div
              style={{
                position: 'absolute',
                left: acceptButton.x,
                top: acceptButton.y,
                width: acceptButton.width,
                height: acceptButton.height,
                borderRadius: radii.pill,
                background: palette.forest,
                opacity: 0.22 * press,
                transform: `translateZ(${buttonLift + 2}px)`,
              }}
            />
            <TapRipple x={acceptCenter.x} y={acceptCenter.y} frame={frame} startFrame={tapAt} color={palette.forest} />
          </FlatScreen>
        }
      />
      <RoleTag role="cuidador" frame={frame} appearAt={beats(0.6)} left={captionLeft} top={captionTop(2, typeScale.caption) - 96} exitAt={duration - 30} />
      <Caption
        lines={copy.caregiverRequest}
        frame={frame}
        startFrame={beats(1)}
        wordStaggerInFrames={6}
        lineStaggerInFrames={10}
        exitFrame={duration - 30}
        left={captionLeft}
        top={captionTop(2, typeScale.caption)}
        color={palette.forest}
        highlightColor={palette.sage}
        highlightStyle="box"
        highlightStartFrame={tapAt + 4}
      />
      <ColorCover color={palette.mist} opacity={ease(frame, duration - 10, duration, curves.glide)} />
    </AbsoluteFill>
  );
};
