import React from 'react';
import {interpolate, useCurrentFrame} from 'remotion';
import {clamp, smooth} from './motion';

type CameraShot = 'front' | 'left' | 'right' | 'wide';
const shotPresets: Record<CameraShot, {scale:number; x:number; y:number}> = {
  front: {scale:1, x:0, y:0},
  left: {scale:1.045, x:22, y:0},
  right: {scale:1.045, x:-22, y:0},
  wide: {scale:0.94, x:0, y:12},
};

/**
 * Camera framing only: the scene is never rotated or perspective-skewed.
 * Left/right are clean lateral reframes; front is neutral; wide reveals more context.
 */
export const CameraEngine: React.FC<{shot?: CameraShot; duration?: number; children: React.ReactNode}> = ({shot='front', duration=90, children}) => {
  const frame = useCurrentFrame();
  const p = smooth(frame, 0, Math.min(duration, 18));
  const preset = shotPresets[shot];
  const scale = interpolate(p, [0, 1], [1, preset.scale], clamp);
  const x = interpolate(p, [0, 1], [0, preset.x], clamp);
  const y = interpolate(p, [0, 1], [0, preset.y], clamp);
  return <div style={{position:'absolute', inset:0, overflow:'hidden'}}>
    <div style={{position:'absolute', inset:0, transformOrigin:'50% 50%', transform:`translate3d(${x}px,${y}px,0) scale(${scale})`, willChange:'transform'}}>
      {children}
    </div>
  </div>;
};

export const ParallaxLayer: React.FC<{depth:number; children:React.ReactNode}> = ({depth,children}) => {
  const frame=useCurrentFrame();
  const drift=Math.sin(frame/120)*depth*3;
  const rise=Math.cos(frame/150)*depth*2;
  return <div style={{position:'absolute',inset:0,transform:`translate3d(${drift}px,${rise}px,0)`,willChange:'transform'}}>{children}</div>;
};
