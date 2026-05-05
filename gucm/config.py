from __future__ import annotations

from pathlib import Path

GLOBAL_SEED: int = 42

REPO_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = REPO_ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
PROCESSED_DIR = DATA_DIR / "processed"
CACHE_DIR = DATA_DIR / "cache"
OUTPUT_DIR = DATA_DIR / "outputs"

ELT_FILENAME = "event_loss_table.parquet"
EP_FILENAME = "ep_curves.parquet"
METADATA_FILENAME = "run_metadata.json"

