import pytest
from phone_repair_quote import repair_quote, repair_days, trade_in_value

# Test cases written to execute every line of phone_repair_quote.py (line / code coverage)


# ---------- repair_quote ----------

def test_budget_screen():
    # screen labour line
    assert repair_quote("screen", "budget", False, False) == 4600


def test_unknown_part_raises():
    with pytest.raises(ValueError):
        repair_quote("speaker", "budget", False, False)


def test_unknown_brand_tier_raises():
    with pytest.raises(ValueError):
        repair_quote("battery", "midrange", False, False)


def test_flagship_battery_warranty_express():
    # flagship doubling, non-screen labour, warranty waiver and express fee lines
    assert repair_quote("battery", "flagship", True, True) == 0 + 300 + 500


# ---------- repair_days ----------

def test_in_stock_quick():
    assert repair_days("battery", True, 2) == 1


def test_no_technician_screen_out_of_stock():
    # technicians_free == 0 and screen/camera out of stock lines
    assert repair_days("screen", False, 0) == 3 + 5


def test_battery_out_of_stock():
    # other part out of stock line
    assert repair_days("battery", False, 1) == 1 + 2


# ---------- trade_in_value ----------

def test_trade_in_invalid_input_raises():
    with pytest.raises(ValueError):
        trade_in_value(0, 10, False)


def test_trade_in_too_old():
    assert trade_in_value(20000, 60, False) == 0


def test_trade_in_new_phone_cracked_screen():
    # <= 12 months and cracked screen lines
    assert trade_in_value(20000, 6, True) == 12000 // 2


def test_trade_in_one_to_two_years():
    assert trade_in_value(20000, 18, False) == 8000


def test_trade_in_two_to_four_years():
    assert trade_in_value(20000, 36, False) == 4000
