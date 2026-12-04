import React, { createContext, useContext } from 'react';
import { useCurrentFrame } from 'remotion';

type SceneClockValue = {
  leadInFrames: number;
  durationInFrames: number;
};

const SceneClockContext = createContext<SceneClockValue>({ leadInFrames: 0, durationInFrames: 0 });

export const SceneClockProvider: React.FC<{
  leadInFrames: number;
  durationInFrames: number;
  children: React.ReactNode;
}> = ({ leadInFrames, durationInFrames, children }) => (
  <SceneClockContext.Provider value={{ leadInFrames, durationInFrames }}>{children}</SceneClockContext.Provider>
);

export const useSceneFrame = () => {
  const frame = useCurrentFrame();
  const { leadInFrames } = useContext(SceneClockContext);
  return frame - leadInFrames;
};

export const useSceneDuration = () => useContext(SceneClockContext).durationInFrames;
