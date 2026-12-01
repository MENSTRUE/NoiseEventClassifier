# Methodology — V4 pipeline

## Experimental tasks and baselines

Two independent clip-level classification experiments: UrbanSound8K (10 classes) and ESC-50 (50 classes). Logistic Regression, RidgeClassifier and MLP are trained and compared on the **same frozen pretrained embedding**; CNN14 backbone weights are not updated.

## Discovery and data partitions

Notebook `notebooks/Day48_NoiseEvent_V4_PANNs_Transfer_Research.ipynb` locates `UrbanSound8K.csv`, `esc50.csv`, their extracted WAV directories, validates 8,732/2,000 records and official fold identifiers. Urban train folds 1–8, val 9, test 10; ESC train 1–3, val 4, test 5. Cross-split source overlaps are embargoed with precedence test > validation > train; source WAV files are not deleted.

## Preprocessing, features and trained heads

`soundfile` decoding → channel mean to mono → `resample_poly` to 32 kHz → leading crop or zero pad to 4 s/5 s → PANNs AudioSet-pretrained CNN14 (`eval()`, `requires_grad=False`) → 2048-dimensional float embedding. Kaggle caches embeddings rather than decoded waveforms. MLP: `LayerNorm(2048) → Linear(2048,512) → GELU → Dropout(0.35) → Linear(512,number_of_classes)`. Baselines use the same inputs. Classifiers selected by **validation macro-F1** (head epochs <=75, patience 12, seed 42). Top-5 uses **uncalibrated softmax**.

## Evidence and limitations

Outputs are `.pt` and `.joblib` heads, selection JSON, held-out metrics, per-class reports, confusion plots, SHA registry and Kaggle ZIP. This is neither full fine-tuning nor official 10/5-fold CV. Because older V3 test folds were previously viewed, V4 held-out metrics are exploratory. See [experiments](experiments.md), [model card](model_card.md), [reproducibility](reproducibility.md).
