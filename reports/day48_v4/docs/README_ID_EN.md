# Day48 V4 — NoiseEvent Classifier / PANNs transfer learning

## Indonesia
Dua dataset independen: UrbanSound8K (10 kelas), ESC-50 (50 kelas). Ekstraksi embedding menggunakan pretrained CNN14 PANNs **frozen**, lalu membandingkan logistic regression, ridge, dan MLP head dengan validation macro-F1. Data audio asli di Kaggle input hanya dibaca. Test resmi per fold dievaluasi sekali setelah pemilihan head. Ada source-group embargo; benchmark full CV belum dilakukan. Hasil test V3 sudah diketahui, maka hasil V4 merupakan evaluasi **eksploratif**, bukan fresh blinded benchmark.

## English
Two distinct audio label ontologies. Pretrained PANNs CNN14 backbone is **frozen** while supervised heads are trained on 2048-d embeddings. Selection uses validation macro-F1 only; held-out results are exploratory due to previously exposed V3 test scores. Restoring requires the same PANNs pretrained checkpoint hash, preprocessing, a verified trained head, and label order stored in model_registry.json. Never deserialize untrusted joblib files.

## Files
`reports/`: source audit, data split, embargo, training and evaluation metrics, class reports, provenance. `models/`: trained heads and best MLP. `plots/`: confusion images.

## Reproducibility limitations
Pretrained download requires Kaggle internet or user-supplied checkpoint; no raw WAV files are bundled; dataset licenses must be checked. Frozen embeddings do not constitute CNN14 fine-tuning; no official cross-validation or out-of-domain deployment claim.
