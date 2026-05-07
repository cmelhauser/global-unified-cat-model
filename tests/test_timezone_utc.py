import datetime as dt

from gucm._time import utc_now_iso


def test_utc_timestamp_has_timezone():
    ts = utc_now_iso()
    parsed = dt.datetime.fromisoformat(ts)
    assert parsed.tzinfo == dt.timezone.utc
