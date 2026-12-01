# Frontend — React + TypeScript + Vite

> **Snapshot audit:** 2026-12-01, branch `main`, commit `3d928663807ca4b3d7915e5b3d3a50f4747f78c6`. Sumber: GitHub repository dan artefak V4 yang terpublikasi. Perubahan lokal setelah commit ini belum termasuk audit.
> **Status:** kode dan laporan diperiksa secara statis; pengujian runtime bersih di Windows, backup kedua, dan checksum berkas biner di laptop **belum diverifikasi secara mandiri**.
## Modul dan alur pengguna

`src/pages/App.tsx` menangani pemilih Urban/ESC, upload drag/drop WAV/FLAC, validasi file <=20 MiB, player lokal WAV, loading/empty/error state, visual Top-5, salin JSON. `src/services/api.ts` memanggil `/api/models` (metadata) dan `/api/predict` (multipart); `src/types/index.ts` menjaga kontrak response. `src/styles/main.css` mengatur dark responsive visual. `vite.config.ts` memproxy `/api` ke backend port 8000.

## Setup, build dan testing

```powershell
cd 'D:\porto\100 day\day 48\frontend'
node --version
npm --version
npm ci
npm run build
npm run dev
```

URL local `http://127.0.0.1:5173`. Tidak ada automated frontend test suite pada snapshot; source tersedia dan screenshot UI di `assets/screenshots/`. `Metadata connected` hanya menandakan `/api/models` sukses; cek `/api/ready` dan output inference untuk memastikan model berfungsi. Runtime production/deployment publik belum diverifikasi.

## Security, hygiene dan known gaps

Jangan menyebut UI sebagai safety-grade. Softmax bukan confidence terkalibrasi. Repository **melacak** `frontend/node_modules/` dan `frontend/dist/` saat audit, sebuah hygiene issue; penanganan penghapusan harus menjadi commit terpisah, bukan perubahan dokumentasi. Frontend tidak memiliki login/auth, server endpoint harus tetap lokal. Lihat [API](../docs/id/architecture.md), [deployment](../docs/id/DEPLOYMENT.md) dan [quality gate](../docs/id/audit_quality_gate.md).
