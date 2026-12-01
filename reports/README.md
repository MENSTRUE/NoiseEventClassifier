# Reports — V4 experiment evidence

> **Snapshot audit:** 2026-12-01, branch `main`, commit `3d928663807ca4b3d7915e5b3d3a50f4747f78c6`. Sumber: GitHub repository dan artefak V4 yang terpublikasi. Perubahan lokal setelah commit ini belum termasuk audit.
> **Status:** kode dan laporan diperiksa secara statis; pengujian runtime bersih di Windows, backup kedua, dan checksum berkas biner di laptop **belum diverifikasi secara mandiri**.
## Audit and metrics directory

`reports/day48_v4/` berisi `*_source_audit.json` (jumlah audio/metadata, SHA metadata), `*_effective_split.csv` dan `*_embargo.json` (leakage), `*_embedding_audit.json`, `*_mlp_history.csv`, `*_validation_selection.json` (pemilihan model), `*_heldout_metrics.json`, `*_heldout_predictions.csv`, `*_per_class_metrics.json`, `*_confusion_matrix.csv`, `model_registry.json`, provenance. Grafik aslinya berada di `assets/plots/day48_v4/`.

## Metrik held-out (bukan validation)

| Dataset | Train | Validation | Test | Validation macro-F1 (MLP) | Held-out accuracy | Held-out macro-F1 | Balanced accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| UrbanSound8K | 7.000 | 816 | 837 | 0,907833 | 0,853047 | 0,864647 | 0,866088 |
| ESC-50 | 1.200 | 398 | 400 | 0,937370 | 0,900000 | 0,898747 | 0,900000 |

Nilai berasal dari JSON, jangan diganti dengan angka hardcode frontend tanpa audit kesesuaian. MLP winner berdasarkan validation macro-F1, test exploratory single-fold dan source-group embargo. Jangan klaim 10/5-fold official CV. Model binary tidak berada di reports GitHub; ZIP output Kaggle tersimpan lokal di `reports/artifacts/` (tidak di Git). Lihat [evaluasi](../docs/id/evaluation.md), [quality audit](../docs/id/audit_quality_gate.md).
