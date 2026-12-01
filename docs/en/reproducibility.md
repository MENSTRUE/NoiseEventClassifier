# Reproducibility — independent recovery paths

## Path A: inference, **no retraining**

1. Clone/audit known commit and inspect `reports/day48_v4/model_registry.json`.
2. Restore two trained MLPs from local disk/backup/original Kaggle ZIP, and CNN14 from existing file/backup/official Zenodo. Check each SHA-256.
3. Restore PANNs AudioSet `class_labels_indices.csv` (527 rows) if required.
4. Install a compatible backend Python environment, start `uvicorn`, call `/api/ready`, then make a genuine WAV POST. Start React with `npm ci && npm run build && npm run dev`.
5. Log version, hashes and observed output. A clean-room restore has **not yet been independently verified**.

```powershell
$registry = Get-Content 'reports/day48_v4/model_registry.json' -Raw | ConvertFrom-Json
$checks = @(
 @{p='models/day48_v4/Cnn14_mAP=0.431.pth';h=$registry.pretrained_weights_sha256},
 @{p='models/day48_v4/urban_panns_mlp_best.pt';h=$registry.datasets.urban.head_sha256.'urban_panns_mlp_best.pt'},
 @{p='models/day48_v4/esc50_panns_mlp_best.pt';h=$registry.datasets.esc50.head_sha256.'esc50_panns_mlp_best.pt'}
)
foreach ($c in $checks) {
 if (!(Test-Path -LiteralPath $c.p)) { throw "Missing $($c.p)" }
 if ((Get-FileHash -LiteralPath $c.p -Algorithm SHA256).Hash -ne $c.h) { throw "SHA mismatch $($c.p)" }
}
```

## Path B: retraining V4, only if necessary

Check existing audio archives → off-machine backup → exact Kaggle dataset → official sources; check metadata SHA and 8,732/2,000 counts; use the V4 notebook at Kaggle with GPU and internet/pre-attached verified weights. Run fold and source-group audit before extracting embeddings, train classifier heads against validation macro-F1, evaluate held-out and export `Day48_V4_Models_Reports_Docs.zip`. Keep original V4 registry distinct from any regenerated run. Hashes might differ across environments and nondeterministic kernels, so document differences rather than claiming byte-for-byte identity.

Training run metadata reports Python 3.13.16 / torch 2.11.0+cu130; backend requirements specify `panns-inference==0.1.1`, and compatibility on a clean Windows machine remains to be tested. Official full-fold CV not implemented. See [dataset provenance](dataset_provenance.md), [model card](model_card.md), [recovery](recovery.md).
