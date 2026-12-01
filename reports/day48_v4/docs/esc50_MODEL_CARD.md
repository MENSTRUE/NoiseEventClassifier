# Model Card — esc50

**Task**: 50-way environmental sound classification.

**Backbone**: official AudioSet-pretrained PANNs CNN14, frozen. **Classifier**: mlp.

**Input**: mono waveform resampled to 32 kHz and padded/cropped to 5 s.

**Checkpoint SHA-256**: 0dc499e40e9761ef5ea061ffc77697697f277f6a960894903df3ada000e34b31.

**Validation selection**: {
  "logreg": {
    "validation": {
      "accuracy": 0.914572864321608,
      "macro_f1": 0.9144374416433239,
      "balanced_accuracy": 0.915
    },
    "path": "/kaggle/working/day48_noiseevent_v4/models/esc50_panns_logreg.joblib"
  },
  "ridge": {
    "validation": {
      "accuracy": 0.8994974874371859,
      "macro_f1": 0.8989123581956397,
      "balanced_accuracy": 0.9
    },
    "path": "/kaggle/working/day48_noiseevent_v4/models/esc50_panns_ridge.joblib"
  },
  "mlp": {
    "validation": {
      "macro_f1": 0.9373697478991596
    },
    "path": "/kaggle/working/day48_noiseevent_v4/models/esc50_panns_mlp_best.pt",
    "epochs": 27
  }
}

**Held-out (exploratory)**: {
  "accuracy": 0.9,
  "macro_f1": 0.8987471060071678,
  "balanced_accuracy": 0.9,
  "test_n": 400,
  "class_count": 50,
  "champion": "mlp",
  "test_fold": 5,
  "protocol": "source embargo on official folds; NOT full cross-validation"
}

**Limitations**: Different source domains and labels cannot be merged; original fold protocol is modified by embargo. No blinded external evaluation, full cross-validation, calibrated confidence, safety-critical deployment, or Indonesian sound validation.

**License**: Review upstream audio (non-commercial) and model checkpoint terms before redistribution.
