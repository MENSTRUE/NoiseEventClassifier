# Notebooks — V4 research notebook

> **Snapshot audit:** 2026-12-01, branch `main`, commit `3d928663807ca4b3d7915e5b3d3a50f4747f78c6`. Sumber: GitHub repository dan artefak V4 yang terpublikasi. Perubahan lokal setelah commit ini belum termasuk audit.
> **Status:** kode dan laporan diperiksa secara statis; pengujian runtime bersih di Windows, backup kedua, dan checksum berkas biner di laptop **belum diverifikasi secara mandiri**.
## Notebook dan cell order

`Day48_NoiseEvent_V4_PANNs_Transfer_Research.ipynb` memuat environment → dataset discovery → original fold/source embargo → pretrained PANNs CNN14 validation → 32 kHz audio/embedding cache → Logistic/Ridge/MLP head experiments → validation selection → held-out evaluation → model registry, documentation, ZIP export. Terdapat **18 sel** pada notebook V4 yang tersedia dalam audit artefak. Notebook dibangun untuk Kaggle input `/kaggle/input/datasets/loliwibu/noiseevent-classifier-dataset`.

## Re-run

Attach exact dataset versi yang cocok, aktifkan GPU + internet atau attach verified checkpoint; Run All secara berurutan; jangan men-skip audit atau mengubah fold untuk menaikkan skor. Output disimpan pada `/kaggle/working/day48_noiseevent_v4/`, final ZIP `Day48_V4_Models_Reports_Docs.zip`. Dua classifier MLP dilatih, **bukan CNN14**. Metrik dan SHA dari `reports/day48_v4/` adalah bukti eksekusi historis; re-run baru harus menyimpan registry baru, bukan menimpa V4 tanpa alasan.

## Batasan

Official full-fold CV belum tersedia; test fold V3 pernah dilihat; validasi runtime notebook pada Kaggle baru tidak dijamin. Baca [methodology](../docs/id/methodology.md), [experiments](../docs/id/experiments.md), [reproducibility](../docs/id/reproducibility.md).
