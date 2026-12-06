import React from 'react';
import {AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame, useVideoConfig, interpolate} from 'remotion';
import {CameraEngine, ParallaxLayer} from './engines/CameraEngine';
import {Backdrop, pickBackdrop, SceneTransition} from './engines/SceneEngine';
import {MusicBed, SceneSfx} from './engines/AudioEngine';
import {breathe, clamp} from './engines/motion';

type Scene = {caption: string; start: number; end: number; angle: number; transition?: 'fade'|'whip'|'zoom'|'paper'};
export type VideoProps = {scenes: Scene[]; durationSeconds: number; watermark: string; mouthLevels?: number[]};
export const defaultProps: VideoProps = {
  scenes: [{caption:'UANG BEKERJA DENGAN CARA YANG PERLU KITA PAHAMI', start:0, end:60, angle:0}],
  durationSeconds:60,
  watermark:'OTAK DUIT',
};

const colors = {yellow:'#efff37', navy:'#0a0c27', white:'#fafaff'};
const Presenter: React.FC<{angle:number; mouthLevel:number}> = ({angle,mouthLevel}) => {
  const f=useCurrentFrame();
  const bob=breathe(f, 4, 54);
  const mouth=2+Math.max(0,Math.min(1,mouthLevel))*23;
  return <svg viewBox="0 0 420 600" style={{position:'absolute',width:470,height:670,left:'50%',top:365,transform:`translateX(-50%) perspective(900px) rotateY(${angle===1?'-13deg':angle===2?'13deg':'0deg'}) translateY(${bob}px)`,overflow:'visible'}}>
    <ellipse cx="210" cy="548" rx="150" ry="22" fill="#000" opacity=".22"/>
    <path d="M75 315 Q210 265 345 315 L375 580 Q210 630 45 580Z" fill="#161e32" stroke="#070914" strokeWidth="9"/>
    <path d="M210 330 L210 560" stroke="#64708a" strokeWidth="4"/>
    <text x="210" y="470" textAnchor="middle" fill={colors.yellow} fontSize="27" fontWeight="900">OTAK DUIT</text>
    <path d="M170 260 L170 325 M250 260 L250 325" stroke="#f6d9c4" strokeWidth="38" strokeLinecap="round"/>
    <ellipse cx="210" cy="195" rx="112" ry="130" fill="#f6dfcb" stroke="#080a14" strokeWidth="9"/>
    <path d="M100 145 Q90 30 170 65 Q210 10 245 65 Q320 38 320 155 L300 116 Q270 82 245 112 Q210 74 180 110 Q145 75 115 145Z" fill="#69391f" stroke="#24130d" strokeWidth="8"/>
    <path d="M155 178 Q175 166 190 178 M230 178 Q250 166 265 178" stroke="#24130d" strokeWidth="8" fill="none" strokeLinecap="round"/>
    <ellipse cx="174" cy="198" rx="10" ry="13" fill="#14131a"/><ellipse cx="246" cy="198" rx="10" ry="13" fill="#14131a"/>
    <path d="M210 202 L201 233 L217 236" stroke="#b87c69" strokeWidth="5" fill="none" strokeLinecap="round"/>
    <ellipse cx="210" cy="260" rx="19" ry={mouth} fill="#681324"/>
    <path d="M75 350 Q20 390 58 460" stroke="#f6dfcb" strokeWidth="32" fill="none" strokeLinecap="round"/>
    <path d="M345 350 Q400 390 362 460" stroke="#f6dfcb" strokeWidth="32" fill="none" strokeLinecap="round"/>
  </svg>;
};

const SceneLayer: React.FC<{scene:Scene; watermark:string; index:number; mouthLevels?:number[]}> = ({scene,watermark,index,mouthLevels=[]}) => {
  const frame=useCurrentFrame();
  const {fps}=useVideoConfig();
  const duration=Math.max(1,(scene.end-scene.start)*fps);
  const globalFrame=Math.round(scene.start*fps)+frame;
  const audioFrame=Math.max(0,Math.min(mouthLevels.length-1,globalFrame));
  const mouthLevel=mouthLevels[audioFrame] ?? 0;
  // Change camera only when the narration is active; hold each angle for a phrase-sized beat.
  const beatFrames=Math.max(1,Math.round(fps*3));
  const beatIndex=Math.floor(globalFrame/beatFrames);
  const beatStart=beatIndex*beatFrames;
  const beatEnd=Math.min(mouthLevels.length,beatStart+beatFrames);
  let beatEnergy=0;
  for(let i=beatStart;i<beatEnd;i++) beatEnergy+=mouthLevels[i] ?? 0;
  beatEnergy=beatEnd>beatStart?beatEnergy/(beatEnd-beatStart):0;
  const speaking=beatEnergy>0.10;
  const cameraAngle=speaking?(beatIndex%3):scene.angle;
  const zoom=interpolate(frame,[0,duration],[1,1.035],clamp);
  const words=scene.caption.split(' ');
  const transition=scene.transition || (index===0?'fade':index%3===0?'whip':index%3===1?'paper':'zoom');
  return <AbsoluteFill style={{transform:`scale(${zoom})`}}>
    <SceneTransition kind={transition}>
      <CameraEngine angle={cameraAngle} duration={duration}>
        <Backdrop kind={pickBackdrop(scene.caption)}/>
        <ParallaxLayer depth={0.6}>
          <div style={{position:'absolute',inset:'5% 5% auto',height:4,background:'linear-gradient(90deg,#36e0ff,#efff37)',boxShadow:'0 0 18px #36e0ff'}}/>
          <div style={{position:'absolute',top:105,left:0,right:0,textAlign:'center',fontSize:38,fontWeight:900,color:colors.yellow,textShadow:'0 3px 12px #000'}}>OTAK DUIT</div>
        </ParallaxLayer>
        <div style={{position:'absolute',top:175,left:'50%',transform:'translateX(-50%)',width:400,height:255,border:'3px solid #65dfff',borderRadius:28,background:'rgba(5,8,30,.8)',boxShadow:'0 14px 40px #050817',display:'flex',alignItems:'center',justifyContent:'center',color:'#efff37',fontSize:36,fontWeight:900,textAlign:'center',padding:22}}>IDE UTAMA<br/>{words.slice(0,3).join(' ')}</div>
        <Presenter angle={cameraAngle} mouthLevel={mouthLevel}/>
        <div style={{position:'absolute',bottom:95,left:28,right:28,padding:'22px 20px',borderRadius:22,background:'rgba(4,6,20,.92)',border:'2px solid #7b7ee5',fontSize:43,lineHeight:1.2,fontWeight:900,textAlign:'center',color:colors.white,textShadow:'0 3px 4px #000'}}>{scene.caption}</div>
        <div style={{position:'absolute',top:28,right:24,padding:'12px 18px',borderRadius:14,border:'2px solid #efff37',background:'#05081b',color:colors.yellow,fontSize:21,fontWeight:900}}>{watermark}</div>
      </CameraEngine>
    </SceneTransition>
    <SceneSfx index={index}/>
  </AbsoluteFill>;
};

export const OtakuDuitVideo: React.FC<VideoProps> = ({scenes,watermark,mouthLevels=[]}) => {
  const {fps}=useVideoConfig();
  return <AbsoluteFill style={{background:colors.navy}}>
    <Audio src={staticFile('voice.mp3')}/>
    <MusicBed/>
    {scenes.map((scene,i)=><Sequence key={i} from={Math.round(scene.start*fps)} durationInFrames={Math.max(1,Math.round((scene.end-scene.start)*fps))}>
      <SceneLayer scene={scene} watermark={watermark} index={i} mouthLevels={mouthLevels}/>
    </Sequence>)}
  </AbsoluteFill>;
};
