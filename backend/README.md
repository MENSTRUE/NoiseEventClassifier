# Backend — FastAPI inference

> **Snapshot audit:** 2026-12-01, branch `main`, commit `3d928663807ca4b3d7915e5b3d3a50f4747f78c6`. Sumber: GitHub repository dan artefak V4 yang terpublikasi. Perubahan lokal setelah commit ini belum termasuk audit.
> **Status:** kode dan laporan diperiksa secara statis; pengujian runtime bersih di Windows, backup kedua, dan checksum berkas biner di laptop **belum diverifikasi secara mandiri**.
## Implementasi nyata

`app/main.py` memuat FastAPI, CORS dan router. `app/api/routes/predict.py` mendefinisikan health terpisah dari model readiness, metadata, dan multipart upload/predict. `app/core/settings.py` membaca path registry dan checkpoint, device, CORS, batas 20 MiB/30 detik. `app/services/audio.py` menangani decoding `soundfile`, mean kanal, resample 32 kHz, crop/pad 4s/5s. `app/services/predictor.py` memuat CNN14 dan dua MLP dengan verifikasi SHA dan torch weights_only; `app/inference/head.py` mendefinisikan `LayerNorm→Linear(512)→GELU→Dropout→Linear`. `app/schemas/prediction.py` menetapkan kontrak JSON.

## API dan error

`GET /api/health` hanya status proses; `/api/models` label dan model registry; `/api/ready` validasi bobot; `POST /api/predict` multipart `dataset=urban|esc50`, `file=<WAV/FLAC>`; hasil `predicted`, `top5`, `pretrained_sha256`. HTTP 413/415/422/503 untuk batas file/format/validasi/model. Skor softmax **belum dikalibrasi**.

## Pengujian dan startup

```powershell
cd 'D:\porto\100 day\day 48'
py -3.11 -m venv backend\.venv
& .\backend\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
& .\backend\.venv\Scripts\python.exe -m pytest backend\tests -q
cd backend
& .\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

`tests/test_api.py`, `test_audio.py`, `test_head.py` tersedia. Hasil clean-room pass **belum diverifikasi**. Pengujian nyata butuh SHA-matched pretrained CNN14, dua trained heads, dan metadata AudioSet CSV 527 baris. Jangan expose `0.0.0.0` ke publik tanpa auth, TLS gateway, rate limiting, logging/security review. Lihat [arsitektur](../docs/id/architecture.md), [deployment](../docs/id/DEPLOYMENT.md), [troubleshooting](../docs/id/troubleshooting.md).
