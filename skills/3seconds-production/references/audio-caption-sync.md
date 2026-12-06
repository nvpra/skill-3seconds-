# Audio, caption, dan sinkronisasi

## Prioritas sumber timing
1. Timestamp kata dari ASR/forced alignment yang cocok dengan audio final.
2. Timestamp per kalimat yang diperiksa manual.
3. Estimasi berdasarkan durasi dan amplitudo audio (hanya fallback).

## Gerak mulut
Analisis amplitudo dapat mengatur besar-kecil bukaan mulut, tetapi bukan lip-sync fonem. Untuk gerakan mulut yang lebih alami, gunakan viseme (misalnya diam, terbuka, lebar, bulat) dari fonem/teks yang disejajarkan dengan audio.

## Caption
- Tampilkan frasa pendek atau kata penting.
- Sinkronkan masuk/keluar caption dengan ucapan.
- Jaga kontras dan ukuran untuk layar ponsel.
- Jangan menumpuk terlalu banyak baris.
- Sisakan jeda baca pada angka, istilah, dan kesimpulan.

## Mixing
- Narasi selalu paling jelas.
- Musik (jika diminta) harus lebih rendah dari narasi dan ducking saat suara masuk.
- Efek suara hanya untuk aksi yang terlihat.
- Periksa loudness, puncak, clipping, fade, dan keutuhan audio setelah encode.
