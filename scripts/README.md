# Scripts dan instalasi aman

> **Snapshot audit:** 2026-12-01, branch `main`, commit `3d928663807ca4b3d7915e5b3d3a50f4747f78c6`. Sumber: GitHub repository dan artefak V4 yang terpublikasi. Perubahan lokal setelah commit ini belum termasuk audit.
> **Status:** kode dan laporan diperiksa secara statis; pengujian runtime bersih di Windows, backup kedua, dan checksum berkas biner di laptop **belum diverifikasi secara mandiri**.
## Existing automation

`scripts/install_fullstack.ps1` memasang file dalam folder root proyek yang sudah memiliki `.git` dan registry, menyimpan backup untuk file yang berubah di folder temporary, menjaga README/AGENTS yang ada. Installer ini merupakan bagian dari setup historis, **bukan recovery lengkap**. `scripts/README_FULLSTACK.md` menjelaskan paket historis. Jangan menjalankan kembali installer jika proyek sudah berisi versi backend/frontend yang disunting tanpa membaca diff dan backup.

## Documentation-only delivery

Arsip ZIP dokumentasi yang dikirim bersama audit membawa `scripts/install_documentation.ps1` sebagai helper di luar repository. Script helper ini tidak disalin ke repo karena tugas ini hanya mengubah Markdown. Jalankan dengan `-Apply` setelah melihat preview; installer hanya mengubah `.md` dan menyalin `.md` ke lokasi standar, membuat backup sebelum overwrite, dan tidak menyentuh API, notebook, checkpoint, dataset, atau frontend source. Jalankan `git diff` manual sebelum commit.

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File '.\scripts\install_documentation.ps1' -ProjectRoot 'D:\porto\100 day\day 48' -PackageRoot 'C:\path\to\extracted_package'
# Re-run with -Apply only after reviewing proposed file list
```

Lihat [recovery runbook](../docs/id/recovery.md) dan [QA](../docs/id/audit_quality_gate.md).
