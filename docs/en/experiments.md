# Experiments, configurations and lineage

| Dataset | Logistic validation macro-F1 | Ridge validation macro-F1 | MLP validation macro-F1 | Winner | Best MLP epoch |
|---|---:|---:|---:|---|---:|
| UrbanSound8K | 0.86222965 | 0.85279036 | **0.90783307** | MLP | 20 |
| ESC-50 | 0.91443744 | 0.89891236 | **0.93736975** | MLP | 27 |

Source evidence: `reports/day48_v4/{urban,esc50}_validation_selection.json`, `*_mlp_history.csv`, `model_registry.json`. Validation scores must not be represented as held-out results.

Seed 42, sampling at 32 kHz, frozen CNN14 pretrained AudioSet, 2048-D feature vectors, hidden layer 512, dropout 0.35, embedding batch 12, classifier batch 128, max 75 epochs, patience 12. Recorded Kaggle runtime Python 3.13.16 / PyTorch 2.11.0+cu130 is **experiment provenance**, not a tested minimum Windows backend requirement.

Earlier V3 scratch CNN metrics are historical, not a directly comparable official cross-validation baseline. V4 shows improved exploratory performance but lacks full-fold and out-of-domain evaluation. Classifier `.pt` files are available only locally or in original Kaggle output ZIP, **not in GitHub**. See [model card](model_card.md), [evaluation](evaluation.md), [recovery](recovery.md).
