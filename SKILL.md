---
name: buat-video-cepat
description: Membuat video vertikal animasi edukasi bergaya studio kartun 3Seconds menggunakan Python, Pillow, FFmpeg, dan TTS pria Indonesia tanpa AI generatif.
---

# Skill Video Animasi 3Seconds

## Arah visual
- Video vertikal 9:16, 720x1280, 30 FPS.
- Studio presenter bernuansa biru-ungu dengan garis neon, rak, jendela, meja, monitor, dan mikrofon.
- Presenter kartun 2D OTAK DUIT: rambut cokelat, hoodie gelap dengan tulisan OTAK DUIT kuning, bentuk wajah dan kostum konsisten.
- Ekspresi per adegan: bicara, serius, berpikir, terkejut, senang, dan sedih.
- Gerakan kepala/tubuh, gestur tangan sesuai ekspresi, dan kedipan mata. Bukaan mulut dianalisis per frame dari amplitudo audio agar gerak bicara mengikuti suara. Bentuk mulut berbuka-tutup mengikuti intensitas suara; ini sinkronisasi audio, bukan pembacaan fonem/viseme.
- Caption besar di bagian bawah; warna putih dan kuning dengan outline gelap.
- Kartu ilustrasi vektor khusus setiap scene: perjalanan, perbandingan, jam, rasa syukur, istirahat, ketenangan, keluarga, dan senyum; aset PNG opsional tetap didukung. Kartu dibatasi maksimal 360x300 piksel di area atas dan dirender di belakang presenter, sehingga tidak menutupi wajah, tangan, atau tubuh karakter.
- Branding konsisten: badge watermark kanan atas dengan ikon otak kuning, nama OTAK DUIT, tagline CERDAS MENGELOLA UANG, logo neon di studio, dan identitas kuning pada hoodie presenter. Badge dirancang tetap terbaca di layar ponsel.
- Kamera dinamis dengan sudut depan, serong kiri, dan serong kanan. Pergantian sudut dipicu jeda audio antarfrasa; bila audio tidak memiliki jeda yang terdeteksi, gunakan pergantian berkala. Zoom/pan halus dan fade singkat tetap menjaga presenter terlihat. Mulut mengikuti amplitudo audio pada setiap frame.

## Input
- `brief.txt`: satu caption untuk setiap scene, satu baris per scene.
- `narasi.txt`: naskah lengkap untuk suara presenter.
- `vo.mp3`: opsional; bila disediakan, gunakan audio ini.
- `assets/scene_01.png`, `assets/scene_02.png`, dan seterusnya: opsional, ilustrasi atau screenshot untuk scene terkait.

## Alur produksi
1. Susun naskah dan pecah menjadi caption singkat per scene.
2. Simpan caption di `brief.txt` dan naskah di `narasi.txt`.
3. Buat suara pria Indonesia ArdiNeural melalui Microsoft Edge TTS bila `vo.mp3` belum disediakan. eSpeak Indonesia menjadi cadangan.
4. Render presenter OTAK DUIT dengan ekspresi dan gestur yang stabil per adegan, studio, caption, gerak, dan kartu ilustrasi dengan Python + Pillow.
5. Analisis amplitudo audio per frame dan deteksi jeda antarfrasa untuk sinkronisasi mulut serta pergantian sudut kamera.
6. Terapkan kamera depan/kiri/kanan, zoom/pan, dan fade transisi yang halus tanpa menutupi presenter.
7. Rapikan audio narasi (level suara, puncak, dan fade) menjadi `vo_final.mp3`.
8. Gabungkan frame dan audio final dengan FFmpeg menjadi MP4.
9. Verifikasi file dengan ffprobe sebelum membagikannya.

## Tanpa AI generatif
Jangan memakai AI generatif untuk membuat gambar, video, karakter, atau menyusun adegan. Visual dibuat oleh kode Python/Pillow dan aset gambar yang disediakan. TTS hanya mengubah naskah menjadi suara; tidak membutuhkan API key atau kredit AI generatif.

## Instalasi Termux
```bash
pkg install python ffmpeg espeak-ng
pip install pillow edge-tts
```

Simpan input di folder Downloads, lalu jalankan:
```bash
python scripts/video_gaya_milmo.py
```

Output: `video_gaya_milmo.mp4` di Downloads. Watermark dapat diatur melalui variabel lingkungan `WATERMARK`; default: `OTAK DUIT`.

## Aturan
- Suara pria Indonesia `id-ID-ArdiNeural` menjadi default dengan tempo sedikit lebih tenang dan pitch lebih rendah; eSpeak Indonesia menjadi cadangan.
- Audio narasi wajib masuk ke MP4; diproses dengan high-pass/low-pass ringan, kompresi, normalisasi loudness target -16 LUFS, limiter, dan fade-in/fade-out singkat. Audio akhir disimpan sebagai `vo_final.mp3`; file `vo.mp3` asli tetap dipertahankan.
- Jika `vo.mp3` disediakan, jangan buat ulang.
- Caption hanya diambil dari `brief.txt`.
- Jangan menghapus input atau MP4 sebelum pengguna mengonfirmasi sudah mengunduh.
- Jangan menyatakan render berhasil sebelum file MP4 benar-benar ada dan lolos pemeriksaan ffprobe.


## Paket skill produksi tambahan

Gunakan skill modular berikut sesuai tahap:
- `skills/3seconds-strategy/SKILL.md` — strategi/topik dan pesan utama.
- `skills/3seconds-hook/SKILL.md` — hook pembuka.
- `skills/3seconds-script/SKILL.md` — naskah dan caption.
- `skills/3seconds-storyboard/SKILL.md` — scene, properti, ekspresi, angle, dan cue.
- `skills/3seconds-voice/SKILL.md` — suara, timing, caption, dan sinkronisasi.
- `skills/3seconds-build/SKILL.md` — render dengan Python/Pillow + FFmpeg.
- `skills/3seconds-qa/SKILL.md` — pemeriksaan hasil dan perbaikan.

Referensi visual, kamera, audio, dan QA ada di `skills/3seconds-production/references/`. Gunakan sebagai panduan adaptasi; jangan mengganti renderer Python yang sudah ada dengan Remotion.

- `skills/3seconds-effects/SKILL.md` — efek visual dan kedalaman.
- `skills/3seconds-transitions/SKILL.md` — transisi scene/kamera.
- `skills/3seconds-sound-design/SKILL.md` — efek suara dan mixing.

- `skills/3seconds-storytelling/SKILL.md` — struktur cerita, metafora visual, dan akurasi.
- `skills/3seconds-frame-planning/SKILL.md` — rencana per-frame, timing, angle, dan transisi.
- `skills/3seconds-assets/SKILL.md` — konsistensi karakter, background, properti, dan aset.
