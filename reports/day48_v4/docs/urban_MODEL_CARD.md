# Model Card — urban

**Task**: 10-way environmental sound classification.

**Backbone**: official AudioSet-pretrained PANNs CNN14, frozen. **Classifier**: mlp.

**Input**: mono waveform resampled to 32 kHz and padded/cropped to 4 s.

**Checkpoint SHA-256**: 0dc499e40e9761ef5ea061ffc77697697f277f6a960894903df3ada000e34b31.

**Validation selection**: {
  "logreg": {
    "validation": {
      "accuracy": 0.8529411764705882,
      "macro_f1": 0.8622296522530375,
      "balanced_accuracy": 0.8734718416004383
    },
    "path": "/kaggle/working/day48_noiseevent_v4/models/urban_panns_logreg.joblib"
  },
  "ridge": {
    "validation": {
      "accuracy": 0.8394607843137255,
      "macro_f1": 0.8527903570958287,
      "balanced_accuracy": 0.8622246505892026
    },
    "path": "/kaggle/working/day48_noiseevent_v4/models/urban_panns_ridge.joblib"
  },
  "mlp": {
    "validation": {
      "macro_f1": 0.9078330693574086
    },
    "path": "/kaggle/working/day48_noiseevent_v4/models/urban_panns_mlp_best.pt",
    "epochs": 20
  }
}

**Held-out (exploratory)**: {
  "accuracy": 0.8530465949820788,
  "macro_f1": 0.8646467507171304,
  "balanced_accuracy": 0.8660877292159842,
  "test_n": 837,
  "class_count": 10,
  "champion": "mlp",
  "test_fold": 10,
  "protocol": "source embargo on official folds; NOT full cross-validation"
}

**Limitations**: Different source domains and labels cannot be merged; original fold protocol is modified by embargo. No blinded external evaluation, full cross-validation, calibrated confidence, safety-critical deployment, or Indonesian sound validation.

**License**: Review upstream audio (non-commercial) and model checkpoint terms before redistribution.
