import React from 'react';
import { AbsoluteFill } from 'remotion';
import { copy } from '../copy';
import { curves, ease, lerp, pulse, springAt, springs } from '../motion/easing';
import { useSceneDuration, useSceneFrame } from '../motion/SceneClock';
import { mixPoses, pose } from '../phone/pose';
import { requestCardLayout, RequestInChatScreen } from '../screens/RequestInChatScreen';
import { palette, radii, typeScale } from '../theme';
import { beats } from '../timeline';
import { ColorField } from '../ui/Atmosphere';
import { Caption } from '../ui/Caption';
import { FlatScreen, type ScreenRect } from '../ui/FlatScreen';
import { RoleTag } from '../ui/RoleTag';
import { TapRipple } from '../ui/TapRipple';
import { captionLeft, captionTop, ColorCover, PhoneOnStage, screenFocus, withCameraDrift } from './shared';

const reviewRows: ScreenRect[] = [
  { x: 40, y: 199, width: 313, height: 56 },
  { x: 40, y: 256, width: 313, height: 56 },
  { x: 40, y: 313, width: 313, height: 56 },
];

const confirmButton: ScreenRect = { x: 20, y: 740, width: 353, height: 51 };

const RowGlow: React.FC<{ rect: ScreenRect; amount: number }> = ({ rect, amount }) =>
  amount <= 0 ? null : (
    <div
      style={{
        position: 'absolute',
        left: rect.x - 10,
        top: rect.y,
        width: rect.width + 20,
        height: rect.height,
        borderRadius: 14,
        background: palette.lavender,
        opacity: 0.28 * amount,
        transform: 'translateZ(1px)',
      }}
    />
  );

export const RequestScene: React.FC = () => {
  const frame = useSceneFrame();
  const duration = useSceneDuration();
  const reviewAt = beats(3);
  const tapAt = beats(5.5);
  const handoffAt = beats(6);
  const pan = ease(frame, beats(4.6), beats(5.3), curves.glide);
  const readingFocus = screenFocus({ x: 196, y: lerp(300, 690, pan) }, 2.1, { x: 470 });
  const drift = ease(frame, 0, reviewAt, curves.glide);
  const openingFocus = screenFocus({ x: 196, y: lerp(250, 300, drift) }, 2.1, { x: 470 });
  const closeFocus = frame < reviewAt ? openingFocus : readingFocus;
  const pullOut = ease(frame, handoffAt, beats(7.3), curves.entrance);
  const restingPose = withCameraDrift(pose({ x: 390, y: 150, scale: 0.95, rotateX: 4, rotateY: -18 }), frame);
  const framed = mixPoses(closeFocus, restingPose, pullOut);
  const matchCut = ease(frame, duration - 36, duration, curves.exit);
  const phonePose = mixPoses(framed, screenFocus(requestCardLayout.center, 6.2), matchCut);
  const flight = springAt(frame, handoffAt + 12, springs.settle);
  const press = pulse(frame, tapAt - 3, 14);
  const screenContent =
    frame < reviewAt ? (
      <FlatScreen src="assets/screens/V06-solicitar-servico.png" />
    ) : frame < handoffAt ? (
      <FlatScreen src="assets/screens/V07-revisar-solicitacao.png">
        {reviewRows.map((rect, index) => (
          <RowGlow key={index} rect={rect} amount={0.5 * Math.sin(Math.PI * Math.min(1, Math.max(0, (frame - beats(3.5 + index * 0.5)) / 24)))} />
        ))}
        <div
          style={{
            position: 'absolute',
            left: confirmButton.x,
            top: confirmButton.y,
            width: confirmButton.width,
            height: confirmButton.height,
            borderRadius: radii.pill,
            background: palette.plum,
            opacity: 0.18 * press,
            transform: 'translateZ(1px)',
          }}
        />
        <TapRipple x={196} y={765} frame={frame} startFrame={tapAt} />
      </FlatScreen>
    ) : (
      <RequestInChatScreen
        card={{ translateY: (1 - flight) * 330, z: (1 - flight) * 140 + 4, scale: 0.92 + flight * 0.08, reveal: Math.min(1, flight * 3) }}
        pendingPulse={pulse(frame, beats(7.6), 14)}
      />
    );
  return (
    <AbsoluteFill>
      <ColorField color={palette.lavender} />
      <PhoneOnStage pose={phonePose} shadowStrength={pullOut} screen={screenContent} />
      <RoleTag role="tutor" frame={frame} appearAt={beats(1.6)} left={captionLeft} top={captionTop(2, typeScale.caption) - 96} exitAt={duration - 30} />
      <Caption
        lines={copy.request}
        frame={frame}
        startFrame={beats(2)}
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
