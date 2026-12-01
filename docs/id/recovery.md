# Disaster Recovery Runbook — Day 48

## Skenario dan inventaris minimum

Skenario: SSD rusak, laptop diganti, checkpoint `.pt` hilang, data Kaggle dipindahkan, versi pip lama gagal, metadata PANNs hilang. Inventaris: commit Git, registry dan checksum, dua MLP, backbone CNN14, original audio dan metadata, dependency/OS, backup kedua. **Status backup kedua saat audit: BELUM TERVERIFIKASI.**

| Artefak | Di GitHub | Pemulihan |
|---|---|---|
| Kode/notebook/reports + checksum | Ya | `git clone` commit audit |
| Backbone CNN14 327.428.481 bytes | Tidak | https://zenodo.org/records/3987831 ; verifikasi SHA registry |
| Dua MLP `.pt` | Tidak | Folder lokal → backup kedua jika tersedia → ZIP output Kaggle `Day48_V4_Models_Reports_Docs.zip` |
| Data mentah | Tidak | Arsip lokal Windows → backup → Kaggle input → sumber resmi (izin berlaku) |
| Metadata AudioSet 527 label | Tidak | https://storage.googleapis.com/us_audioset/youtube_corpus/v1/csv/class_labels_indices.csv |

## Jalur 1 — jalankan inference **tanpa training ulang**

1. Clone checkout commit `3d928663807ca4b3d7915e5b3d3a50f4747f78c6` (atau commit rilis lain dengan registri cocok).
2. Dari backup/Kaggle ZIP, tempatkan MLP di `models/day48_v4/`. Jika backup ZIP mengandung folder `models/`, ekstrak sesuai strukturnya lalu cek lokasi; jangan menaruh file di bawah `reports/day48_v4/models/`.
3. Download backbone dari Zenodo hanya jika tidak tersedia; SHA: `0dc499e40e9761ef5ea061ffc77697697f277f6a960894903df3ada000e34b31`.
4. Install `class_labels_indices.csv` ke `$env:USERPROFILE\panns_data` jika PANNs belum menemukannya.
5. Verifikasi SHA masing-masing checkpoint menggunakan snippet pada [reproducibility](reproducibility.md); gagal hash = jangan menjalankan model.
6. Install backend/frontend, jalankan `/api/ready` dan satu POST inference dengan file audio yang lisensinya valid; tulis hasil uji dan device/versi.

## Jalur 2 — retraining terakhir bila MLP benar-benar tidak ada

1. Gunakan data source resmi dan cek metadata SHA (lihat [dataset card](dataset_provenance.md)).
2. Jalankan notebook Kaggle V4 hingga ekspor. **Jangan mengubah fold atau label untuk mengejar skor**.
3. Periksa validation selection, held-out, checkpoint hash, dan `model_registry.json` baru. Backup hasil ke dua media terpisah.

## Audit backup dan pemulihan

```powershell
cd 'D:\porto\100 day\day 48'
git rev-parse HEAD
Get-FileHash -LiteralPath 'models\day48_v4\urban_panns_mlp_best.pt' -Algorithm SHA256
Get-FileHash -LiteralPath 'models\day48_v4\esc50_panns_mlp_best.pt' -Algorithm SHA256
Get-FileHash -LiteralPath 'models\day48_v4\Cnn14_mAP=0.431.pth' -Algorithm SHA256
```

Simpan copy terenkripsi/akses terbatas pada disk terpisah atau cloud pribadi; backup sync saja bukan bukti restore. Lakukan restore test di folder terisolasi, cocokkan checksum dan catat tanggal, lokasi serta hasil. Jangan mempublikasikan `joblib` tanpa verifikasi lisensi/trust; pickle execution berisiko.
