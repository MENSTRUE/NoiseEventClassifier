# Metodologi — pipeline V4

## Tujuan dan baseline

Dua eksperimen klasifikasi klip independen (UrbanSound8K 10 kelas; ESC-50 50 kelas). Baseline/pembanding adalah Logistic Regression, RidgeClassifier, dan MLP berdasarkan fitur yang sama. PANNs pretrained bukan model yang dilatih ulang di sini.

## Discovery, validasi, dan split

Notebook `notebooks/Day48_NoiseEvent_V4_PANNs_Transfer_Research.ipynb` mencari metadata `UrbanSound8K.csv` dan `esc50.csv` dalam folder ekstraksi serta WAV-nya, memverifikasi 8732/2000 entri dan nomor fold. Training Urban folds 1–8 / val 9 / test 10; ESC folds 1–3 / val 4 / test 5. Sumber overlap ditangani embargo dengan prioritas test > val > train. Berkas asli tidak dimodifikasi. 

## Feature extraction

Audio di-decode dengan `soundfile`, channel di-average menjadi mono, resample `scipy.signal.resample_poly` ke 32 kHz, crop dari awal atau zero-pad hingga 4 detik (Urban) atau 5 detik (ESC). Audio bentuk `(1,128000)` / `(1,160000)` diteruskan ke `panns_inference.AudioTagging` pretrained CNN14 (mode eval, `requires_grad=False`) menghasilkan embedding 2.048-D. Cache embedding (bukan audio) dibuat per dataset pada Kaggle working. Gunakan SHA backbone yang sama pada inference.

## Head, seleksi dan output

MLP `LayerNorm(2048) → Linear(2048,512) → GELU → Dropout(0.35) → Linear(512,nclasses)`; class order dari CSV/registry. Logistic Regression dan Ridge digunakan sebagai pembanding. Seleksi champion menggunakan validation **macro-F1** dengan early stopping untuk MLP (maks 75 epoch, patience 12, seed 42), bukan test accuracy. Softmax untuk Top-5 **belum dikalibrasi**.

## Reproduksi dan batasan

Output training adalah file `.pt`, `.joblib`, metrics JSON/CSV, confusion PNG, model registry SHA dan ZIP artefak. Tidak ada full fine-tuning CNN14, tidak ada full 10/5-fold cross-validation, dan evaluasi V4 menggunakan held-out eksploratif setelah V3 pernah mengungkap fold test. Lihat [eksperimen](experiments.md), [model card](model_card.md), [reproducibility](reproducibility.md).
