# Day 48 — Menjalankan aplikasi lokal (Indonesia)

## Komponen dan status

- Dataset original dan pipeline training: tersedia melalui Kaggle notebook V4 yang sudah dijalankan pengguna.
- PANNs CNN14 backbone: memerlukan **file pretrained yang sama persis dengan training**. Checksumnya tercatat dalam `reports/day48_v4/model_registry.json`.
- Dua MLP head hasil training: `models/day48_v4/urban_panns_mlp_best.pt`, `models/day48_v4/esc50_panns_mlp_best.pt`.
- Backend FastAPI: diimplementasikan pada paket ini, harus diuji pada Windows dengan checkpoint asli.
- Frontend React: diimplementasikan pada paket ini, harus diuji bersama API lokal.

## Prasyarat

Windows PowerShell, Python 3.11 (disarankan), Node.js 20+, npm, koneksi internet untuk instal dependensi. CPU dapat dipakai (lebih lambat). PANNs `panns-inference` memerlukan versi pustaka audio yang kompatibel; cek error instal jika environment berbeda.

## Bobot PANNs: wajib, tanpa retraining

Notebook V4 mengunduh `Cnn14_mAP=0.431.pth` dari Zenodo (`https://zenodo.org/records/3987831`). File backbone ini **tidak ada dalam ZIP training 9 MB**, karena berukuran sekitar 327 MB. Unduh file dari sumber tepercaya atau salin dari cache Kaggle. Letakkan file di `models/day48_v4/Cnn14_mAP=0.431.pth`. SHA256 harus sama persis dengan `pretrained_weights_sha256` di registry; API menolak bobot berbeda. **Jangan** menjalankan inference menggunakan random weights.

Gunakan installer `scripts/install_fullstack.ps1` terlebih dahulu dari ZIP rilis. Lalu:

```powershell
cd "D:\porto\100 day\day 48"
py -3.11 -m venv backend\.venv
& .\backend\.venv\Scripts\python.exe -m pip install --upgrade pip
& .\backend\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
cd backend
& .\.venv\Scripts\python.exe -m pytest -q
& .\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Terminal VS Code kedua:

```powershell
cd "D:\porto\100 day\day 48\frontend"
npm install
npm run build
npm run dev
```

Buka `http://127.0.0.1:5173`. Periksa `http://127.0.0.1:8000/api/ready` (harus 200 setelah model benar-benar dimuat; 503 jika checkpoint bermasalah). API docs `http://127.0.0.1:8000/docs`.

## Smoke test inference nyata

Pilih WAV atau FLAC asli berdurasi maksimal 30 detik dan ukurannya maksimal 20 MiB, lalu lakukan inference di web. Atau gunakan PowerShell:

```powershell
# Sesuaikan path file dengan audio legal yang kamu miliki
curl.exe -X POST "http://127.0.0.1:8000/api/predict" -F "dataset=urban" -F "file=@C:\path\to\sample.wav"
```

Jika sukses, JSON berisi `predicted`, `top5`, `pretrained_sha256`, `score_note`. Tidak ada klaim bahwa model bekerja dengan akurasi benchmark di audio di luar dataset. Softmax tidak dikalibrasi sebagai kepercayaan probabilistik. Aplikasi belum punya login, proteksi rate-limit, pemantauan produksi, atau validasi audio lapangan; jangan buka ke internet publik.

## Troubleshooting

- `503 pretrained checkpoint missing`: taruh bobot CNN14 di lokasi yang dijelaskan; tidak perlu training ulang.
- `503 SHA256 mismatch`: file PANNs atau MLP berbeda dari registry; cek artefak asli.
- `module panns_inference not found`: instal `backend/requirements.txt` di virtualenv yang sama dengan server.
- `No module named app`: jalankan Uvicorn dari folder `backend`.
- `Failed to fetch`: nyalakan backend di port 8000 dan frontend Vite 5173.
- `422 audio`: periksa ekstensi, durasi, metadata WAV/FLAC.
- File ZIP rilis berisi source saja; checkpoint pengguna tetap lokal, tidak dipublikasikan di GitHub.
