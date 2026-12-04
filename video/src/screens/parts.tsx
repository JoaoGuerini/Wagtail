import React from 'react';
import { Img, staticFile } from 'remotion';
import { fonts, palette, phoneGeometry, radii } from '../theme';
import { depthStack } from '../ui/Lift';

export const uiText = (size: number, weight: 400 | 500 | 600 | 700 | 800, color: string): React.CSSProperties => ({
  fontFamily: fonts.ui,
  fontSize: size,
  fontWeight: weight,
  color,
  lineHeight: 'normal',
  margin: 0,
});

export const displayText = (size: number, color: string = palette.plum): React.CSSProperties => ({
  fontFamily: fonts.display,
  fontSize: size,
  fontWeight: 400,
  color,
  lineHeight: 'normal',
  margin: 0,
});

export const ScreenSurface: React.FC<{ children: React.ReactNode; style?: React.CSSProperties }> = ({ children, style }) => (
  <div
    style={{
      position: 'absolute',
      left: 0,
      top: 0,
      width: phoneGeometry.screenWidth,
      height: phoneGeometry.screenHeight,
      borderRadius: radii.screen,
      background: palette.white,
      display: 'flex',
      flexDirection: 'column',
      alignItems: 'stretch',
      ...depthStack,
      ...style,
    }}
  >
    {children}
  </div>
);

export const CompactStatusBar: React.FC<{ height?: number; paddingTop?: number }> = ({ height = 31, paddingTop = 16 }) => (
  <div
    style={{
      height,
      flexShrink: 0,
      display: 'flex',
      justifyContent: 'space-between',
      alignItems: 'flex-start',
      paddingTop,
      paddingLeft: 24,
      paddingRight: 24,
      boxSizing: 'border-box',
      ...uiText(12.5, 600, palette.ink),
    }}
  >
    <span>9:41</span>
    <span>Wagtail</span>
  </div>
);

export const DeviceStatusBar: React.FC = () => (
  <div
    style={{
      height: 44,
      flexShrink: 0,
      display: 'flex',
      justifyContent: 'space-between',
      alignItems: 'center',
      paddingLeft: 24,
      paddingRight: 24,
      ...uiText(12.5, 600, palette.ink),
    }}
  >
    <span>9:41</span>
    <div style={{ display: 'flex', alignItems: 'center', gap: 8 }}>
      <span>Wagtail</span>
      <div style={{ display: 'flex', alignItems: 'center', gap: 4 }}>
        <Img src={staticFile('assets/icons/ios-signal.svg')} style={{ width: 17, height: 11 }} />
        <Img src={staticFile('assets/icons/ios-wifi.svg')} style={{ width: 15, height: 11 }} />
        <Img src={staticFile('assets/icons/ios-battery.svg')} style={{ width: 25, height: 11 }} />
      </div>
    </div>
  </div>
);

export const BackLink: React.FC<{ label: string }> = ({ label }) => (
  <div style={{ height: 30, flexShrink: 0, paddingTop: 14, paddingLeft: 20, paddingRight: 20, boxSizing: 'border-box' }}>
    <p style={{ ...uiText(13, 600, palette.violet), whiteSpace: 'pre' }}>{`‹  ${label}`}</p>
  </div>
);

export const ScreenTitle: React.FC<{ text: string }> = ({ text }) => (
  <div style={{ paddingTop: 20, paddingLeft: 20, paddingRight: 20, flexShrink: 0 }}>
    <p style={displayText(26)}>{text}</p>
  </div>
);

export const HomeIndicator: React.FC<{ color?: string }> = ({ color = palette.homeIndicator }) => (
  <div
    style={{
      position: 'absolute',
      left: 130,
      top: 839,
      width: 134,
      height: 5,
      borderRadius: 100,
      background: color,
    }}
  />
);

export const InitialsAvatar: React.FC<{ initials: string; size: number; fontSize: number }> = ({ initials, size, fontSize }) => (
  <div
    style={{
      width: size,
      height: size,
      flexShrink: 0,
      borderRadius: radii.pill,
      background: palette.lavender,
      display: 'flex',
      alignItems: 'center',
      justifyContent: 'center',
    }}
  >
    <span style={uiText(fontSize, 600, palette.plumDeep)}>{initials}</span>
  </div>
);

export const CertifiedSeal: React.FC = () => (
  <div
    style={{
      display: 'inline-flex',
      alignItems: 'center',
      gap: 4,
      paddingLeft: 8,
      paddingRight: 9,
      paddingTop: 3,
      paddingBottom: 3,
      borderRadius: radii.pill,
      background: palette.lavender,
      whiteSpace: 'nowrap',
    }}
  >
    <span style={uiText(10.5, 600, palette.plumDeep)}>✓</span>
    <span style={uiText(11, 600, palette.plumDeep)}>Certificado</span>
  </div>
);

export const revealStyle = (progress: number, distance = 14): React.CSSProperties =>
  progress >= 1
    ? {}
    : {
        opacity: Math.min(1, Math.max(0, progress * 1.8)),
        transform: `translateY(${((1 - progress) * distance).toFixed(2)}px) scale(${(0.96 + 0.04 * progress).toFixed(4)})`,
      };
