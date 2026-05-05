from __future__ import annotations

from gucm.config import (
    CACHE_DIR,
    DATA_DIR,
    ELT_FILENAME,
    EP_FILENAME,
    METADATA_FILENAME,
    OUTPUT_DIR,
    PROCESSED_DIR,
    RAW_DIR,
    REPO_ROOT,
)


def test_repo_paths_are_consistent() -> None:
    assert (REPO_ROOT / "pyproject.toml").is_file()
    assert (REPO_ROOT / "gucm").is_dir()
    assert DATA_DIR == REPO_ROOT / "data"
    assert RAW_DIR == DATA_DIR / "raw"
    assert PROCESSED_DIR == DATA_DIR / "processed"
    assert CACHE_DIR == DATA_DIR / "cache"
    assert OUTPUT_DIR == DATA_DIR / "outputs"


def test_output_artifact_filenames() -> None:
    assert ELT_FILENAME.endswith(".parquet")
    assert EP_FILENAME.endswith(".parquet")
    assert METADATA_FILENAME.endswith(".json")
