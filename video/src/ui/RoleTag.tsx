import React from 'react';
import { copy } from '../copy';
import { curves, ease, springAt, springs } from '../motion/easing';
import { fonts, palette } from '../theme';

export type Role = 'tutor' | 'cuidador';

const tagColors = (role: Role, onDark: boolean) => {
  if (role === 'tutor') {
    return onDark
      ? { background: palette.lavender, ink: palette.plum, dot: palette.plum, note: palette.violet }
      : { background: palette.plum, ink: palette.white, dot: palette.lavender, note: palette.lavenderPale };
  }
  return onDark
    ? { background: palette.mint, ink: palette.forest, dot: palette.leaf, note: palette.leafInk }
    : { background: palette.leaf, ink: palette.white, dot: palette.mint, note: palette.mint };
};

export const RoleTag: React.FC<{
  role: Role;
  frame: number;
  appearAt: number;
  left: number;
  top: number;
  onDark?: boolean;
  note?: string;
  exitAt?: number;
  centered?: boolean;
  size?: number;
}> = ({ role, frame, appearAt, left, top, onDark = false, note, exitAt, centered = false, size = 30 }) => {
  const entrance = springAt(frame, appearAt, springs.snappy);
  const exit = exitAt === undefined ? 0 : ease(frame, exitAt, exitAt + 14, curves.exit);
  const visibility = Math.min(1, entrance * 1.6) * (1 - exit);
  if (visibility <= 0) {
    return null;
  }
  const colors = tagColors(role, onDark);
  return (
    <div
      style={{
        position: 'absolute',
        left,
        top,
        display: 'flex',
        alignItems: 'center',
        gap: size * 0.45,
        height: size * 2,
        padding: `0 ${size * 0.9}px 0 ${size * 0.7}px`,
        borderRadius: 999,
        background: colors.background,
        fontFamily: fonts.ui,
        fontSize: size,
        whiteSpace: 'nowrap',
        opacity: visibility,
        transformOrigin: centered ? 'center center' : 'left center',
        transform: `${centered ? 'translateX(-50%) ' : ''}translateX(${(1 - entrance) * -28}px) scale(${0.86 + 0.14 * entrance})`,
        filter: `blur(${((1 - Math.min(1, entrance * 1.3)) * 8 + exit * 8).toFixed(2)}px)`,
        boxShadow: '0 10px 30px rgba(20, 8, 40, 0.16)',
      }}
    >
      <span style={{ width: size * 0.42, height: size * 0.42, borderRadius: 999, background: colors.dot }} />
      <span style={{ fontWeight: 800, letterSpacing: '0.06em', textTransform: 'uppercase', color: colors.ink }}>
        {copy.roleLabels[role]}
      </span>
      {note ? <span style={{ fontWeight: 600, color: colors.note }}>{note}</span> : null}
    </div>
  );
};
