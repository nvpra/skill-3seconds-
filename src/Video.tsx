import React from 'react';
import {AbsoluteFill,Audio,Sequence,staticFile,useCurrentFrame,useVideoConfig,interpolate} from 'remotion';
import {CameraEngine,ParallaxLayer} from './engines/CameraEngine';
import {Backdrop,pickBackdrop,SceneTransition} from './engines/SceneEngine';
import {MusicBed,SceneSfx} from './engines/AudioEngine';
import {breathe,clamp} from './engines/motion';

type Scene={caption:string;start:number;end:number;angle:number;transition?:'fade'|'whip'|'zoom'|'paper'};
export type VideoProps={scenes:Scene[];durationSeconds:number;watermark:string;mouthLevels?:number[]};
export const defaultProps:VideoProps={scenes:[{caption:'UANG BEKERJA DENGAN CARA YANG PERLU KITA PAHAMI',start:0,end:60,angle:0}],durationSeconds:60,watermark:'OTAK DUIT'};

const Presenter:React.FC<{mouthLevel:number;shot:number}> = ({mouthLevel,shot})=>{
 const f=useCurrentFrame();
 const bob=breathe(f,3,48);
 const mouth=4+Math.max(0,Math.min(1,mouthLevel))*18;
 const turn=shot===1?-1:shot===2?1:0;
 return <div style={{position:'absolute',width:460,height:650,left:'50%',top:335,transform:`translateX(-50%) translateY(${bob}px) rotateY(${turn*8}deg)`,transformStyle:'preserve-3d',filter:'drop-shadow(0 28px 22px rgba(15,20,35,.3))'}}>
  <svg viewBox="0 0 460 650" width="100%" height="100%" style={{overflow:'visible'}}>
   <defs>
    <radialGradient id="skin3d" cx="32%" cy="23%"><stop stopColor="#fff0dc"/><stop offset=".62" stopColor="#edc7a9"/><stop offset="1" stopColor="#b77f69"/></radialGradient>
    <linearGradient id="shirt3d" x2="1" y2="1"><stop stopColor="#465a78"/><stop offset=".55" stopColor="#18263e"/><stop offset="1" stopColor="#0b1225"/></linearGradient>
    <linearGradient id="hair3d" x2=".8" y2="1"><stop stopColor="#9b603a"/><stop offset=".5" stopColor="#58331f"/><stop offset="1" stopColor="#24160f"/></linearGradient>
    <radialGradient id="cheek3d"><stop stopColor="#e98f83" stopOpacity=".65"/><stop offset="1" stopColor="#e98f83" stopOpacity="0"/></radialGradient>
   </defs>
   <ellipse cx="230" cy="614" rx="145" ry="24" fill="#101827" opacity=".24"/>
   <path d="M85 365Q230 300 375 365L405 600Q230 655 55 600Z" fill="url(#shirt3d)" stroke="#10182a" strokeWidth="9"/>
   <path d="M145 350L180 420L230 455L280 420L315 350" fill="#f3dfc9" stroke="#a77e69" strokeWidth="6"/>
   <path d="M230 450V590" stroke="#7586a1" strokeWidth="5" opacity=".65"/>
   <rect x="155" y="500" width="150" height="42" rx="18" fill="#111b30" opacity=".75"/>
   <text x="230" y="529" textAnchor="middle" fill="#ffe36e" fontSize="23" fontWeight="900" letterSpacing="2">OTAK DUIT</text>
   <path d="M100 390Q38 435 66 520" stroke="#17243b" strokeWidth="58" fill="none" strokeLinecap="round"/>
   <path d="M360 390Q422 435 394 520" stroke="#17243b" strokeWidth="58" fill="none" strokeLinecap="round"/>
   <path d="M100 390Q38 435 66 520" stroke="url(#skin3d)" strokeWidth="35" fill="none" strokeLinecap="round"/>
   <path d="M360 390Q422 435 394 520" stroke="url(#skin3d)" strokeWidth="35" fill="none" strokeLinecap="round"/>
   <ellipse cx="230" cy="240" rx="126" ry="145" fill="url(#skin3d)" stroke="#5a382d" strokeWidth="8"/>
   <path d="M108 210Q80 80 176 82Q224 25 280 77Q372 70 356 216L330 158Q293 120 268 157Q225 111 188 155Q147 124 125 200Z" fill="url(#hair3d)" stroke="#3a2418" strokeWidth="9"/>
   <path d="M130 160Q156 112 195 131M220 104Q276 91 316 140" fill="none" stroke="#d69a66" strokeWidth="11" strokeLinecap="round" opacity=".45"/>
   <ellipse cx="177" cy="242" rx="17" ry="23" fill="#fff"/><ellipse cx="283" cy="242" rx="17" ry="23" fill="#fff"/>
   <ellipse cx="181" cy="246" rx="9" ry="14" fill="#241c1b"/><ellipse cx="279" cy="246" rx="9" ry="14" fill="#241c1b"/>
   <circle cx="184" cy="240" r="4" fill="#fff"/><circle cx="282" cy="240" r="4" fill="#fff"/>
   <path d="M151 207Q176 190 199 205M260 205Q284 190 308 207" stroke="#543426" strokeWidth="9" fill="none" strokeLinecap="round"/>
   <ellipse cx="135" cy="292" rx="34" ry="21" fill="url(#cheek3d)"/><ellipse cx="325" cy="292" rx="34" ry="21" fill="url(#cheek3d)"/>
   <path d="M230 253L216 289L235 293" stroke="#b77f69" strokeWidth="6" fill="none" strokeLinecap="round"/>
   <ellipse cx="230" cy="324" rx="23" ry={mouth} fill="#762d3d"/>
   <path d="M207 323Q230 333 253 323" stroke="#8f3d47" strokeWidth="4" fill="none"/>
   <ellipse cx="230" cy="112" rx="92" ry="20" fill="#fff" opacity=".08"/>
  </svg>
 </div>;
};

const SceneLayer:React.FC<{scene:Scene;watermark:string;index:number;mouthLevels?:number[]}>=({scene,watermark,index,mouthLevels=[]})=>{
 const frame=useCurrentFrame();
 const {fps}=useVideoConfig();
 const duration=Math.max(1,(scene.end-scene.start)*fps);
 const globalFrame=Math.round(scene.start*fps)+frame;
 const audioFrame=Math.max(0,Math.min(mouthLevels.length-1,globalFrame));
 const mouthLevel=mouthLevels[audioFrame]??0;
 const zoom=interpolate(frame,[0,duration],[1,1.025],clamp);
 const shot=scene.angle%4;
 const words=scene.caption.split(' ');
 return <AbsoluteFill style={{transform:`scale(${zoom})`}}>
  <SceneTransition kind={scene.transition||'fade'}>
   <CameraEngine shot={shot===0?'front':shot===1?'left':shot===2?'right':'wide'} duration={duration}>
    <Backdrop kind={pickBackdrop(scene.caption)}/>
    <ParallaxLayer depth={.45}>
     <div style={{position:'absolute',top:58,left:34,right:34,display:'flex',justifyContent:'space-between',alignItems:'center'}}>
      <div style={{padding:'10px 18px',borderRadius:18,background:'rgba(20,34,55,.78)',border:'2px solid rgba(255,255,255,.55)',color:'#fff',fontSize:21,fontWeight:900,letterSpacing:2}}>OTAK DUIT</div>
      <div style={{padding:'9px 16px',borderRadius:16,background:'rgba(255,224,127,.92)',color:'#45311c',fontSize:17,fontWeight:900}}>{watermark}</div>
     </div>
    </ParallaxLayer>
    <Presenter mouthLevel={mouthLevel} shot={shot}/>
    <div style={{position:'absolute',top:195,left:35,right:35,minHeight:92,padding:'18px 24px',borderRadius:24,background:'linear-gradient(145deg,rgba(255,255,255,.94),rgba(219,231,241,.9))',border:'3px solid rgba(255,255,255,.9)',boxShadow:'0 18px 35px rgba(20,30,45,.22)',display:'flex',alignItems:'center',justifyContent:'center',color:'#26384e',fontSize:27,lineHeight:1.12,fontWeight:900,textAlign:'center',textShadow:'0 1px 0 #fff'}}>
     {words.slice(0,6).join(' ')}
    </div>
    <div style={{position:'absolute',bottom:70,left:34,right:34,padding:'17px 20px',borderRadius:22,background:'rgba(18,29,47,.88)',border:'2px solid rgba(255,255,255,.58)',boxShadow:'0 14px 28px rgba(10,20,35,.3)',fontSize:27,lineHeight:1.18,fontWeight:800,textAlign:'center',color:'#fff'}}>{scene.caption}</div>
   </CameraEngine>
  </SceneTransition>
  <SceneSfx index={index}/>
 </AbsoluteFill>;
};

export const OtakuDuitVideo:React.FC<VideoProps>=({scenes,watermark,mouthLevels=[]})=>{
 const {fps}=useVideoConfig();
 return <AbsoluteFill style={{background:'#b9d9ee'}}>
  <Audio src={staticFile('voice.mp3')}/>
  <MusicBed/>
  {scenes.map((scene,i)=>{
   const from=Math.round(scene.start*fps);
   const to=Math.round(scene.end*fps);
   return <Sequence key={i} from={from} durationInFrames={Math.max(1,to-from)}>
    <SceneLayer scene={scene} watermark={watermark} index={i} mouthLevels={mouthLevels}/>
   </Sequence>;
  })}
 </AbsoluteFill>;
};
