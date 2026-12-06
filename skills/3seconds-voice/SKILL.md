---
name: 3seconds-voice
description: Menghasilkan atau memeriksa narasi suara dan menyelaraskan caption serta gerak karakter ke audio.
---

# Voice dan sinkronisasi

1. Jika `vo.mp3` diberikan, gunakan file itu; jangan membuat ulang.
2. Jika tidak ada, gunakan Edge TTS `id-ID-ArdiNeural`; fallback eSpeak Indonesia.
3. Simpan audio final terpisah sebagai `vo_final.mp3`; jangan menimpa sumber.
4. Analisis audio per frame untuk level suara dan jeda. Gunakan level untuk bukaan mulut, tetapi jangan menyebutnya lip-sync fonem.
5. Untuk sinkronisasi kata yang presisi, gunakan timestamp ASR/forced alignment bila tersedia. Jika tidak, tandai timing sebagai estimasi amplitudo/jeda.
6. Caption mengikuti kata/frasa yang benar-benar diucapkan, bukan pembagian durasi scene rata.
7. Normalisasi loudness dan batasi puncak tanpa membuat suara pecah. Target sekitar -16 LUFS untuk konten sosial, lalu dengarkan hasilnya.
8. Periksa awal/akhir audio, jeda, clipping, dan kesesuaian durasi sebelum render final.
