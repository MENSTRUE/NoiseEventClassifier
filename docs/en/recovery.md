# Disaster Recovery Runbook — Day 48

## Scenarios and inventory

Laptop or SSD loss, local `.pt` deletion, unavailable Kaggle data, incompatible pip/Node versions, missing PANNs class labels. Minimum inventory: known Git SHA, registry, two trained heads, CNN14 backbone, original audio + metadata and SHA, a **second independent backup** (not verified in this audit).

| Artifact | In GitHub? | Restore source |
|---|---|---|
| Code, notebook, metrics registry | Yes | Checkout known Git commit |
| CNN14 pretrained backbone (327,428,481 bytes) | No | Existing copy → backup → https://zenodo.org/records/3987831 with SHA check |
| Urban and ESC MLPs | No | Existing copy → separate backup → original Kaggle output `Day48_V4_Models_Reports_Docs.zip` |
| Raw WAV corpus | No | Windows archive → separate backup → Kaggle Input → official sources |
| AudioSet labels CSV (527 classes) | No | https://storage.googleapis.com/us_audioset/youtube_corpus/v1/csv/class_labels_indices.csv |

## Path 1: recover inference **without retraining**

1. Clone `3d928663807ca4b3d7915e5b3d3a50f4747f78c6` or another specifically validated release.
2. Put `urban_panns_mlp_best.pt` and `esc50_panns_mlp_best.pt` under `models/day48_v4/`; inspect the Kaggle ZIP inner folder layout before copying.
3. Restore CNN14 from a validated local copy/backup or official Zenodo, expected SHA `0dc499e40e9761ef5ea061ffc77697697f277f6a960894903df3ada000e34b31`.
4. Restore 527-row AudioSet class labels to `$env:USERPROFILE\panns_data` if needed.
5. Validate all checksums with [reproducibility](reproducibility.md), install dependencies, run `/api/ready` and a real WAV POST, then frontend.

## Path 2: regenerate the trained classifier if backups are truly lost

Fetch the same data revision, verify metadata and fold counts, run V4 Kaggle notebook, export all heads/registry and compare to expected protocol. Do not silently change class order or split. Retain both old and new experiment lineages.

```powershell
cd 'D:\porto\100 day\day 48'
git rev-parse HEAD
Get-FileHash -LiteralPath 'models\day48_v4\urban_panns_mlp_best.pt' -Algorithm SHA256
Get-FileHash -LiteralPath 'models\day48_v4\esc50_panns_mlp_best.pt' -Algorithm SHA256
Get-FileHash -LiteralPath 'models\day48_v4\Cnn14_mAP=0.431.pth' -Algorithm SHA256
```

Back up to independent storage, validate restored file hashes and record last tested restore. Avoid untrusted `.joblib`/pickle loaders; never call unverified sync a disaster recovery plan.
