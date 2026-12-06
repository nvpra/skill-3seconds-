import React from 'react';
import {interpolate,useCurrentFrame} from 'remotion';
import {clamp,smooth} from './motion';

type CameraShot='front'|'left'|'right'|'wide';
const presets:Record<CameraShot,{scale:number;x:number;y:number;rotateY:number;rotateX:number}> = {
 front:{scale:1,x:0,y:0,rotateY:0,rotateX:0},
 left:{scale:1.035,x:28,y:0,rotateY:7,rotateX:0},
 right:{scale:1.035,x:-28,y:0,rotateY:-7,rotateX:0},
 wide:{scale:.91,x:0,y:20,rotateY:0,rotateX:1}
};

/** Gentle virtual camera orbit with perspective depth; avoid aggressive skew or sudden cuts. */
export const CameraEngine:React.FC<{shot?:CameraShot;duration?:number;children:React.ReactNode}>=({shot='front',duration=90,children})=>{
 const frame=useCurrentFrame();
 const p=smooth(frame,0,Math.min(duration,24));
 const preset=presets[shot];
 const scale=interpolate(p,[0,1],[1,preset.scale],clamp);
 const x=interpolate(p,[0,1],[0,preset.x],clamp);
 const y=interpolate(p,[0,1],[0,preset.y],clamp);
 const rotateY=interpolate(p,[0,1],[0,preset.rotateY],clamp);
 const rotateX=interpolate(p,[0,1],[0,preset.rotateX],clamp);
 return <div style={{position:'absolute',inset:0,overflow:'hidden',perspective:1100,perspectiveOrigin:'50% 46%'}}>
  <div style={{position:'absolute',inset:'-2%',transformOrigin:'50% 48%',transformStyle:'preserve-3d',transform:`translate3d(${x}px,${y}px,0) rotateX(${rotateX}deg) rotateY(${rotateY}deg) scale(${scale})`,willChange:'transform'}}>
   {children}
  </div>
 </div>;
};

export const ParallaxLayer:React.FC<{depth:number;children:React.ReactNode}>=({depth,children})=>{
 const frame=useCurrentFrame();
 const drift=Math.sin(frame/110)*depth*5;
 const rise=Math.cos(frame/145)*depth*3;
 return <div style={{position:'absolute',inset:0,transform:`translate3d(${drift}px,${rise}px,${depth*12}px)`,transformStyle:'preserve-3d',willChange:'transform'}}>{children}</div>;
};
