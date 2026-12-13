"""Tests for bondmath.py.

Every expected value comes from Excel: the two reference CSV files in this folder, or a small hand
table whose values those files confirm. Run from this folder with:  python -m pytest
"""
import csv
from pathlib import Path

import pytest

import bondmath

# the reference files sit in the same folder as this test file
HERE = Path(__file__).parent


def read_rows(file_name: str) -> list[dict]:
    """Read a reference CSV from this folder: one dict per row, every value a string."""
    with open(HERE / file_name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


TVM = read_rows("bondmath_excel_reference_tvm.csv")


def tvm_rows(function: str) -> list[dict]:
    """The week 1 reference rows for one Excel function, for example "FV"."""
    rows = [row for row in TVM if row["function"] == function]
    assert rows, f"no {function} rows in the reference file"
    return rows


def test_future_value_matches_excel_fv():
    for row in tvm_rows("FV"):
        # the inputs, in course units
        amount, rate_pct = float(row["amount"]), float(row["rate_pct"])
        years, frequency = float(row["years"]), int(row["frequency"])
        result = bondmath.future_value(amount, rate_pct, years, frequency)
        # Excel's FV, with the amount entered as -amount, is positive
        assert result == pytest.approx(float(row["excel_value"]), abs=1e-6), row["case_id"]


def test_present_value_matches_excel_pv():
    for row in tvm_rows("PV"):
        amount, rate_pct = float(row["amount"]), float(row["rate_pct"])
        years, frequency = float(row["years"]), int(row["frequency"])
        result = bondmath.present_value(amount, rate_pct, years, frequency)
        # Excel's PV of a positive amount is negative (money paid now), so compare with minus the Excel value
        assert result == pytest.approx(-float(row["excel_value"]), abs=1e-6), row["case_id"]


def test_present_value_undoes_future_value():
    for frequency in (1, 2, 4):
        # grow 100 for 3 years at 5 percent, then discount it back
        grown = bondmath.future_value(100, 5.0, 3, frequency)
        assert bondmath.present_value(grown, 5.0, 3, frequency) == pytest.approx(100, abs=1e-9)


REFERENCE = read_rows("bondmath_excel_reference.csv")


def test_cash_flows_count_and_final_flow():
    flows = bondmath.cash_flows(6.0, 5, 2)
    # 5 years of half-year coupons is 10 cash flows
    assert len(flows) == 10
    # the first is a 3.00 coupon after half a year, the last is the coupon plus the face at 5 years
    assert flows[0] == pytest.approx((0.5, 3.0))
    assert flows[-1] == pytest.approx((5.0, 103.0))


def test_cash_flows_raises_on_part_periods():
    # 2.3 years is not a whole number of half years, so cash_flows must stop with a ValueError
    try:
        bondmath.cash_flows(6.0, 2.3, 2)
    except ValueError:
        return
    assert False, "cash_flows accepted 2.3 years at frequency 2"


def test_price_from_yield_matches_excel():
    # Excel's -PV with a coupon: a bond priced on a coupon date
    for row in tvm_rows("PV_BOND"):
        result = bondmath.price_from_yield(float(row["coupon_pct"]), float(row["rate_pct"]),
                                           float(row["years"]), int(row["frequency"]))
        assert result == pytest.approx(float(row["excel_value"]), abs=1e-6), row["case_id"]
    # Excel's PRICE on the rows that settle on a coupon date (no days accrued)
    coupon_date_rows = [row for row in REFERENCE if row["coupdaybs"] == "0"]
    assert coupon_date_rows, "no coupon-date rows in the reference file"
    for row in coupon_date_rows:
        years = int(row["coupnum"]) / int(row["frequency"])
        result = bondmath.price_from_yield(float(row["coupon_pct"]), float(row["yield_pct"]),
                                           years, int(row["frequency"]))
        assert result == pytest.approx(float(row["price"]), abs=1e-6), row["case_id"]


def test_convert_yield_matches_excel_effect_and_nominal():
    # EFFECT restates a rate compounded `frequency` times a year as an annually compounded rate
    for row in tvm_rows("EFFECT"):
        result = bondmath.convert_yield(float(row["rate_pct"]), int(row["frequency"]), 1)
        # Excel returns a decimal, bondmath a percent
        assert result == pytest.approx(float(row["excel_value"]) * 100, abs=1e-9), row["case_id"]
    # NOMINAL goes the other way: from annual compounding to `frequency` times a year
    for row in tvm_rows("NOMINAL"):
        result = bondmath.convert_yield(float(row["rate_pct"]), 1, int(row["frequency"]))
        assert result == pytest.approx(float(row["excel_value"]) * 100, abs=1e-9), row["case_id"]


def test_convert_yield_round_trip():
    # semiannual to quarterly and back gives the yield we started with
    quarterly = bondmath.convert_yield(6.0, 2, 4)
    assert bondmath.convert_yield(quarterly, 4, 2) == pytest.approx(6.0, abs=1e-12)


def test_yield_from_price_matches_excel():
    # Excel's RATE, times the frequency, is the annual yield as a decimal
    for row in tvm_rows("RATE"):
        result = bondmath.yield_from_price(float(row["coupon_pct"]), float(row["price"]),
                                           float(row["years"]), int(row["frequency"]))
        assert result == pytest.approx(float(row["excel_value"]) * 100, abs=1e-6), row["case_id"]
    # Excel's YIELD on the coupon-date rows, already in percent in the reference file
    coupon_date_rows = [row for row in REFERENCE if row["coupdaybs"] == "0"]
    assert coupon_date_rows, "no coupon-date rows in the reference file"
    for row in coupon_date_rows:
        frequency = int(row["frequency"])
        years = int(row["coupnum"]) / frequency
        result = bondmath.yield_from_price(float(row["coupon_pct"]), float(row["price"]), years, frequency)
        assert result == pytest.approx(float(row["yield_pct_from_price"]), abs=1e-6), row["case_id"]


def test_yield_raises_outside_bracket():
    # no yield between -5 and 100 percent gives a price of 1,000 or of 0.01
    with pytest.raises(ValueError):
        bondmath.yield_from_price(6.0, 1000.0, 5, 2)
    with pytest.raises(ValueError):
        bondmath.yield_from_price(6.0, 0.01, 5, 2)


def test_yield_round_trip():
    # price a bond from a yield, then solve the yield back from that price
    bond_price = bondmath.price_from_yield(5.25, 6.1, 7, 2)
    assert bondmath.yield_from_price(5.25, bond_price, 7, 2) == pytest.approx(6.1, abs=1e-8)


def test_par_bond_prices_at_100():
    # a coupon equal to the yield prices at 100 for every frequency and term
    for frequency in (1, 2, 4):
        for years in (1, 2, 5, 10, 30):
            assert bondmath.price_from_yield(5.5, 5.5, years, frequency) == pytest.approx(100, abs=1e-9)


def test_price_falls_as_yield_rises():
    # price a 10-year 6 percent bond at yields from 2 to 12 percent
    prices = [bondmath.price_from_yield(6.0, yield_pct, 10, 2) for yield_pct in (2, 4, 6, 8, 10, 12)]
    # every price is below the one before it
    for earlier, later in zip(prices, prices[1:]):
        assert later < earlier


from datetime import date


def test_add_months_clamps_to_month_end():
    # 31 August back 6 months: 28 February, or 29 February in a leap year
    assert bondmath.add_months(date(2031, 8, 31), -6) == date(2031, 2, 28)
    assert bondmath.add_months(date(2032, 8, 31), -6) == date(2032, 2, 29)
    # 31 January forward 1 month
    assert bondmath.add_months(date(2027, 1, 31), 1) == date(2027, 2, 28)
    # a day every month has is kept, across a year end
    assert bondmath.add_months(date(2026, 11, 15), 3) == date(2027, 2, 15)


def test_coupon_dates_match_excel():
    for row in REFERENCE:
        settlement, maturity = date.fromisoformat(row["settlement"]), date.fromisoformat(row["maturity"])
        dates = bondmath.coupon_dates(settlement, maturity, int(row["frequency"]))
        # [0] is COUPPCD, [1] is COUPNCD, and the number of dates after [0] is COUPNUM
        assert dates[0] == date.fromisoformat(row["couppcd"]), row["case_id"]
        assert dates[1] == date.fromisoformat(row["coupncd"]), row["case_id"]
        assert len(dates) - 1 == int(row["coupnum"]), row["case_id"]


BASIS = {"0": "30/360", "1": "ACT/ACT"}  # Excel's basis number to bondmath's name


def bond_inputs(row: dict) -> tuple:
    """settlement, maturity, coupon_pct, yield_pct, frequency, basis from a reference row."""
    # the two dates
    settlement = date.fromisoformat(row["settlement"])
    maturity = date.fromisoformat(row["maturity"])
    # coupon and yield in percent a year
    coupon_pct, yield_pct = float(row["coupon_pct"]), float(row["yield_pct"])
    # payments a year, and the basis as bondmath names it
    return settlement, maturity, coupon_pct, yield_pct, int(row["frequency"]), BASIS[row["basis"]]


# (start, end, expected days, the Excel function that confirms the count)
RULE_CASES = [
    (date(2026, 8, 16), date(2026, 9, 30), 44, "COUPDAYBS"),    # no rule
    (date(2027, 2, 28), date(2027, 3, 1), 1, "COUPDAYBS"),      # rule 1
    (date(2027, 2, 28), date(2028, 2, 29), 360, "YEARFRAC"),    # rule 2
    (date(2026, 8, 31), date(2026, 9, 30), 30, "COUPDAYBS"),    # rule 3
    (date(2026, 7, 30), date(2026, 10, 31), 90, "COUPDAYBS"),   # rule 4
    (date(2026, 10, 15), date(2026, 10, 31), 16, "COUPDAYBS"),  # a 31st end after a 15th stays 31
    (date(2027, 2, 28), date(2027, 3, 31), 31, "COUPDAYBS"),    # rule 1; the 31st end stays 31
    (date(2026, 11, 15), date(2027, 2, 28), 103, "COUPDAYBS"),  # a 28 February end is unchanged
]


def reference_coupdaybs(start: date, end: date) -> int:
    """COUPDAYBS from the 30/360 reference row with previous coupon start and settlement end."""
    for row in REFERENCE:
        # the same two dates, on basis 0
        same_dates = row["couppcd"] == start.isoformat() and row["settlement"] == end.isoformat()
        if row["basis"] == "0" and same_dates:
            return int(row["coupdaybs"])
    raise AssertionError(f"no reference row with previous coupon {start} and settlement {end}")


def test_days_30_360_rule_cases():
    for start, end, expected, source in RULE_CASES:
        assert bondmath.days_30_360(start, end) == expected, (start, end)
        # a COUPDAYBS case must match its reference row, so the table cannot drift from Excel
        if source == "COUPDAYBS":
            assert reference_coupdaybs(start, end) == expected
        # YEARFRAC(start, end, 0) x 360 = 360 was checked in Excel by the reference tool


def excel_period_days(row: dict) -> tuple[int, int, int]:
    """(A, E, DSC) for a reference row, as Excel's PRICE uses them."""
    days_accrued = int(row["coupdaybs"])
    # 30/360: E is COUPDAYS, and DSC = E - A
    if row["basis"] == "0":
        days_in_period = int(row["coupdays"])
        return days_accrued, days_in_period, days_in_period - days_accrued
    # ACT/ACT: E is the period's actual length (COUPDAYS can differ), and DSC is COUPDAYSNC
    period_start = date.fromisoformat(row["couppcd"])
    period_end = date.fromisoformat(row["coupncd"])
    return days_accrued, (period_end - period_start).days, int(row["coupdaysnc"])


def test_coupon_period_days_match_excel():
    for row in REFERENCE:
        settlement, maturity, _, _, frequency, basis = bond_inputs(row)
        # bondmath's A, E and DSC against Excel's
        result = bondmath.coupon_period_days(settlement, maturity, frequency, basis)
        assert result == excel_period_days(row), row["case_id"]


def test_accrued_matches_excel():
    for row in REFERENCE:
        settlement, maturity, coupon_pct, _, frequency, basis = bond_inputs(row)
        result = bondmath.accrued_interest(settlement, maturity, coupon_pct, frequency, basis)
        assert result == pytest.approx(float(row["accrued"]), abs=1e-9), row["case_id"]


def test_price_matches_excel():
    for row in REFERENCE:
        result = bondmath.price(*bond_inputs(row))
        assert result == pytest.approx(float(row["price"]), abs=1e-6), row["case_id"]


def test_dirty_is_clean_plus_accrued():
    for row in REFERENCE:
        result = bondmath.dirty_price(*bond_inputs(row))
        # Excel's PRICE plus Excel's accrued formula
        expected = float(row["price"]) + float(row["accrued"])
        assert result == pytest.approx(expected, abs=1e-6), row["case_id"]


def test_price_on_coupon_date_equals_week1():
    coupon_date_rows = [row for row in REFERENCE if row["coupdaybs"] == "0"]
    assert coupon_date_rows, "no coupon-date rows in the reference file"
    for row in coupon_date_rows:
        settlement, maturity, coupon_pct, yield_pct, frequency, basis = bond_inputs(row)
        # on a coupon date the bond has a whole number of periods left
        years = int(row["coupnum"]) / frequency
        week1_price = bondmath.price_from_yield(coupon_pct, yield_pct, years, frequency)
        result = bondmath.price(settlement, maturity, coupon_pct, yield_pct, frequency, basis)
        assert result == pytest.approx(week1_price, abs=1e-9), row["case_id"]


def test_final_period_matches_excel():
    final_period_rows = [row for row in REFERENCE if row["coupnum"] == "1"]
    assert final_period_rows, "no final-period rows in the reference file"
    for row in final_period_rows:
        # one coupon left: Excel prices it with simple interest
        result = bondmath.price(*bond_inputs(row))
        assert result == pytest.approx(float(row["price"]), abs=1e-6), row["case_id"]


def test_yield_to_maturity_matches_excel():
    for row in REFERENCE:
        settlement, maturity, coupon_pct, _, frequency, basis = bond_inputs(row)
        # solve the yield from Excel's price, and compare with Excel's YIELD of that price
        excel_price = float(row["price"])
        result = bondmath.yield_to_maturity(settlement, maturity, coupon_pct, excel_price,
                                            frequency, basis)
        expected = float(row["yield_pct_from_price"])
        assert result == pytest.approx(expected, abs=1e-6), row["case_id"]


def test_macaulay_matches_excel_duration():
    # every reference row against Excel's DURATION, to 1e-6 years
    for row in REFERENCE:
        result = bondmath.macaulay_duration(*bond_inputs(row))
        assert result == pytest.approx(float(row["duration"]), abs=1e-6), row["case_id"]


def test_modified_matches_excel_mduration():
    # every reference row against Excel's MDURATION, to 1e-6 years
    for row in REFERENCE:
        result = bondmath.modified_duration(*bond_inputs(row))
        assert result == pytest.approx(float(row["mduration"]), abs=1e-6), row["case_id"]


def test_dv01_matches_excel_formula():
    # every reference row against Excel's MDURATION x (PRICE + accrued) / 10000
    for row in REFERENCE:
        result = bondmath.dv01(*bond_inputs(row))
        # tighter than the durations: 1e-8 price points per 100 of face
        assert result == pytest.approx(float(row["dv01"]), abs=1e-8), row["case_id"]


def test_dv01_close_to_bump():
    # the final period is simple interest, so the bump measures another formula there
    rows = [row for row in REFERENCE if row["coupnum"] != "1"]
    for row in rows:
        # Excel's PRICE 1 bp lower and 1 bp higher, half the difference
        bump = (float(row["price_down_1bp"]) - float(row["price_up_1bp"])) / 2
        assert bondmath.dv01(*bond_inputs(row)) == pytest.approx(bump, abs=1e-6), row["case_id"]


def test_convexity_matches_excel_finite_difference():
    # the final period is simple interest, so Excel's curvature there is another formula's
    rows = [row for row in REFERENCE if row["coupnum"] != "1"]
    for row in rows:
        # Excel: (PRICE(y+h) + PRICE(y-h) - 2 PRICE(y)) / ((PRICE(y) + accrued) h^2), with h = 1 bp
        result = bondmath.convexity(*bond_inputs(row))
        assert result == pytest.approx(float(row["convexity_fd"]), abs=1e-3), row["case_id"]


# The invented curve the holdings file was built on, at ten tenors:
# round(3.55 + 1.05 x (1 - exp(-T / 7)), 3)
CURVE_TENORS = [0.25, 0.5, 1, 2, 3, 5, 7, 10, 20, 30]
CURVE_YIELDS_PCT = [3.587, 3.622, 3.69, 3.811, 3.916, 4.086, 4.214, 4.348, 4.54, 4.586]


def test_on_a_tenor_returns_its_yield():
    # each of the ten points gives back its own yield
    for tenor, yield_pct in zip(CURVE_TENORS, CURVE_YIELDS_PCT):
        result = bondmath.interpolate_yield(tenor, CURVE_TENORS, CURVE_YIELDS_PCT)
        assert result == pytest.approx(yield_pct, abs=1e-12)


def test_matches_numpy_interp():
    # numpy is in the course requirements; bondmath itself does not use it
    import numpy as np

    # tenors inside the curve and beyond both ends
    for tenor in (0.1, 0.92, 1.5, 4.0, 6.4, 8.75, 15.0, 29.9, 35.0):
        expected = float(np.interp(tenor, CURVE_TENORS, CURVE_YIELDS_PCT))
        result = bondmath.interpolate_yield(tenor, CURVE_TENORS, CURVE_YIELDS_PCT)
        assert result == pytest.approx(expected, abs=1e-12)


def test_flat_beyond_the_ends():
    # below the first tenor: the first yield; above the last: the last yield
    assert bondmath.interpolate_yield(0.1, CURVE_TENORS, CURVE_YIELDS_PCT) == 3.587
    assert bondmath.interpolate_yield(40, CURVE_TENORS, CURVE_YIELDS_PCT) == 4.586


def test_raises_when_tenors_not_ascending():
    # 3 years typed before 2 is a jumbled curve
    with pytest.raises(ValueError):
        bondmath.interpolate_yield(4, [1, 3, 2], [3.7, 3.9, 3.8])


import math


def test_years_to_maturity_cases():
    # (settlement, maturity, 30/360 days)
    # Excel returned each count as YEARFRAC(settlement, maturity, 0) x 360
    cases = [
        (date(2026, 9, 30), date(2036, 9, 30), 3600),  # exactly ten years
        (date(2026, 9, 30), date(2032, 6, 18), 2058),  # the first bond in holdings.csv
        (date(2027, 2, 28), date(2031, 8, 31), 1621),  # a 28 February start keeps the 31st
    ]
    for settlement, maturity, days in cases:
        # the function's years against Excel's days over 360
        result = bondmath.years_to_maturity(settlement, maturity)
        assert result == pytest.approx(days / 360, abs=1e-12)


def test_spread_to_curve_known_case():
    # a 5 percent yield at 6 years: halfway between the 5-year (4.086) and 7-year (4.214) points
    curve_at_6_years = 4.086 + (4.214 - 4.086) * (6 - 5) / (7 - 5)
    expected_bp = (5.0 - curve_at_6_years) * 100
    result = bondmath.spread_to_curve_bp(5.0, 6.0, CURVE_TENORS, CURVE_YIELDS_PCT)
    assert result == pytest.approx(expected_bp, abs=1e-9)


# five rows of holdings.csv as of 2026-09-30: cusip, maturity, yield_pct, oas
OAS_ROWS = [
    ("99080CAE8", date(2032, 6, 18), 5.606, 147),
    ("99049XAE2", date(2029, 4, 17), 9.22, 535),
    ("99039NAC0", date(2030, 6, 3), 5.509, 153),
    ("99039NAG1", date(2053, 4, 9), 6.756, 218),
    ("99034IAD4", date(2036, 4, 5), 5.6, 127),
]


def file_curve_pct(years):
    # the formula the file was built on, read at the bond's own years, rounded to 3 decimals
    return round(3.55 + 1.05 * (1 - math.exp(-years / 7)), 3)


def test_spread_reproduces_oas_rows():
    for cusip, maturity, yield_pct, oas in OAS_ROWS:
        # the bond's years on 30/360
        years = bondmath.years_to_maturity(date(2026, 9, 30), maturity)
        # a one-point curve at exactly those years carries the file's curve yield
        curve_pct = file_curve_pct(years)
        result = bondmath.spread_to_curve_bp(yield_pct, years, [years], [curve_pct])
        # a failing row names its CUSIP
        assert result == pytest.approx(oas, abs=1e-9), cusip


def test_spread_duration_equals_modified_duration():
    # leave out final-period rows: Excel prices them with simple interest, a different measure
    rows = [row for row in REFERENCE if row["coupnum"] != "1"]
    for row in rows:
        # for a bullet priced at curve plus spread, a spread move is a yield move
        result = bondmath.spread_duration(*bond_inputs(row))
        expected = bondmath.modified_duration(*bond_inputs(row))
        # the 1 bp bump sits above the exact slope by up to 1.6e-5 years on a 30-year bond
        assert result == pytest.approx(expected, abs=5e-5), row["case_id"]


def test_dts_reproduces_file_rows():
    # five rows of holdings.csv: cusip, spread_duration, oas, dts (the file rounds dts to 1 decimal)
    rows = [
        ("99080CAE8", 4.627, 147, 680.2),
        ("99049XAE2", 2.165, 535, 1158.3),
        ("99039NAC0", 3.25, 153, 497.2),
        ("99039NAG1", 12.113, 218, 2640.6),
        ("99034IAD4", 7.338, 127, 931.9),
    ]
    for cusip, spread_duration_years, spread_bp, file_dts in rows:
        # the module's DTS for the file's own two inputs, within the file's rounding
        result = bondmath.dts(spread_duration_years, spread_bp)
        assert result == pytest.approx(file_dts, abs=0.05 + 1e-9), cusip


def test_weighted_average_known_case():
    # (4 x 1 + 6 x 1 + 10 x 2) / (1 + 1 + 2) = 30 / 4
    assert bondmath.weighted_average([4.0, 6.0, 10.0], [1, 1, 2]) == pytest.approx(7.5, abs=1e-12)


def test_weighted_average_raises_on_zero_weights():
    with pytest.raises(ValueError):
        bondmath.weighted_average([4.0, 6.0], [0, 0])


def test_estimate_close_to_full_reprice_for_small_shift():
    shift_bp = 5
    # the 200 holdings rows of the reference file, Excel's inputs
    rows = [row for row in REFERENCE if row["group"] == "holdings"]
    for row in rows:
        settlement, maturity, coupon_pct, yield_pct, frequency, basis = bond_inputs(row)
        # full reprice: the dirty price after the shift minus the dirty price before
        before = bondmath.dirty_price(settlement, maturity, coupon_pct, yield_pct, frequency, basis)
        after = bondmath.dirty_price(settlement, maturity, coupon_pct, yield_pct + shift_bp / 100, frequency, basis)
        # the estimate from duration and convexity
        duration_years = bondmath.modified_duration(settlement, maturity, coupon_pct, yield_pct, frequency, basis)
        convexity_years2 = bondmath.convexity(settlement, maturity, coupon_pct, yield_pct, frequency, basis)
        estimate = bondmath.price_change_estimate(before, duration_years, convexity_years2, shift_bp)
        assert estimate == pytest.approx(after - before, abs=1e-4), row["case_id"]
