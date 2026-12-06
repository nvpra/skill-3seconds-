import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame} from 'remotion';
import {clamp} from './motion';

export type TransitionKind = 'fade' | 'whip' | 'zoom' | 'paper';
type BackdropName =
  | 'gamer-bedroom'|'server-room'|'home-office-day'|'cafe'|'startup-office'|'rooftop-day'
  | 'city-street-night'|'garage-workshop'|'library'|'classroom'|'lab'|'stage-spotlight'
  | 'kitchen'|'park-day'|'art-gallery'|'gallery-lobby'|'courtroom'|'bank-vault'
  | 'warehouse'|'mission-control'|'airport-gate'|'subway-platform'|'diner'|'bedroom-day';

const catalogue: Record<BackdropName,{wall:string;floor:string;accent:string;night?:boolean}> = {
 'gamer-bedroom':{wall:'#28263c',floor:'#282432',accent:'#9c62ff',night:true},
 'server-room':{wall:'#142b35',floor:'#34434a',accent:'#43d8d0',night:true},
 'home-office-day':{wall:'#f1dcae',floor:'#b77e4d',accent:'#68a9bd'},
 'cafe':{wall:'#b76c50',floor:'#8b543d',accent:'#f2bd68'},
 'startup-office':{wall:'#c5d5df',floor:'#8799a5',accent:'#4e9fba'},
 'rooftop-day':{wall:'#9ac8e4',floor:'#8b929c',accent:'#e9c18a'},
 'city-street-night':{wall:'#243746',floor:'#35404a',accent:'#ffb85d',night:true},
 'garage-workshop':{wall:'#b68c65',floor:'#77716a',accent:'#f4b84c'},
 'library':{wall:'#633d48',floor:'#4a3432',accent:'#d8ad65'},
 'classroom':{wall:'#e6dfc3',floor:'#bd9566',accent:'#719b76'},
 'lab':{wall:'#cde8df',floor:'#a7c5bf',accent:'#57a9a2'},
 'stage-spotlight':{wall:'#48263f',floor:'#5c3a43',accent:'#f2c36d',night:true},
 'kitchen':{wall:'#e6e7d5',floor:'#b77c57',accent:'#8aab88'},
 'park-day':{wall:'#a8d4e8',floor:'#7d9d62',accent:'#5e914f'},
 'art-gallery':{wall:'#eee9dc',floor:'#b98c58',accent:'#c69a54'},
 'gallery-lobby':{wall:'#c9d4ce',floor:'#858d88',accent:'#b4935d'},
 'courtroom':{wall:'#c7d0ad',floor:'#9b704c',accent:'#b68c4e'},
 'bank-vault':{wall:'#6e8584',floor:'#536968',accent:'#d1b36b'},
 'warehouse':{wall:'#c7b18d',floor:'#77736a',accent:'#d88a39'},
 'mission-control':{wall:'#182b43',floor:'#202d3b',accent:'#42d8d0',night:true},
 'airport-gate':{wall:'#b9cbd6',floor:'#8999a5',accent:'#6b9bb2'},
 'subway-platform':{wall:'#34545a',floor:'#6d7775',accent:'#e4c34c',night:true},
 'diner':{wall:'#a7c4b7',floor:'#d6b8a0',accent:'#d75c55'},
 'bedroom-day':{wall:'#cbb7d8',floor:'#b78b69',accent:'#e7a68e'},
};

export const pickBackdrop = (caption: string): BackdropName => {
 const s=caption.toLowerCase();
 if(/server|cloud|hosting|database|data center|infrastruktur/.test(s)) return 'server-room';
 if(/game|gaming|pc|komputer|streaming/.test(s)) return 'gamer-bedroom';
 if(/kantor|tim|startup|perusahaan|kerja|bisnis|manajemen/.test(s)) return 'startup-office';
 if(/kafe|cafe|kopi|ngobrol|freelance/.test(s)) return 'cafe';
 if(/atap|masa depan|peluang|visi|target besar/.test(s)) return 'rooftop-day';
 if(/malam|jalanan|kota|keamanan|pengiriman/.test(s)) return 'city-street-night';
 if(/bengkel|alat|memperbaiki|membangun|prototipe/.test(s)) return 'garage-workshop';
 if(/riset|belajar|pengetahuan|membaca|buku/.test(s)) return 'library';
 if(/kelas|pelajaran|tutorial|cara kerja|langkah|edukasi/.test(s)) return 'classroom';
 if(/sains|eksperimen|uji|penelitian|laboratorium/.test(s)) return 'lab';
 if(/pengumuman|panggung|perkenalkan|final|penutup/.test(s)) return 'stage-spotlight';
 if(/masak|resep|dapur|bahan makanan/.test(s)) return 'kitchen';
 if(/alam|taman|sehat|bertumbuh|kebiasaan baik/.test(s)) return 'park-day';
 if(/pameran|karya|galeri|museum/.test(s)) return 'art-gallery';
 if(/resepsionis|lobi|gedung|institusi/.test(s)) return 'gallery-lobby';
 if(/hukum|aturan|pengadilan|keputusan|kebijakan/.test(s)) return 'courtroom';
 if(/rahasia|aman|lindungi|aset|brankas|tabungan/.test(s)) return 'bank-vault';
 if(/stok|gudang|logistik|distribusi|persediaan/.test(s)) return 'warehouse';
 if(/monitor|pantau|dashboard|operasional|agen ai|kontrol/.test(s)) return 'mission-control';
 if(/pesawat|bandara|perjalanan|berangkat|menunggu/.test(s)) return 'airport-gate';
 if(/kereta|stasiun|transportasi|rute/.test(s)) return 'subway-platform';
 if(/makan|restoran|sarapan|pesanan/.test(s)) return 'diner';
 if(/rumah|pagi|tidur|rutinitas|keluarga/.test(s)) return 'bedroom-day';
 if(/uang|gaji|koin|belanja|pengeluaran|harga|biaya|dompet|investasi|utang|rugi|bocor|hilang|untung|solusi/.test(s)) return 'bank-vault';
 return 'home-office-day';
};

export const Backdrop: React.FC<{kind: string}> = ({kind}) => {
 const id=(kind in catalogue?kind:'home-office-day') as BackdropName;
 const c=catalogue[id];
 const windowView=<><rect x="70" y="100" width="260" height="230" rx="10" fill="#b9d9e7" stroke="#f5e9d2" strokeWidth="14"/><path d="M200 100V330M70 215H330" stroke="#f5e9d2" strokeWidth="10"/><circle cx="275" cy="145" r="28" fill="#fff0b5"/></>;
 const books=<>{[0,1,2,3,4].map(i=><g key={i}><rect x={35+i*58} y="110" width="43" height="260" fill={['#875346','#b78a52','#466b66','#6c577a','#c18a59'][i]}/><path d={`M${35+i*58} 155h43M${35+i*58} 315h43`} stroke="#f0d7aa" strokeWidth="5"/></g>)}</>;
 return <AbsoluteFill style={{background:c.wall}}>
  <svg viewBox="0 0 720 1280" preserveAspectRatio="xMidYMid slice" style={{position:'absolute',width:'100%',height:'100%'}}>
   <defs><linearGradient id="bgFloor" x2="0" y2="1"><stop stopColor={c.floor}/><stop offset="1" stopColor="#171b26" stopOpacity=".35"/></linearGradient></defs>
   <rect width="720" height="1280" fill={c.wall}/>
   {id==='home-office-day'||id==='bedroom-day'||id==='airport-gate'?windowView:null}
   {id==='library'?books:null}
   {id==='server-room'||id==='mission-control'?<>{[0,1,2,3].map(i=><g key={i}><rect x={25+i*175} y="120" width="135" height="760" rx="9" fill="#17232e" stroke={c.accent} strokeWidth="5"/>{[0,1,2,3,4,5,6].map(j=><g key={j}><rect x={40+i*175} y={150+j*95} width="105" height="68" fill="#243d4b"/><circle cx={58+i*175} cy={170+j*95} r="5" fill={c.accent}/><circle cx={78+i*175} cy={170+j*95} r="5" fill="#e9c76b"/></g>)}</g>)}</>:null}
   {id==='park-day'||id==='rooftop-day'?<><circle cx="580" cy="170" r="68" fill="#fff0b4"/><path d="M0 700Q180 540 360 700T720 660V950H0Z" fill="#709b77"/><path d="M0 820Q200 690 400 820T720 780V970H0Z" fill="#527b60"/>{[70,620].map(x=><g key={x}><rect x={x+35} y="520" width="28" height="270" fill="#76513c"/><circle cx={x+50} cy="490" r="100" fill="#5d915e"/></g>)}</>:null}
   {id==='bank-vault'?<><circle cx="180" cy="570" r="220" fill="#839896" stroke={c.accent} strokeWidth="24"/><circle cx="180" cy="570" r="145" fill="#526d6c" stroke="#d7c28b" strokeWidth="14"/><circle cx="180" cy="570" r="40" fill="#d7c28b"/>{[0,45,90,135].map(a=><path key={a} d="M180 425V715" stroke="#d7c28b" strokeWidth="12" transform={`rotate(${a} 180 570)`}/>)}</>:null}
   {id==='courtroom'?<><rect x="35" y="650" width="240" height="185" fill="#8c694b" stroke="#d6bd8b" strokeWidth="12"/><path d="M35 650l120-90 120 90" fill="#a78056"/><circle cx="360" cy="260" r="65" fill={c.accent}/><rect x="525" y="640" width="150" height="190" fill="#9b7655"/></>:null}
   {id==='warehouse'||id==='garage-workshop'?<>{[0,1].map(i=><g key={i}><rect x={i?535:30} y="350" width="150" height="430" fill="#b16f36" stroke="#694b32" strokeWidth="12"/>{[0,1,2].map(j=><g key={j}><path d={`M${i?535:30} ${470+j*105}h150`} stroke="#684b33" strokeWidth="12"/><rect x={i?550:45} y={390+j*105} width="115" height="65" fill="#c79b63"/></g>)}</g>)}</>:null}
   {id==='classroom'?<><rect x="105" y="170" width="510" height="300" rx="8" fill="#315c4d" stroke="#b88b59" strokeWidth="20"/><path d="M155 250h400M155 330h300" stroke="#d8e5ce" strokeWidth="9" opacity=".6"/></>:null}
   {id==='lab'?<>{[0,1,2].map(i=><g key={i}><path d={`M${145+i*205} 430v190q-55 90 0 130q55-40 0-130v-190`} fill="#a4d9d3" stroke="#477f7c" strokeWidth="10"/><path d={`M${115+i*205} 700h60`} stroke="#477f7c" strokeWidth="10"/></g>)}</>:null}
   {id==='stage-spotlight'?<><path d="M360 0L90 900H630Z" fill="#f5d38b" opacity=".18"/><path d="M0 180Q360 300 720 180V250Q360 370 0 250Z" fill="#8b4257"/><path d="M0 0h80v980H0M640 0h80v980h-80" fill="#692e49"/></>:null}
   {id==='kitchen'||id==='cafe'||id==='diner'?<><rect x="35" y="570" width="650" height="85" rx="10" fill="#9b6748"/><rect x="55" y="655" width="615" height="190" fill="#79533e"/><circle cx="175" cy="535" r="44" fill="#e6c18a"/><path d="M150 500h50v65h-50" fill="#7c5141"/><path d="M510 490h90v75h-90" fill="#e7e0ce"/></>:null}
   {id==='subway-platform'?<><path d="M500 900V560Q610 360 700 560V900Z" fill="#172d36" stroke={c.accent} strokeWidth="20"/><rect x="0" y="900" width="720" height="18" fill="#e6c84d"/><rect x="50" y="470" width="220" height="100" fill="#1c343a" stroke="#9db6b2" strokeWidth="8"/></>:null}
   {id==='city-street-night'?<>{[0,1,2].map(i=><g key={i}><rect x={20+i*250} y="300" width="190" height="500" fill="#283d49"/><rect x={45+i*250} y="370" width="140" height="130" fill="#e6ad62" opacity=".65"/><rect x={45+i*250} y="560" width="140" height="130" fill="#e6ad62" opacity=".5"/></g>)}</>:null}
   {id==='gamer-bedroom'?<><rect x="80" y="540" width="560" height="80" fill="#252a3c" stroke={c.accent} strokeWidth="8"/><rect x="470" y="360" width="120" height="180" rx="12" fill="#101722" stroke={c.accent} strokeWidth="8"/><rect x="135" y="300" width="280" height="180" rx="12" fill="#172536" stroke="#6d65b7" strokeWidth="8"/></>:null}
   {id==='startup-office'||id==='gallery-lobby'||id==='art-gallery'?<><rect x="80" y="250" width="560" height="340" fill="#e6e5dc" opacity=".16" stroke="#fff" strokeWidth="8"/><rect x="80" y="750" width="560" height="45" fill="#8c765f"/><rect x="110" y="795" width="28" height="150" fill="#6d645b"/><rect x="580" y="795" width="28" height="150" fill="#6d645b"/></>:null}
   <rect y="930" width="720" height="350" fill="url(#bgFloor)"/><path d="M0 930H720" stroke={c.accent} strokeWidth="8" opacity=".8"/>
   <path d="M0 1080H720M0 1180H720" stroke="#fff" strokeWidth="2" opacity=".08"/>
   <rect x="18" y="18" width="684" height="894" rx="18" fill="none" stroke="#fff" strokeWidth="3" opacity=".12"/>
   <rect x="0" y="0" width="720" height="1280" fill={c.night?'#06101e':'#fff'} opacity={c.night?.22:.04}/>
  </svg>
 </AbsoluteFill>;
};

export const SceneTransition: React.FC<{kind?: TransitionKind; children: React.ReactNode}> = ({kind = 'paper', children}) => {
 const f=useCurrentFrame();
 const opacity=interpolate(f,[0,9],[0,1],clamp);
 const shift=interpolate(f,[0,12],[kind==='whip'?110:24,0],clamp);
 const scale=interpolate(f,[0,12],[kind==='zoom'?1.16:1.035,1],clamp);
 const clip=kind==='paper'? `inset(0 ${100-interpolate(f,[0,14],[0,100],clamp)}% 0 0 round 0px)`:'inset(0 0 0 0)';
 return <AbsoluteFill style={{opacity,transform:`translateX(${shift}px) scale(${scale})`,clipPath:clip,willChange:'transform, clip-path'}}>{children}</AbsoluteFill>;
};
