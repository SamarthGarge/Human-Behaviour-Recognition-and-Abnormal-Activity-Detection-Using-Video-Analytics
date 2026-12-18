# Week 01 Verification Summary

- **Total Real Clips:** `1412` (`1212` HMDB51 + `200` KTH)
- **Observable Categories:** `falling, running, sitting, standing, walking`
- **Reserved Independent KTH Subjects:** `person21, person22, person23, person24, person25` (`173` total clips in `reserved_independent`)
- **Flagged Ambiguous Clips:** `207`

## Automated Verification Checks

| Check | Status | Details |
| --- | --- | --- |
| `all_files_exist` | PASS | Verified 1412 video files exist on disk. |
| `valid_observable_labels` | PASS | All 1412 labels match activity_categories.csv. |
| `valid_interval_bounds` | PASS | All start/end timestamps and frames sit within video bounds. |
| `ambiguities_documented` | PASS | 207 ambiguous clips documented with reason & notes. |
| `zero_subject_leakage` | PASS | 0 KTH subjects shared across any split. |
| `zero_source_video_leakage` | PASS | 0 source movies or subjects shared across any split. |
| `reserved_independent_verified` | PASS | Reserved subjects ['person21', 'person22', 'person23', 'person24', 'person25'] + unseen HMDB51 movies cover normal & abnormal. |

## Split Distribution Across Activity Categories

| Split | falling | running | sitting | standing | walking | All |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `reserved_independent` | 7 | 40 | 20 | 25 | 81 | 173 |
| `test` | 31 | 50 | 19 | 29 | 110 | 239 |
| `train` | 72 | 195 | 84 | 79 | 374 | 804 |
| `val` | 26 | 47 | 19 | 21 | 83 | 196 |
| `All` | 136 | 332 | 142 | 154 | 648 | 1412 |
