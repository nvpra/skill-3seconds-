# Skill Buat Video Cepat (gaya 3seconds / Milmo)

Skill untuk membuat video animasi vertikal dari brief + narasi AI + TTS pria Indonesia menjadi MP4.

## Isi paket
- `SKILL.md` — instruksi skill untuk AI agent
- `scripts/video_gaya_milmo.py` — script render Python + Pillow + FFmpeg
- `examples/brief.txt` — contoh brief

## Input
- `brief.txt`: caption satu baris per scene
- `narasi.txt`: naskah lengkap yang dibacakan AI
- `vo.mp3`: opsional; jika tidak disediakan, dibuat otomatis

## TTS otomatis
Menggunakan Microsoft Edge TTS dengan suara pria Indonesia **ArdiNeural (id-ID-ArdiNeural)**. Tidak memerlukan API key atau kredit API. Jika Edge TTS gagal karena internet, script otomatis mencoba eSpeak bahasa Indonesia (suara cadangan lebih sederhana dan dapat berjalan offline).

## Instalasi di Termux
```bash
pkg install python ffmpeg espeak-ng
pip install pillow edge-tts
```

Simpan brief.txt dan narasi.txt di Downloads, lalu jalankan:
```bash
python scripts/video_gaya_milmo.py
```

Output: `video_gaya_milmo.mp4` di Downloads. MP4 harus diverifikasi dengan ffprobe sebelum dibagikan.

## Cara pakai dengan AI agent
1. Salin folder skill ke folder skills agent.
2. Minta AI membuat naskah, caption, lalu simpan sebagai narasi.txt dan brief.txt.
3. Jalankan script untuk membuat TTS dan MP4.

## Catatan
Ini implementasi mandiri bergaya alur 3seconds, bukan salinan resmi skill berbayar @milimiloreal.


## Uji terbaru
Render uji 1 menit: Cara Bahagia Tanpa Harus Menunggu Hidup Sempurna.


<!-- Render pipeline refresh: MP4 save step is now conflict-safe. -->


<!-- Stage 4 camera motion render trigger -->


### Pembaruan audio dan penyimpanan MP4
Workflow merender secara bergiliran agar file MP4 tidak saling bertabrakan. Hasil render disimpan setelah sinkronisasi branch utama.


Workflow test: synchronize Git before copying rendered MP4 into the tracked output directory.


### Tahap 7 — Branding OTAK DUIT
Badge watermark kanan atas kini memuat ikon otak kuning, nama kanal, dan tagline “CERDAS MENGELOLA UANG”. Identitas visual diselaraskan dengan logo neon studio dan tulisan pada hoodie presenter.


### Tahap 8 — Otomatisasi produksi
Setiap perubahan file proyek di branch `main` memicu workflow render. Render dijalankan bergiliran, MP4 diverifikasi dengan ffprobe, salinan cadangan diunggah sebagai artefak GitHub selama 7 hari, dan ringkasan durasi serta ukuran dicatat pada hasil Actions. MP4 utama tetap disimpan di `output/` pada repository.


## Paket skill produksi

Workflow produksi kini dilengkapi skill modular:
1. Strategi — `skills/3seconds-strategy/SKILL.md`
2. Hook — `skills/3seconds-hook/SKILL.md`
3. Naskah — `skills/3seconds-script/SKILL.md`
4. Storyboard — `skills/3seconds-storyboard/SKILL.md`
5. Voice & sinkronisasi — `skills/3seconds-voice/SKILL.md`
6. Build/render — `skills/3seconds-build/SKILL.md`
7. QA — `skills/3seconds-qa/SKILL.md`

Referensi tambahan gaya cut-paper, prinsip gerak/kamera, audio-caption sync, dan QA berada di `skills/3seconds-production/references/`.

Paket ini mengadaptasi alur dan prinsip dari [papercut-explainer](https://github.com/0xS4N4TG/papercut-explainer), bukan menyalin seluruh library Remotion. Renderer utama tetap Python + Pillow + FFmpeg agar sesuai dengan skill 3seconds dan penggunaan Termux/Android. Pemberitahuan lisensi ada di `THIRD_PARTY_NOTICES.md`.


Skill tambahan efek visual, transisi, dan sound design: `skills/3seconds-effects/SKILL.md`, `skills/3seconds-transitions/SKILL.md`, `skills/3seconds-sound-design/SKILL.md`.

### Skill tambahan yang baru disalin
- Storytelling — `skills/3seconds-storytelling/SKILL.md`
- Frame planning — `skills/3seconds-frame-planning/SKILL.md`
- Asset design — `skills/3seconds-assets/SKILL.md`

Ketiganya merupakan adaptasi panduan Papercut Explainer untuk renderer Python/Pillow/FFmpeg; bukan penyalinan library Remotion atau aset berat.
