# Evaluasi dan batas penafsiran

## Hasil held-out V4 asli

| Dataset | Train | Validation | Test | Validation macro-F1 (MLP) | Held-out accuracy | Held-out macro-F1 | Balanced accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| UrbanSound8K | 7.000 | 816 | 837 | 0,907833 | 0,853047 | 0,864647 | 0,866088 |
| ESC-50 | 1.200 | 398 | 400 | 0,937370 | 0,900000 | 0,898747 | 0,900000 |

Held-out: Urban fold 10 (837 klip), ESC fold 5 (400 klip). Pemilihan champion menggunakan validation macro-F1; angka per kelas ada di `reports/day48_v4/{urban,esc50}_per_class_metrics.json`, confusion CSV dan plot asli di `assets/plots/day48_v4/`.

![Urban confusion matrix](../../assets/plots/day48_v4/urban_confusion.png)

*Confusion matrix UrbanSound8K dari artefak asli.*

![ESC confusion matrix](../../assets/plots/day48_v4/esc50_confusion.png)

*Confusion matrix ESC-50 dari artefak asli.*

## Perhatian ilmiah

1. Ini **single exploratory held-out** dengan embargo sumber, **bukan official cross-validation**.
2. Test fold V3 telah diketahui sebelumnya; nilai V4 tidak boleh dipakai sebagai benchmark eksternal buta.
3. Accuracy, macro-F1 dan balanced accuracy berbeda; jangan menyamakan validation dengan test.
4. Skor softmax tidak dikalibrasi; uji individu yang keliru bukan bukti pipeline fake atau validitas real-world.
5. External acoustic domain shift, noise, recording devices, dan multilingual audio belum diuji. Prioritas: repeated stratified official CV, holdout terpisah, reliability calibration dan error taxonomy.

Sumber mesin: `../../reports/day48_v4/model_registry.json` dan semua JSON metrik.
