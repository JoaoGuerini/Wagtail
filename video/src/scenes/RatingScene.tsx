import React from 'react';
import { AbsoluteFill } from 'remotion';
import { copy } from '../copy';
import { curves, ease, pulse, springAt, springs } from '../motion/easing';
import { useSceneFrame } from '../motion/SceneClock';
import { mixPoses, pose } from '../phone/pose';
import { ratingLayout, RatingScreen } from '../screens/RatingScreen';
import { palette, typeScale } from '../theme';
import { beats } from '../timeline';
import { ColorField } from '../ui/Atmosphere';
import { Caption } from '../ui/Caption';
import { FlatScreen, LiftedRegion } from '../ui/FlatScreen';
import { RoleTag } from '../ui/RoleTag';
import { TapRipple } from '../ui/TapRipple';
import { captionLeft, captionTop, ColorCover, PhoneOnStage, screenFocus, withCameraDrift } from './shared';

const sentScreen = 'assets/screens/V14-avaliacao-enviada.png';

export const RatingScene: React.FC = () => {
  const frame = useSceneFrame();
  const pullOut = ease(frame, beats(6), beats(7.2), curves.entrance);
  const closeUp = screenFocus({ x: ratingLayout.starsCenter.x, y: ratingLayout.starsCenter.y + 20 }, 2.4, { x: 480 });
  const restingPose = withCameraDrift(pose({ x: 390, y: 150, scale: 0.95, rotateX: 4, rotateY: -12 }), frame);
  const phonePose = mixPoses(closeUp, restingPose, pullOut);
  const starFill = [0, 1, 2, 3].map((index) => springAt(frame, beats(2 + index), springs.snappy)).concat([0]);
  const starLift = [0, 1, 2, 3]
    .map((index) => Math.max(0, springAt(frame, beats(2 + index), springs.pop) - springAt(frame, beats(2 + index) + 12, springs.soft)) * 38)
    .concat([0]);
  const chipOn = [
    ease(frame, beats(6.5), beats(6.5) + 8, curves.glide),
    ease(frame, beats(6.75), beats(6.75) + 8, curves.glide),
    0,
    0,
    0,
    ease(frame, beats(7), beats(7) + 8, curves.glide),
  ];
  const tapAt = beats(7.5);
  const sentAt = beats(8);
  const checkPop = springAt(frame, sentAt + 2, springs.settle);
  const screenContent =
    frame < sentAt ? (
      <>
        <RatingScreen
          starFill={starFill}
          starLift={starLift}
          verdictOpacity={ease(frame, beats(5.5), beats(5.5) + 12, curves.glide)}
          chipOn={chipOn}
          sendPress={pulse(frame, tapAt - 3, 14)}
        />
        <TapRipple x={ratingLayout.sendButtonCenter.x} y={ratingLayout.sendButtonCenter.y} frame={frame} startFrame={tapAt} />
      </>
    ) : (
      <FlatScreen src={sentScreen}>
        <LiftedRegion
          src={sentScreen}
          rect={{ x: 117, y: 199, width: 160, height: 160 }}
          z={(1 - checkPop) * 90 + 2}
          radius={80}
          scale={0.6 + 0.4 * checkPop}
          socketColor={palette.white}
        />
      </FlatScreen>
    );
  return (
    <AbsoluteFill>
      <ColorField color={palette.lavender} />
      <PhoneOnStage pose={phonePose} shadowStrength={pullOut} screen={screenContent} />
      <RoleTag role="tutor" frame={frame} appearAt={beats(1.6)} left={captionLeft} top={captionTop(2, typeScale.caption) - 96} size={26} />
      <RoleTag role="cuidador" frame={frame} appearAt={beats(2.1)} left={captionLeft + 172} top={captionTop(2, typeScale.caption) - 96} size={26} />
      <Caption
        lines={copy.rating}
        frame={frame}
        startFrame={beats(2)}
        wordStaggerInFrames={6}
        lineStaggerInFrames={10}
        left={captionLeft}
        top={captionTop(2, typeScale.caption)}
        color={palette.plum}
      />
      <ColorCover color={palette.white} opacity={1 - ease(frame, 0, 10, curves.glide)} />
    </AbsoluteFill>
  );
};
