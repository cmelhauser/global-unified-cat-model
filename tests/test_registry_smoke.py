from gucm.perils.registry import peril_keys


def test_peril_registry_nonempty():
    keys = peril_keys()
    assert "tc" in keys
    assert len(keys) >= 6
