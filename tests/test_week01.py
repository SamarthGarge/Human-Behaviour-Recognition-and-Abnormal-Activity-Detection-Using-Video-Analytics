"""Automated Week 01 verification tests checking the generated manifest and splits."""

from __future__ import annotations

from itertools import combinations
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_CSV = ROOT / "data" / "clip_manifest.csv"
CATEGORIES_CSV = ROOT / "data" / "activity_categories.csv"


def test_week01_files_and_counts() -> None:
    assert MANIFEST_CSV.exists(), "Run week01_data_and_manifest.ipynb first."
    assert CATEGORIES_CSV.exists(), "Run week01_data_and_manifest.ipynb first."

    df = pd.read_csv(MANIFEST_CSV)
    cats = pd.read_csv(CATEGORIES_CSV)

    assert len(df) == 1412
    assert (df["dataset"] == "hmdb51").sum() == 1212
    assert (df["dataset"] == "kth").sum() == 200
    assert set(df["observable_label"]) == set(cats["observable_label"])


def test_interval_bounds_and_ambiguity_documentation() -> None:
    df = pd.read_csv(MANIFEST_CSV)

    assert (df["start_sec"] >= 0).all()
    assert (df["end_sec"] > df["start_sec"]).all()
    assert (df["end_sec"] <= df["duration_sec"] + 0.1).all()
    assert (df["start_frame"] >= 0).all()
    assert (df["end_frame"] > df["start_frame"]).all()
    assert (df["end_frame"] <= df["total_frames"]).all()

    ambig = df[df["is_ambiguous"] == True]  # noqa: E712
    assert len(ambig) > 0
    assert (ambig["ambiguity_reason"].fillna("").str.strip() != "").all()
    assert (ambig["ambiguity_notes"].fillna("").str.strip() != "").all()


def test_zero_subject_and_video_leakage_and_reserved_holdout() -> None:
    df = pd.read_csv(MANIFEST_CSV)
    splits = sorted(df["split"].unique())
    assert set(splits) == {"train", "val", "test", "reserved_independent"}

    for s1, s2 in combinations(splits, 2):
        sub1 = set(df[(df["split"] == s1) & (df["subject_id"] != "unknown")]["subject_id"])
        sub2 = set(df[(df["split"] == s2) & (df["subject_id"] != "unknown")]["subject_id"])
        assert sub1.isdisjoint(sub2), f"Subject leakage between {s1} and {s2}"

        k1 = set(df[df["split"] == s1]["split_key"])
        k2 = set(df[df["split"] == s2]["split_key"])
        assert k1.isdisjoint(k2), f"Source video leakage between {s1} and {s2}"

    reserved = df[df["split"] == "reserved_independent"]
    kth_reserved = sorted(reserved[reserved["dataset"] == "kth"]["subject_id"].unique())
    assert kth_reserved == ["person21", "person22", "person23", "person24", "person25"]
    assert set(reserved["activity_type"]) == {"normal", "abnormal"}
    assert (df["is_reserved_subject"] == (df["split"] == "reserved_independent")).all()
