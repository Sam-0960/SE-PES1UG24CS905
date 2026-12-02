from hypothesis import given, strategies as st
from phone_repair_quote_parser import mask_imei, parse_parts_order, parse_model


@given(st.text() | st.none())
def test_mask_imei_no_crash(s):
    try:
        result = mask_imei(s)
    except Exception as e:
        assert False, f"mask_imei crashed with: {type(e).__name__}: {e}"
    # A masked IMEI must never reveal more than the last four characters.
    if result is not None:
        assert len(result) >= 4, f"mask_imei leaked a short value unmasked: {result!r}"
        assert set(result[:-4]) <= {'*'}, f"mask_imei left digits visible: {result!r}"


@given(st.text() | st.none())
def test_parse_parts_order_no_crash(s):
    try:
        parse_parts_order(s)
    except Exception as e:
        assert False, f"parse_parts_order crashed with: {type(e).__name__}: {e}"


@given(st.text() | st.none())
def test_parse_model_no_crash(s):
    try:
        parse_model(s)
    except Exception as e:
        assert False, f"parse_model crashed with: {type(e).__name__}: {e}"
