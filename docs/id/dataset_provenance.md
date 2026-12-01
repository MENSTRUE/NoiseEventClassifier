# Dataset card — Asal, lisensi, audit, dan pemulihan

## Sumber, versi, dan hak penggunaan

| Properti | UrbanSound8K | ESC-50 |
|---|---|---|
| Penyelenggara | NYU / Justin Salamon dkk. | Karol J. Piczak |
| URL asli | https://urbansounddataset.weebly.com/urbansound8k.html | https://github.com/karolpiczak/ESC-50 |
| Data yang diaudit | 8.732 klip WAV, 10 kelas, fold 1–10 | 2.000 WAV, 50 kelas, fold 1–5 |
| Lisensi | CC BY-NC 3.0, perlu cek lisensi audio asal | CC BY-NC 3.0 untuk dataset keseluruhan, atribusi klip per sumber |
| Versi arsip / tanggal akses | **Belum tercatat** | Checkout dataset asli `ESC-50-master`, commit/tag belum tercatat |
| SHA metadata | `b207f7a53f9e5eb02a5dd71d58fb8b66c88c24c0637b926dc72d9d400a6a2354` | `ca660da60191a97de289983a05821c9382d852a38a2ba8428980816b68cf6246` |

Catatan: SHA di atas adalah **file metadata**, bukan SHA seluruh dataset/arsip. Lisensi kode proyek `LICENSE` belum dipilih; jangan menganggap dataset boleh dipakai komersial.

## Lokasi, ukuran, dan backup

- **Kaggle input yang digunakan:** `/kaggle/input/datasets/loliwibu/noiseevent-classifier-dataset/sources/UrbanSound8K/UrbanSound8K` dan `/sources/ESC-50_original/ESC-50-master` di bawah root yang sama.
- **Folder arsip Windows yang terdokumentasi historis:** `D:\porto@ day\Environment_Datasets\Day48_NoiseEvent_Classifier` dengan `UrbanSound8K.tar.gz` dan `ESC-50_original.zip`. Keberadaan file ini di Windows saat ini **belum diverifikasi**.
- **Ukuran arsip byte dan SHA arsip:** belum tercatat. **Backup kedua** pada perangkat/cloud berbeda: belum terverifikasi. Kaggle Input bukan jaminan snapshot permanen pribadi.
- **Redistribusi:** jangan mengupload WAV mentah ke GitHub/release tanpa pemeriksaan ketentuan lisensi per dataset/klip.

## Label, unit, dan desain split

Unit target adalah **kelas klip** (bukan event timestamp, bukan multilabel). Urban label berurutan: `air_conditioner, car_horn, children_playing, dog_bark, drilling, engine_idling, gun_shot, jackhammer, siren, street_music`; ESC 50 label persis mengikuti `label_order` di `model_registry.json`. Hindari menerjemahkan label saat inferensi.

Split Urban: train 7000 / validation 816 / test 837 / embargo 79. ESC: train 1200 / validation 398 / test 400 / embargo 2. Yang dikeluarkan dari training hanya sumber rekaman yang overlap; sumber `.wav` tetap utuh. Detail lihat `reports/day48_v4/{urban,esc50}_embargo.json` dan `*_effective_split.csv`. Pengujian bukan cross-validation resmi.

## Retrieval & recovery tanpa download ulang

1. Periksa arsip lokal di path historis; catat checksum SHA-256 baru dan jumlah file.
2. Jika tidak ada, cari **backup kedua** (lokasi belum tercatat) dan bandingkan SHA serta metadata.
3. Jika belum ada, pulihkan dataset terlampir di Kaggle atau sumber primer di atas sesuai lisensi; jangan berasumsi versi mirror identik.
4. Audit ulang jumlah, audio decodable, folder metadata, `fold` dan `fsID`/`src_file` sebelum menjalankan notebook.
5. Jika metadata SHA berbeda, **hentikan klaim reproduksi identik**; dokumentasikan revisi data yang berbeda.

Lihat [metodologi](methodology.md), [evaluasi](evaluation.md), dan [recovery](recovery.md).
