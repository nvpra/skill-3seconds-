import {Easing, interpolate} from 'remotion';

export const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
export const smooth = (frame: number, from: number, to: number) =>
  interpolate(frame, [from, Math.max(from + 1, to)], [0, 1], {...clamp, easing: Easing.bezier(0.22, 0.7, 0.25, 1)});
export const keyed = (frame: number, keys: [number, number][]) => {
  if (frame <= keys[0][0]) return keys[0][1];
  for (let i = 1; i < keys.length; i++) {
    const [a, av] = keys[i - 1], [b, bv] = keys[i];
    if (frame <= b) return av + (bv - av) * smooth(frame, a, b);
  }
  return keys[keys.length - 1][1];
};
export const breathe = (frame: number, amplitude = 3, period = 48) =>
  Math.sin((frame / period) * Math.PI * 2) * amplitude;
export const settle = (frame: number, at: number, amplitude = 9, decay = 10, period = 16) =>
  frame < at ? 0 : amplitude * Math.exp(-(frame - at) / decay) * Math.sin(((frame - at) / period) * Math.PI * 2);
