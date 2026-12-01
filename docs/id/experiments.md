# Eksperimen, konfigurasi, lineage

## Perbandingan V4 yang benar-benar tercatat

| Dataset | LogReg val macro-F1 | Ridge val macro-F1 | MLP val macro-F1 | Champion | Epoch terbaik |
|---|---:|---:|---:|---|---:|
| UrbanSound8K | 0,86222965 | 0,85279036 | **0,90783307** | MLP | 20 |
| ESC-50 | 0,91443744 | 0,89891236 | **0,93736975** | MLP | 27 |

Bukti: `reports/day48_v4/urban_validation_selection.json`, `esc50_validation_selection.json`, `*_mlp_history.csv`, dan `model_registry.json`. Angka validation tidak boleh ditampilkan sebagai held-out test.

## Konfigurasi

Seed 42; 32 kHz; PANNs CNN14 AudioSet pretrained dibekukan; embedding 2048D; MLP hidden 512, dropout 0,35; batch embedding 12; head batch 128; maksimum head epoch 75 dan patience 12. Jalur Kaggle input dan lingkungan Python/Torch yang dilaporkan ada di registry. PyTorch 2.11.0+cu130, Python 3.13.16 adalah **rekaman sesi Kaggle**, bukan persyaratan identik backend Windows.

## Before/Now

V3 adalah CNN dilatih dari awal dengan pendekatan terpisah; angka V3 historis tidak menjadi baseline resmi publikasi per-fold yang setara tanpa pemeriksaan protokol. V4 menggunakan frozen pretrained representation untuk meningkatkan generalisasi pada dataset terbatas. Walau V4 memiliki peningkatan historis, evaluasi full-fold dan audio eksternal belum dilakukan.

## Model release

Head MLP tersimpan lokal dan di ZIP hasil Kaggle (laporan percakapan); tidak ada binary checkpoint di GitHub snapshot. Periksa SHA sebelum menamai suatu checkpoint sebagai champion. Baca [model card](model_card.md), [evaluation](evaluation.md) dan [recovery](recovery.md).
