import React from 'react';
import { Composition, Folder } from 'remotion';
import { Film } from './film/Film';
import { heroScreens, ScreenCheck, type HeroScreenName } from './screens/ScreenCheck';
import { canvas } from './theme';
import { totalDurationInFrames } from './timeline';

export const Root: React.FC = () => (
  <>
    <Composition
      id="WagtailLaunch"
      component={Film}
      durationInFrames={totalDurationInFrames}
      fps={canvas.fps}
      width={canvas.width}
      height={canvas.height}
    />
    <Folder name="ScreenCheck">
      {(Object.keys(heroScreens) as HeroScreenName[]).map((name) => (
        <Composition
          key={name}
          id={`Check-${name}`}
          component={ScreenCheck}
          defaultProps={{ name }}
          durationInFrames={1}
          fps={canvas.fps}
          width={393}
          height={852}
        />
      ))}
    </Folder>
  </>
);
