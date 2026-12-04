import React from 'react';
import { AbsoluteFill } from 'remotion';
import { copy } from '../copy';
import { lerp, pulse, springAt, springs } from '../motion/easing';
import { useSceneFrame } from '../motion/SceneClock';
import { pose } from '../phone/pose';
import { palette, typeScale } from '../theme';
import { beats } from '../timeline';
import { ColorField } from '../ui/Atmosphere';
import { Caption } from '../ui/Caption';
import { FlatScreen, ScreenCrop, type ScreenRect } from '../ui/FlatScreen';
import { Lift } from '../ui/Lift';
import { RoleTag } from '../ui/RoleTag';
import { TapRipple } from '../ui/TapRipple';
import { captionLeft, PhoneOnStage, withCameraDrift } from './shared';

const screen = 'assets/screens/V15-escolha-perfil.png';

const tutorCard: ScreenRect = { x: 20, y: 225, width: 353, height: 100 };
const caregiverCard: ScreenRect = { x: 20, y: 337, width: 353, height: 100 };

const RoleCard: React.FC<{ rect: ScreenRect; z: number; outline: string; outlineAmount: number }> = ({
  rect,
  z,
  outline,
  outlineAmount,
}) => (
  <>
    {z > 0.5 ? (
      <div
        style={{
          position: 'absolute',
          left: rect.x,
          top: rect.y,
          width: rect.width,
          height: rect.height,
          borderRadius: 20,
          background: palette.white,
          boxShadow: 'inset 0 2px 8px rgba(38,10,70,0.10)',
          transform: 'translateZ(0.5px)',
        }}
      />
    ) : null}
    <Lift z={z + 1} radius={20} style={{ position: 'absolute', left: rect.x, top: rect.y, width: rect.width, height: rect.height }}>
      <ScreenCrop src={screen} rect={rect} radius={20} />
      <div
        style={{
          position: 'absolute',
          inset: 0,
          borderRadius: 20,
          boxShadow: `inset 0 0 0 3px ${outline}`,
          opacity: outlineAmount,
        }}
      />
    </Lift>
  </>
);

export const RolesScene: React.FC = () => {
  const frame = useSceneFrame();
  const arrival = springAt(frame, 0, springs.heavy);
  const tutorAt = beats(3);
  const caregiverAt = beats(4.5);
  const tapAt = beats(7.5);
  const tutorRise = springAt(frame, tutorAt, springs.settle);
  const caregiverRise = springAt(frame, caregiverAt, springs.settle);
  const tutorZ = tutorRise * 70 - springAt(frame, caregiverAt, springs.soft) * 40 + springAt(frame, tapAt - 6, springs.pop) * 50;
  const caregiverZ = caregiverRise * 70 - springAt(frame, tapAt - 12, springs.soft) * 50;
  const phonePose = withCameraDrift(
    pose({ x: 390, y: 150, z: lerp(-300, 0, arrival), scale: 0.95, rotateX: 5, rotateY: lerp(-26, -12, arrival), rotateZ: lerp(3, 0, arrival) }),
    frame,
  );
  const press = pulse(frame, tapAt - 3, 14);
  return (
    <AbsoluteFill>
      <ColorField color={palette.mist} />
      <PhoneOnStage
        pose={phonePose}
        screen={
          <FlatScreen src={screen}>
            <RoleCard rect={tutorCard} z={Math.max(0, tutorZ) + press * -6} outline={palette.plum} outlineAmount={tutorRise} />
            <RoleCard rect={caregiverCard} z={Math.max(0, caregiverZ)} outline={palette.leaf} outlineAmount={caregiverRise} />
            <TapRipple x={196} y={275} frame={frame} startFrame={tapAt} />
          </FlatScreen>
        }
      />
      <Caption
        lines={copy.roles.headline}
        frame={frame}
        startFrame={beats(0.6)}
        wordStaggerInFrames={beats(0.5)}
        lineStaggerInFrames={0}
        left={captionLeft}
        top={290}
        color={palette.plum}
        highlightColor={palette.lavender}
        highlightStyle="box"
        highlightStartFrame={beats(2.2)}
      />
      <RoleTag role="tutor" note={copy.roles.tutorNote} frame={frame} appearAt={tutorAt + 4} left={captionLeft} top={520} />
      <RoleTag role="cuidador" note={copy.roles.caregiverNote} frame={frame} appearAt={caregiverAt + 4} left={captionLeft} top={612} />
    </AbsoluteFill>
  );
};
