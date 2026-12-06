import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame} from 'remotion';
import {clamp} from './motion';

export type TransitionKind = 'fade' | 'whip' | 'zoom' | 'paper';
export const pickBackdrop = (caption: string) => {
  const s = caption.toLowerCase();
  if (/uang|gaji|koin|belanja|pengeluaran|harga|biaya|dompet|tabungan/.test(s)) return 'finance';
  if (/masalah|rugi|utang|bocor|hilang|bahaya|salah/.test(s)) return 'warning';
  if (/naik|tumbuh|untung|investasi|berhasil|solusi/.test(s)) return 'growth';
  return 'studio';
};

export const Backdrop: React.FC<{kind: string}> = ({kind}) => {
  const palettes: Record<string, [string,string,string]> = {
    finance: ['#07182c','#123d61','#4a287f'],
    warning: ['#230d20','#62233b','#a34b35'],
    growth: ['#082b2b','#17665a','#354f9a'],
    studio: ['#0a0c27','#191e63','#492291'],
  };
  const c = palettes[kind] || palettes.studio;
  return <AbsoluteFill style={{background: `radial-gradient(circle at 18% 24%, ${c[2]} 0%, transparent 38%), linear-gradient(155deg,${c[0]},${c[1]} 58%,${c[2]})`}}>
    <div style={{position:'absolute',inset:'8% 7%',border:'1px solid rgba(255,255,255,.10)',borderRadius:32}}/>
    <div style={{position:'absolute',right:'-12%',top:'20%',width:310,height:310,borderRadius:'50%',border:'2px solid rgba(255,255,255,.08)'}}/>
    <div style={{position:'absolute',left:'-15%',bottom:'18%',width:390,height:390,borderRadius:'50%',border:'2px solid rgba(255,255,255,.07)'}}/>
  </AbsoluteFill>;
};

export const SceneTransition: React.FC<{kind?: TransitionKind; children: React.ReactNode}> = ({kind = 'paper', children}) => {
  const f = useCurrentFrame();
  const opacity = interpolate(f, [0, 9], [0, 1], clamp);
  const shift = interpolate(f, [0, 12], [kind === 'whip' ? 110 : 24, 0], clamp);
  const scale = interpolate(f, [0, 12], [kind === 'zoom' ? 1.16 : 1.035, 1], clamp);
  const clip = kind === 'paper'
    ? `inset(0 ${100 - interpolate(f,[0,14],[0,100],clamp)}% 0 0 round 0px)`
    : 'inset(0 0 0 0)';
  return <AbsoluteFill style={{opacity, transform: `translateX(${shift}px) scale(${scale})`, clipPath: clip, willChange:'transform, clip-path'}}>
    {children}
  </AbsoluteFill>;
};
