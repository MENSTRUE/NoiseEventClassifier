# Assets — provenance dan batasan gambar

> **Snapshot audit:** 2026-12-01, branch `main`, commit `3d928663807ca4b3d7915e5b3d3a50f4747f78c6`. Sumber: GitHub repository dan artefak V4 yang terpublikasi. Perubahan lokal setelah commit ini belum termasuk audit.
> **Status:** kode dan laporan diperiksa secara statis; pengujian runtime bersih di Windows, backup kedua, dan checksum berkas biner di laptop **belum diverifikasi secara mandiri**.
## Inventaris bukti visual asli

- `plots/day48_v4/urban_confusion.png` — confusion matrix Urban test hasil Kaggle V4, dipakai di README utama.
- `plots/day48_v4/esc50_confusion.png` — confusion matrix ESC test hasil Kaggle V4, dipakai di README utama.
- `screenshots/Screenshot 2026-12-01 220457.png` dan `screenshots/Screenshot 2026-12-01 220518.png` — dua capture UI tersimpan; **bukan** bukti deployment produksi atau benchmark independen.
- `examples/` dan `diagrams/` belum memiliki bukti prediksi audio lapangan atau gambar arsitektur raster. Diagram Mermaid di dokumentasi merepresentasikan kode yang diaudit; tidak ada screenshot atau plot sintetis.

## Aturan

Pakai path relatif, caption, kredit dan konteks; jangan tampilkan gambar generatif sebagai evidence. Jangan mengunggah audio mentah atau dataset berlisensi nonkomersial ke assets tanpa izin. Bila menambah screenshot baru, simpan tanggal lingkungan, commit dan reproducibility steps. Lihat [evaluasi](../docs/id/evaluation.md), [quality gate](../docs/id/audit_quality_gate.md).
