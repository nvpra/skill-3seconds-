---
name: 3seconds-qa
description: Memeriksa kualitas video 3seconds sebelum MP4 diberikan kepada pengguna.
---

# Quality assurance

Periksa video dari awal, tengah, dan akhir serta frame pada setiap perpindahan scene.

Checklist wajib:
- [ ] MP4 terbuka dan lolos ffprobe.
- [ ] Audio terdengar, tidak senyap, pecah, clipping, atau terpotong.
- [ ] Caption sesuai ucapan dan terbaca di layar ponsel.
- [ ] Mulut bergerak saat bicara dan tidak bergerak berlebihan saat jeda.
- [ ] Angle berubah pada jeda/gagasan, bukan memotong kata.
- [ ] Wajah, tangan, dan badan presenter tidak tertutup ilustrasi atau teks.
- [ ] Tidak ada objek melayang, kedipan posisi, frame putih, atau artefak.
- [ ] Transisi tidak memotong kepala/tubuh atau watermark.
- [ ] Branding dan safe area konsisten.
- [ ] Durasi, rasio 9:16, dan watermark sesuai brief.

Jika gagal, laporkan scene/waktu dan penyebab spesifik, perbaiki, render ulang, lalu ulangi QA. Jangan klaim lolos hanya karena FFmpeg selesai.
