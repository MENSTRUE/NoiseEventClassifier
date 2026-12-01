# Notebooks
The Kaggle research notebook for Day 48 is `Day48_NoiseEvent_V4_PANNs_Transfer_Research.ipynb`.
It trains downstream classifiers on frozen pretrained PANNs CNN14 embeddings separately for UrbanSound8K (10 classes) and ESC-50 (50 classes).

## Reproduce
Attach the original Kaggle dataset at the path recorded in the notebook. Install its dependencies, enable GPU and internet or attach a trusted PANNs checkpoint, then execute cells in order. The notebook holds model selection to validation and evaluates test once. Upstream data and checkpoints are not checked into Git.

## Evidence and limits
Executed V4 metrics are in `../reports/day48_v4/`. V4 is an exploratory modified-fold evaluation with a source-group embargo, not official full cross-validation. Always distinguish V3 results, validation scores, and held-out scores.
