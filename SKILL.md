---
name: buat-video-cepat
description: Membuat video animasi vertikal gaya 3seconds dari brief.txt dan narasi AI menjadi MP4 dengan TTS pria Indonesia.
---

# Buat Video Cepat

Input:
- brief.txt: satu baris untuk setiap scene/caption.
- narasi.txt: naskah lengkap yang dibacakan.
- vo.mp3: opsional. Jika tidak ada, buat otomatis dari narasi.txt.

## Alur AI
1. Buat naskah narasi sesuai topik dan durasi yang diminta pengguna.
2. Buat caption singkat per scene di brief.txt.
3. Simpan naskah lengkap sebagai narasi.txt.
4. Jalankan renderer. Jika vo.mp3 belum ada, renderer mencoba Microsoft Edge TTS suara pria Indonesia ArdiNeural (id-ID-ArdiNeural). Jika koneksi/Edge TTS gagal, renderer otomatis mencoba eSpeak bahasa Indonesia sebagai cadangan.
5. Render MP4 vertikal 720x1280, 24 fps dengan audio narasi.
6. Verifikasi MP4 menggunakan ffprobe sebelum memberikan tautan.

## Instalasi dan menjalankan di Termux
```bash
pkg install python ffmpeg espeak-ng
pip install pillow edge-tts
python scripts/video_gaya_milmo.py
```

Script membaca brief.txt dan narasi.txt dari ~/storage/downloads, membuat vo.mp3 otomatis jika belum tersedia, lalu menyimpan video_gaya_milmo.mp4 di Downloads.

Aturan:
- Gunakan suara pria Indonesia id-ID-ArdiNeural secara default.
- Tidak memerlukan API key atau kredit API. Edge TTS membutuhkan internet; eSpeak menjadi cadangan offline dengan kualitas suara lebih sederhana.
- Jika pengguna sudah menyediakan vo.mp3, gunakan audio itu dan jangan membuat ulang.
- Caption hanya diambil dari brief.txt.
- Audio wajib masuk ke MP4.
- Verifikasi file MP4 sebelum menyatakan selesai.
- Jangan menghapus input pengguna atau MP4 sebelum pengguna mengonfirmasi sudah mengunduh.
