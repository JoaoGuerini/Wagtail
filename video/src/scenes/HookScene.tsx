import React from 'react';
import { AbsoluteFill } from 'remotion';
import { copy } from '../copy';
import { lerp, springAt, springs, easeBeats, curves } from '../motion/easing';
import { useSceneFrame } from '../motion/SceneClock';
import { pose } from '../phone/pose';
import { fonts, palette, typeScale } from '../theme';
import { beats } from '../timeline';
import { ColorField } from '../ui/Atmosphere';
import { FlatScreen } from '../ui/FlatScreen';
import { PhoneOnStage, withCameraDrift } from './shared';

const HeadlineWord: React.FC<{ word: string; frame: number; appearAt: number; highlighted: boolean }> = ({
  word,
  frame,
  appearAt,
  highlighted,
}) => {
  const entrance = springAt(frame, appearAt, springs.soft);
  return (
    <span
      style={{
        display: 'inline-block',
        marginRight: '0.22em',
        transform: `translateY(${((1 - entrance) * 0.38).toFixed(4)}em)`,
        opacity: Math.min(1, entrance * 1.8),
        filter: `blur(${((1 - Math.min(1, entrance * 1.3)) * 14).toFixed(2)}px)`,
        color: highlighted ? palette.sun : palette.white,
      }}
    >
      {word}
    </span>
  );
};

export const HookScene: React.FC = () => {
  const frame = useSceneFrame();
  const splitAt = beats(3.5);
  const split = springAt(frame, splitAt, springs.settle);
  const drop = springAt(frame, splitAt + 4, { damping: 14, stiffness: 85, mass: 1.15 });
  const settleTilt = easeBeats(frame, 5, 8, curves.glide);
  const groupGap = 185 * split;
  const phonePose = withCameraDrift(
    pose({
      x: 0,
      y: lerp(330, 300, drop),
      z: lerp(-2800, 0, drop),
      rotateX: lerp(40, 9, drop) - settleTilt * 3,
      rotateY: lerp(-18, 0, drop),
      rotateZ: lerp(-6, 0, drop),
      scale: 0.74,
    }),
    frame,
    0.6,
  );
  return (
    <AbsoluteFill>
      <ColorField color={palette.plum} />
      <AbsoluteFill
        style={{
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          fontFamily: fonts.display,
          fontSize: typeScale.hookHeadline,
          letterSpacing: typeScale.captionTracking,
          lineHeight: 1,
          paddingBottom: 120,
        }}
      >
        <div style={{ display: 'flex', alignItems: 'baseline', whiteSpace: 'nowrap' }}>
          <div style={{ transform: `translateX(${-groupGap}px)` }}>
            {copy.hook.leftGroup.map((word, index) => (
              <HeadlineWord key={word} word={word} frame={frame} appearAt={beats(index)} highlighted={false} />
            ))}
          </div>
          <div style={{ transform: `translateX(${groupGap}px)` }}>
            {copy.hook.rightGroup.map((word, index) => (
              <HeadlineWord
                key={word}
                word={word}
                frame={frame}
                appearAt={beats(copy.hook.leftGroup.length + index)}
                highlighted={word === copy.hook.highlightWord}
              />
            ))}
          </div>
        </div>
      </AbsoluteFill>
      {frame >= splitAt + 4 ? (
        <PhoneOnStage pose={phonePose} screen={<FlatScreen src="assets/screens/V00-boas-vindas.png" />} shadowStrength={drop} />
      ) : null}
    </AbsoluteFill>
  );
};
