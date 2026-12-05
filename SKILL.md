---
name: buat-video-cepat
description: Buat video animasi vertikal TikTok gaya Milmo dari brief.txt dan vo.mp3. Pakai skill ini kalau user bilang "editkan, jadikan MP4", "buatkan video seperti Milmo", atau kirim brief.txt + vo.mp3. Hasilnya video 720x1280 MP4 dengan karakter baju biru, caption besar, dan suara yang sinkron.
---

# Buat Video Cepat (gaya 3seconds / Milmo)

Skill ini meniru alur di video TikTok @milimiloreal: user cukup kirim
`brief.txt` dan `vo.mp3`, lalu bilang "Editkan, jadikan MP4".
Tidak perlu prompt gambar, tidak perlu prompt video.

## Input yang dibutuhkan

1. `brief.txt` — 1 baris = 1 scene / 1 caption.
   Contoh:
   ```
   PAKAI CLAUDE SEKARANG!
   GAK PERLU LAGI PROMPT GAMBAR
   EDITKAN, JADIKAN MP4
   ```
2. `vo.mp3` — rekaman suara user, format MP3.
   Kalau tidak ada, pakai gTTS dari teks di `brief.txt`.

Kedua file harus ada di folder kerja yang sama (di Termux: `~/storage/downloads`).

## Cara kerja

1. Baca `brief.txt`, hitung jumlah scene.
2. Cek durasi `vo.mp3` pakai `ffprobe`.
3. Bagi durasi suara rata-rata ke tiap scene.
   Durasi scene = durasi vo / jumlah scene.
   Jangan tambah atau kurangi durasi, supaya audio dan video sinkron.
4. Render tiap scene jadi frame PNG pakai Pillow:
   - Ukuran 720x1280 vertikal, 24 fps
   - Background biru-ungu gelap, rak buku, meja, komputer, mic
   - Karakter: kepala putih, rambut coklat, baju biru, mulut buka-tutup pas bicara
   - Caption besar putih dengan outline hitam di bawah meja
   - Progress bar kuning di bawah
5. Gabung frame + `vo.mp3` pakai FFmpeg jadi MP4:
   ```
   ffmpeg -y -framerate 24 -i frames_milmo/f%05d.png -i vo.mp3 \
     -c:v libx264 -pix_fmt yuv420p -c:a aac -shortest video_gaya_milmo.mp4
   ```
6. Hapus folder frame bekas biar hemat ruang.
7. Pindah hasil ke Movies (Termux):
   ```
   mv video_gaya_milmo.mp4 ~/storage/movies/
   ```

## Script

Jalankan script ini, jangan tulis ulang dari nol kalau sudah ada:
```
python scripts/video_gaya_milmo.py
```

Script itu sudah melakukan semua langkah di atas:
membaca `brief.txt`, mengukur `vo.mp3`, merender frame,
menggabungkan jadi MP4, lalu menghapus frame bekas.

## Aturan

- Karakter selalu baju biru muda, rambut coklat. Jangan ubah ke merah.
- Video selalu vertikal 720x1280 untuk TikTok.
- Caption selalu dari `brief.txt`, jangan karang caption baru.
- Kalau `vo.mp3` tidak ada, beri tahu user untuk merekam dulu,
  jangan lanjut render tanpa suara.
- Kalau user minta 10 jenis video lain, pakai pola yang sama:
  ganti isi `brief.txt` dan gambar latarnya, tapi alur
  brief + vo -> MP4 tetap sama.
