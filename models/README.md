# Models
`day48_v4/` holds local downstream classifier checkpoints (`.pt`, `.joblib`) recovered from the Kaggle release ZIP. They are ignored by ordinary Git commits; this folder in the public repository contains documentation only.

These heads depend on the **separate pretrained PANNs CNN14 checkpoint**, its exact architecture, its embedding extraction configuration (32 kHz audio), and the label mappings in `reports/day48_v4/model_registry.json`. A classifier head alone is not standalone audio inference.

## Restoring
Download the trusted original pretrained checkpoint and verify the hash against `reports/day48_v4/pretrained_model_provenance.json`. Preserve the Kaggle notebook and its requirements. Do not load untrusted serialized PyTorch/joblib objects.
