# Human Behaviour Recognition and Abnormal Activity Detection (Week 01)

Clean, self-contained **Week 01** deliverable built around a step-by-step Jupyter Notebook using the real **HMDB51** (`1,212` clips) and **KTH** (`200` clips) datasets (`1,412` clips total).

## Workspace Contents

- [week01_data_and_manifest.ipynb](week01_data_and_manifest.ipynb) — Main step-by-step Week 01 notebook (dataset inventory, observable categories, interval extraction, ambiguity flagging, subject/video-disjoint splitting, independent subject reservation, charts, and verification checks).
- [data/activity_categories.csv](data/activity_categories.csv) — Observable activity definitions (`walking`, `running`, `sitting`, `standing` as `normal`; `falling` as `abnormal`).
- [data/clip_manifest.csv](data/clip_manifest.csv) — Complete Week 01 clip manifest with observable labels, `subject_id`, `source_video_id`, `split_key`, interval annotations (`start_sec`, `end_sec`, `start_frame`, `end_frame`), split assignments, and ambiguity flags.
- [docs/ambiguous_categories.md](docs/ambiguous_categories.md) — Documentation of ambiguous categories and edge cases.
- [docs/week01_verification_summary.md](docs/week01_verification_summary.md) — Verification report exported by the notebook.
- [tests/test_week01.py](tests/test_week01.py) — Automated `pytest` verification checks on the generated manifest.

## How to Run

Open [week01_data_and_manifest.ipynb](week01_data_and_manifest.ipynb) in VS Code or Jupyter to view all rendered outputs or re-run cells top-to-bottom. To run automated tests:

```powershell
python -m pytest -v
```
