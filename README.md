# NoiseEvent Classifier — Day 48 / 100 Days of Projects

> **Snapshot audit:** 2026-12-01, branch `main`, commit `3d928663807ca4b3d7915e5b3d3a50f4747f78c6`. Sumber: GitHub repository dan artefak V4 yang terpublikasi. Perubahan lokal setelah commit ini belum termasuk audit.
> **Status:** kode dan laporan diperiksa secara statis; pengujian runtime bersih di Windows, backup kedua, dan checksum berkas biner di laptop **belum diverifikasi secara mandiri**.

## Ringkasan eksekutif

Prototipe **klasifikasi klip audio** lingkungan dan perkotaan dengan dua taksonomi terpisah: **UrbanSound8K (10 kelas)** serta **ESC-50 (50 kelas)**. Backbone PANNs CNN14 yang **pretrained dari AudioSet dibekukan**, kemudian classifier head MLP **dilatih dengan supervisi** pada masing-masing dataset. Ini **transfer learning / frozen feature extraction**, **bukan** pelatihan penuh CNN14 dari nol ataupun end-to-end fine-tuning.

Aplikasi lokal: **FastAPI** untuk inference dan **React/TypeScript + Vite** untuk antarmuka. Aplikasi tidak mendeteksi interval kejadian sepanjang waktu; output adalah satu label klip dan lima skor kelas.

## Masalah, pengguna, tujuan dan batasan

**Masalah:** audio lapangan sulit disaring secara manual; klasifikasi klip dapat membantu peneliti melakukan eksplorasi awal. **Pengguna:** pembelajar ML, peneliti, pengembang demo akustik. **Tujuan:** pipeline auditable dari dataset resmi ke model dan aplikasi; membandingkan classifier embedding secara transparan. **Non-goals:** perangkat keselamatan, sistem darurat, diagnosis medis, surveillance, kalibrasi probabilitas, sound event detection bertimestamp, atau layanan produksi publik.

## Before → Now → Next

| Tahap | Bukti dan status |
|---|---|
| Before | Eksperimen V3 melatih CNN dari awal; laporan historis disimpan terpisah, hasil V3 bukan hasil V4. README lama masih menyatakan `TRAINING NOT STARTED`; pernyataan tersebut sudah usang. |
| Now | Notebook V4, metadata valid 8.732 + 2.000, split audit dan held-out metrics terarsip; backend dan frontend tersedia di GitHub. User telah memperlihatkan prediksi aplikasi pada komputer lokal, bukan tes independen. |
| Next | Reproducible Windows clean-room test, official 10-fold/5-fold evaluation, kalibrasi, uji domain shift, pengecekan lisensi dan backup kedua. |

## Status fitur (per 1 Desember 2026)

| Fitur | Kode di repo | Bukti run / batasan |
|---|---|---|
| Dataset discovery + source-group embargo | Ya, notebook V4 | Audit Kaggle dan split CSV tersedia |
| Logistic, Ridge, MLP comparison | Ya | Validation selection CSV/JSON tersedia |
| Frozen PANNs + trained MLP | Ya | SHA-256 tercatat di model registry; bobot tidak di repo |
| API `/api/health`, `/api/models`, `/api/ready`, `/api/predict` | Ya | Screenshot user membuktikan satu jalur inference lokal; tes environment bersih belum dilakukan |
| Upload WAV/FLAC, pemilih model, Top-5 | Ya | React source dan screenshot tersedia |
| Full cross-validation | Tidak | Belum dilaksanakan |
| Deployment publik, autentikasi, rate limit | Tidak | Belum tersedia |

## Arsitektur

```mermaid
flowchart TD
    A[WAV / FLAC, <=20 MiB, <=30 s] --> B[FastAPI validation and decoding]
    B --> C[Mono and 32 kHz resample]
    C --> D[Leading crop or zero padding: 4s / 5s]
    D --> E[PANNs CNN14 AudioSet pretrained - frozen]
    E --> F[2048-dimensional embedding]
    F --> G{Dataset selected}
    G --> H[UrbanSound8K trained MLP - 10 classes]
    G --> I[ESC-50 trained MLP - 50 classes]
    H --> J[Softmax / Top-5 JSON]
    I --> J
    J --> K[React / Vite result panel]
```

**Alur request:** browser mengirim multipart `dataset=urban|esc50` dan `file`. FastAPI membatasi file maksimal 20 MiB, durasi maksimal 30 detik, dan validasi decoder. Audio menjadi mono, di-resample ke 32.000 Hz, crop/pad awal 4 detik Urban atau 5 detik ESC-50; CNN14 menghasilkan embedding 2.048-D; MLP menghasilkan logits lalu softmax Top-5. `softmax` **tidak dikalibrasi**, sehingga bukan tingkat kepastian atau ukuran keselamatan.

## Dataset dan provenance

- [UrbanSound8K — official project](https://urbansounddataset.weebly.com/urbansound8k.html) — 8.732 rekaman, 10 kelas, 10 fold; CC BY-NC 3.0 menurut dokumentasi dataset; izin redistribusi perlu diperiksa sebelum publikasi audio.
- [ESC-50 — repository resmi](https://github.com/karolpiczak/ESC-50) — 2.000 rekaman, 50 kelas, 5 fold; lisensi dataset keseluruhan CC BY-NC 3.0; klip individual memiliki atribusi tambahan.
- [PANNs — kode riset resmi](https://github.com/qiuqiangkong/audioset_tagging_cnn), [checkpoint CNN14 di Zenodo](https://zenodo.org/records/3987831); lisensi bobot pretrained perlu dikaji tersendiri.
- [Dataset Kaggle terpasang pada notebook](https://www.kaggle.com/datasets/loliwibu/noiseevent-classifier-dataset) — lokasi/mirror kerja; versi/commit dataset Kaggle yang tepat **belum dicatat**.
- [Standar dokumentasi](https://github.com/MENSTRUE/documentation) dan [master prompt](https://github.com/MENSTRUE/documentation/blob/main/prompts/MASTER_PROMPT_DOKUMENTASI.md).

**Artefak audit:** `reports/day48_v4/*_source_audit.json`, `*_effective_split.csv`, `*_embargo.json`. File audio mentah **tidak masuk repo**. Notebook memakai path Kaggle `/kaggle/input/datasets/loliwibu/noiseevent-classifier-dataset`; arsip kerja Windows historis disebut dalam `docs/DATASET_REGISTRY.md` sebagai `D:\porto\100 day\Environment_Datasets\Day48_NoiseEvent_Classifier`, tetapi keberadaan lokasi itu pada mesin sekarang **belum dicek**. Lihat [dataset card](docs/id/dataset_provenance.md).

## Split, leakage dan desain eksperimen

- Seed 42, split berdasarkan fold asli: Urban train folds 1–8, val 9, test 10; ESC train 1–3, val 4, test 5.
- Tidak mengganti nomor fold resmi, tetapi **embargo** sumber tumpang tindih: Urban 79 baris, ESC 2 baris. Ini **modifikasi protokol**, bukan cross-validation resmi.
- Pemilihan champion berdasarkan **validation macro-F1**. Test dilakukan setelah pemilihan; namun test fold V3 historis sudah pernah dilihat, sehingga perbandingan V4 bersifat **eksploratif**, bukan blind external benchmark.
- Pembanding: Logistic Regression, Ridge, dan MLP; keduanya memenangkan seleksi dengan MLP.

## Hasil eksperimen yang tercatat

| Dataset | Train | Validation | Test | Validation macro-F1 (MLP) | Held-out accuracy | Held-out macro-F1 | Balanced accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| UrbanSound8K | 7.000 | 816 | 837 | 0,907833 | 0,853047 | 0,864647 | 0,866088 |
| ESC-50 | 1.200 | 398 | 400 | 0,937370 | 0,900000 | 0,898747 | 0,900000 |

Sumber angka: [`model_registry.json`](reports/day48_v4/model_registry.json), [`urban_heldout_metrics.json`](reports/day48_v4/urban_heldout_metrics.json), [`esc50_heldout_metrics.json`](reports/day48_v4/esc50_heldout_metrics.json). **Validation macro-F1** berbeda dari held-out **accuracy**; angka tidak boleh dipertukarkan. Analisis per kelas ada di `reports/day48_v4/*_per_class_metrics.json` dan confusion matrix CSV.

### Visual bukti asli

![Confusion matrix UrbanSound8K](assets/plots/day48_v4/urban_confusion.png)

*Gambar 1 — Confusion matrix hasil UrbanSound8K V4, tidak dibuat ulang atau disimulasikan.*

![Confusion matrix ESC-50](assets/plots/day48_v4/esc50_confusion.png)

*Gambar 2 — Confusion matrix hasil ESC-50 V4. Perhatikan klasifikasi 50 kelas harus ditafsirkan terpisah dari UrbanSound8K.*

![Tampilan aplikasi lokal — screenshot yang ada di repository](assets/screenshots/Screenshot%202026-12-01%20220457.png)

*Gambar 3 — Screenshot frontend yang tersimpan di GitHub. Tanggal screenshot mengacu pada nama berkas, bukan audit deployment.*

## Model, checksum, dan pemulihan

Di laptop pembuat, checkpoint MLP dilaporkan pada `models/day48_v4/`; **binary tidak dilacak GitHub**. Backbone `Cnn14_mAP=0.431.pth` harus diambil dari sumber resmi atau backup. Lokasi model tidak boleh ditebak dari nama. Backend akan mengecek SHA-256 registry, shape embedding, label order, dan perbedaan checkpoint. Detail serta checksum ada di [model card](docs/id/model_card.md), [model registry](models/README.md), dan [recovery runbook](docs/id/recovery.md).

## Instalasi singkat (Windows PowerShell)

```powershell
# Clone: lakukan hanya jika belum memiliki repo lokal.
git clone https://github.com/MENSTRUE/NoiseEventClassifier.git
cd NoiseEventClassifier
py -3.11 -m venv backend\.venv
& .\backend\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
# Pastikan checkpoint sesuai registry tersedia SEBELUM inference.
& .\backend\.venv\Scripts\python.exe -m pytest backend\tests -q
cd backend
& .\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

**Terminal kedua:**

```powershell
cd 'D:\porto\100 day\day 48\frontend'  # gunakan path proyek lokal yang benar
npm ci
npm run build
npm run dev
```

Frontend: `http://127.0.0.1:5173`; backend: `http://127.0.0.1:8000/docs`. **Jangan menganggap `/api/health` membuktikan model siap**. Cek `/api/ready` dan prediksi asli; lihat [deployment](docs/id/DEPLOYMENT.md) dan [reproducibility](docs/id/reproducibility.md).

## API, keamanan dan privasi

- `GET /api/health`: status proses API, bukan verifikasi model.
- `GET /api/models`: metadata label dan metrik dari registry.
- `GET /api/ready`: memuat dan memverifikasi backbone dan dua head; HTTP 503 jika gagal.
- `POST /api/predict`: multipart, `dataset=urban|esc50` + file `.wav/.flac`, max 20 MiB, max durasi 30 s. Contoh di [arsitektur](docs/id/architecture.md).
- Sumber kode tidak menulis audio upload ke disk pada jalur normal; **privasi end-to-end belum diuji**. CORS terbatas ke localhost secara default. Tidak ada autentikasi maupun rate limiting; **jangan expose API langsung ke internet**.
- File checkpoint dan `joblib` hanya dimuat dari sumber tepercaya. Lisensi kode saat ini **belum dipilih**; `LICENSE` di repo merupakan placeholder, bukan MIT yang sah.

## Struktur sumber aktual (dipadatkan)

```text
README.md, AGENTS.md, LICENSE, .env.example, .gitignore
notebooks/Day48_NoiseEvent_V4_PANNs_Transfer_Research.ipynb
models/README.md                    # Bobot lokal, tidak berada dalam repo
reports/day48_v4/                  # Audit, metrics, history, registry
assets/plots/day48_v4/             # Dua confusion matrices
assets/screenshots/                # Dua screenshot aplikasi
backend/app/{api,core,inference,schemas,services}/, backend/tests/
frontend/src/{pages,services,types,styles}/, frontend/package.json
frontend/node_modules/, frontend/dist/  # TERLANJUR TRACKED: audit hygiene
scripts/install_fullstack.ps1

 docs/id/, docs/en/                # Dokumentasi ini ketika terpasang
```

## Testing, keterbatasan, roadmap

Validasi statis kode dan artefak dilakukan pada snapshot; tes backend mandiri dan build frontend **belum dijalankan pada checkout GitHub bersih**. `frontend/node_modules/` dan `frontend/dist/` saat ini muncul di git tree (lebih dari 5.000 entri total); hapus dari Git di **tugas maintenance terpisah**, bukan di commit dokumentasi. Evaluasi cross-fold dan domain shift belum ada. Kinerja satu file audio tidak membuktikan 85–90% pada audio liar. Prioritas selanjutnya: checksum backup, clean room test, audit format audio, kalibrasi, evaluasi lintas fold, keputusan lisensi.

## FAQ ringkas

**Apakah ini fine-tuning CNN14?** Tidak; CNN14 dibekukan, MLP dilatih dari awal. **Mengapa ESC-50 90%?** Itu akurasi pada test fold eksploratif berisi 400 klip, bukan cross-validation resmi. **Apakah boleh komersial?** Jangan berasumsi boleh; dataset CC BY-NC 3.0 dan lisensi bobot/kode perlu diverifikasi. **Bagaimana jika laptop rusak?** Gunakan [recovery runbook](docs/id/recovery.md); model MLP memerlukan backup eksternal, karena belum tersedia di GitHub.

## Indeks dokumentasi

- **Bahasa Indonesia:** [Docs index](docs/id/README.md) · [Dataset card](docs/id/dataset_provenance.md) · [Metodologi](docs/id/methodology.md) · [Eksperimen](docs/id/experiments.md) · [Model card](docs/id/model_card.md) · [Evaluasi](docs/id/evaluation.md) · [Arsitektur](docs/id/architecture.md) · [Reproduksibilitas](docs/id/reproducibility.md) · [Deployment](docs/id/DEPLOYMENT.md) · [Recovery](docs/id/recovery.md) · [Troubleshooting](docs/id/troubleshooting.md) · [Limitasi](docs/id/limitations.md).
- **English:** [Documentation index](docs/en/README.md).
- **Komponen:** [Backend](backend/README.md) · [Frontend](frontend/README.md) · [Models](models/README.md) · [Notebook](notebooks/README.md) · [Reports](reports/README.md) · [Assets](assets/README.md) · [Scripts](scripts/README.md).
- [Audit QA](docs/id/audit_quality_gate.md) · [Standar dokumentasi](https://github.com/MENSTRUE/documentation/blob/main/prompts/MASTER_PROMPT_DOKUMENTASI.md).

## Lisensi dan kredit

`LICENSE` saat ini belum menetapkan izin penggunaan kode. Dataset UrbanSound8K dan ESC-50 tunduk lisensi **CC BY-NC 3.0**; kredit pengarang dan pemilik klip asli tetap wajib. Model CNN14 berasal dari riset PANNs/AudioSet dan bobot Zenodo. Periksa lisensi resmi setiap artefak sebelum redistribusi atau penggunaan komersial. Dokumentasi tidak memberikan izin baru atas materi pihak ketiga.
