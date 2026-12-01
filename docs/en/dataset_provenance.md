# Dataset Card — Sources, licenses, audit and restoration

## Source data and use restrictions

| Property | UrbanSound8K | ESC-50 |
|---|---|---|
| Provider | NYU / Justin Salamon et al. | Karol J. Piczak |
| Primary URL | https://urbansounddataset.weebly.com/urbansound8k.html | https://github.com/karolpiczak/ESC-50 |
| Audited audio | 8,732 WAV clips, 10 classes, folds 1–10 | 2,000 WAV clips, 50 classes, folds 1–5 |
| Overall license | CC BY-NC 3.0; verify original-clip terms | CC BY-NC 3.0; individual clips have further attributions |
| Release tag / access date | **Not recorded** | Source is `ESC-50-master`, exact revision not recorded |
| Metadata SHA-256 | `b207f7a53f9e5eb02a5dd71d58fb8b66c88c24c0637b926dc72d9d400a6a2354` | `ca660da60191a97de289983a05821c9382d852a38a2ba8428980816b68cf6246` |

These checksums refer to **metadata files, not the full raw archives**. Source audio cannot be assumed commercially reusable. The project code's `LICENSE` is currently only a placeholder.

## Storage and backups

- Kaggle root: `/kaggle/input/datasets/loliwibu/noiseevent-classifier-dataset` with `sources/UrbanSound8K/UrbanSound8K` and `sources/ESC-50_original/ESC-50-master`.
- Previously documented Windows archive directory: `D:\porto@ day\Environment_Datasets\Day48_NoiseEvent_Classifier`; filenames `UrbanSound8K.tar.gz`, `ESC-50_original.zip`. **Current local presence not independently verified.**
- Exact dataset archive version, file sizes and full archive hashes **not recorded**. Second backup storage location and tested recovery **not verified**.
- Never redistribute the raw WAV corpus through GitHub without verifying rights and attribution per dataset/clip.

## Units, labels, splits and leakage

Targets are **clip-level mutually exclusive sound classes**, not timestamped event detection. Urban label order: `air_conditioner, car_horn, children_playing, dog_bark, drilling, engine_idling, gun_shot, jackhammer, siren, street_music`; ESC label order must come exactly from `model_registry.json`. Effective Urban train/val/test = 7000/816/837 with 79 embargoed records; ESC = 1200/398/400 and 2 embargoed. Fold metadata is preserved, but overlapping source groups are embargoed. See `reports/day48_v4/{urban,esc50}_embargo.json` and `*_effective_split.csv`.

## Restoration order

Check existing local archive → separately stored backup (location unknown) → original attached Kaggle dataset → primary source. Recheck WAV counts, fold membership, source-group overlap and metadata SHA before notebook execution. If SHA differs, record a different dataset revision instead of claiming byte-identical reproducibility.

See [methodology](methodology.md), [evaluation](evaluation.md) and [recovery](recovery.md).
