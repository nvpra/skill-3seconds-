---
name: 3seconds-build
description: Membangun video 3seconds dengan renderer Python Pillow dan FFmpeg yang sudah ada.
---

# Build

Gunakan `scripts/video_gaya_milmo.py` sebagai renderer utama. Jangan mengganti pipeline dengan Remotion atau menambahkan ketergantungan besar tanpa alasan dan persetujuan.

Urutan:
1. Validasi `brief.txt`, `narasi.txt`, aset opsional, dan audio.
2. Validasi jumlah scene, durasi, ukuran frame, FPS, dan font.
3. Buat semua frame deterministik dari storyboard.
4. Gambar latar dan ilustrasi terlebih dahulu, karakter di atasnya, lalu caption/watermark pada safe area.
5. Sinkronkan ekspresi, gerak mulut, gestur, dan perubahan kamera ke timeline audio.
6. Render MP4 dengan FFmpeg; simpan log dan jangan hapus input.
7. Jalankan ffprobe dan pastikan resolusi 9:16, FPS, durasi, stream audio, serta ukuran file masuk akal.

Renderer saat ini memakai Pillow dan FFmpeg; fitur Papercut/Remotion di referensi harus diterjemahkan ke teknik yang kompatibel, bukan diimpor langsung.
