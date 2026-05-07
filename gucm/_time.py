"""Time utilities for manifests.

All manifests and run metadata are recorded in UTC to avoid timezone-dependent diffs.
"""

from __future__ import annotations

import datetime as _dt


def utc_now_iso() -> str:
    """Return the current UTC time as an ISO-8601 string with timezone info."""

    return _dt.datetime.now(tz=_dt.timezone.utc).isoformat()
