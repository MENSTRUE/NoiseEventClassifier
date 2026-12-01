# Troubleshooting — observed and expected failures

| Symptom | Cause | Remedy / confirmation |
|---|---|---|
| UI says `Metadata connected` | Only `/api/models` succeeded | Check `/api/ready`; metadata is not model readiness |
| Missing `class_labels_indices.csv` under `panns_data` | PANNs 527 AudioSet labels absent | Download official CSV to home `panns_data`, verify row count |
| `PANNs checkpoint missing` | Backbone omitted | Restore official/local verified CNN14 and compare SHA |
| Head SHA-256 mismatch | Wrong/incomplete `.pt` | Recover original trained head from trusted Kaggle ZIP; fail closed |
| `Model loading failed` | Missing metadata, incompatible torch or damaged weights | Check backend stack trace and `/api/ready` reason |
| Wrong Top-1 for example audio | Wrong Urban/ESC selection, model error, domain shift | Match dataset, examine Top-5 and provenance, never judge from one clip |
| npm install or build fails | Node/dependency/lock issues | `npm ci`, `npm run build`, inspect versions |
| HTTP 413/415/422 | Size >20 MiB, bad extension or invalid audio | Valid WAV/FLAC <=30s, supported 1–192kHz |
| HTTP 503 | Model unavailable | Inspect registry, MLP and backbone hashes |
| No trained weights after git clone | Weight binaries intentionally ignored | Recover separate backup; never assume git includes `.pt` |

Keep exact 32 kHz preprocessing and label mapping. Changing it may invalidate evaluation comparisons. See [deployment](DEPLOYMENT.md) and [recovery](recovery.md).
