import { bundle } from '@remotion/bundler';
import { renderStill, selectComposition } from '@remotion/renderer';
import { mkdirSync } from 'node:fs';
import path from 'node:path';

const [, , outputDirectory = 'out/stills', scaleArgument = '0.5', ...frameArguments] = process.argv;
const frames = frameArguments.map(Number).filter((value) => Number.isFinite(value));
const scale = Number(scaleArgument);

mkdirSync(outputDirectory, { recursive: true });

const serveUrl = await bundle({ entryPoint: path.resolve('src/index.ts') });
const composition = await selectComposition({ serveUrl, id: 'WagtailLaunch', chromiumOptions: { gl: 'angle' } });

for (const frame of frames) {
  const output = path.join(outputDirectory, `frame-${String(frame).padStart(4, '0')}.png`);
  await renderStill({ composition, serveUrl, output, frame, scale, chromiumOptions: { gl: 'angle' } });
  console.log(output);
}
