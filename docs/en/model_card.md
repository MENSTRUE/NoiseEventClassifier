# Model Card — Day48 V4 PANNs CNN14 frozen features + trained MLP

## Intended use and unsuitable uses

Research-oriented **clip** classification into UrbanSound8K (10) or ESC-50 (50) labels. Returns Top-1/Top-5 model scores, not timestamps. Do not use for emergency decisions, medical diagnosis, monitoring enforcement, or production safety systems.

## Model architecture and preprocessing

AudioSet-pretrained `Cnn14_mAP=0.431.pth` frozen to output a 2048-dimensional embedding. Separate trained MLPs: `LayerNorm(2048)→Linear(512)→GELU→Dropout(0.35)→Linear(N)`. API accepts decoded WAV/FLAC, 1–8 channels, 1–192 kHz source sample rate, <=20 MiB, <=30 seconds; converts to mono, resamples to 32 kHz, takes beginning 4s Urban / 5s ESC, zero pads if short. Output JSON contains selected label, Top-5 softmax scores and provenance. Label order must come from registry.

## Checkpoint registry and hashes

| Artifact | Local location, excluded from Git | Expected SHA-256 |
|---|---|---|
| Frozen PANNs CNN14 | `models/day48_v4/Cnn14_mAP=0.431.pth` | `0dc499e40e9761ef5ea061ffc77697697f277f6a960894903df3ada000e34b31` |
| Urban MLP | `models/day48_v4/urban_panns_mlp_best.pt` | `44e38ea50c6f704b029f9fa2471224b0428fc5b719bd0e076b03964466c912e1` |
| ESC-50 MLP | `models/day48_v4/esc50_panns_mlp_best.pt` | `0e03823c58c1a6b879c447cce3cd0d706704423e82cdf1614cb4cad909e1a3d0` |

Backbone official source: https://zenodo.org/records/3987831 . MLPs were produced by the V4 Kaggle notebook; **no verified public head download link**. Recovery: existing local files → separately held backup (not verified) → original `Day48_V4_Models_Reports_Docs.zip` Kaggle output → retrain only as last resort. Logistic/Ridge `.joblib` competitors are not deployment champions. No binary checkpoints are available in the Git repository.

## Evaluation and safety

Urban test accuracy 0.85304659, macro-F1 0.86464675, n=837; ESC accuracy 0.9000, macro-F1 0.89874711, n=400. Not official full cross-validation; no measured calibration or out-of-domain robustness. Training run records Python 3.13.16 and PyTorch 2.11.0+cu130, seed 42. Strict loading checks backbone/head SHA, embedding dim 2048, class mapping and state dict. `torch.load(weights_only=True)` is used for heads; avoid untrusted pickle/joblib inputs.

PANNs library may require the 527-row `class_labels_indices.csv` under `~/panns_data`; fetch from the official AudioSet metadata URL listed in [recovery](recovery.md). Dataset use is noncommercial under CC BY-NC 3.0; upstream model licensing remains subject to review.
