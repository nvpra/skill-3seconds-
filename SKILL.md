---
name: buat-video-cepat
description: Membuat video animasi vertikal TikTok gaya Milmo dari brief.txt dan vo.mp3 menjadi MP4.
---

# Buat Video Cepat

Input:
- brief.txt: satu baris untuk setiap scene/caption.
- vo.mp3: narasi suara. Wajib tersedia; jangan render tanpa audio.

Jalankan dari Termux:
```bash
pkg install python ffmpeg
pip install pillow
python scripts/video_gaya_milmo.py
```

Script membaca brief.txt dan vo.mp3 dari ~/storage/downloads, membuat video vertikal 720x1280 pada 24 fps, lalu menyimpan video_gaya_milmo.mp4 di folder Downloads.

Aturan:
- Caption hanya diambil dari brief.txt.
- Karakter ilustrasi memakai rambut coklat dan baju biru.
- Audio harus ikut dalam MP4.
- Verifikasi file MP4 sebelum menyatakan selesai.
- Jangan menghapus input pengguna.
