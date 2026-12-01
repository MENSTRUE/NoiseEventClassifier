# Architecture, API and data flow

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

## Implemented modules

FastAPI `backend/app/main.py` creates the app, CORS and routes. `api/routes/predict.py` validates multipart audio, dataset type and HTTP errors. `services/audio.py` decodes and resamples; `services/predictor.py` validates registry SHA, loads pretrained CNN14 and both trained MLP heads and performs prediction. `inference/head.py` holds the exact head structure.

React UI resides in `frontend/src/pages/App.tsx`, API calls in `frontend/src/services/api.ts`; it supports dataset selection, WAV/FLAC upload, WAV browser audio playback, errors/loading, Top-5 and copying JSON. Vite proxies `/api` from port 5173 to port 8000.

| Route | Request/response or limitation |
|---|---|
| `GET /api/health` | Process online, **does not load or confirm weights** |
| `GET /api/models` | Registry-backed metadata, 503 on registry error |
| `GET /api/ready` | Loads/validates CNN14 and both MLP heads, 200 `ready:true` or 503 `reason` |
| `POST /api/predict` | Multipart `dataset=urban|esc50` and `file` WAV/FLAC; Top-5 prediction JSON |

HTTP 413 size >20 MiB, 415 extension, 422 invalid dataset/audio, 503 unavailable model. Default CORS origins are local `localhost:5173` and `127.0.0.1:5173`. No auth, rate limits, public SSL termination or disk persistence in the normal upload pipeline. Public hosting **not verified**.

```powershell
Invoke-RestMethod 'http://127.0.0.1:8000/api/health'
Invoke-RestMethod 'http://127.0.0.1:8000/api/ready'
curl.exe -X POST 'http://127.0.0.1:8000/api/predict' -F 'dataset=esc50' -F 'file=@C:\path\to\test.wav'
```

See [deployment](DEPLOYMENT.md) and [troubleshooting](troubleshooting.md).
