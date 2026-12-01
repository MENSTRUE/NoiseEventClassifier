# Audit mutu dokumentasi dan implementasi — 2026-12-01

## Ruang audit dan baseline

GitHub `MENSTRUE/NoiseEventClassifier`, branch main commit `3d928663807ca4b3d7915e5b3d3a50f4747f78c6`. Standar: `MENSTRUE/documentation/prompts/MASTER_PROMPT_DOKUMENTASI.md`. Tree GitHub diaudit; terdapat **5.511 entri tree** (termasuk `frontend/node_modules/`, `frontend/dist/`). Notebook V4, source API/React, registry dan metrik JSON dibaca. Binary checkpoint pada disk pengguna dan Kaggle private tidak tersedia untuk hash ulang; screenshot dan laporan Kaggle adalah bukti tidak langsung.

## Matriks klaim → bukti → status → risiko

| Klaim | Bukti di repo | Status | Risiko/tindakan |
|---|---|---|---|
| Training V4 selesai dan MLP dipilih | `model_registry.json`, `*_validation_selection.json`, notebook | **PASS: evidence present** | README lama `TRAINING NOT STARTED` usang; ganti lewat paket docs |
| Urban accuracy 85.304659% | `urban_heldout_metrics.json` | **PASS** | Tetap sebut exploratory single fold |
| ESC accuracy 90% | `esc50_heldout_metrics.json` | **PASS** | Tidak sama dengan official CV |
| CNN14 frozen, train MLP | notebook V4, `backend/app/services/predictor.py` | **PASS static** | Jangan klaim fine-tuning |
| Full pretrained/MLP binaries available to clone | `.gitignore`, Git tree tidak memuat `.pt` | **FAIL** | Perlu backup atau release terverifikasi; jangan buat URL fiktif |
| Source datasets available on original archives | `*_source_audit.json`, `docs/DATASET_REGISTRY.md` | **PARTIAL** | Version/date/full raw SHA dan backup belum diketahui |
| Backend implements real `/api/predict` | `backend/app/api/routes/predict.py`, `services/predictor.py` | **PASS static** | Runtime Windows clean-room belum diuji |
| Frontend uses genuine API | `frontend/src/services/api.ts`, `App.tsx` | **PASS static** | UI success via screenshot/chat, bukan independent CI |
| API ready with model on every machine | No CI/clean-room evidence | **UNKNOWN** | Restore 3 weights + 527 AudioSet CSV then test |
| Noncommercial dataset licenses | ESC source LICENSE; Urban upstream metadata | **PASS source license** | Model/code licensing separately unresolved |
| Project code MIT licensed | Root `LICENSE` reads `LICENSE NOT YET SELECTED` | **FAIL** | Do not assert MIT; owner must choose legal terms |
| Frontend dependencies excluded from Git | Git tree `frontend/node_modules`, `dist` | **FAIL** | Hygiene fix in separate code-maintenance task |
| Off-device backup tested | No backup inventory/test artifact | **UNKNOWN** | Record external location and successful restore date |

## QA gates

| Gate | Audit outcome |
|---|---|
| Actual repository paths | PASS — paths obtained from GitHub tree |
| Provenance source metadata | PASS — hashes and counts in reports |
| Raw dataset exact version + archive SHA | UNKNOWN |
| Model architecture and SHA registry | PASS — recorded; binary rehash UNKNOWN |
| Metric cross-check | PASS — data from heldout JSON and validation selection |
| Full-fold cross-validation | FAIL — not implemented |
| Windows clean-room backend/frontend tests | UNKNOWN |
| Deployment externally secured | FAIL — no auth/rate-limit/public readiness |
| GitHub content hygiene | FAIL — tracked `node_modules`/`dist` |
| Backup & disaster recovery drill | UNKNOWN |
| License declaration for project code | FAIL — placeholder LICENSE |
| Documentation internal link syntax | PASS in generated ZIP; external availability requires online spot checks |

## Follow-up acceptance criteria

1. Restore 3 checkpoints from independent backup, run SHA check and inference on clean clone; record Python/torch versions.
2. Put dataset archive version, SHA archive and verified second-backup path in registry.
3. Run both API tests and frontend production build cleanly; record command logs.
4. Approve license for code separately after reviewing upstream dataset and weights restrictions.
5. Remove tracked dependency/build outputs in a separate, reviewed Git change; preserve user local files.
6. Run full 10/5-fold CV and external evaluation as new experiment, not retroactive V4 metrics.

No source code, checkpoint or dataset is modified by this documentation package.
