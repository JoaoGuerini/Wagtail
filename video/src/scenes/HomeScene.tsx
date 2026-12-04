import React from 'react';
import { AbsoluteFill } from 'remotion';
import { copy } from '../copy';
import { curves, ease, lerp, pulse, springAt, springs } from '../motion/easing';
import { useSceneDuration, useSceneFrame } from '../motion/SceneClock';
import { offsetPose, pose } from '../phone/pose';
import { palette, typeScale } from '../theme';
import { beats } from '../timeline';
import { ColorField } from '../ui/Atmosphere';
import { Caption } from '../ui/Caption';
import { FlatScreen, LiftedRegion, type ScreenRect } from '../ui/FlatScreen';
import { RoleTag } from '../ui/RoleTag';
import { TapRipple } from '../ui/TapRipple';
import { captionLeft, captionTop, PhoneOnStage, withCameraDrift } from './shared';

const screen = 'assets/screens/V01-inicio-tutor.png';

const serviceCards: { name: string; rect: ScreenRect; pulseBeat: number }[] = [
  { name: 'Passeio', rect: { x: 20, y: 394, width: 105, height: 60 }, pulseBeat: 1.5 },
  { name: 'Visita', rect: { x: 134, y: 394, width: 105, height: 60 }, pulseBeat: 2.5 },
  { name: 'Hospedagem', rect: { x: 247, y: 394, width: 106, height: 60 }, pulseBeat: 1 },
];

export const HomeScene: React.FC = () => {
  const frame = useSceneFrame();
  const duration = useSceneDuration();
  const arrival = springAt(frame, 0, springs.heavy);
  const turn = ease(frame, 0, duration, curves.glide);
  const flipOut = ease(frame, duration - 21, duration, curves.exit);
  const tapAt = beats(3);
  const hospedagemLift = 64 * springAt(frame, tapAt, springs.settle) - 64 * springAt(frame, beats(4.2), springs.soft);
  const base = pose({ x: 390, y: 150, z: lerp(-260, 0, arrival), scale: 0.95, rotateX: 5, rotateY: lerp(-24, -13, turn) });
  const drifting = withCameraDrift(base, frame);
  const phonePose = offsetPose(drifting, { rotateY: flipOut * (90 - drifting.rotateY) });
  return (
    <AbsoluteFill>
      <ColorField color={palette.lavender} />
      <PhoneOnStage
        pose={phonePose}
        screen={
          <FlatScreen src={screen}>
            {serviceCards.map((card) => {
              const isHospedagem = card.name === 'Hospedagem';
              const wordPulse = 22 * pulse(frame, beats(card.pulseBeat), 18);
              const z = isHospedagem ? Math.max(wordPulse, hospedagemLift) : wordPulse;
              return <LiftedRegion key={card.name} src={screen} rect={card.rect} z={z} radius={20} socketColor={palette.white} />;
            })}
            <TapRipple x={300} y={424} frame={frame} startFrame={tapAt} />
          </FlatScreen>
        }
      />
      <RoleTag role="tutor" frame={frame} appearAt={beats(0.6)} left={captionLeft} top={captionTop(2, typeScale.caption) - 96} />
      <Caption
        lines={copy.home}
        frame={frame}
        startFrame={beats(1)}
        wordStaggerInFrames={beats(0.5)}
        lineStaggerInFrames={0}
        left={captionLeft}
        top={captionTop(2, typeScale.caption)}
        color={palette.plum}
      />
    </AbsoluteFill>
  );
};
