"""Automated Week 02 verification tests for fixed-length clips, normalization, and lighting/occlusion inspection."""

from __future__ import annotations

from itertools import combinations
from pathlib import Path

import cv2
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
WEEK02_MANIFEST = ROOT / "data" / "fixed_clips_manifest.csv"
NORM_CSV = ROOT / "data" / "normalization_comparison.csv"
INSPECT_CSV = ROOT / "data" / "quality_inspection_samples.csv"


def test_week02_outputs_exist() -> None:
    assert WEEK02_MANIFEST.exists(), "Run week02_clip_extraction_and_normalization.ipynb first."
    assert NORM_CSV.exists(), "Missing data/normalization_comparison.csv."
    assert INSPECT_CSV.exists(), "Missing data/quality_inspection_samples.csv."
    assert (ROOT / "docs" / "images" / "normalization_comparison.png").exists()
    assert (ROOT / "docs" / "images" / "occlusion_and_lighting_samples.png").exists()


def test_fixed_length_clips_consistent_fps_frames_and_size() -> None:
    df = pd.read_csv(WEEK02_MANIFEST)
    assert len(df) >= 1412
    assert (df["target_fps"] == 15.0).all()
    assert (df["extracted_frames"] == 24).all()
    assert (df["width"] == 160).all()
    assert (df["height"] == 120).all()
    assert (df["fixed_duration_sec"] == 1.6).all()

    # Spot-check actual MP4 streams across datasets & splits with OpenCV
    sample = df.groupby(["dataset", "split"], group_keys=False).head(3)
    for _, row in sample.iterrows():
        clip_path = ROOT / str(row["fixed_clip_path"])
        assert clip_path.exists(), f"Missing extracted clip: {clip_path}"
        cap = cv2.VideoCapture(str(clip_path))
        assert cap.isOpened(), f"OpenCV failed opening {clip_path}"
        fps = round(float(cap.get(cv2.CAP_PROP_FPS)), 2)
        fc = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        ok, frame = cap.read()
        cap.release()
        assert ok and frame is not None
        assert fps == 15.0
        assert fc == 24
        assert (w, h) == (160, 120)


def test_week02_preserves_zero_subject_and_video_leakage() -> None:
    df = pd.read_csv(WEEK02_MANIFEST)
    splits = sorted(df["split"].unique())
    assert set(splits) == {"train", "val", "test", "reserved_independent"}

    for s1, s2 in combinations(splits, 2):
        sub1 = set(df[(df["split"] == s1) & (df["subject_id"] != "unknown")]["subject_id"])
        sub2 = set(df[(df["split"] == s2) & (df["subject_id"] != "unknown")]["subject_id"])
        assert sub1.isdisjoint(sub2), f"Subject leakage between {s1} and {s2}"

        k1 = set(df[df["split"] == s1]["split_key"])
        k2 = set(df[df["split"] == s2]["split_key"])
        assert k1.isdisjoint(k2), f"Source video leakage between {s1} and {s2}"


def test_normalization_comparison_and_quality_inspection_metrics() -> None:
    norm_df = pd.read_csv(NORM_CSV)
    assert set(norm_df["method"]) == {
        "raw_0_1",
        "imagenet_zscore",
        "per_clip_zscore",
        "clahe_luma_0_1",
    }
    assert norm_df[["hmdb51_mean", "kth_mean", "dataset_mean_gap", "dark_edge_strength"]].notna().all().all()

    df = pd.read_csv(WEEK02_MANIFEST)
    assert set(df["lighting_condition"].unique()).issuperset({"dark_underexposed", "normal_lighting"})
    assert set(df["occlusion_status"].unique()).issuperset({"clear_visibility", "partial_body_occluded"})
    inspect_df = pd.read_csv(INSPECT_CSV)
    assert len(inspect_df) >= 12
