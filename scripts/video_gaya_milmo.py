import os, math, subprocess, shutil
from PIL import Image, ImageDraw, ImageFont

W,H,FPS=720,1280,30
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
    if os.path.isfile("vo.mp3") and os.path.getsize("vo.mp3"): return
    if not os.path.isfile("narasi.txt"): raise SystemExit("narasi.txt tidak ditemukan.")
    edge=shutil.which("edge-tts")
    if edge:
        try:
            subprocess.run([edge,"--voice","id-ID-ArdiNeural","--file","narasi.txt","--write-media","vo.mp3"],check=True,timeout=120)
            if os.path.isfile("vo.mp3") and os.path.getsize("vo.mp3"): return
        except Exception as e: print("Edge TTS gagal:",e)
    espeak=shutil.which("espeak-ng") or shutil.which("espeak")
    if espeak:
        subprocess.run([espeak,"-v","id","-s","145","-p","38","-f","narasi.txt","-w","voice.wav"],check=True)
        subprocess.run(["ffmpeg","-y","-i","voice.wav","-codec:a","libmp3lame","-qscale:a","3","vo.mp3"],check=True)
        os.remove("voice.wav")
        return
    raise SystemExit("TTS gagal. Pasang edge-tts atau espeak-ng.")

def background(t):
    im=Image.new("RGB",(W,H)); p=im.load()
    for y in range(H):
        q=y/H
        c=tuple(int(NAVY[k]*(1-q)+BLUE[k]*q) for k in range(3))
        for x in range(W): p[x,y]=c
    d=ImageDraw.Draw(im,"RGBA")
    # Neon studio frame and wall panels
    d.rectangle((0,0,W,14),fill=(0,0,0,90))
    d.line((0,390,W,390),fill=(239,72,220,210),width=5)
    d.line((0,397,W,397),fill=(60,220,255,100),width=2)
    for x in range(28,710,92):
        d.polygon([(x,245),(x+26,230),(x+52,245),(x+52,275),(x+26,290),(x,275)],outline=(120,150,255,80),width=3)
    # shelf
    d.rectangle((20,440,255,456),fill=(20,17,50,255))
    for x,col in [(38,(65,210,160,255)),(92,(236,208,70,255)),(150,(95,150,245,255))]:
        d.rounded_rectangle((x,395,x+35,440),radius=7,fill=col)
    d.ellipse((184,385,225,430),fill=(80,190,150,255))
    # window
    d.rounded_rectangle((560,430,690,610),radius=8,fill=(10,15,45,255),outline=(190,190,255,220),width=5)
    d.line((625,435,625,605),fill=(190,190,255,180),width=3)
    d.line((565,520,685,520),fill=(190,190,255,180),width=3)
    return im

def draw_character(d,t,expression="talk"):
    bob=int(5*math.sin(t*4)); cx,cy=360,710+bob
    # body and neck
    d.rounded_rectangle((cx-105,cy+95,cx+105,cy+350),radius=34,fill=(24,104,205),outline=(8,8,20),width=7)
    d.text((cx-57,cy+195),"MILMO",font=font( thirty:=30,True),fill=WHITE,stroke_width=1,stroke_fill=(10,20,60))
    d.rectangle((cx-28,cy+65,cx+28,cy+120),fill=(245,215,190))
    # arms, simple animated gestures
    swing=math.sin(t*3)*22
    d.line((cx-82,cy+135,cx-145,cy+195+swing),fill=(250,225,205),width=24)
    d.line((cx+82,cy+135,cx+145,cy+190-swing),fill=(250,225,205),width=24)
    d.ellipse((cx-158,cy+180+swing,cx-132,cy+208+swing),fill=(250,225,205))
    d.ellipse((cx+132,cy+176-swing,cx+158,cy+204-swing),fill=(250,225,205))
    # head
    d.ellipse((cx-112,cy-115,cx+112,cy+112),fill=(255,247,232),outline=(8,8,20),width=7)
    # spiky brown hair
    for x,top in [(-92,-105),(-68,-145),(-34,-157),(0,-148),(34,-158),(68,-142),(94,-105)]:
        d.polygon([(cx+x-22,cy-70),(cx+x,cy+top),(cx+x+23,cy-70)],fill=(115,58,28),outline=(25,13,18))
    # eyebrows and eyes
    d.line((cx-65,cy-25,cx-25,cy-20),fill=(20,20,25),width=7)
    d.line((cx+25,cy-20,cx+65,cy-25),fill=(20,20,25),width=7)
    d.line((cx-53,cy-2,cx-28,cy-2),fill=(10,10,15),width=8)
    d.line((cx+28,cy-2,cx+53,cy-2),fill=(10,10,15),width=8)
    if expression=="happy":
        d.arc((cx-35,cy+18,cx+35,cy+75),0,180,fill=(90,20,30),width=8)
        d.ellipse((cx-76,cy+28,cx-45,cy+45),fill=(255,145,155))
        d.ellipse((cx+45,cy+28,cx+76,cy+45),fill=(255,145,155))
    elif expression=="surprised":
        d.ellipse((cx-17,cy+30,cx+17,cy+76),fill=(50,15,25))
    else:
        mouth=10+int(13*abs(math.sin(t*9)))
        d.ellipse((cx-17,cy+32,cx+17,cy+32+mouth),fill=(60,12,24))

def overlay_card(im,idx,progress):
    path=f"assets/scene_{idx+1:02d}.png"
    if not os.path.isfile(path): return im
    try:
        card=Image.open(path).convert("RGB")
        card.thumbnail((520,570))
        x=(W-card.width)//2; y=390-int(12*math.sin(progress*math.pi))
        shadow=Image.new("RGBA",(card.width+24,card.height+24),(0,0,0,0))
        sd=ImageDraw.Draw(shadow); sd.rounded_rectangle((0,0,card.width+23,card.height+23),radius=22,fill=(0,0,0,150))
        im.paste(shadow,(x-12,y-12),shadow)
        im.paste(card,(x,y))
    except Exception as e: print("Gagal memuat",path,e)
    return im

def make_frame(caption,t,idx,total,scene_count):
    im=background(t); d=ImageDraw.Draw(im)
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
    draw_character(d,t,"happy" if idx%5==4 else "talk")
    im=overlay_card(im,idx,(t*FPS)%FPS/FPS)
    d=ImageDraw.Draw(im)
    # Caption panel, alternating yellow/white emphasis
    lines=wrap(d,caption,font(47,True),W-70)
    if len(lines)>3: lines=lines[:3]
    block_h=len(lines)*59+30; top=1120-block_h
    d.rounded_rectangle((24,top,W-24,1135),radius=18,fill=(5,7,22),outline=(100,85,220),width=3)
    for j,line in enumerate(lines):
        color=YELLOW if (idx+j)%2 else WHITE
        box=d.textbbox((0,0),line,font=font(47,True)); x=(W-(box[2]-box[0]))//2
        y=top+12+j*59
        d.text((x,y),line,font=font(47,True),fill=color,stroke_width=4,stroke_fill=(0,0,0))
    # progress bar and watermark
    d.rectangle((0,H-12,W,H),fill=(8,8,20))
    d.rectangle((0,H-12,int(W*(idx+1)/max(1,scene_count)),H),fill=YELLOW)
    watermark=os.environ.get("WATERMARK","OTAK DUIT")\n    d.text((W-205,28),watermark,font=font(20,True),fill=(255,255,255,210))
    return im

def main():
    if not os.path.isfile("brief.txt"): raise SystemExit("brief.txt tidak ditemukan.")
    with open("brief.txt",encoding="utf-8") as f: scenes=[x.strip() for x in f if x.strip()]
    if not scenes: raise SystemExit("brief.txt kosong.")
    voice()
    q=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","default=nw=1:nk=1","vo.mp3"],capture_output=True,text=True,check=True)
    duration=float(q.stdout.strip())
    total=max(1,round(duration*FPS))
    folder="frames_milmo"; shutil.rmtree(folder,ignore_errors=True); os.makedirs(folder)
    try:
        idx=0
        for s,caption in enumerate(scenes):
            start=round(s*total/len(scenes)); end=round((s+1)*total/len(scenes))
            for n in range(start,end):
                make_frame(caption,n/FPS,n+1,total,len(scenes)).save(f"{folder}/f{idx:06d}.jpg",quality=92); idx+=1
        subprocess.run(["ffmpeg","-y","-framerate",str(FPS),"-i",f"{folder}/f%06d.jpg","-i","vo.mp3","-c:v","libx264","-preset","veryfast","-crf","21","-pix_fmt","yuv420p","-c:a","aac","-shortest","-movflags","+faststart","video_gaya_milmo.mp4"],check=True)
        subprocess.run(["ffprobe","-v","error","-show_entries","format=duration:stream=width,height","video_gaya_milmo.mp4"],check=True)
        print("MP4 berhasil dibuat:",os.path.abspath("video_gaya_milmo.mp4"))
    finally: shutil.rmtree(folder,ignore_errors=True)

if __name__=="__main__": main()
