# AGENTS — NoiseEvent Classifier

> **Snapshot audit:** 2026-12-01, branch `main`, commit `3d928663807ca4b3d7915e5b3d3a50f4747f78c6`. Sumber: GitHub repository dan artefak V4 yang terpublikasi. Perubahan lokal setelah commit ini belum termasuk audit.
> **Status:** kode dan laporan diperiksa secara statis; pengujian runtime bersih di Windows, backup kedua, dan checksum berkas biner di laptop **belum diverifikasi secara mandiri**.

## Kontrak operasional agen

1. Baca `README.md`, `reports/day48_v4/model_registry.json`, notebook V4, laporan metrik, dan semua README komponen **sebelum mengubah kode**. Angka yang tidak ada di artefak = `belum diverifikasi`.
2. Struktur root tetap: README, AGENTS, LICENSE, .gitignore, .env.example, notebooks, models, reports, assets, backend, frontend, docs, scripts. Tidak membuat `datasets/` di repo, tidak memindahkan folder tanpa approval, tidak menghapus checkpoint lokal.
3. Data asli ditempatkan di luar repo. Rekam URL, versi, lisensi, sha metadata, lokasi lokal dan backup. Dataset UrbanSound8K/ESC-50 terpisah; jangan gabung label atau kelompok sumber.
4. **Source-of-truth prioritas:** kode/API aktual > registry/metrik Kaggle yang dapat diverifikasi > notebook > screenshot/log > dokumen lama > asumsi. Koreksi dokumen usang; jangan merevisi laporan metrik tanpa eksperimen baru.
5. CNN14 AudioSet adalah frozen pretrained backbone; MLP dilatih terpisah. Jangan menulis end-to-end fine-tuning atau training dari nol untuk V4. Model hanya boleh dimuat bila SHA registry cocok; cek shape embedding 2048, 32 kHz, crop/pad 4/5 s dan label order.
6. Pemilihan champion hanya dari validation macro-F1; test V4 bersifat exploratory akibat fold historis telah diketahui; embargo bukan full 10/5-fold cross-validation.
7. Backend: validasi MIME/ekstensi & decode, panjang, sample rate, file size, schema error; gunakan minimal akses ke file upload, hindari pencatatan audio pribadi, jangan expose CORS terlalu luas. Test dengan `python -m pytest backend/tests -q`.
8. Frontend: gunakan hanya API nyata (`/api/models`, `/api/predict`, `/api/ready`), tampilkan loading/error/empty, jangan hardcode hasil prediksi. Test `npm ci && npm run build` pada checkout bersih.
9. Jangan mengklaim API ready dari `/api/health`; `/api/ready` dan inference berbasis checkpoint adalah acceptance gate.
10. Dokumen Indonesia dan Inggris harus sejajar cakupan, tautan relatif diperiksa, diagram/gambar harus berbasis file repo sebenarnya. Jangan buat screenshot/model/angka palsu.
11. Security: jangan commit rahasia, audio mentah, checkpoint besar, `.venv`, node_modules, dist; repo saat ini memiliki tracked `node_modules/dist`, yang harus dibenahi lewat PR terpisah setelah tinjauan.
12. Definition of Done: audit diff, lint/sintaks, tes unit, backend readiness, satu inference nyata untuk kedua taksonomi jika model tersedia, build frontend, QA dokumentasi, checksum, dan status bukti jelas.
13. Git: buat branch, stage file terbatas, tinjau `git diff --cached`, pesan commit profesional, jangan force push. Dokumentasi saja tidak boleh mengganti kode atau binary.
14. Before–Now–Next: sebelum V4 CNN scratch; sekarang PANNs frozen + MLP serta prototype lokal; berikutnya clean-room validation, backup kedua, cross-validation, keamanan deployment dan keputusan lisensi.

## Checklist perubahan

- [ ] Tidak mengubah split/label/model tanpa keputusan dan laporan baru.
- [ ] Tidak menambah data atau URL fiktif.
- [ ] Seluruh tes yang dilaporkan benar-benar dijalankan.
- [ ] README, model card, dataset card dan recovery diperbarui bila kontrak berubah.
- [ ] Tidak membuka aset nonkomersial untuk redistribusi publik tanpa izin.
