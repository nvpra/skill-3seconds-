import React from 'react';
import {interpolate, useCurrentFrame} from 'remotion';
import {clamp, smooth} from './motion';

type CameraAngle = 0 | 1 | 2;
export const CameraEngine: React.FC<{angle?: number; duration?: number; children: React.ReactNode}> = ({angle = 0, duration = 90, children}) => {
  const frame = useCurrentFrame();
  const p = smooth(frame, 0, duration);
  const yaw = angle === 1 ? -12 : angle === 2 ? 12 : 0;
  const zoom = interpolate(p, [0, 1], [1, 1.055], clamp);
  const pan = angle === 1 ? 12 * p : angle === 2 ? -12 * p : 0;
  return <div style={{position: 'absolute', inset: 0, perspective: 1100, overflow: 'hidden'}}>
    <div style={{position: 'absolute', inset: 0, transformOrigin: '50% 55%', transform: `translateX(${pan}px) perspective(1100px) rotateY(${yaw}deg) scale(${zoom})`, backfaceVisibility: 'hidden'}}>
      {children}
    </div>
  </div>;
};

export const ParallaxLayer: React.FC<{depth: number; children: React.ReactNode}> = ({depth, children}) => {
  const frame = useCurrentFrame();
  const drift = Math.sin(frame / 95) * depth * 8;
  const rise = Math.cos(frame / 130) * depth * 3;
  return <div style={{position: 'absolute', inset: 0, transform: `translate3d(${drift}px,${rise}px,0)`, willChange: 'transform'}}>{children}</div>;
};
