import React from 'react';
import { AbsoluteFill, Img, staticFile } from 'remotion';
import { copy } from '../copy';
import { curves, easeBeats, springAt, springs } from '../motion/easing';
import { useSceneFrame } from '../motion/SceneClock';
import { fonts, palette } from '../theme';
import { beats } from '../timeline';
import { ColorField } from '../ui/Atmosphere';
import { circleClip } from '../transitions/Overlays';

const TaglineWord: React.FC<{ word: string; frame: number; appearAt: number }> = ({ word, frame, appearAt }) => {
  const entrance = springAt(frame, appearAt, springs.soft);
  return (
    <span
      style={{
        display: 'inline-block',
        marginRight: '0.24em',
        opacity: Math.min(1, entrance * 1.7),
        transform: `translateY(${((1 - entrance) * 0.4).toFixed(4)}em)`,
        filter: `blur(${((1 - Math.min(1, entrance * 1.25)) * 10).toFixed(2)}px)`,
      }}
    >
      {word}
    </span>
  );
};

export const OutroScene: React.FC = () => {
  const frame = useSceneFrame();
  const markEntrance = springAt(frame, beats(1), springs.settle);
  const wordmarkEntrance = springAt(frame, beats(2), springs.soft);
  const ctaEntrance = springAt(frame, beats(7), springs.soft);
  const wash = easeBeats(frame, 9, 11.5, curves.entrance);
  const settleScale = 1 + easeBeats(frame, 2, 12, curves.glide) * 0.03;
  return (
    <AbsoluteFill>
      <ColorField color={palette.mist} />
      {wash > 0 ? (
        <AbsoluteFill style={{ clipPath: circleClip(wash, { x: 0.5, y: 0.42 }) }}>
          <ColorField color={palette.lavender} />
        </AbsoluteFill>
      ) : null}
      <AbsoluteFill style={{ perspective: 1800, transform: `scale(${settleScale})` }}>
        <Img
          src={staticFile('assets/logo/logo-mark.png')}
          style={{
            position: 'absolute',
            left: 960 - 150,
            top: 150,
            width: 300,
            opacity: Math.min(1, markEntrance * 2),
            transform: `translateY(${(1 - markEntrance) * 60}px) rotateY(${(1 - markEntrance) * 28}deg) rotateZ(${(1 - markEntrance) * -10}deg) scale(${0.8 + 0.2 * markEntrance})`,
          }}
        />
        <Img
          src={staticFile('assets/logo/logo-wordmark.png')}
          style={{
            position: 'absolute',
            left: 960 - 230,
            top: 425,
            width: 460,
            opacity: Math.min(1, wordmarkEntrance * 2),
            transform: `translateY(${(1 - wordmarkEntrance) * 50}px)`,
            filter: `blur(${((1 - Math.min(1, wordmarkEntrance * 1.3)) * 10).toFixed(2)}px)`,
          }}
        />
        <div
          style={{
            position: 'absolute',
            left: 0,
            right: 0,
            top: 610,
            textAlign: 'center',
            fontFamily: fonts.display,
            fontSize: 60,
            letterSpacing: '-0.015em',
            color: palette.plum,
          }}
        >
          {copy.outro.tagline.map((word, index) => (
            <TaglineWord key={`${word}-${index}`} word={word} frame={frame} appearAt={beats(4) + index * 5} />
          ))}
        </div>
        <div
          style={{
            position: 'absolute',
            left: 0,
            right: 0,
            top: 730,
            textAlign: 'center',
            fontFamily: fonts.ui,
            fontWeight: 600,
            fontSize: 34,
            letterSpacing: '0.01em',
            color: palette.violet,
            opacity: Math.min(1, ctaEntrance * 1.8),
            transform: `translateY(${(1 - ctaEntrance) * 24}px)`,
          }}
        >
          {copy.outro.callToAction}
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
