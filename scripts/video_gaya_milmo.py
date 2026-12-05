# Video gaya Milmo / TikTok @milimiloreal - dibuat di Termux
# Cara kerja mirip skill "3seconds" di video itu, tapi gratis pakai kode ini:
#   1. Tulis naskah di brief.txt (1 baris = 1 scene / 1 caption)
#   2. Rekam suara kamu jadi vo.mp3, taruh di Downloads
#   3. Jalanin script ini, ketik: Editkan, jadikan MP4
#      (di Termux: python video_gaya_milmo.py)
# Hasil: video_gaya_milmo.mp4 (720x1280 vertikal, buat TikTok)
#   mv video_gaya_milmo.mp4 ~/storage/movies/
#
# Isi contoh brief.txt:
#   PAKAI CLAUDE SEKARANG!
#   GAK PERLU LAGI PROMPT GAMBAR
#   GAK PERLU LAGI PROMPT VIDEO
#   CUKUP KIRIM BRIEF DAN SUARA
#   EDITKAN, JADIKAN MP4

import os
import subprocess
import math
from PIL import Image, ImageDraw, ImageFont

LEBAR, TINGGI = 720, 1280
FPS = 24
HASIL = "video_gaya_milmo.mp4"
BRIEF = "brief.txt"
VO = "vo.mp3"

DOWNLOADS = os.path.expanduser("~/storage/downloads")
if os.path.isdir(DOWNLOADS):
    os.chdir(DOWNLOADS)

def font(ukuran, tebal=False):
    for p in [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if tebal else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/data/data/com.termux/files/usr/share/fonts/DejaVuSans-Bold.ttf" if tebal else "/data/data/com.termux/files/usr/share/fonts/DejaVuSans.ttf",
    ]:
        if os.path.exists(p):
            return ImageFont.truetype(p, ukuran)
    return ImageFont.load_default()

def durasi_audio(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", path],
        capture_output=True, text=True)
    try:
        return float(out.stdout.strip())
    except Exception:
        return 10.0

def baca_brief():
    if not os.path.exists(BRIEF):
        return ["PAKAI CLAUDE SEKARANG!", "GAK PERLU LAGI PROMPT GAMBAR",
                "GAK PERLU LAGI PROMPT VIDEO", "CUKUP KIRIM BRIEF DAN SUARA",
                "EDITKAN, JADIKAN MP4"]
    with open(BRIEF, encoding="utf-8") as f:
        baris = [b.strip() for b in f if b.strip()]
    return baris if baris else ["EDITKAN, JADIKAN MP4"]

def bungkus_teks(d, teks, f, lebar_max):
    kata = teks.split()
    baris, cur = [], ""
    for k in kata:
        tes = (cur + " " + k).strip()
        w = d.textbbox((0, 0), tes, font=f)[2]
        if w <= lebar_max:
            cur = tes
        else:
            baris.append(cur)
            cur = k
    if cur:
        baris.append(cur)
    return baris

def gambar_karakter(d, cx, cy, waktu, bicara):
    # Kepala putih, rambut coklat runcing, baju biru
    d.ellipse([cx - 70, cy - 70, cx + 70, cy + 70], fill=(255, 255, 255), outline=(0, 0, 0), width=4)
    for dx, dy in [(-55, -45), (-25, -65), (0, -70), (25, -65), (55, -45)]:
        d.polygon([(cx + dx - 18, cy - 40), (cx + dx, cy + dy - 10), (cx + dx + 18, cy - 40)], fill=(140, 80, 30))
    d.arc([cx - 70, cy - 70, cx + 70, cy + 10], 180, 360, fill=(140, 80, 30), width=18)
    kedip = 1 if (waktu % 3) < 2.8 else 0.2
    d.ellipse([cx - 35, cy - 10, cx - 15, cy - 10 + 18 * kedip], fill=(0, 0, 0))
    d.ellipse([cx + 15, cy - 10, cx + 35, cy - 10 + 18 * kedip], fill=(0, 0, 0))
    buka = 12 + 10 * abs(math.sin(waktu * 8)) if bicara else 6
    d.ellipse([cx - 15, cy + 25, cx + 15, cy + 25 + buka], fill=(0, 0, 0))
    d.rounded_rectangle([cx - 90, cy + 75, cx + 90, cy + 220], radius=20, fill=(40, 110, 220), outline=(0, 0, 0), width=3)
    d.text((cx - 38, cy + 130), "Milmo", fill=(255, 255, 255), font=font(32, True))
    ay = cy + 120 - (25 if bicara else 0)
    d.line([(cx - 90, cy + 110), (cx - 140, ay)], fill=(255, 255, 255), width=10)
    d.line([(cx + 90, cy + 110), (cx + 140, cy + 130)], fill=(255, 255, 255), width=10)

def gambar_frame(caption, idx, total, waktu, scene_no, total_scene):
    img = Image.new("RGB", (LEBAR, TINGGI), (25, 25, 90))
    d = ImageDraw.Draw(img)
    for (x, y, c) in [(90, 180, (120, 220, 120)), (160, 140, (255, 220, 80)), (600, 200, (150, 150, 255))]:
        d.polygon([(x, y - 25), (x + 22, y - 12), (x + 22, y + 12), (x, y + 25), (x - 22, y + 12), (x - 22, y - 12)], fill=c)
    d.rectangle([40, 320, 220, 340], fill=(120, 70, 40))
    for i, c in enumerate([(200, 80, 80), (80, 200, 120), (120, 120, 255)]):
        d.rectangle([55 + i * 50, 270, 90 + i * 50, 320], fill=c)
    d.rectangle([0, 980, LEBAR, 1010], fill=(210, 150, 90))
    d.rectangle([40, 1010, 70, 1180], fill=(180, 120, 60))
    d.rectangle([650, 1010, 680, 1180], fill=(180, 120, 60))
    d.rectangle([60, 820, 230, 970], fill=(240, 240, 240), outline=(0, 0, 0), width=3)
    for yy in range(850, 950, 25):
        d.line([(80, yy), (210, yy)], fill=(180, 180, 180), width=6)
    d.ellipse([560, 840, 620, 920], fill=(180, 180, 180), outline=(0, 0, 0), width=3)
    d.line([(590, 920), (590, 980)], fill=(0, 0, 0), width=8)
    gambar_karakter(d, LEBAR // 2, 700, waktu, bicara=True)
    f = font(52, True)
    baris = bungkus_teks(d, caption, f, LEBAR - 60)
    y = 1050
    for b in baris:
        w = d.textbbox((0, 0), b, font=f)[2]
        for dx, dy in [(-2, 0), (2, 0), (0, -2), (0, 2)]:
            d.text(((LEBAR - w) // 2 + dx, y + dy), b, fill=(0, 0, 0), font=f)
        d.text(((LEBAR - w) // 2, y), b, fill=(255, 255, 255), font=f)
        y += 62
    d.rounded_rectangle([130, 40, 590, 100], radius=15, outline=(255, 80, 200), width=3)
    d.text((150, 55), "TikTok @milimiloreal", fill=(100, 220, 255), font=font(28, True))
    d.text((30, 120), f"{scene_no}/{total_scene}", fill=(255, 255, 255), font=font(28, True))
    d.rectangle([0, TINGGI - 14, LEBAR, TINGGI], fill=(0, 0, 0))
    d.rectangle([0, TINGGI - 14, int(LEBAR * (idx / max(1, total))), TINGGI], fill=(255, 210, 60))
    return img

def main():
    captions = baca_brief()
    print("Brief dibaca:", len(captions), "scene")
    for c in captions:
        print(" -", c)
    if not os.path.exists(VO):
        print("vo.mp3 tidak ketemu di Downloads! Rekam dulu suara kamu jadi vo.mp3")
        raise SystemExit(1)
    total = durasi_audio(VO)
    print(f"Durasi vo.mp3: {total:.2f} detik")
    per_scene = total / len(captions)
    print(f"Per scene: {per_scene:.2f} detik")
    os.makedirs("frames_milmo", exist_ok=True)
    frame_no = 0
    for si, cap in enumerate(captions):
        n = int(per_scene * FPS)
        print(f"Render scene {si+1}: {n} frame...")
        for i in range(n):
            img = gambar_frame(cap, i, n, i / FPS, si + 1, len(captions))
            img.save(f"frames_milmo/f{frame_no:05d}.png")
            frame_no += 1
            if frame_no % 240 == 0:
                print(f"  frame {frame_no}")
    print(f"Total frame: {frame_no}, gabung jadi video...")
    subprocess.run([
        "ffmpeg", "-y", "-framerate", str(FPS), "-i", "frames_milmo/f%05d.png",
        "-i", VO, "-c:v", "libx264", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-shortest", HASIL
    ], check=False)
    print("Selesai! Video:", HASIL)
    import shutil
    if os.path.isdir("frames_milmo"):
        shutil.rmtree("frames_milmo")
    print("Bekas frame sudah dihapus.")

if __name__ == "__main__":
    main()
