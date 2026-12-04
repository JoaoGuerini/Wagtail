import React from 'react';
import { AbsoluteFill } from 'remotion';
import { copy } from '../copy';
import { curves, ease, lerp, pulse, springAt, springs } from '../motion/easing';
import { useSceneDuration, useSceneFrame } from '../motion/SceneClock';
import { mixPoses, offsetPose, pose } from '../phone/pose';
import { StayInProgressScreen } from '../screens/StayInProgressScreen';
import { palette, radii, typeScale } from '../theme';
import { beats } from '../timeline';
import { ColorField } from '../ui/Atmosphere';
import { Caption } from '../ui/Caption';
import { FlatScreen, LiftedRegion, type ScreenRect } from '../ui/FlatScreen';
import { RoleTag } from '../ui/RoleTag';
import { TapRipple } from '../ui/TapRipple';
import { captionLeft, ColorCover, PhoneOnStage, screenFocus, withCameraDrift } from './shared';

const reportScreen = 'assets/screens/C12-retorno-rex.png';
const reportFields: ScreenRect[] = [
  { x: 20, y: 163, width: 353, height: 42 },
  { x: 20, y: 239, width: 353, height: 42 },
  { x: 20, y: 315, width: 353, height: 42 },
  { x: 20, y: 391, width: 353, height: 47 },
];
const sendButton: ScreenRect = { x: 20, y: 468, width: 353, height: 52 };

const phoneScale = 0.82;
const caregiverX = 175;
const tutorX = 610;
const phoneY = 190;
const tagTop = 270;
const tutorFocus = { x: 196, y: 330 };

export const BothSidesScene: React.FC = () => {
  const frame = useSceneFrame();
  const duration = useSceneDuration();
  const caregiverArrival = springAt(frame, 0, springs.heavy);
  const tutorAt = beats(4);
  const tutorArrival = springAt(frame, tutorAt, springs.heavy);
  const sendAt = beats(3);
  const pushIn = ease(frame, duration - 36, duration, curves.exit);
  const caregiverPose = offsetPose(
    withCameraDrift(
      pose({ x: caregiverX, y: lerp(phoneY + 420, phoneY, caregiverArrival), scale: phoneScale, rotateX: 6, rotateY: 16, rotateZ: lerp(6, 1.5, caregiverArrival) }),
      frame,
    ),
    { x: pushIn * -1400, rotateY: pushIn * 30 },
  );
  const tutorResting = withCameraDrift(
    pose({ x: tutorX, y: lerp(phoneY + 520, phoneY, tutorArrival), z: lerp(-200, 0, tutorArrival), scale: phoneScale, rotateX: 6, rotateY: -16, rotateZ: lerp(-6, -1.5, tutorArrival) }),
    frame,
    0.8,
  );
  const tutorPose = mixPoses(tutorResting, screenFocus(tutorFocus, 6.4), pushIn);
  const fieldLift = reportFields.map((_, index) => {
    const at = beats(0.8 + index * 0.45);
    return Math.max(0, springAt(frame, at, springs.pop) - springAt(frame, at + 18, springs.soft) * 0.8) * 40;
  });
  const press = pulse(frame, sendAt - 3, 14);
  const sentLift = Math.max(0, springAt(frame, sendAt + 4, springs.pop) - springAt(frame, sendAt + 30, springs.soft)) * 44;
  const deliveryDone = springAt(frame, beats(5.5), springs.pop);
  const boardingActive = springAt(frame, beats(6.5), springs.pop);
  const deliveryLift = Math.max(0, deliveryDone - springAt(frame, beats(5.5) + 16, springs.soft)) * 40;
  const boardingLift = Math.max(0, boardingActive - springAt(frame, beats(6.5) + 16, springs.soft)) * 40;
  const tagsExit = duration - 40;
  return (
    <AbsoluteFill>
      <ColorField color={palette.plum} />
      <PhoneOnStage
        pose={caregiverPose}
        shadowStrength={caregiverArrival * (1 - pushIn)}
        screen={
          <FlatScreen src={reportScreen}>
            {reportFields.map((rect, index) => (
              <LiftedRegion key={rect.y} src={reportScreen} rect={rect} z={fieldLift[index]} radius={12} socketColor={palette.white} />
            ))}
            <LiftedRegion src={reportScreen} rect={sendButton} z={sentLift} radius={radii.pill} socketColor={palette.white} />
            <div
              style={{
                position: 'absolute',
                left: sendButton.x,
                top: sendButton.y,
                width: sendButton.width,
                height: sendButton.height,
                borderRadius: radii.pill,
                background: palette.forest,
                opacity: 0.22 * press,
                transform: `translateZ(${sentLift + 2}px)`,
              }}
            />
            <TapRipple x={196} y={494} frame={frame} startFrame={sendAt} color={palette.forest} />
          </FlatScreen>
        }
      />
      {frame >= tutorAt - 2 ? (
        <PhoneOnStage
          pose={tutorPose}
          shadowStrength={tutorArrival * (1 - pushIn)}
          screen={
            <StayInProgressScreen
              deliveryDone={deliveryDone}
              boardingActive={boardingActive}
              deliveryLift={deliveryLift}
              boardingLift={boardingLift}
            />
          }
        />
      ) : null}
      <RoleTag role="cuidador" frame={frame} appearAt={beats(0.8)} left={960 + caregiverX} top={tagTop} onDark centered exitAt={tagsExit} />
      <RoleTag role="tutor" frame={frame} appearAt={tutorAt + 10} left={960 + tutorX} top={tagTop} onDark centered exitAt={tagsExit} />
      <Caption
        lines={copy.bothSides.caregiver}
        frame={frame}
        startFrame={beats(1)}
        wordStaggerInFrames={8}
        exitFrame={duration - 30}
        left={captionLeft}
        top={420}
        width={700}
        color={palette.white}
        highlightColor={palette.sage}
      />
      <Caption
        lines={copy.bothSides.tutor}
        frame={frame}
        startFrame={tutorAt + 8}
        wordStaggerInFrames={8}
        exitFrame={duration - 30}
        left={captionLeft}
        top={420 + typeScale.caption}
        width={700}
        color={palette.white}
        highlightColor={palette.sun}
      />
      <ColorCover color={palette.white} opacity={ease(frame, duration - 10, duration, curves.glide)} />
    </AbsoluteFill>
  );
};
