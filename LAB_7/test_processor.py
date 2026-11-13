from hypothesis import given, strategies as st
from processor import parse_transit_corridor, lookup_concession_discount, compute_passenger_density


@given(st.text() | st.none())
def test_parse_transit_corridor_no_crash(s):
    try:
        result = parse_transit_corridor(s)
        assert isinstance(result, str)
    except Exception as e:
        assert False, f"parse_transit_corridor crashed on {s!r} with: {type(e).__name__}: {e}"


@given(st.text() | st.none())
def test_lookup_concession_discount_safe(s):
    try:
        result = lookup_concession_discount(s)
        assert result is None or 0.0 <= result <= 1.0
    except Exception as e:
        assert False, f"lookup_concession_discount crashed on {s!r} with: {type(e).__name__}: {e}"


@given(st.text() | st.none())
def test_compute_passenger_density_safe(s):
    try:
        result = compute_passenger_density(s)
        assert result is None or result >= 0
    except Exception as e:
        assert False, f"compute_passenger_density crashed on {s!r} with: {type(e).__name__}: {e}"