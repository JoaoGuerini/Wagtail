import React from 'react';
import { AbsoluteFill } from 'remotion';
import { copy } from '../copy';
import { curves, ease, springAt, springs } from '../motion/easing';
import { useSceneDuration, useSceneFrame } from '../motion/SceneClock';
import { mixPoses, pose } from '../phone/pose';
import { palette, typeScale } from '../theme';
import { beats } from '../timeline';
import { ColorField } from '../ui/Atmosphere';
import { Caption } from '../ui/Caption';
import { FlatScreen, LiftedRegion, type ScreenRect } from '../ui/FlatScreen';
import { RoleTag } from '../ui/RoleTag';
import { captionLeft, captionTop, PhoneOnStage, screenFocus, withCameraDrift } from './shared';

const screen = 'assets/screens/V16-localizacao.png';
const mapRect: ScreenRect = { x: 36, y: 245, width: 321, height: 148 };
const headerRect: ScreenRect = { x: 36, y: 177, width: 321, height: 60 };
const userDot = { x: 196, y: 313 };
const gpsBlue = '#1C7EEB';

const PulseRings: React.FC<{ frame: number; startFrame: number; z: number }> = ({ frame, startFrame, z }) => (
  <div style={{ position: 'absolute', left: userDot.x, top: userDot.y, width: 0, height: 0, transform: `translateZ(${z}px)` }}>
    {[0, 1, 2, 3].map((index) => {
      const start = startFrame + index * 30;
      const grow = ease(frame, start, start + 54, curves.entrance);
      if (grow <= 0 || grow >= 1) {
        return null;
      }
      const radius = 6 + grow * 62;
      return (
        <div
          key={index}
          style={{
            position: 'absolute',
            left: -radius,
            top: -radius,
            width: radius * 2,
            height: radius * 2,
            borderRadius: 999,
            border: `2px solid ${gpsBlue}`,
            background: 'rgba(28,126,235,0.10)',
            opacity: 1 - grow,
          }}
        />
      );
    })}
  </div>
);

export const LocationScene: React.FC = () => {
  const frame = useSceneFrame();
  const duration = useSceneDuration();
  const flipIn = springAt(frame, 0, { damping: 17, stiffness: 120, mass: 1 });
  const liftAt = beats(2);
  const mapLift = springAt(frame, liftAt, springs.settle);
  const headerLift = springAt(frame, liftAt + 8, springs.settle) - springAt(frame, beats(5), springs.soft);
  const restingPose = withCameraDrift(pose({ x: 390, y: 150, scale: 0.95, rotateX: 5, rotateY: -90 + flipIn * 74 }), frame);
  const pushIn = ease(frame, beats(3), beats(5.5), curves.glide);
  const framed = mixPoses(restingPose, screenFocus(userDot, 2.3, { x: 470 }), pushIn);
  const finalPush = ease(frame, duration - 30, duration, curves.exit);
  const phonePose = mixPoses(framed, screenFocus(userDot, 3.2, { x: 470 }), finalPush);
  const mapZ = mapLift * 56;
  return (
    <AbsoluteFill>
      <ColorField color={palette.plum} />
      <PhoneOnStage
        pose={phonePose}
        shadowStrength={1 - pushIn}
        screen={
          <FlatScreen src={screen}>
            <LiftedRegion src={screen} rect={headerRect} z={Math.max(0, headerLift) * 30} radius={10} socketColor={palette.mist} />
            <LiftedRegion src={screen} rect={mapRect} z={mapZ} radius={14} socketColor={palette.mist} />
            <PulseRings frame={frame} startFrame={liftAt + 10} z={mapZ + 3} />
          </FlatScreen>
        }
      />
      <RoleTag role="tutor" frame={frame} appearAt={beats(0.6)} left={captionLeft} top={captionTop(2, typeScale.caption) - 96} onDark />
      <Caption
        lines={copy.location}
        frame={frame}
        startFrame={beats(1)}
        wordStaggerInFrames={6}
        lineStaggerInFrames={10}
        left={captionLeft}
        top={captionTop(2, typeScale.caption)}
        color={palette.white}
      />
    </AbsoluteFill>
  );
};
