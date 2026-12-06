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
