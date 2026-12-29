# Rancang Denah Rumah

Aplikasi untuk konsumen Freshea Green Garden (FGG) menyusun denah rumahnya sendiri. Konsumen memilih kavling dari site plan, ukuran tanahnya langsung terkunci, lalu menyusun ruang, pintu, jendela, dan perabot. Hasilnya bisa dilihat dalam 3D dan diunduh sebagai PDF atau DXF untuk tim Home Design Consultant (HDC).

## Isi repo

| File | Isi |
| --- | --- |
| `index.html` | Aplikasi yang tayang. Satu file, semuanya sudah di dalam. |
| `sumber/denah.html` | Sumber yang diedit. |
| `sumber/three.min.js` | Pustaka 3D (Three.js r149). |
| `sumber/rakit.py` | Menggabungkan sumber menjadi `index.html`. |
| `netlify.toml` | Pengaturan Netlify: folder utama langsung tayang, tanpa build. |

## Mengubah aplikasi

1. Edit `sumber/denah.html`. Jangan edit `index.html` langsung, karena akan tertimpa.
2. Jalankan `python3 sumber/rakit.py`.
3. Commit dan push ke `main`. Kalau repo ini sudah tersambung ke Netlify, situsnya berganti sendiri.

## Data kavling

Ukuran, bentuk, dan status 176 kavling diambil dari site plan 15 Desember 2026, sama dengan data di Keliling FGG. Statusnya tidak ikut berubah sendiri, jadi perlu diperbarui di `sumber/denah.html`.
