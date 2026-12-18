# Ambiguous Activity Categories & Edge Cases (Week 01)

All categories in `data/activity_categories.csv` are defined by **observable motion and posture** rather than hidden intent. Because this project uses real unconstrained video clips (**HMDB51**) alongside controlled recordings (**KTH**), borderline cases are documented explicitly and flagged in `data/clip_manifest.csv` (`is_ambiguous = True`).

## Documented Ambiguity Cases

| Ambiguity Reason | Categories Affected | Why It Is Ambiguous | How It Is Flagged |
| --- | --- | --- | --- |
| `sit_stand_transition` | `sitting`, `standing` | HMDB51 `sit` and `stand` clips primarily capture *sitting down* and *standing up* transitions rather than static seated/standing poses; multi-person scenes complicate focus. | Documented category note + multi-person (`_np2`/`_np3`) HMDB51 `sit`/`stand` clips flagged `is_ambiguous = True`. |
| `short_clip_duration` | All categories | Clips shorter than the category minimum window (`1.5s` walking, `1.0s` running, `2.0s` sitting/standing, `0.8s` falling) lack enough pre/post motion context. | Automatically flagged `is_ambiguous = True` when `duration_sec < min_duration_sec`. |
| `camera_motion_and_low_quality` | All HMDB51 classes | Simultaneous heavy camera pan/shake (`_cm`) and degraded visual quality (`_bad`) blur limb posture (e.g., walking vs running stride or falling vs sitting). | Automatically flagged `is_ambiguous = True` for HMDB51 clips containing both `_cm_` and `_bad_`. |

## Subject & Source-Video Caveat

- **KTH (`200` clips):** Includes `25` known human subjects (`person01`–`person25`). Clips are split strictly by `subject_id`, with `person21`–`person25` (`40` clips) held out in `reserved_independent`.
- **HMDB51 (`1,212` clips):** Movie/YouTube clips do not carry person IDs (`subject_id = unknown`). Clips are grouped and split atomically by their **source movie/video name** (`split_key = hmdb51:<movie_name>`) so clips from the same source video never appear across multiple splits.
