# Model registry dan artifacts

> **Snapshot audit:** 2026-12-01, branch `main`, commit `3d928663807ca4b3d7915e5b3d3a50f4747f78c6`. Sumber: GitHub repository dan artefak V4 yang terpublikasi. Perubahan lokal setelah commit ini belum termasuk audit.
> **Status:** kode dan laporan diperiksa secara statis; pengujian runtime bersih di Windows, backup kedua, dan checksum berkas biner di laptop **belum diverifikasi secara mandiri**.
## Model dan checkpoint

V4 memakai backbone pretrained PANNs CNN14 **frozen**, embedding 2048D dengan dua MLP head hasil train terpisah. `models/day48_v4/` adalah lokasi checkpoint **di mesin lokal** (tidak dilacak Git). `reports/day48_v4/model_registry.json` adalah registry source-of-truth untuk SHA dan label order.

| File | SHA-256 di registry | Status GitHub |
|---|---|---|
| `Cnn14_mAP=0.431.pth` | `0dc499e40e9761ef5ea061ffc77697697f277f6a960894903df3ada000e34b31` | Tidak ada; Zenodo https://zenodo.org/records/3987831 |
| `urban_panns_mlp_best.pt` | `44e38ea50c6f704b029f9fa2471224b0428fc5b719bd0e076b03964466c912e1` | Tidak ada; pulihkan Kaggle ZIP |
| `esc50_panns_mlp_best.pt` | `0e03823c58c1a6b879c447cce3cd0d706704423e82cdf1614cb4cad909e1a3d0` | Tidak ada; pulihkan Kaggle ZIP |

Other baselines: `*_panns_logreg.joblib`, `*_panns_ridge.joblib`, not deployment champions. Never load untrusted pickle. Check expected shape/label order, trained-head provenance, source-group split, and checksum before inference. See [model card](../docs/id/model_card.md), [recovery](../docs/id/recovery.md).
