# Local deployment and production readiness

**Requirements:** Windows PowerShell, Git, compatible Python (3.11 suggested for local installation, not a proven Kaggle reproduction version), Node/npm, two verified trained heads and CNN14, and 527-row AudioSet label CSV if PANNs requires it. Environment variables: `NOISEEVENT_PANNS_CHECKPOINT`, `NOISEEVENT_DEVICE`, `NOISEEVENT_CORS_ORIGINS` are read via `os.environ`. Merely copying `.env.example` does **not** load it automatically.

Backend:

```powershell
cd 'D:\porto\100 day\day 48'
py -3.11 -m venv backend\.venv
& .\backend\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
& .\backend\.venv\Scripts\python.exe -m pytest backend\tests -q
cd backend
& .\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Frontend, separate terminal:

```powershell
cd 'D:\porto\100 day\day 48\frontend'
npm ci
npm run build
npm run dev
```

Use `http://127.0.0.1:5173` and `http://127.0.0.1:8000/docs`; validate `GET /api/ready` plus real POST inference. Static frontend build is **not** a production deployment. The current app has no auth, rate limiting, HTTPS gateway, production logging policy or externally audited security model. Do not expose port 8000 to the Internet; dataset licensing CC BY-NC 3.0 also warrants noncommercial restrictions. See [architecture](architecture.md), [reproducibility](reproducibility.md) and [troubleshooting](troubleshooting.md).
