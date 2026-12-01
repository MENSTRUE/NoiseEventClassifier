# Reproduksibilitas — dua jalur yang dipisahkan

## Jalur A — inference tanpa training ulang

1. Checkout repository pada commit audit; **jangan berharap file `.pt` muncul dari git clone**.
2. Temukan `urban_panns_mlp_best.pt`, `esc50_panns_mlp_best.pt` dan backbone CNN14 dari laptop/backup/Kaggle; validasi SHA dengan `reports/day48_v4/model_registry.json`.
3. Siapkan `class_labels_indices.csv` AudioSet jika pustaka PANNs memerlukannya. Periksa jumlah 527 kelas.
4. Instal backend dengan Python 3.11 dan dependency `backend/requirements.txt` (versi Python ini rekomendasi setup, bukan environment Kaggle yang dibuktikan).
5. Jalankan backend, cek `/api/ready`, jalankan POST WAV nyata, lalu frontend `npm ci && npm run build && npm run dev`. Catat hasil tes.

```powershell
$root = (Get-Location).Path
$registry = Get-Content 'reports/day48_v4/model_registry.json' -Raw | ConvertFrom-Json
$files = @(
  @{ p='models/day48_v4/Cnn14_mAP=0.431.pth'; h=$registry.pretrained_weights_sha256 },
  @{ p='models/day48_v4/urban_panns_mlp_best.pt'; h=$registry.datasets.urban.head_sha256.'urban_panns_mlp_best.pt' },
  @{ p='models/day48_v4/esc50_panns_mlp_best.pt'; h=$registry.datasets.esc50.head_sha256.'esc50_panns_mlp_best.pt' }
)
foreach ($x in $files) {
  if (!(Test-Path -LiteralPath $x.p)) { throw "Missing: $($x.p)" }
  if ((Get-FileHash -LiteralPath $x.p -Algorithm SHA256).Hash -ne $x.h) { throw "SHA mismatch: $($x.p)" }
}
```

## Jalur B — reproduksi training V4

1. Periksa arsip lokal → backup eksternal → Kaggle attach → dataset resmi (urut sesuai recovery). Dataset WAV/metadata tidak ada di repo.
2. Pastikan metadata SHA dan jumlah file cocok; gunakan jalur Kaggle notebook. Set GPU dan internet bila harus mengunduh pretrained CNN14; gunakan checkpoint tepercaya 327.428.481 byte yang SHA-nya cocok.
3. Import dan Run All `notebooks/Day48_NoiseEvent_V4_PANNs_Transfer_Research.ipynb` pada lingkungan kompatibel; jalankan audit fold/embargo sebelum embedding extraction.
4. Model selection validation macro-F1, evaluasi held-out, export `Day48_V4_Models_Reports_Docs.zip` ke `/kaggle/working/day48_noiseevent_v4/`.
5. Bandingkan jumlah audio, split, metrik dan SHA; hash head bisa berubah karena environment sehingga tidak otomatis harus identik byte. Ketidaksesuaian wajib dicatat.

## Batasan klaim

Status: prosedur didokumentasikan, **belum diuji clean-room**. GPU/driver dan paket pip dapat berubah; `panns-inference==0.1.1` dalam backend, Kaggle memakai `panns_inference` yang dipasang saat runtime. Hasil CV resmi tidak tersedia. Lihat [dataset card](dataset_provenance.md), [model card](model_card.md), [recovery](recovery.md).
