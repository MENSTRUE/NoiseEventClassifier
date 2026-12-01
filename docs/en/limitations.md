# Limitations, claim boundaries and priorities

| Topic | Evidence | Prohibited interpretation |
|---|---|---|
| Training approach | AudioSet-pretrained frozen CNN14 + newly trained MLPs | Not full CNN14 fine-tuning or scratch training |
| Test accuracy | Urban 85.3047%, ESC 90.0% | Exploratory single holdout, not official 10-/5-fold CV or external validation |
| Leakage | 79 Urban + 2 ESC source-group embargo | Modified split does not equal official protocol |
| Confidence | Uncalibrated Top-5 softmax | Not safety confidence or trustworthy probabilities |
| Runtime | Local FastAPI and React, screenshots present | No verified hosted production deployment |
| Datasets | Kaggle metadata and audio audit | Raw archives absent from Git; second backup unverified; noncommercial license |
| Models | SHA registry for 3 weights | `.pt` binaries not in Git; backup availability not verified |
| Reproducibility | Notebook, reports and requirements | Clean-room Windows reproduction not verified |
| Hygiene | node_modules and dist tracked in Git tree | Maintenance removal needed in a separate scoped change |
| License | Root LICENSE placeholder | No valid declared repository code license |

Priorities: off-device backup and restore test; license and clip attribution review; clean-room startup; official cross-validation; independent acoustic-domain tests; calibration and deployment security before public service.
