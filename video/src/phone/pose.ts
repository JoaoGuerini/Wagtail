import { lerp } from '../motion/easing';

export type PhonePose = {
  x: number;
  y: number;
  z: number;
  rotateX: number;
  rotateY: number;
  rotateZ: number;
  scale: number;
};

export const neutralPose: PhonePose = { x: 0, y: 0, z: 0, rotateX: 0, rotateY: 0, rotateZ: 0, scale: 1 };

export const pose = (overrides: Partial<PhonePose>): PhonePose => ({ ...neutralPose, ...overrides });

export const mixPoses = (from: PhonePose, to: PhonePose, amount: number): PhonePose => ({
  x: lerp(from.x, to.x, amount),
  y: lerp(from.y, to.y, amount),
  z: lerp(from.z, to.z, amount),
  rotateX: lerp(from.rotateX, to.rotateX, amount),
  rotateY: lerp(from.rotateY, to.rotateY, amount),
  rotateZ: lerp(from.rotateZ, to.rotateZ, amount),
  scale: lerp(from.scale, to.scale, amount),
});

export const offsetPose = (base: PhonePose, delta: Partial<PhonePose>): PhonePose => ({
  x: base.x + (delta.x ?? 0),
  y: base.y + (delta.y ?? 0),
  z: base.z + (delta.z ?? 0),
  rotateX: base.rotateX + (delta.rotateX ?? 0),
  rotateY: base.rotateY + (delta.rotateY ?? 0),
  rotateZ: base.rotateZ + (delta.rotateZ ?? 0),
  scale: base.scale * (delta.scale ?? 1),
});

export const poseTransform = (value: PhonePose) =>
  `translate3d(${value.x}px, ${value.y}px, ${value.z}px) rotateX(${value.rotateX}deg) rotateY(${value.rotateY}deg) rotateZ(${value.rotateZ}deg) scale(${value.scale})`;

export const focusPose = (
  screenPoint: { x: number; y: number },
  scale: number,
  screenSize: { width: number; height: number },
): PhonePose =>
  pose({
    x: -(screenPoint.x - screenSize.width / 2) * scale,
    y: -(screenPoint.y - screenSize.height / 2) * scale,
    scale,
  });
