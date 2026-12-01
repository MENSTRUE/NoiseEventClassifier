# Menjalankan lokal dan batasan deployment

## Prasyarat

Windows PowerShell, Git, Python kompatibel (disarankan 3.11 untuk backend), Node.js/npm, serta 3 checkpoint terverifikasi dan metadata AudioSet. `NOISEEVENT_PANNS_CHECKPOINT` untuk override lokasi backbone, `NOISEEVENT_DEVICE=cpu|cuda`, `NOISEEVENT_CORS_ORIGINS` untuk asal frontend. `.env.example` di repo harus diperiksa; backend membaca env sistem langsung melalui `os.environ`, bukan otomatis memuat `.env`.

## Backend

```powershell
cd 'D:\porto\100 day\day 48'
py -3.11 -m venv backend\.venv
& .\backend\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
& .\backend\.venv\Scripts\python.exe -m pytest backend\tests -q
cd backend
& .\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

## Frontend (terminal terpisah)

```powershell
cd 'D:\porto\100 day\day 48\frontend'
npm ci
npm run build
npm run dev
```

Buka `http://127.0.0.1:5173`, Swagger `http://127.0.0.1:8000/docs`; jalankan readiness test dan satu upload eksternal. Build produksi statis belum sama dengan deployment server produksi.

## Kesiapan dan keamanan

Status *local prototype*. Tidak ada autentikasi, throttling, HTTPS termination, reverse-proxy atau observability produksi. Jangan ubah `--host 127.0.0.1` menjadi `0.0.0.0` tanpa menambah kontrol keamanan. Browser tidak harus menyimpan file, tetapi review log/proxy dan kebijakan retention diperlukan sebelum layanan publik. Lisensi dataset CC BY-NC 3.0 menghambat penggunaan komersial.

Lihat [arsitektur](architecture.md), [reproducibility](reproducibility.md) dan [troubleshooting](troubleshooting.md).
