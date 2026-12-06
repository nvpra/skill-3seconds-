---
name: buat-video-cepat
description: Membuat video animasi edukasi vertikal OTAK DUIT dengan Remotion, React, TypeScript, dan audio TTS pria Indonesia.
---

# Skill Video Animasi 3Seconds — Remotion

## Mesin render
- Renderer utama: Remotion + React + TypeScript.
- Komposisi standar: 720x1280, 30 FPS, rasio 9:16.
- Render MP4 H.264/AAC melalui Remotion CLI.
- Gunakan GitHub Actions untuk render cloud; Android dipakai untuk brief, review, dan unduh hasil. Render lokal di Termux tidak dijadikan jalur utama karena Chromium/Remotion membutuhkan dependensi sistem dan memori cukup besar.

## Alur produksi
1. Buat strategi, hook, naskah, dan caption dengan skill modular.
2. Rancang storyboard per scene: karakter, ekspresi, properti, framing, angle, transisi, dan timing.
3. Buat audio pria Indonesia id-ID-ArdiNeural; pertahankan file audio manual bila disediakan.
4. Baca durasi audio dengan ffprobe dan buat timing scene dari brief.txt melalui scripts/make-props.mjs.
5. Render komposisi Remotion dari src/Video.tsx.
6. Verifikasi durasi, ukuran, resolusi, audio, dan hasil visual sebelum membagikan MP4.

## Aturan visual
- Presenter selalu terbaca dan tidak tertutup kartu, subtitle, atau efek.
- Kamera depan, serong kiri, dan serong kanan berganti mengikuti struktur audio/scene.
- Gerakan mulut wajib ditingkatkan menuju sinkronisasi audio; jangan mengklaim lip-sync fonem/viseme bila belum diterapkan.
- Subtitle harus mengikuti timing ucapan, maksimal 2–3 baris, dengan safe area.
- Gerak, transisi, efek, dan sound design mendukung isi, bukan mengganggu keterbacaan.
- Konsistensi bentuk karakter, pakaian, warna, dan aset dijaga antar-scene.
- Watermark OTAK DUIT opsional sesuai brief.

## Input
- brief.txt: caption/ide scene, satu baris per scene.
- narasi.txt: naskah TTS.
- public/voice.mp3: audio manual opsional; bila tersedia, jangan dibuat ulang.
- public/assets/: aset gambar/karakter/background tambahan.

## Perintah
```bash
npm install
npx remotion studio src/index.ts
npm run render
```

Output render: out/otak-duit.mp4. Wajib lolos ffprobe dan pemeriksaan visual sebelum dinyatakan selesai.

## Skill modular
Gunakan skill strategi, hook, script, storyboard, voice, build, QA, effects, transitions, sound-design, storytelling, frame-planning, dan assets. Pertahankan referensi produksi yang sudah ada dan adaptasikan instruksinya untuk komponen React/Remotion.

## Catatan migrasi
Renderer Python lama dipertahankan sebagai fallback selama migrasi dan pengujian. Jangan hapus sampai komposisi Remotion menghasilkan MP4 valid dan kualitas visualnya disetujui.
