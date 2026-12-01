# Evaluation and interpretation

| Dataset | Train | Validation | Test | Validation macro-F1 (MLP) | Held-out accuracy | Held-out macro-F1 | Balanced accuracy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| UrbanSound8K | 7,000 | 816 | 837 | 0.907833 | 0.853047 | 0.864647 | 0.866088 |
| ESC-50 | 1,200 | 398 | 400 | 0.937370 | 0.900000 | 0.898747 | 0.900000 |

Held-out datasets: Urban fold 10 (n=837); ESC fold 5 (n=400). Champion selected on validation macro-F1, not held-out accuracy. Per-class evidence: `reports/day48_v4/{urban,esc50}_per_class_metrics.json`, confusion matrices CSV, and the plots below.

![UrbanSound8K confusion matrix](../../assets/plots/day48_v4/urban_confusion.png)

*Original Kaggle V4 Urban confusion matrix.*

![ESC-50 confusion matrix](../../assets/plots/day48_v4/esc50_confusion.png)

*Original Kaggle V4 ESC confusion matrix.*

**Interpretation constraints:** single exploratory held-out with source-group embargo, not official complete 10/5-fold CV. V3 test fold was previously exposed, so do not claim blind external evaluation. Keep test accuracy, macro-F1, balanced accuracy and validation scores distinct. Softmax output is uncalibrated. Domain-shift robustness to new microphones, environments, overlapping events, unknown classes, and real-world acoustic noise **has not been evaluated**. Next evaluation milestones: official cross-validation, genuinely new external holdout, class error analysis and calibration.
