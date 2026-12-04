import React from 'react';
import { Img, staticFile } from 'remotion';
import { deviceFinish, phoneGeometry } from '../theme';
import { type PhonePose, poseTransform } from './pose';

const bodyWidth = phoneGeometry.screenWidth + phoneGeometry.bezel * 2;
const bodyHeight = phoneGeometry.screenHeight + phoneGeometry.bezel * 2;
const halfThickness = phoneGeometry.thickness / 2;

const normalizedAngle = (degrees: number) => {
  const wrapped = ((degrees + 180) % 360 + 360) % 360 - 180;
  return wrapped;
};

const EdgeSlices: React.FC = () => {
  const slices = Array.from({ length: phoneGeometry.edgeSlices }, (_, index) => index);
  return (
    <>
      {slices.map((index) => {
        const depth = -halfThickness + (index / (slices.length - 1)) * phoneGeometry.thickness;
        const distanceFromMiddle = Math.abs(index / (slices.length - 1) - 0.5) * 2;
        const isChamfer = distanceFromMiddle > 0.82;
        return (
          <div
            key={index}
            style={{
              position: 'absolute',
              inset: isChamfer ? 1.5 : 0,
              borderRadius: phoneGeometry.bodyRadius - (isChamfer ? 1.5 : 0),
              background: isChamfer
                ? `linear-gradient(135deg, ${deviceFinish.frameHighlight} 0%, ${deviceFinish.frame} 45%, ${deviceFinish.frameShadow} 100%)`
                : `linear-gradient(135deg, #47444E 0%, ${deviceFinish.frame} 40%, ${deviceFinish.frameShadow} 100%)`,
              transform: `translateZ(${depth}px)`,
            }}
          />
        );
      })}
    </>
  );
};

const PhoneBack: React.FC = () => (
  <div
    style={{
      position: 'absolute',
      inset: 0,
      borderRadius: phoneGeometry.bodyRadius,
      background: `radial-gradient(120% 90% at 30% 20%, ${deviceFinish.backSheen} 0%, ${deviceFinish.back} 55%, #1C1B20 100%)`,
      transform: `translateZ(${-halfThickness - 0.6}px) rotateY(180deg)`,
      backfaceVisibility: 'hidden',
      boxShadow: 'inset 0 0 0 2px rgba(255,255,255,0.05)',
    }}
  >
    <div
      style={{
        position: 'absolute',
        left: 26,
        top: 26,
        width: 150,
        height: 150,
        borderRadius: 42,
        background: 'linear-gradient(145deg, #3A3741 0%, #232127 100%)',
        boxShadow: 'inset 0 1px 0 rgba(255,255,255,0.08), 0 2px 6px rgba(0,0,0,0.35)',
      }}
    >
      {[
        { left: 18, top: 18 },
        { left: 18, top: 82 },
        { left: 82, top: 50 },
      ].map((lens, index) => (
        <div
          key={index}
          style={{
            position: 'absolute',
            left: lens.left,
            top: lens.top,
            width: 50,
            height: 50,
            borderRadius: 25,
            background: 'radial-gradient(circle at 40% 35%, #2C3142 0%, #0A0A0E 60%)',
            boxShadow: '0 0 0 5px #17161B, 0 0 0 6px rgba(255,255,255,0.06)',
          }}
        />
      ))}
    </div>
    <Img
      src={staticFile('assets/logo/logo-mark.png')}
      style={{
        position: 'absolute',
        left: bodyWidth / 2 - 70,
        top: bodyHeight / 2 - 60,
        width: 140,
        filter: 'grayscale(1) brightness(0.55) contrast(1.1)',
        opacity: 0.55,
      }}
    />
  </div>
);

const ScreenGlare: React.FC<{ pose: PhonePose }> = ({ pose }) => {
  const yaw = normalizedAngle(pose.rotateY);
  const pitch = normalizedAngle(pose.rotateX);
  const sweep = 118 + yaw * 0.9 - pitch * 0.4;
  const strength = 0.06 + Math.min(0.1, Math.abs(Math.sin((yaw * Math.PI) / 180)) * 0.12 + Math.abs(pitch) / 900);
  const dimming = Math.min(0.28, Math.max(0, Math.abs(yaw) - 35) / 160);
  return (
    <div
      style={{
        position: 'absolute',
        left: phoneGeometry.bezel,
        top: phoneGeometry.bezel,
        width: phoneGeometry.screenWidth,
        height: phoneGeometry.screenHeight,
        borderRadius: phoneGeometry.screenRadius,
        background: `linear-gradient(${sweep}deg, rgba(255,255,255,0) 18%, rgba(255,255,255,${strength}) 34%, rgba(255,255,255,0) 52%), linear-gradient(0deg, rgba(10,8,20,${dimming}), rgba(10,8,20,${dimming}))`,
        transform: 'translateZ(0.8px)',
        pointerEvents: 'none',
      }}
    />
  );
};

export const Phone: React.FC<{
  pose: PhonePose;
  screen: React.ReactNode;
  showGlare?: boolean;
}> = ({ pose, screen, showGlare = true }) => (
  <div
    style={{
      position: 'absolute',
      left: -bodyWidth / 2,
      top: -bodyHeight / 2,
      width: bodyWidth,
      height: bodyHeight,
      transformStyle: 'preserve-3d',
      transform: poseTransform(pose),
    }}
  >
    <EdgeSlices />
    <PhoneBack />
    <div
      style={{
        position: 'absolute',
        inset: 0,
        transformStyle: 'preserve-3d',
        transform: `translateZ(${halfThickness + 0.6}px)`,
      }}
    >
      <div
        style={{
          position: 'absolute',
          inset: 0,
          borderRadius: phoneGeometry.bodyRadius,
          background: deviceFinish.bezel,
          boxShadow: 'inset 0 0 0 1.5px rgba(255,255,255,0.10)',
          backfaceVisibility: 'hidden',
        }}
      />
      <div
        style={{
          position: 'absolute',
          left: phoneGeometry.bezel,
          top: phoneGeometry.bezel,
          width: phoneGeometry.screenWidth,
          height: phoneGeometry.screenHeight,
          borderRadius: phoneGeometry.screenRadius,
          transformStyle: 'preserve-3d',
          transform: 'translateZ(0.3px)',
          backfaceVisibility: 'hidden',
        }}
      >
        {screen}
      </div>
      <div
        style={{
          position: 'absolute',
          left: bodyWidth / 2 - 60,
          top: phoneGeometry.bezel + 10,
          width: 120,
          height: 34,
          borderRadius: 17,
          background: deviceFinish.island,
          transform: 'translateZ(0.6px)',
          backfaceVisibility: 'hidden',
        }}
      />
      {showGlare ? <ScreenGlare pose={pose} /> : null}
    </div>
  </div>
);

export const PhoneShadow: React.FC<{ pose: PhonePose; strength?: number; offset?: { x: number; y: number } }> = ({
  pose,
  strength = 1,
  offset = { x: 60, y: 90 },
}) => {
  const yaw = (normalizedAngle(pose.rotateY) * Math.PI) / 180;
  const pitch = (normalizedAngle(pose.rotateX) * Math.PI) / 180;
  const widthFactor = Math.max(0.12, Math.abs(Math.cos(yaw)));
  const heightFactor = Math.max(0.2, Math.abs(Math.cos(pitch)));
  const lift = Math.max(0, pose.z + 400) / 400;
  return (
    <div
      style={{
        position: 'absolute',
        left: -bodyWidth / 2,
        top: -bodyHeight / 2,
        width: bodyWidth,
        height: bodyHeight,
        borderRadius: phoneGeometry.bodyRadius,
        background: 'rgba(18, 6, 36, 0.9)',
        opacity: 0.32 * strength,
        filter: `blur(${38 + lift * 16}px)`,
        transform: `translate3d(${pose.x + offset.x * pose.scale}px, ${pose.y + offset.y * pose.scale}px, ${Math.min(pose.z, 0) - 420}px) rotateZ(${pose.rotateZ}deg) scale(${pose.scale * widthFactor * 1.06}, ${pose.scale * heightFactor * 1.02})`,
      }}
    />
  );
};

export const phoneBodySize = { width: bodyWidth, height: bodyHeight };
