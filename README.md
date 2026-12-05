# Skill Buat Video Cepat (gaya 3seconds / Milmo)

Skill Claude / AndCode / OpenCode untuk membuat video animasi
vertikal TikTok dari `brief.txt` + `vo.mp3`.

## Isi paket

- `SKILL.md` — instruksi skill untuk AI agent
- `scripts/video_gaya_milmo.py` — script render (Python + Pillow + FFmpeg)
- `examples/brief.txt` — contoh brief

## Cara pakai di AndCode / Claude

1. Copy folder `skill-3seconds` ini ke folder skill agent kamu.
   Di Claude: `~/.claude/skills/buat-video-cepat/`
   Di AndCode / OpenCode: taruh di folder skill yang sama.
2. Di chat agent, kirim `brief.txt` dan `vo.mp3`, lalu ketik:
   `Editkan, jadikan MP4`
3. Agent akan jalankan `scripts/video_gaya_milmo.py`.

## Cara pakai di Termux (tanpa agent)

```
cd ~/storage/downloads
python video_gaya_milmo.py
mv video_gaya_milmo.mp4 ~/storage/movies/
```

`brief.txt` dan `vo.mp3` harus ada di Downloads dulu.

## Catatan

Skill asli "3seconds" di video TikTok @milimiloreal adalah
skill berbayar / join member. Skill ini adalah versi tiruan
gratis yang saya buat dari nol, dengan alur yang sama:
brief + suara -> MP4.
