import React from 'react';
import { AbsoluteFill } from 'remotion';
import { copy } from '../copy';
import { curves, ease, lerp, pulse, springAt, springs } from '../motion/easing';
import { useSceneDuration, useSceneFrame } from '../motion/SceneClock';
import { mixPoses, pose } from '../phone/pose';
import { caregiverListLayout, CaregiverListScreen } from '../screens/CaregiverListScreen';
import { palette, typeScale } from '../theme';
import { beats } from '../timeline';
import { ColorField } from '../ui/Atmosphere';
import { Caption } from '../ui/Caption';
import { RoleTag } from '../ui/RoleTag';
import { TapRipple } from '../ui/TapRipple';
import { captionLeft, captionTop, ColorCover, PhoneOnStage, screenFocus, withCameraDrift } from './shared';

export const CaregiversScene: React.FC = () => {
  const frame = useSceneFrame();
  const duration = useSceneDuration();
  const arrival = springAt(frame, 0, springs.heavy);
  const rowReveal = [0, 1, 2, 3].map((index) => springAt(frame, beats(0.5) + index * 4, springs.snappy));
  const liftUp = springAt(frame, beats(3), springs.settle);
  const liftDown = springAt(frame, beats(5) + 6, springs.soft);
  const lift = Math.max(0, liftUp - liftDown);
  const tapAt = beats(5);
  const press = pulse(frame, tapAt - 3, 14);
  const restingPose = withCameraDrift(
    pose({ x: 390, y: 150, z: lerp(-320, 0, arrival), scale: 0.95, rotateX: 4, rotateY: lerp(-30, 16, arrival), rotateZ: lerp(4, 0, arrival) }),
    frame,
  );
  const matchCut = ease(frame, duration - 36, duration, curves.exit);
  const phonePose = mixPoses(restingPose, screenFocus(caregiverListLayout.marinaRowCenter, 7.5), matchCut);
  return (
    <AbsoluteFill>
      <ColorField color={palette.mist} />
      <PhoneOnStage
        pose={phonePose}
        shadowStrength={1 - matchCut}
        screen={
          <>
            <CaregiverListScreen rowReveal={rowReveal} marinaLift={lift * 112} sealLift={lift * 42} marinaPress={press} />
            <TapRipple x={caregiverListLayout.marinaRowCenter.x} y={caregiverListLayout.marinaRowCenter.y} frame={frame} startFrame={tapAt} />
          </>
        }
      />
      <RoleTag role="tutor" frame={frame} appearAt={beats(0.6)} left={captionLeft} top={captionTop(2, typeScale.caption) - 96} exitAt={duration - 30} />
      <Caption
        lines={copy.caregivers}
        frame={frame}
        startFrame={beats(1)}
        wordStaggerInFrames={6}
        lineStaggerInFrames={10}
        exitFrame={duration - 30}
        left={captionLeft}
        top={captionTop(2, typeScale.caption)}
        color={palette.plum}
      />
      <ColorCover color={palette.mist} opacity={ease(frame, duration - 10, duration, curves.glide)} />
    </AbsoluteFill>
  );
};
