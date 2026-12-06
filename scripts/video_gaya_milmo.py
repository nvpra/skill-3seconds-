import os, math, subprocess, shutil
from PIL import Image, ImageDraw, ImageFont

W,H,FPS=720,1280,30
AUDIO_LEVELS=[]
CAMERA_CUTS=[]
BASE=os.path.expanduser("~/storage/downloads")
if os.path.isdir(BASE): os.chdir(BASE)

NAVY=(10,12,39); BLUE=(25,31,100); PURPLE=(73,34,145)
YELLOW=(239,255,55); WHITE=(250,250,255); CYAN=(54,224,255)

def font(size,bold=False):
    names=(["/data/data/com.termux/files/usr/share/fonts/DejaVuSans-Bold.ttf","/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"] if bold else
           ["/data/data/com.termux/files/usr/share/fonts/DejaVuSans.ttf","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"])
    for p in names:
        if os.path.isfile(p): return ImageFont.truetype(p,size)
    return ImageFont.load_default()

def wrap(draw,text,f,maxw):
    lines=[]; line=""
    for word in text.split():
        candidate=(line+" "+word).strip()
        if draw.textbbox((0,0),candidate,font=f)[2] <= maxw: line=candidate
        else:
            if line: lines.append(line)
            line=word
    if line: lines.append(line)
    return lines

def voice():
    # Pertahankan audio manual; buat TTS hanya bila vo.mp3 belum tersedia.
    if os.path.isfile("vo.mp3") and os.path.getsize("vo.mp3"): return
    if not os.path.isfile("narasi.txt"): raise SystemExit("narasi.txt tidak ditemukan.")
    edge=shutil.which("edge-tts")
    if edge:
        try:
            subprocess.run([edge,"--voice","id-ID-ArdiNeural","--rate=-5%","--pitch=-2Hz","--volume=+0%","--file","narasi.txt","--write-media","vo.mp3"],check=True,timeout=180)
            if os.path.isfile("vo.mp3") and os.path.getsize("vo.mp3"): return
        except Exception as e: print("Edge TTS gagal:",e)
    espeak=shutil.which("espeak-ng") or shutil.which("espeak")
    if espeak:
        subprocess.run([espeak,"-v","id","-s","140","-p","38","-a","165","-f","narasi.txt","-w","voice.wav"],check=True)
        subprocess.run(["ffmpeg","-y","-i","voice.wav","-codec:a","libmp3lame","-b:a","192k","vo.mp3"],check=True)
        os.remove("voice.wav")
        return
    raise SystemExit("TTS gagal. Pasang edge-tts atau espeak-ng.")

def prepare_audio():
    # Samakan loudness dan durasi akhir sesuai target produksi bila diminta.
    q=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","default=nw=1:nk=1","vo.mp3"],capture_output=True,text=True,check=True)
    duration=float(q.stdout.strip())
    if duration<=0: raise SystemExit("Audio narasi kosong atau durasinya tidak valid.")
    fade_out=max(0.0,duration-0.8)
    af=("highpass=f=75,lowpass=f=10500,"
        "acompressor=threshold=-18dB:ratio=2.2:attack=15:release=220,"
        "loudnorm=I=-16:TP=-1.5:LRA=11,"
        "afade=t=in:st=0:d=0.25,"
        f"afade=t=out:st={fade_out:.3f}:d=0.8,"
        "alimiter=limit=0.95")
    subprocess.run(["ffmpeg","-y","-i","vo.mp3","-af",af,"-ar","48000","-b:a","192k","vo_final.mp3"],check=True)
    target=os.environ.get("TARGET_DURATION")
    if target:
        target=float(target)
        if target<=0: raise SystemExit("TARGET_DURATION harus lebih dari nol.")
        subprocess.run(["ffmpeg","-y","-i","vo_final.mp3","-af","apad","-t",str(target),"-ar","48000","-b:a","192k","vo_target.mp3"],check=True)
        os.replace("vo_target.mp3","vo_final.mp3")
        return target
    return duration


def analyze_audio(path,fps,duration):
    # Analisis amplitudo per frame untuk sinkronisasi mulut dan jeda kamera.
    raw=subprocess.run(["ffmpeg","-v","error","-i",path,"-ac","1","-ar","8000","-f","s16le","-"],capture_output=True,check=True).stdout
    import array
    samples=array.array("h"); samples.frombytes(raw)
    if not samples: raise SystemExit("Audio tidak dapat dianalisis.")
    hop=max(1,8000//fps); levels=[]
    for start in range(0,len(samples),hop):
        chunk=samples[start:start+hop]
        if not chunk: break
        rms=math.sqrt(sum(v*v for v in chunk)/len(chunk))/32768.0
        levels.append(rms)
    ordered=sorted(levels)
    reference=ordered[min(len(ordered)-1,int(len(ordered)*0.90))]
    reference=max(reference,0.008)
    levels=[max(0.0,min(1.0,(v/reference-0.07)/0.62)) for v in levels]
    # Cari jeda suara yang cukup panjang; kamera berpindah saat jeda frasa.
    cuts=[]; quiet_start=None; last_cut=-3*fps
    for i,v in enumerate(levels):
        if v<0.10:
            if quiet_start is None: quiet_start=i
        else:
            if quiet_start is not None and i-quiet_start>=5 and i-last_cut>=int(2.5*fps):
                cut=i/fps
                if 0.5<cut<duration-0.5:
                    cuts.append(cut); last_cut=i
            quiet_start=None
    # Jika TTS nyaris tanpa jeda, gunakan interval teratur agar sudut tetap bervariasi.
    if not cuts:
        cuts=[t for t in (4,8,12,16,20,24,28,32,36,40,44,48,52,56) if t<duration-0.5]
    return levels,cuts

def audio_level_at(t):
    if not AUDIO_LEVELS: return 0.35
    i=max(0,min(len(AUDIO_LEVELS)-1,int(t*FPS)))
    return AUDIO_LEVELS[i]

def camera_view_at(t):
    import bisect
    shot=bisect.bisect_right(CAMERA_CUTS,t)
    return (0,-1,1)[shot%3]  # depan, serong kiri, serong kanan

def background(t):
    # Studio OTAK DUIT: ruang 2D berlapis dengan lampu bergerak dan properti.
    strip=Image.new("RGB",(1,H)); pix=strip.load()
    for y in range(H):
        q=y/H
        pix[0,y]=tuple(int(NAVY[k]*(1-q)+BLUE[k]*q) for k in range(3))
    im=strip.resize((W,H)); d=ImageDraw.Draw(im,"RGBA")
    pulse=int(18+10*(0.5+0.5*math.sin(t*1.7)))
    # ceiling and side wall panels
    d.rectangle((0,0,W,170),fill=(5,7,25,170))
    d.polygon([(0,0),(245,0),(80,390),(0,390)],fill=(33,42,105,95))
    d.polygon([(720,0),(490,0),(640,390),(720,390)],fill=(85,35,125,80))
    # ceiling neon strips with gentle pulse
    d.line((45,72,675,72),fill=(80,220,255,pulse+90),width=5)
    d.line((75,88,645,88),fill=(225,75,220,pulse+80),width=2)
    # acoustic wall panels
    for x in range(28,710,92):
        d.rounded_rectangle((x,210,x+54,340),radius=8,fill=(8,12,46,145),outline=(125,145,255,90),width=3)
        d.line((x+12,230,x+12,320),fill=(85,100,190,70),width=3)
        d.line((x+27,230,x+27,320),fill=(85,100,190,70),width=3)
    # center neon brand sign
    d.rounded_rectangle((245,120,475,195),radius=16,fill=(5,8,28,190),outline=(239,255,55,210),width=3)
    d.text((275,140),"OTAK DUIT",font=font(31,True),fill=(239,255,55,255),stroke_width=1,stroke_fill=(20,20,20,255))
    # back wall glowing horizon
    d.line((0,390,W,390),fill=(239,72,220,210),width=5)
    d.line((0,398,W,398),fill=(60,220,255,140),width=2)
    # left shelf and books
    d.rounded_rectangle((18,440,250,458),radius=5,fill=(17,15,48,255),outline=(100,115,190,180),width=2)
    for x,col,h in [(35,(65,210,160,255),48),(76,(236,208,70,255),62),(119,(95,150,245,255),42),(162,(230,105,165,255),56)]:
        d.rounded_rectangle((x,458-h,x+28,440),radius=4,fill=col)
    d.ellipse((195,408,231,444),fill=(80,190,150,255))
    d.line((213,438,213,405),fill=(45,145,95,255),width=5)
    # right studio window, skyline and crossbars
    d.rounded_rectangle((550,420,700,620),radius=10,fill=(9,15,48,255),outline=(150,180,255,230),width=5)
    for x in [570,600,635,666]:
        h=40+int(35*abs(math.sin(x)))
        d.rectangle((x,580-h,x+18,580),fill=(50,75,140,170))
    d.line((625,425,625,615),fill=(190,205,255,180),width=3)
    d.line((555,520,695,520),fill=(190,205,255,180),width=3)
    # small plant in front of window
    d.rectangle((670,605,699,632),fill=(120,70,48,255))
    d.ellipse((655,570,683,615),fill=(50,170,110,230))
    d.ellipse((679,555,706,608),fill=(55,190,125,230))
    # floor reflection and ambient floating specks
    d.rectangle((0,635,W,650),fill=(20,22,65,130))
    for i in range(9):
        x=(i*91+int(t*13))%W; y=180+(i*47)%430
        d.ellipse((x,y,x+4,y+4),fill=(120,210,255,75))
    return im

def draw_character(d,t,expression="talk",view=0,mouth_open=0.35):
    # Presenter OTAK DUIT: bentuk dan kostum konsisten di semua scene.
    bob=int(5*math.sin(t*3.2)); cx,cy=360,710+bob
    sway=math.sin(t*2.4)*9
    skin=(250,224,202); hair=(105,53,29); shirt=(22,30,48); yellow=(239,255,55)
    # torso / hoodie
    d.rounded_rectangle((cx-112,cy+92,cx+112,cy+360),radius=38,fill=shirt,outline=(8,8,20),width=7)
    d.line((cx,cy+118,cx,cy+330),fill=(85,95,120),width=3)
    d.text((cx-73,cy+208),"OTAK DUIT",font=font(25,True),fill=yellow,stroke_width=1,stroke_fill=(0,0,0))
    # neck
    d.rounded_rectangle((cx-28,cy+66,cx+28,cy+130),radius=12,fill=skin)
    # animated arms / hands: gesture changes with expression
    if expression=="thinking":
        d.line((cx-84,cy+140,cx-142,cy+206+sway),fill=skin,width=25)
        d.line((cx+84,cy+140,cx+54,cy+68),fill=skin,width=25)
        d.ellipse((cx+37,cy+48,cx+70,cy+82),fill=skin)
        d.line((cx+52,cy+73,cx+79,cy+42),fill=skin,width=13)
    elif expression=="surprised":
        d.line((cx-84,cy+140,cx-145,cy+115-sway),fill=skin,width=25)
        d.line((cx+84,cy+140,cx+145,cy+115+sway),fill=skin,width=25)
        d.ellipse((cx-160,cy+97-sway,cx-132,cy+127-sway),fill=skin)
        d.ellipse((cx+132,cy+97+sway,cx+160,cy+127+sway),fill=skin)
    else:
        lift=22 if expression=="happy" else 0
        d.line((cx-84,cy+140,cx-145,cy+198+sway-lift),fill=skin,width=25)
        d.line((cx+84,cy+140,cx+145,cy+190-sway-lift),fill=skin,width=25)
        d.ellipse((cx-160,cy+184+sway-lift,cx-132,cy+212+sway-lift),fill=skin)
        d.ellipse((cx+132,cy+176-sway-lift,cx+160,cy+204-sway-lift),fill=skin)
    # Kepala 3/4: kamera depan, serong kiri, dan serong kanan.
    face_cx=cx+view*10
    head_w=112-abs(view)*8
    d.ellipse((face_cx-head_w,cy-115,face_cx+head_w,cy+112),fill=(255,247,232),outline=(8,8,20),width=7)
    for x,top in [(-92,-105),(-68,-145),(-34,-157),(0,-148),(34,-158),(68,-142),(94,-105)]:
        d.polygon([(face_cx+x-22,cy-70),(face_cx+x,cy+top),(face_cx+x+23,cy-70)],fill=hair,outline=(25,13,18))
    # Hidung dan telinga memberi petunjuk arah pandang 3/4.
    if view:
        near=1 if view>0 else -1
        ear_a=face_cx+near*(head_w-8)-7
        ear_b=face_cx+near*(head_w+8)+7
        d.ellipse((min(ear_a,ear_b),cy-8,max(ear_a,ear_b),cy+35),fill=skin,outline=(8,8,20),width=3)
        d.line((face_cx+view*8,cy+8,face_cx+view*17,cy+35,face_cx+view*8,cy+39),fill=(180,120,105),width=4)
    else:
        d.line((face_cx,cy+3,face_cx-4,cy+31,face_cx+5,cy+34),fill=(180,120,105),width=3)
    # Alis dan mata menyesuaikan perspektif; mata jauh dibuat lebih sempit.
    if expression=="sad":
        d.line((face_cx-67,cy-30,face_cx-28,cy-42),fill=(35,22,18),width=8)
        d.line((face_cx+28,cy-42,face_cx+67,cy-30),fill=(35,22,18),width=8)
    elif expression=="surprised":
        d.arc((face_cx-68,cy-44,face_cx-20,cy-4),180,350,fill=(35,22,18),width=7)
        d.arc((face_cx+20,cy-44,face_cx+68,cy-4),190,360,fill=(35,22,18),width=7)
    else:
        d.line((face_cx-65,cy-27,face_cx-25,cy-23),fill=(35,22,18),width=7)
        d.line((face_cx+25,cy-23,face_cx+65,cy-27),fill=(35,22,18),width=7)
    blink=(int(t*2.1)%7==0 and (t*2.1)%1<0.12)
    far_scale=0.62 if view else 1.0
    if blink:
        d.line((face_cx-55,cy+1,face_cx-27,cy+1),fill=(20,20,25),width=7)
        d.line((face_cx+27,cy+1,face_cx+55,cy+1),fill=(20,20,25),width=7)
    else:
        left_w=22*(far_scale if view>0 else 1.0)
        right_w=22*(far_scale if view<0 else 1.0)
        d.ellipse((face_cx-40-left_w/2,cy-7,face_cx-40+left_w/2,cy+13),fill=(20,20,25))
        d.ellipse((face_cx+40-right_w/2,cy-7,face_cx+40+right_w/2,cy+13),fill=(20,20,25))
        d.ellipse((face_cx-45,cy-4,face_cx-39,cy+2),fill=WHITE)
        d.ellipse((face_cx+35,cy-4,face_cx+41,cy+2),fill=WHITE)
    # Bukaan mulut mengikuti amplitudo audio pada setiap frame.
    opening=5+int(25*max(0.0,min(1.0,mouth_open)))
    d.ellipse((face_cx-17,cy+43,face_cx+17,cy+43+opening),fill=(75,12,25))
    if mouth_open>0.58:
        d.arc((face_cx-12,cy+49,face_cx+12,cy+43+opening-2),0,180,fill=(255,130,140),width=3)

def overlay_card(im,idx,progress):
    # Ilustrasi edukasi vektor unik untuk setiap adegan.
    path=f"assets/scene_{idx+1:02d}.png"
    try:
        if os.path.isfile(path):
            card=Image.open(path).convert("RGB"); card.thumbnail((360,300))
        else:
            card=Image.new("RGB",(500,430),(13,20,65)); d=ImageDraw.Draw(card,"RGBA")
            d.rounded_rectangle((4,4,496,426),radius=28,fill=(13,20,65,245),outline=(100,210,255,230),width=4)
            d.ellipse((385,25,455,95),fill=(239,255,55,240)); d.rectangle((25,320,475,385),fill=(29,45,105,255))
            d.line((25,320,475,320),fill=(90,210,255,230),width=4); scene=idx%8
            if scene==0:
                d.polygon([(35,320),(155,165),(260,320)],fill=(65,110,175,255)); d.polygon([(175,320),(330,125),(470,320)],fill=(90,75,160,255)); d.line((65,320,130,275,190,280,255,220,315,235,390,165),fill=(239,255,55,255),width=12)
            elif scene==1:
                for x,col,h in [(90,(65,190,255,255),125),(205,(239,255,55,255),175),(320,(175,110,255,255),95)]: d.rounded_rectangle((x,320-h,x+75,320),radius=14,fill=col)
                d.text((125,90),"JALANMU SENDIRI",font=font(27,True),fill="white")
            elif scene==2:
                d.ellipse((135,75,365,305),outline=(239,255,55,255),width=13); d.line((250,190,250,115),fill="white",width=9); d.line((250,190,315,225),fill="white",width=9); d.ellipse((237,177,263,203),fill=(239,255,55,255))
            elif scene==3:
                d.rounded_rectangle((150,205,345,320),radius=24,fill=(185,110,65,255)); d.arc((310,220,385,300),270,90,fill=(239,255,55,255),width=12); d.ellipse((215,140,285,205),fill=(150,230,255,170)); d.text((135,85),"HAL SEDERHANA",font=font(30,True),fill="white")
            elif scene==4:
                d.line((90,320,170,245,235,280,315,170,405,210),fill=(239,255,55,255),width=13); d.rounded_rectangle((125,285,375,330),radius=18,fill=(160,105,75,255)); d.text((155,115),"BOLEH REHAT",font=font(30,True),fill="white")
            elif scene==5:
                for y in [210,245,280,315]: d.arc((50,y-35,450,y+35),0,180,fill=(80,220,255,230),width=8)
                d.ellipse((205,95,295,185),fill=(239,255,55,255)); d.text((190,130),"TENANG",font=font(25,True),fill=(20,30,70,255))
            elif scene==6:
                for x,y,r,col in [(155,150,42,(255,190,170,255)),(250,115,48,(255,220,180,255)),(345,150,42,(180,220,255,255))]:
                    d.ellipse((x-r,y-r,x+r,y+r),fill=col,outline="white",width=4); d.rounded_rectangle((x-48,y+42,x+48,y+180),radius=30,fill=(95,135,220,255))
                d.arc((155,130,345,315),0,180,fill=(239,255,55,255),width=12)
            else:
                d.ellipse((165,70,335,240),outline=(239,255,55,255),width=13); d.arc((205,125,295,205),5,175,fill="white",width=9); d.ellipse((205,115,225,135),fill="white"); d.ellipse((275,115,295,135),fill="white")
                for x,y in [(90,100),(390,115),(115,260),(390,270)]: d.line((x-15,y,x+15,y),fill=(100,220,255,255),width=5); d.line((x,y-15,x,y+15),fill=(100,220,255,255),width=5)
        x=(W-card.width)//2; y=190-int(8*math.sin(progress*math.pi))
        shadow=Image.new("RGBA",(card.width+24,card.height+24),(0,0,0,0)); sd=ImageDraw.Draw(shadow); sd.rounded_rectangle((0,0,card.width+23,card.height+23),radius=24,fill=(0,0,0,155))
        im.paste(shadow,(x-12,y-12),shadow); im.paste(card,(x,y))
    except Exception as e: print("Gagal membuat ilustrasi scene",idx+1,e)
    return im

def draw_subtitle(im,caption,phase,scene_id):
    # Subtitle responsif: muncul bertahap, kata kunci diberi aksen kuning.
    d=ImageDraw.Draw(im)
    words=caption.split()
    if not words: return im
    reveal_ratio=max(0.18,min(1.0,phase/0.22))
    visible=max(1,min(len(words),math.ceil(len(words)*reveal_ratio)))
    shown=words[:visible]
    size=46
    while size>32:
        f=font(size,True); lines=[]; current=[]; width=0
        for word in shown:
            ww=d.textbbox((0,0),word,font=f)[2]
            extra=ww+(12 if current else 0)
            if current and width+extra>W-90:
                lines.append(current); current=[word]; width=ww
            else:
                current.append(word); width+=extra
        if current: lines.append(current)
        if len(lines)<=3: break
        size-=2
    f=font(size,True)
    line_h=size+17
    panel_h=len(lines)*line_h+34
    top=1128-panel_h
    rise=int(18*(1-min(1,phase/0.16)))
    top+=rise
    d.rounded_rectangle((22,top,W-22,top+panel_h),radius=20,fill=(5,7,22),outline=(105,105,230),width=3)
    keywords={"uang","bahagia","gaji","utang","hemat","waktu","keluarga","istirahat","stres","tenang","pilihan","hidup","kaya"}
    for li,line in enumerate(lines):
        widths=[d.textbbox((0,0),w,font=f)[2] for w in line]
        total_w=sum(widths)+12*(len(line)-1)
        x=(W-total_w)//2
        y=top+14+li*line_h
        for word,ww in zip(line,widths):
            clean=word.strip(".,!?;:()[]{}\"'").lower()
            color=YELLOW if clean in keywords or ((scene_id+li)%5==0 and word==line[-1]) else WHITE
            d.text((x+2,y+3),word,font=f,fill=(0,0,0),stroke_width=3,stroke_fill=(0,0,0))
            d.text((x,y),word,font=f,fill=color,stroke_width=2,stroke_fill=(0,0,0))
            x+=ww+12
    return im


def make_frame(caption,t,idx,total,scene_count,scene_id=None):
    if scene_id is None: scene_id=idx
    im=background(t)
    # Ilustrasi berada di area atas dan digambar sebelum presenter.
    # Ukuran maksimal 360x300; area ini berakhir sebelum kepala presenter.
    im=overlay_card(im,scene_id,(t*FPS)%FPS/FPS)
    d=ImageDraw.Draw(im)
    # monitor and desk studio
    d.rounded_rectangle((22,795,220,945),radius=12,fill=(8,10,22),outline=(210,220,255),width=5)
    d.rectangle((38,812,204,927),fill=(228,232,244))
    for y in range(833,910,22): d.line((53,y,186,y),fill=(135,145,165),width=4)
    d.rectangle((0,1000,W,1060),fill=(170,105,65))
    d.polygon([(0,1060),(W,1060),(W,1100),(0,1100)],fill=(100,57,45))
    # microphone
    d.line((590,890,590,1000),fill=(10,10,20),width=13)
    d.ellipse((562,850,618,925),fill=(35,37,48),outline=(200,205,225),width=4)
    # keyboard
    d.rounded_rectangle((275,1012,460,1044),radius=7,fill=(24,25,35),outline=(220,220,230),width=2)
    draw_character(d,t,["talk","serious","thinking","surprised","happy","sad"][scene_id%6],camera_view_at(t),audio_level_at(t))
    d=ImageDraw.Draw(im)
    # Subtitle scene-timed: progressive reveal, keyword highlight, safe-area layout.
    scene_duration=max(0.5,(total/FPS)/max(1,scene_count))
    phase=(t % scene_duration)/scene_duration
    im=draw_subtitle(im,caption,phase,scene_id)
    d=ImageDraw.Draw(im)
    # progress bar and watermark
    d.rectangle((0,H-12,W,H),fill=(8,8,20))
    d.rectangle((0,H-12,int(W*(idx+1)/max(1,scene_count)),H),fill=YELLOW)
    # Identitas brand OTAK DUIT: badge kontras, ikon otak sederhana, dan tagline.
    watermark=os.environ.get("WATERMARK","OTAK DUIT")
    badge_w=230
    bx,by=W-badge_w-22,24
    d.rounded_rectangle((bx,by,bx+badge_w,by+72),radius=18,fill=(5,8,27,220),outline=(239,255,55,235),width=3)
    # Ikon otak geometris kuning agar tetap terbaca pada layar kecil.
    d.ellipse((bx+12,by+13,bx+56,by+57),fill=(239,255,55,255))
    d.arc((bx+19,by+19,bx+37,by+47),185,355,fill=(15,20,55,255),width=3)
    d.arc((bx+30,by+19,bx+49,by+47),185,355,fill=(15,20,55,255),width=3)
    d.line((bx+34,by+20,bx+34,by+49),fill=(15,20,55,255),width=3)
    d.text((bx+65,by+8),watermark,font=font(19,True),fill=(239,255,55,255),stroke_width=1,stroke_fill=(0,0,0))
    d.text((bx+66,by+39),"CERDAS MENGELOLA UANG",font=font(9,True),fill=(250,250,255,240))
    # Kamera dinamis: zoom halus dan pan bergantian, tetap menjaga kanvas 9:16.
    zoom=1.0+0.075*(0.5-0.5*math.cos(2*math.pi*phase))
    sw,sh=int(W*zoom),int(H*zoom)
    enlarged=im.resize((sw,sh),Image.Resampling.LANCZOS)
    max_x,max_y=sw-W,sh-H
    pattern=scene_id%4
    if pattern==0:
        ox=int(max_x*phase); oy=int(max_y*0.35)
    elif pattern==1:
        ox=int(max_x*(1-phase)); oy=int(max_y*0.55)
    elif pattern==2:
        ox=int(max_x*0.5); oy=int(max_y*phase)
    else:
        ox=int(max_x*(0.5+0.5*math.sin(phase*math.pi))); oy=int(max_y*0.5)
    im=enlarged.crop((ox,oy,ox+W,oy+H))
    # Fade singkat di awal dan akhir tiap adegan sebagai transisi lembut.
    edge=min(phase,1-phase)
    fade=max(0.0,min(1.0,edge/0.10))
    if fade<1:
        veil=Image.new("RGB",(W,H),(4,5,18))
        im=Image.blend(veil,im,fade)
    return im

def main():
    if not os.path.isfile("brief.txt"): raise SystemExit("brief.txt tidak ditemukan.")
    with open("brief.txt",encoding="utf-8") as f: scenes=[x.strip() for x in f if x.strip()]
    if not scenes: raise SystemExit("brief.txt kosong.")
    voice()
    duration=prepare_audio()
    global AUDIO_LEVELS,CAMERA_CUTS
    AUDIO_LEVELS,CAMERA_CUTS=analyze_audio("vo_final.mp3",FPS,duration)
    print("Audio sync:",len(AUDIO_LEVELS),"frame levels; camera cuts:",CAMERA_CUTS)
    total=max(1,round(duration*FPS))
    folder="frames_milmo"; shutil.rmtree(folder,ignore_errors=True); os.makedirs(folder)
    try:
        idx=0
        for s,caption in enumerate(scenes):
            start=round(s*total/len(scenes)); end=round((s+1)*total/len(scenes))
            for n in range(start,end):
                make_frame(caption,n/FPS,n+1,total,len(scenes),s).save(f"{folder}/f{idx:06d}.jpg",quality=92); idx+=1
        subprocess.run(["ffmpeg","-y","-framerate",str(FPS),"-i",f"{folder}/f%06d.jpg","-i","vo_final.mp3","-c:v","libx264","-preset","veryfast","-crf","21","-pix_fmt","yuv420p","-c:a","aac","-shortest","-movflags","+faststart","video_gaya_milmo.mp4"],check=True)
        subprocess.run(["ffprobe","-v","error","-show_entries","format=duration:stream=width,height","video_gaya_milmo.mp4"],check=True)
        print("MP4 berhasil dibuat:",os.path.abspath("video_gaya_milmo.mp4"))
    finally: shutil.rmtree(folder,ignore_errors=True)

if __name__=="__main__": main()
