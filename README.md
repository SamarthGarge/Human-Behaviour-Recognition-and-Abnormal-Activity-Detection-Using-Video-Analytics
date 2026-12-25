# Human Behaviour Recognition and Abnormal Activity Detection

Clean, step-by-step Jupyter Notebook workflow using the real **HMDB51** (`1,212` clips) and **KTH** (`200` clips) datasets (`1,412` source videos total).

## Week 01 — Data Collection, Ontology, Manifest & Disjoint Splits

- [week01_data_and_manifest.ipynb](week01_data_and_manifest.ipynb) — Step-by-step dataset inventory, observable categories, interval annotations, ambiguity flagging, and subject/source-video-disjoint splits.
- [data/activity_categories.csv](data/activity_categories.csv) — Observable activity definitions (`walking`, `running`, `sitting`, `standing` as `normal`; `falling` as `abnormal`).
- [data/clip_manifest.csv](data/clip_manifest.csv) — Week 01 clip manifest (`1,412` clips across `train`, `val`, `test`, `reserved_independent`).
- [docs/ambiguous_categories.md](docs/ambiguous_categories.md) & [docs/week01_verification_summary.md](docs/week01_verification_summary.md).
- [tests/test_week01.py](tests/test_week01.py) — Automated `pytest` checks for Week 01.

## Week 02 — Fixed-Length Clip Extraction, Frame Normalization & Lighting/Occlusion Inspection

- [week02_clip_extraction_and_normalization.ipynb](week02_clip_extraction_and_normalization.ipynb) — Extracts fixed-length `24`-frame (`1.60s`) clips at `15.0 fps` (`160x120` aspect-preserved) under `data/fixed_clips/`, compares 4 frame normalization modes (`raw_0_1`, `imagenet_zscore`, `per_clip_zscore`, `clahe_luma_0_1`), and inspects occlusion and poor-lighting samples.
- [data/fixed_clips_manifest.csv](data/fixed_clips_manifest.csv) — Manifest of extracted fixed-length clips with timing, padding flags, luminance/contrast/sharpness metrics, and lighting/occlusion tags.
- [data/normalization_comparison.csv](data/normalization_comparison.csv) & [data/quality_inspection_samples.csv](data/quality_inspection_samples.csv).
- [docs/week02_verification_summary.md](docs/week02_verification_summary.md) & visual inspection charts in `docs/images/`.
- [tests/test_week02.py](tests/test_week02.py) — Automated `pytest` checks for Week 02.

## How to Run Tests

```powershell
python -m pytest -v
```
