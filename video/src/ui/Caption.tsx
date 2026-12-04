import React from 'react';
import { AbsoluteFill } from 'remotion';
import type { CaptionLine } from '../copy';
import { curves, ease, springAt, springs } from '../motion/easing';
import { fonts, palette, typeScale } from '../theme';

type HighlightStyle = 'color' | 'box';

const WordHighlightBox: React.FC<{ progress: number; color: string }> = ({ progress, color }) => (
  <span
    style={{
      position: 'absolute',
      left: '-0.08em',
      right: '-0.08em',
      top: '0.12em',
      bottom: '0.02em',
      background: color,
      borderRadius: '0.14em',
      transformOrigin: 'left center',
      transform: `scaleX(${progress})`,
      zIndex: -1,
    }}
  />
);

export const Caption: React.FC<{
  lines: readonly CaptionLine[];
  frame: number;
  startFrame: number;
  wordStaggerInFrames?: number;
  lineStaggerInFrames?: number;
  exitFrame?: number;
  left: number;
  top: number;
  width?: number;
  fontSize?: number;
  color?: string;
  highlightColor?: string;
  highlightStyle?: HighlightStyle;
  highlightStartFrame?: number;
  align?: 'left' | 'center' | 'right';
  fontFamily?: string;
}> = ({
  lines,
  frame,
  startFrame,
  wordStaggerInFrames = 6,
  lineStaggerInFrames = 10,
  exitFrame,
  left,
  top,
  width = 900,
  fontSize = typeScale.caption,
  color = palette.white,
  highlightColor = palette.sun,
  highlightStyle = 'color',
  highlightStartFrame,
  align = 'left',
  fontFamily = fonts.display,
}) => {
  let wordIndex = 0;
  const exit = exitFrame === undefined ? 0 : ease(frame, exitFrame, exitFrame + 16, curves.exit);
  if (exit >= 1) {
    return null;
  }
  return (
    <AbsoluteFill style={{ pointerEvents: 'none' }}>
      <div
        style={{
          position: 'absolute',
          left,
          top,
          width,
          fontFamily,
          fontSize,
          lineHeight: typeScale.captionLineHeight,
          letterSpacing: typeScale.captionTracking,
          color,
          textAlign: align,
          fontKerning: 'normal',
        }}
      >
        {lines.map((line, lineIndex) => (
          <div key={lineIndex} style={{ whiteSpace: 'nowrap', paddingBottom: '0.06em' }}>
            {line.words.map((word, indexInLine) => {
              const appearAt = startFrame + wordIndex * wordStaggerInFrames + lineIndex * lineStaggerInFrames;
              wordIndex += 1;
              const entrance = springAt(frame, appearAt, springs.soft);
              const exitShift = exit * (0.4 + lineIndex * 0.15);
              const isHighlighted = line.highlightWord === word;
              const highlightProgress =
                isHighlighted && highlightStyle === 'box'
                  ? ease(frame, highlightStartFrame ?? appearAt + 12, (highlightStartFrame ?? appearAt + 12) + 22, curves.entrance)
                  : 0;
              return (
                <span
                  key={`${word}-${indexInLine}`}
                  style={{
                    position: 'relative',
                    display: 'inline-block',
                    marginRight: indexInLine < line.words.length - 1 ? '0.24em' : 0,
                    transform: `translateY(${((1 - entrance) * 0.42 - exitShift * 0.5).toFixed(4)}em)`,
                    opacity: Math.min(1, entrance * 1.7) * (1 - exit),
                    filter: `blur(${((1 - Math.min(1, entrance * 1.25)) * 12 + exit * 14).toFixed(2)}px)`,
                    color: isHighlighted && highlightStyle === 'color' ? highlightColor : undefined,
                    isolation: 'isolate',
                  }}
                >
                  {isHighlighted && highlightStyle === 'box' ? (
                    <WordHighlightBox progress={highlightProgress} color={highlightColor} />
                  ) : null}
                  {word}
                </span>
              );
            })}
          </div>
        ))}
      </div>
    </AbsoluteFill>
  );
};
