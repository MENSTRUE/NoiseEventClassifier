# Model Card — Day48 V4: PANNs CNN14 frozen + MLP heads

## Intended use

Klasifikasi **satu klip** audio lingkungan/perkotaan untuk riset lokal; output Top-1/Top-5 dan skor model. Bukan alat emergency, deteksi waktu-kejadian, diagnosis, atau layanan produksi.

## Arsitektur, input dan output

Backbone PANNs `Cnn14_mAP=0.431.pth` pretrained AudioSet (frozen, 2048D embedding). Dua MLP head terpisah: Urban 10 kelas dan ESC 50 kelas, `LayerNorm→Linear(512)→GELU→Dropout(0.35)→Linear(n)`. WAV/FLAC input 1–8 kanal dan sample rate 1–192 kHz diterima backend, lalu mono, resample 32 kHz, crop/pad dari awal 4 detik/5 detik. Backend mengembalikan JSON Top-5 softmax, label order **harus dari registry**, bukan urutan alfabet baru.

## Inventaris checkpoint

| ID | Local path (tidak di Git) | SHA-256 dari registry |
|---|---|---|
| CNN14 backbone | `models/day48_v4/Cnn14_mAP=0.431.pth` | `0dc499e40e9761ef5ea061ffc77697697f277f6a960894903df3ada000e34b31` |
| Urban trained MLP | `models/day48_v4/urban_panns_mlp_best.pt` | `44e38ea50c6f704b029f9fa2471224b0428fc5b719bd0e076b03964466c912e1` |
| ESC trained MLP | `models/day48_v4/esc50_panns_mlp_best.pt` | `0e03823c58c1a6b879c447cce3cd0d706704423e82cdf1614cb4cad909e1a3d0` |

**Asal model:** backbone [Zenodo PANNs](https://zenodo.org/records/3987831). Head dilatih dengan notebook V4 di Kaggle; **unduhan publik head belum tersedia**. Prioritas restore head: berkas lokal → backup kedua (belum terverifikasi) → ZIP hasil Kaggle `Day48_V4_Models_Reports_Docs.zip` → training ulang sebagai upaya terakhir. Checkpoint `joblib` untuk LogReg/Ridge ada dalam arsip lokal tetapi **bukan champion**. Tidak ada bobot binary dalam GitHub.

## Hasil dan environment

Urban held-out accuracy 0,85304659, macro-F1 0,86464675, test n=837. ESC accuracy 0,9, macro-F1 0,89874711, test n=400. Python 3.13.16 dan torch 2.11.0+cu130 adalah lingkungan eksperimen Kaggle yang terekam; backend dapat menggunakan environment kompatibel yang belum diuji clean-room.

## Load contract dan smoke test

`GET /api/ready` harus `ready:true`; SHA-256 backbone dan head dicek oleh backend, `embedding_dim=2048`, `nclasses`, `pretrained_sha256` dari checkpoint, `state_dict` strict, lalu `torch.load(weights_only=True)`. File CSV AudioSet `~/panns_data/class_labels_indices.csv` diperlukan oleh library PANNs pada sebagian instalasi. Tes `POST /api/predict` dengan audio eksternal yang sah; satu prediksi tidak menjamin akurasi.

## Bias, keselamatan, lisensi

Subset suara terbatas pada dataset terkurasi; domain shift dan kelas tak dikenal dapat menghasilkan prediksi salah; probabilitas softmax **tidak dikalibrasi**. Kedua dataset berlisensi nonkomersial, ketentuan pretrained weights harus dikaji sebelum redistribusi. `joblib` hanya load dari sumber tepercaya karena pickle dapat mengeksekusi kode.
