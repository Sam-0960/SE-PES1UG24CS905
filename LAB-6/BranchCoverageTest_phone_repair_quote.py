import pytest
from phone_repair_quote import repair_quote, repair_days, trade_in_value

# Test cases written so every decision in phone_repair_quote.py evaluates
# to both True and False (branch coverage), including boundary values.


# ---------- repair_quote ----------

# if part not in PART_COST -> True
def test_unknown_part_raises():
    with pytest.raises(ValueError):
        repair_quote("speaker", "budget", False, False)


# if brand_tier not in (...) -> True
def test_unknown_brand_tier_raises():
    with pytest.raises(ValueError):
        repair_quote("battery", "midrange", False, False)


# flagship False, screen True, warranty False, express False
def test_budget_screen():
    assert repair_quote("screen", "budget", False, False) == 4600


# flagship True, screen False, warranty True, express True
def test_flagship_battery_warranty_express():
    assert repair_quote("battery", "flagship", True, True) == 300 + 500


# flagship True with screen: cost doubles, screen labour
def test_flagship_screen_no_warranty():
    assert repair_quote("screen", "flagship", False, False) == 8000 + 600


# warranty True but part is screen -> warranty does NOT waive cost
def test_screen_under_warranty_still_charged():
    assert repair_quote("screen", "budget", True, False) == 4000 + 600


# warranty False with non-screen part -> cost charged
def test_budget_camera_no_warranty_express():
    assert repair_quote("camera", "budget", False, True) == 2500 + 300 + 500


def test_flagship_charging_port_no_warranty():
    assert repair_quote("charging_port", "flagship", False, False) == 1600 + 300


# ---------- repair_days ----------

# technicians_free == 0 False, parts_in_stock True
def test_in_stock_quick():
    assert repair_days("battery", True, 2) == 1


# technicians_free == 0 True, parts_in_stock True
def test_no_technician_in_stock():
    assert repair_days("battery", True, 0) == 3


# out of stock, part == "screen" True
def test_screen_out_of_stock():
    assert repair_days("screen", False, 0) == 3 + 5


# out of stock, part == "screen" False but part == "camera" True
def test_camera_out_of_stock():
    assert repair_days("camera", False, 1) == 1 + 5


# out of stock, neither screen nor camera
def test_battery_out_of_stock():
    assert repair_days("battery", False, 1) == 1 + 2


def test_charging_port_out_of_stock_no_technician():
    assert repair_days("charging_port", False, 0) == 3 + 2


# ---------- trade_in_value ----------

# original_price <= 0 True
def test_trade_in_zero_price_raises():
    with pytest.raises(ValueError):
        trade_in_value(0, 10, False)


# original_price <= 0 False, age_months < 0 True
def test_trade_in_negative_age_raises():
    with pytest.raises(ValueError):
        trade_in_value(20000, -1, False)


# age_months > 48 True
def test_trade_in_too_old():
    assert trade_in_value(20000, 49, False) == 0


# boundary: age_months == 48 is not > 48, falls to 20% bracket
def test_trade_in_exactly_48_months():
    assert trade_in_value(20000, 48, False) == 4000


# age_months <= 12 True, cracked True
def test_trade_in_new_phone_cracked_screen():
    assert trade_in_value(20000, 6, True) == 12000 // 2


# boundary: age_months == 0 and == 12
def test_trade_in_brand_new():
    assert trade_in_value(20000, 0, False) == 12000


def test_trade_in_exactly_12_months():
    assert trade_in_value(20000, 12, False) == 12000


# age_months <= 12 False, <= 24 True
def test_trade_in_one_to_two_years():
    assert trade_in_value(20000, 18, False) == 8000


def test_trade_in_exactly_24_months_cracked():
    assert trade_in_value(20000, 24, True) == 8000 // 2


# age_months <= 24 False -> 20% bracket, cracked False and True
def test_trade_in_two_to_four_years():
    assert trade_in_value(20000, 36, False) == 4000


def test_trade_in_two_to_four_years_cracked():
    assert trade_in_value(20000, 30, True) == 4000 // 2


# integer division rounding
def test_trade_in_odd_price_rounds_down():
    assert trade_in_value(999, 6, True) == (999 * 60 // 100) // 2
