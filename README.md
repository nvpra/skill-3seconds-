# 3 Seconds — Remotion Video Studio

Produksi video animasi edukasi vertikal OTAK DUIT menggunakan **Remotion + React + TypeScript**.

## Mesin video
- Remotion untuk komposisi, animasi, kamera, transisi, subtitle, dan render MP4.
- TTS pria Indonesia: Microsoft Edge TTS `id-ID-ArdiNeural`.
- Format: 720×1280, 30 FPS, 9:16.
- GitHub Actions sebagai mesin render cloud agar workflow tetap praktis dari Android.

## Input
- `brief.txt`: caption/ide scene, satu baris per scene.
- `narasi.txt`: naskah narasi.
- `public/voice.mp3`: audio manual opsional.

## Render
```bash
npm install
npx remotion studio src/index.ts
npm run render
```
Output: `out/otak-duit.mp4`.

## GitHub Actions
Workflow `.github/workflows/render-remotion.yml` menjalankan TTS, membuat timing scene, merender MP4, memeriksa file dengan ffprobe, lalu mengunggah artifact untuk diuji.

## Migrasi
Renderer Python lama belum dihapus. Ia dipertahankan sebagai fallback sampai Remotion lolos pengujian visual dan audio.

## Skill produksi
Semua skill modular di `skills/` tetap dipakai: strategi, hook, naskah, storyboard, voice, build, QA, efek, transisi, sound design, storytelling, frame planning, dan assets.

Prinsip produksi dari Papercut Explainer diadaptasi sebagai referensi; lihat `THIRD_PARTY_NOTICES.md`.
