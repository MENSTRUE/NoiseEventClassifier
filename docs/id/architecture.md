# Arsitektur sistem, API, dan data flow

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

## Komponen riil

- Backend `backend/app/main.py`: FastAPI dan CORS localhost default. `api/routes/predict.py`: validasi upload. `services/audio.py`: decode, mono, resample dan crop/pad. `services/predictor.py`: SHA registry, loading backbone/head, inference. `inference/head.py`: arsitektur head.
- Frontend `frontend/src/pages/App.tsx`: memilih dataset, upload, player WAV, loading/error, Top-5, copy JSON. `src/services/api.ts` melakukan fetch ke `/api/models` dan POST `/api/predict`; Vite proxy dari port 5173 ke port 8000.

## Kontrak API

| Method & path | Hasil / batasan |
|---|---|
| `GET /api/health` | `status: online`; tidak memuat model. |
| `GET /api/models` | Dua metadata model, label, heldout metrics; 503 jika registry tidak tersedia. |
| `GET /api/ready` | Memuat backbone dan dua head serta SHA; 200 `ready:true` atau 503 dengan `reason`. |
| `POST /api/predict` | `multipart/form-data`: `dataset=urban|esc50`, `file=<WAV/FLAC>`; JSON `predicted`, `top5`, durasi, SHA, peringatan. |

Status error: 415 ekstensi tak didukung, 413 ukuran >20 MiB, 422 dataset/filename/audio invalid, 503 model unavailable. CORS local origin default `http://localhost:5173,http://127.0.0.1:5173`; tidak ada rate limit/auth. Setiap request decoding menggunakan memori; server tidak menyimpan upload dalam flow normal. Cloud deployment belum dikonfigurasi.

## PowerShell sample

```powershell
Invoke-RestMethod 'http://127.0.0.1:8000/api/health'
Invoke-RestMethod 'http://127.0.0.1:8000/api/ready'
curl.exe -X POST 'http://127.0.0.1:8000/api/predict' -F 'dataset=esc50' -F 'file=@C:\path\to\test.wav'
```

Gunakan WAV yang lisensinya jelas. Hasil Top-1 tidak dijamin benar. Lihat [deployment](DEPLOYMENT.md) dan [troubleshooting](troubleshooting.md).
