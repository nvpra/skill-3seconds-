import os, math, subprocess, shutil
from PIL import Image, ImageDraw, ImageFont

W,H,FPS=720,1280,24
BASE=os.path.expanduser("~/storage/downloads")
if os.path.isdir(BASE): os.chdir(BASE)

def get_font(size,bold=False):
    paths=["/data/data/com.termux/files/usr/share/fonts/DejaVuSans-Bold.ttf" if bold else "/data/data/com.termux/files/usr/share/fonts/DejaVuSans.ttf",
           "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
    for p in paths:
        if os.path.isfile(p): return ImageFont.truetype(p,size)
    return ImageFont.load_default()

def wrap(draw,text,font,maxw):
    out=[]; line=""
    for word in text.split():
        test=(line+" "+word).strip()
        if draw.textbbox((0,0),test,font=font)[2] <= maxw: line=test
        else:
            if line: out.append(line)
            line=word
    if line: out.append(line)
    return out

def make_voice():
    if os.path.isfile("vo.mp3") and os.path.getsize("vo.mp3") > 0: return
    if not os.path.isfile("narasi.txt"):
        raise SystemExit("narasi.txt tidak ditemukan. AI harus menulis naskah narasi terlebih dahulu.")
    if os.path.exists("vo.mp3"): os.remove("vo.mp3")

    edge = shutil.which("edge-tts")
    if edge:
        print("Mencoba Edge TTS suara pria Indonesia ArdiNeural...")
        try:
            subprocess.run([edge,"--voice","id-ID-ArdiNeural","--file","narasi.txt","--write-media","vo.mp3"],check=True,timeout=90)
            if os.path.isfile("vo.mp3") and os.path.getsize("vo.mp3") > 0:
                print("Suara berhasil dibuat dengan Edge TTS.")
                return
        except (subprocess.SubprocessError, OSError) as exc:
            print("Edge TTS gagal:", exc)
        if os.path.exists("vo.mp3"): os.remove("vo.mp3")

    voice = shutil.which("espeak-ng") or shutil.which("espeak")
    if voice:
        print("Memakai suara cadangan eSpeak bahasa Indonesia...")
        wav = "vo_fallback.wav"
        try:
            subprocess.run([voice,"-v","id","-s","145","-p","38","-a","165","-f","narasi.txt","-w",wav],check=True,timeout=120)
            subprocess.run(["ffmpeg","-y","-i",wav,"-codec:a","libmp3lame","-qscale:a","3","vo.mp3"],check=True,timeout=120)
        finally:
            if os.path.exists(wav): os.remove(wav)
        if os.path.isfile("vo.mp3") and os.path.getsize("vo.mp3") > 0:
            print("Suara berhasil dibuat dengan eSpeak.")
            return

    raise SystemExit("TTS gagal. Instal edge-tts atau espeak-ng, lalu coba lagi.")

def frame(caption,t,idx,total):
    im=Image.new("RGB",(W,H),(24,25,82)); d=ImageDraw.Draw(im)
    d.rectangle((0,970,W,1000),fill=(180,125,75))
    d.rectangle((55,820,235,960),fill=(225,230,240),outline="black",width=4)
    for y in range(845,950,25): d.line((75,y,215,y),fill=(100,110,130),width=5)
    d.ellipse((555,835,625,915),fill=(160,165,175),outline="black",width=3)
    d.line((590,915,590,970),fill="black",width=8)
    cx,cy=360,680
    d.ellipse((cx-72,cy-72,cx+72,cy+72),fill="white",outline="black",width=4)
    for dx,dy in [(-55,-45),(-25,-65),(0,-70),(25,-65),(55,-45)]:
        d.polygon([(cx+dx-18,cy-40),(cx+dx,cy+dy-10),(cx+dx+18,cy-40)],fill=(135,75,30))
    d.ellipse((cx-35,cy-8,cx-15,cy+12),fill="black"); d.ellipse((cx+15,cy-8,cx+35,cy+12),fill="black")
    mouth=12+10*abs(math.sin(t*8)); d.ellipse((cx-14,cy+25,cx+14,cy+25+mouth),fill="black")
    d.rounded_rectangle((cx-92,cy+75,cx+92,cy+245),radius=22,fill=(45,115,220),outline="black",width=4)
    d.text((cx-40,cy+135),"AI",font=get_font(34,True),fill="white")
    f=get_font(48,True); lines=wrap(d,caption,f,W-60); y=1040
    for line in lines:
        box=d.textbbox((0,0),line,font=f); x=(W-(box[2]-box[0]))//2
        d.text((x,y),line,font=f,fill="white",stroke_width=3,stroke_fill="black"); y+=60
    d.rectangle((0,H-14,W,H),fill="black")
    d.rectangle((0,H-14,int(W*idx/max(1,total)),H),fill=(255,210,55))
    return im

def main():
    if not os.path.isfile("brief.txt"): raise SystemExit("brief.txt tidak ditemukan.")
    with open("brief.txt",encoding="utf-8") as f: scenes=[x.strip() for x in f if x.strip()]
    if not scenes: raise SystemExit("brief.txt kosong.")
    make_voice()
    probe=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","default=nw=1:nk=1","vo.mp3"],capture_output=True,text=True,check=True)
    duration=float(probe.stdout.strip())
    if duration<=0: raise SystemExit("Durasi audio tidak valid.")
    folder="frames_milmo"; shutil.rmtree(folder,ignore_errors=True); os.makedirs(folder)
    total=max(1,round(duration*FPS)); idx=0
    try:
        for s,caption in enumerate(scenes):
            start=round(s*total/len(scenes)); end=round((s+1)*total/len(scenes))
            for n in range(start,end):
                frame(caption,n/FPS,n+1,total).save(f"{folder}/f{idx:05d}.png"); idx+=1
        subprocess.run(["ffmpeg","-y","-framerate",str(FPS),"-i",f"{folder}/f%05d.png","-i","vo.mp3","-c:v","libx264","-pix_fmt","yuv420p","-c:a","aac","-shortest","video_gaya_milmo.mp4"],check=True)
        subprocess.run(["ffprobe","-v","error","video_gaya_milmo.mp4"],check=True)
        print("MP4 berhasil dibuat dan diverifikasi:",os.path.abspath("video_gaya_milmo.mp4"))
    finally: shutil.rmtree(folder,ignore_errors=True)

if __name__=="__main__": main()
