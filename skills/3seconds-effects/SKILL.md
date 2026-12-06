---
name: 3seconds-effects
description: Merancang dan menerapkan efek visual 2D yang ringan untuk video animasi edukasi 3seconds.
---

# Efek visual 3seconds

Gunakan efek untuk memperjelas pesan, bukan sekadar hiasan. Implementasi harus kompatibel dengan Python, Pillow, dan FFmpeg yang sudah dipakai.

## Efek yang direkomendasikan
- Paper cutout: objek tampak seperti potongan kertas berlapis, dengan tekstur halus dan bayangan lembut.
- Layer shadow: bayangan terpisah untuk memberi kedalaman; arah dan blur konsisten dengan sumber cahaya.
- Parallax: latar, objek tengah, dan foreground bergerak dengan offset berbeda.
- Pop/bounce: objek masuk dengan overshoot kecil lalu settle; jangan memantul terus-menerus.
- Slide/reveal: objek atau kartu muncul dari luar area dengan easing.
- Highlight: lingkaran, garis, glow, atau spotlight untuk menekankan satu objek/angka.
- Motion trail: jejak gerak singkat untuk aksi cepat, jangan menimbulkan blur berlebihan.
- Particles: partikel sederhana hanya untuk konteks (debu, kilau, uang), batasi jumlah dan durasinya.
- Focus/blur: latar sedikit diredupkan atau diburamkan ketika fokus ke objek; karakter tetap tajam.
- Impact: squash/stretch ringan pada properti saat benturan; jangan mengubah bentuk karakter secara permanen.

## Aturan
1. Maksimal satu efek utama dan satu efek pendukung per beat.
2. Jangan menutupi mata, mulut, tangan, caption, atau watermark.
3. Gunakan easing halus (ease-in-out) dan durasi sesuai audio.
4. Hindari flash putih, shake berlebihan, flicker, dan efek yang mengganggu keterbacaan.
5. Sediakan fallback tanpa efek bila perangkat lambat.
6. Efek harus bisa dimatikan melalui konfigurasi, bukan mengubah sumber aset.
7. Render uji dan periksa frame pada awal/tengah/akhir efek.
