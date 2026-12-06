import React from 'react';
import {AbsoluteFill} from 'remotion';

export type TransitionKind = 'fade'|'whip'|'zoom'|'paper';
type BackdropName = 'office'|'city'|'studio'|'bank'|'classroom'|'cafe'|'park'|'workshop';
const catalogue: Record<BackdropName,{wall:string;floor:string;accent:string;sky:string}> = {
  office:{wall:'#d8e4ec',floor:'#98775f',accent:'#f4b94f',sky:'#b9d9ee'},
  city:{wall:'#253b59',floor:'#596779',accent:'#ffcf72',sky:'#789fca'},
  studio:{wall:'#d8c9df',floor:'#876c87',accent:'#e7a2c1',sky:'#d5c9e9'},
  bank:{wall:'#8da8a5',floor:'#536f70',accent:'#e8c779',sky:'#b7d1d0'},
  classroom:{wall:'#e9e0c8',floor:'#a77b56',accent:'#72a6a0',sky:'#b9d9e8'},
  cafe:{wall:'#c58b70',floor:'#805b4c',accent:'#f2c47d',sky:'#eac9a8'},
  park:{wall:'#a8d0db',floor:'#68885e',accent:'#f6d47c',sky:'#a9d8ed'},
  workshop:{wall:'#b78d6b',floor:'#75695d',accent:'#f2b74e',sky:'#c7d6d7'}
};
export const pickBackdrop=(caption:string):BackdropName=>{
 const s=caption.toLowerCase();
 if(/kota|jalanan|gedung|malam|perjalanan/.test(s)) return 'city';
 if(/studio|konten|video|kamera/.test(s)) return 'studio';
 if(/uang|gaji|bank|tabungan|investasi|utang|dompet|belanja/.test(s)) return 'bank';
 if(/kelas|belajar|edukasi|langkah|tutorial/.test(s)) return 'classroom';
 if(/kafe|kopi|makan|restoran/.test(s)) return 'cafe';
 if(/alam|taman|sehat|bertumbuh/.test(s)) return 'park';
 if(/bengkel|alat|membangun|memperbaiki/.test(s)) return 'workshop';
 return 'office';
};

/** A layered, perspective-built cartoon set: floor plane, side walls, furniture and soft studio lighting. */
export const Backdrop:React.FC<{kind:string}>=({kind})=>{
 const id=(kind in catalogue?kind:'office') as BackdropName;
 const c=catalogue[id];
 return <AbsoluteFill style={{overflow:'hidden',background:c.wall}}>
  <svg viewBox="0 0 720 1280" preserveAspectRatio="xMidYMid slice" style={{position:'absolute',width:'100%',height:'100%'}}>
   <defs>
    <linearGradient id="wall3d" x2="0" y2="1"><stop stopColor={c.sky}/><stop offset="1" stopColor={c.wall}/></linearGradient>
    <linearGradient id="floor3d" x2="0" y2="1"><stop stopColor={c.floor}/><stop offset="1" stopColor="#292b38"/></linearGradient>
    <linearGradient id="wood3d" x2="0" y2="1"><stop stopColor="#d9ae78"/><stop offset="1" stopColor="#80583e"/></linearGradient>
    <radialGradient id="light3d"><stop stopColor="#fff7d7" stopOpacity=".7"/><stop offset="1" stopColor="#fff7d7" stopOpacity="0"/></radialGradient>
    <filter id="shadow3d"><feGaussianBlur stdDeviation="16"/></filter>
   </defs>
   <rect width="720" height="890" fill="url(#wall3d)"/>
   <path d="M0 0L105 90V880L0 960Z" fill="#000" opacity=".12"/>
   <path d="M720 0L615 90V880L720 960Z" fill="#000" opacity=".16"/>
   <path d="M105 90L615 90L720 0H0Z" fill="#fff" opacity=".13"/>
   <rect x="82" y="145" width="245" height="330" rx="16" fill="#e9f3f6" stroke="#fff4df" strokeWidth="22"/>
   <rect x="100" y="163" width="209" height="294" rx="7" fill={c.sky}/>
   <path d="M204 163V457M100 310H309" stroke="#fff4df" strokeWidth="12"/>
   <circle cx="260" cy="220" r="35" fill="#fff0b9"/>
   <path d="M100 385Q160 320 220 385T309 375V457H100Z" fill="#789c88" opacity=".75"/>
   <rect x="420" y="160" width="205" height="270" rx="12" fill="#263747" opacity=".92"/>
   <rect x="437" y="177" width="171" height="235" rx="6" fill="#45616d"/>
   {id==='city'?<g fill="#273d58">{[0,1,2,3,4].map(i=><rect key={i} x={444+i*34} y={220+(i%2)*35} width="26" height={175-(i%2)*35}/>)}</g>:<g>{[0,1,2].map(i=><g key={i}><rect x="450" y={205+i*62} width="145" height="8" fill={c.accent}/><rect x={460+i*25} y={170+i*62} width="17" height="35" rx="4" fill="#e7c18a"/><rect x={490+i*25} y={170+i*62} width="17" height="35" rx="4" fill="#79a6a1"/></g>)}</g>}
   <ellipse cx="360" cy="930" rx="370" ry="100" fill="#111827" opacity=".32" filter="url(#shadow3d)"/>
   <path d="M0 820L720 820L720 1280H0Z" fill="url(#floor3d)"/>
   <path d="M0 820L360 730L720 820" fill="none" stroke="#fff" strokeOpacity=".22" strokeWidth="5"/>
   {[0,1,2,3,4].map(i=><path key={i} d={`M${360+i*72} 820L${720} 1280M${360-i*72} 820L0 1280`} stroke="#fff" strokeOpacity=".08" strokeWidth="3"/>)}
   <path d="M75 790L645 790L700 920L20 920Z" fill="url(#wood3d)" stroke="#5b463b" strokeWidth="8"/>
   <path d="M75 790L645 790L700 830L20 830Z" fill="#e0b781"/>
   <path d="M70 830L95 1110L125 1110L115 840M600 840L590 1110L620 1110L645 830" fill="#6b4c3a"/>
   <rect x="120" y="755" width="120" height="25" rx="10" fill="#e9d2a8"/>
   <rect x="480" y="748" width="100" height="42" rx="10" fill="#3c5369"/>
   <rect x="490" y="758" width="80" height="22" rx="5" fill="#7de0d4"/>
   <ellipse cx="360" cy="550" rx="430" ry="510" fill="url(#light3d)"/>
   <rect x="18" y="18" width="684" height="1244" fill="none" stroke="#fff" strokeOpacity=".12" strokeWidth="8"/>
  </svg>
  <div style={{position:'absolute',inset:'0 0 28%',background:'linear-gradient(115deg,rgba(255,255,255,.16),transparent 45%,rgba(10,20,35,.12))',pointerEvents:'none'}}/>
 </AbsoluteFill>;
};

export const SceneTransition:React.FC<{kind:TransitionKind;children:React.ReactNode}> = ({kind,children})=>{
 // Use a clean fade as the default; never expose the navy composition background between shots.
 return <AbsoluteFill style={{opacity:1,overflow:'hidden'}}>{children}</AbsoluteFill>;
};
