import React from 'react';
import {Img} from 'remotion';
import {AbsoluteFill,Audio,Sequence,staticFile,useCurrentFrame,useVideoConfig,interpolate} from 'remotion';
import {CameraEngine,ParallaxLayer} from './engines/CameraEngine';
import {Backdrop,pickBackdrop,SceneTransition} from './engines/SceneEngine';
import {MusicBed,SceneSfx} from './engines/AudioEngine';
import {breathe,clamp} from './engines/motion';

type Scene={caption:string;start:number;end:number;angle:number;transition?:'fade'|'whip'|'zoom'|'paper'};
export type VideoProps={scenes:Scene[];durationSeconds:number;watermark:string;mouthLevels?:number[]};
export const defaultProps:VideoProps={scenes:[{caption:'UANG BEKERJA DENGAN CARA YANG PERLU KITA PAHAMI',start:0,end:60,angle:0}],durationSeconds:60,watermark:'OTAK DUIT'};

const selectCharacterSprite = (caption: string) => {
 const text = caption.toLowerCase();
 if (/(berhasil|selamat|sukses|semangat|hebat|tumbuh)/.test(text)) return 'pose-cheer.png';
 if (/(tunjuk|perhatikan|lihat|menunjukkan|contoh|pilih)/.test(text)) return 'pose-point.png';
 if (/(belajar|laptop|komputer|bekerja|\bkerja\b|mengetik)/.test(text)) return 'pose-laptop.png';
 if (/(berpikir|\bpikir\b|rencana|analisis|pertimbangkan|strategi)/.test(text)) return 'pose-thinking.png';
 if (/(menjelaskan|membahas|presentasi|kesimpulan)/.test(text)) return 'pose-present.png';
 return 'turnaround-front.png';
};

const Presenter:React.FC<{mouthLevel:number;shot:number;caption:string}> = ({mouthLevel,shot,caption})=>{
 const f=useCurrentFrame();
 const bob=breathe(f,4,52);
 const sway=Math.sin((f/90)*Math.PI*2)*1.1;
 const tilt=shot===1?-0.8:shot===2?0.8:0;
 const sprite=selectCharacterSprite(caption);
 // Mouth viseme animation remains a Stage 4 task; do not fake lip-sync by moving the whole sprite.
 void mouthLevel;
 return <div style={{position:'absolute',width:360,height:820,left:'50%',top:390,transform:`translateX(-50%) translateY(${bob}px) rotate(${sway+tilt}deg)`,transformOrigin:'center bottom',filter:'drop-shadow(0 18px 14px rgba(15,20,35,.24))'}}>
  <Img src={staticFile(`character/${sprite}`)} style={{width:'100%',height:'100%',objectFit:'contain'}}/>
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
    <Presenter mouthLevel={mouthLevel} shot={shot} caption={scene.caption}/>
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
