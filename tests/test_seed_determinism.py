from gucm._determinism import derive_seed


def test_derive_seed_stable():
    s1 = derive_seed(42, "run1", "tc", "13", 7)
    s2 = derive_seed(42, "run1", "tc", "13", 7)
    assert s1 == s2
