# Troubleshooting berbasis error riil

| Gejala | Penyebab teramati/kemungkinan | Diagnosis dan resolusi |
|---|---|---|
| Frontend terlihat, `Metadata connected` | `/api/models` sukses, **bukan** readiness model | `Invoke-RestMethod http://127.0.0.1:8000/api/ready` |
| `class_labels_indices.csv` hilang pada `panns_data` | Metadata 527 kelas AudioSet belum tersedia | Unduh metadata resmi ke `$env:USERPROFILE\panns_data`; cek 527 baris CSV |
| `PANNs checkpoint missing` | Model 327 MB tidak ada di expected path | Pulihkan file lokal/backup/Zenodo, cocokkan SHA registry |
| `Classifier SHA256 mismatch` | `.pt` berbeda/tidak lengkap | Restore head dari Kaggle ZIP asli, jangan abaikan checksum |
| `Model loading failed` | PANNs/PyTorch mismatch, metadata, file corrupt, runtime | Periksa log Python dan `/api/ready`; gunakan environment bersih |
| UI Top-1 tak cocok kelas audio contoh | Mode Urban vs ESC salah, domain shift, atau salah klasifikasi | Cocokkan mode dan ground-truth; lihat Top-5; jangan klaim akurasi dari satu klip |
| npm install lama / build gagal | Node/paket install/lock mismatch | `npm ci`, `npm run build`, cek `node -v`, `npm -v` |
| HTTP 413 / 415 / 422 | File >20MiB, format salah atau durasi/metadata tidak sesuai | WAV/FLAC valid, 30 s max, sample rate 1–192 kHz |
| HTTP 503 | Model belum siap | Cek `.pt` dan backbone; `GET /api/ready` memberi `reason` |
| `git status` bersih tapi file `.pt` tak ada GitHub | `.gitignore` memang mengecualikan bobot | Backup terpisah wajib |

Jangan mengubah preprocessing, class order atau mengunduh model lain sebagai jalan pintas; inference kontrak V4 harus tetap identik. Lihat [deployment](DEPLOYMENT.md) dan [recovery](recovery.md).
