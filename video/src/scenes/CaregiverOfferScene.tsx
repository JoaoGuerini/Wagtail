import React from 'react';
import { AbsoluteFill } from 'remotion';
import { copy } from '../copy';
import { curves, ease, lerp, springAt, springs } from '../motion/easing';
import { useSceneDuration, useSceneFrame } from '../motion/SceneClock';
import { pose } from '../phone/pose';
import { palette, typeScale } from '../theme';
import { beats } from '../timeline';
import { ColorField } from '../ui/Atmosphere';
import { Caption } from '../ui/Caption';
import { FlatScreen, LiftedRegion, type ScreenRect } from '../ui/FlatScreen';
import { RoleTag } from '../ui/RoleTag';
import { captionLeft, captionTop, PhoneOnStage, withCameraDrift } from './shared';

const screen = 'assets/screens/C10-perfil-cuidador.png';

const offerRows: ScreenRect[] = [155, 212, 269, 326].map((y) => ({ x: 40, y, width: 313, height: 56 }));
const activeToggle: ScreenRect = { x: 20, y: 440, width: 353, height: 68 };

export const CaregiverOfferScene: React.FC = () => {
  const frame = useSceneFrame();
  const duration = useSceneDuration();
  const arrival = springAt(frame, 0, springs.heavy);
  const turn = ease(frame, 0, duration, curves.glide);
  const phonePose = withCameraDrift(
    pose({ x: 390, y: 150, z: lerp(-320, 0, arrival), scale: 0.95, rotateX: 5, rotateY: lerp(-26, -12, turn), rotateZ: lerp(-3, 0, arrival) }),
    frame,
  );
  const rowLift = offerRows.map((_, index) => {
    const at = beats(2 + index * 0.5);
    return Math.max(0, springAt(frame, at, springs.pop) - springAt(frame, at + 20, springs.soft) * 0.6) * 46;
  });
  const toggleLift = Math.max(0, springAt(frame, beats(5), springs.pop) - springAt(frame, beats(6.5), springs.soft)) * 60;
  return (
    <AbsoluteFill>
      <ColorField color={palette.forest} />
      <PhoneOnStage
        pose={phonePose}
        screen={
          <FlatScreen src={screen}>
            {offerRows.map((rect, index) => (
              <LiftedRegion key={rect.y} src={screen} rect={rect} z={rowLift[index]} radius={10} socketColor={palette.mint} />
            ))}
            <LiftedRegion src={screen} rect={activeToggle} z={toggleLift} radius={20} socketColor={palette.white} />
          </FlatScreen>
        }
      />
      <RoleTag role="cuidador" frame={frame} appearAt={beats(0.6)} left={captionLeft} top={captionTop(2, typeScale.caption) - 96} onDark />
      <Caption
        lines={copy.caregiverOffer}
        frame={frame}
        startFrame={beats(1)}
        wordStaggerInFrames={6}
        lineStaggerInFrames={10}
        exitFrame={duration - 24}
        left={captionLeft}
        top={captionTop(2, typeScale.caption)}
        color={palette.white}
        highlightColor={palette.sage}
      />
    </AbsoluteFill>
  );
};
