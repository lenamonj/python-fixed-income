"""bondmath: bond math for fixed-rate bullet bonds, checked against Excel.

Written day by day in Python for Fixed Income, Course 2: Bond Math.

Units, the same in every function:
- coupon_pct and yield_pct are annual rates in percent: 7.0 means 7 percent. Excel takes decimals (0.07).
- Prices and accrued interest are per 100 of face.
- Durations are in years, convexity in years squared, spreads in basis points.
- frequency is the number of coupons (or compounding periods) a year: 1, 2, or 4.
- basis is the day count: "30/360" (Excel basis 0) or "ACT/ACT" (Excel basis 1).
- Dates are datetime.date values.
"""


def check_frequency(frequency: int) -> None:
    """Stop on a frequency the course does not use: 1, 2, or 4 periods a year are allowed."""
    if frequency not in (1, 2, 4):
        raise ValueError(f"frequency must be 1, 2, or 4, not {frequency}")


def future_value(amount: float, rate_pct: float, years: float, frequency: int = 2) -> float:
    """Grow an amount at an annual rate compounded `frequency` times a year.

    Units: amount in dollars (or per 100 of face), rate_pct in percent, years in years.
    Convention: periodic compounding, amount x (1 + rate / frequency) ** (frequency x years).
    Excel: =FV(rate_pct/100/frequency, frequency*years, 0, -amount)
    """
    # stop on a frequency the course does not use
    check_frequency(frequency)
    # the rate for one period, as a decimal
    period_rate = rate_pct / 100 / frequency
    # the number of compounding periods
    periods = frequency * years
    # grow the amount over every period
    return amount * (1 + period_rate) ** periods


def present_value(amount: float, rate_pct: float, years: float, frequency: int = 2) -> float:
    """Discount an amount due in `years` at an annual rate compounded `frequency` times a year.

    Units: amount in dollars (or per 100 of face), rate_pct in percent, years in years.
    Convention: periodic compounding, amount / (1 + rate / frequency) ** (frequency x years).
    Excel: =-PV(rate_pct/100/frequency, frequency*years, 0, amount), as PV returns it negative.
    """
    # stop on a frequency the course does not use
    check_frequency(frequency)
    # the rate for one period, as a decimal
    period_rate = rate_pct / 100 / frequency
    # the number of compounding periods
    periods = frequency * years
    # discount the amount over every period
    return amount / (1 + period_rate) ** periods


def whole_periods(years: float, frequency: int) -> int:
    """The number of coupon periods in `years`. Raises ValueError unless it is a whole number."""
    # stop on a frequency the course does not use
    check_frequency(frequency)
    # years x frequency must be whole, within a small tolerance because decimals are not exact
    periods = years * frequency
    if periods <= 0 or abs(periods - round(periods)) > 1e-9:
        message = f"{years} years is not a whole number of periods at frequency {frequency}"
        raise ValueError(message)
    return round(periods)


def cash_flows(coupon_pct: float, years: float, frequency: int = 2) -> list[tuple[float, float]]:
    """The cash flows of a bullet bond bought on a coupon date, as (time in years, amount) pairs.

    Units: coupon_pct in percent of face a year, years in years, each amount per 100 of face.
    Convention: coupon_pct / frequency every 1 / frequency years, and 100 back with the last coupon.
    """
    # the number of whole coupon periods, and the coupon paid in each
    periods = whole_periods(years, frequency)
    coupon = coupon_pct / frequency
    flows = []
    for k in range(1, periods + 1):
        # payment k comes k / frequency years from today; the last one also repays the 100
        amount = coupon + 100 if k == periods else coupon
        flows.append((k / frequency, amount))
    return flows


def price_from_yield(coupon_pct: float, yield_pct: float, years: float, frequency: int = 2) -> float:
    """Price of a bullet bond on a coupon date, from its yield.

    Units: coupon_pct and yield_pct in percent a year, years in years, price per 100 of face.
    Convention: each cash flow is discounted at yield_pct compounded `frequency` times a year.
    On a coupon date there is no accrued interest, so this is both the clean and the dirty price.
    Excel: =-PV(yield_pct/100/frequency, frequency*years, coupon_pct/frequency, 100)
    """
    # the yield for one period, as a decimal
    period_yield = yield_pct / 100 / frequency
    price = 0.0
    for time_years, amount in cash_flows(coupon_pct, years, frequency):
        # discount each cash flow by one factor per period until it is paid
        price += amount / (1 + period_yield) ** (time_years * frequency)
    return price


def growth_in_one_year(yield_pct: float, frequency: int) -> float:
    """What 1 grows to in one year at yield_pct percent a year, compounded `frequency` times."""
    # stop on a frequency the course does not use
    check_frequency(frequency)
    # one period's rate as a decimal, compounded once for each period of the year
    return (1 + yield_pct / 100 / frequency) ** frequency


def convert_yield(yield_pct: float, from_frequency: int, to_frequency: int) -> float:
    """The same yield restated at another compounding frequency.

    Units: yield_pct in percent a year; the result is in percent a year.
    Convention: both rates grow 100 to the same amount in one year.
    Excel: convert_yield(y, f, 1) is =EFFECT(y/100, f)*100, and convert_yield(y, 1, f) is =NOMINAL(y/100, f)*100.
    """
    # step 1: how much 1 grows to in one year at the frequency you have
    growth_one_year = growth_in_one_year(yield_pct, from_frequency)
    # stop on a frequency you want that the course does not use
    check_frequency(to_frequency)
    # step 2: the rate per period at the frequency you want that gives the same growth
    period_rate = growth_one_year ** (1 / to_frequency) - 1
    # back to an annual rate in percent
    return period_rate * to_frequency * 100


def check_price_in_bracket(coupon_pct: float, price: float, years: float, frequency: int,
                           low_pct: float, high_pct: float) -> None:
    """Raise ValueError if no yield from low_pct to high_pct percent gives this price."""
    # price falls as yield rises, so the low yield gives the high price
    highest_price = price_from_yield(coupon_pct, low_pct, years, frequency)
    lowest_price = price_from_yield(coupon_pct, high_pct, years, frequency)
    # a chained comparison: true only when the price sits between the two
    if not lowest_price <= price <= highest_price:
        raise ValueError(f"price {price} is outside {lowest_price:.6f} to {highest_price:.6f}, "
                         f"the prices at yields of {high_pct} and {low_pct} percent")


def bisect_yield(coupon_pct: float, price: float, years: float, frequency: int,
                 low_pct: float, high_pct: float) -> float:
    """Halve a bracket of yields, in percent, until it is under 1e-10 percent wide."""
    while high_pct - low_pct > 1e-10:
        # price the middle of the bracket
        mid_pct = (low_pct + high_pct) / 2
        mid_price = price_from_yield(coupon_pct, mid_pct, years, frequency)
        # too high a price at the middle: the yield is above it, so keep the upper half
        if mid_price > price:
            low_pct = mid_pct
        else:
            high_pct = mid_pct
    # the middle of the final bracket
    return (low_pct + high_pct) / 2


def yield_from_price(coupon_pct: float, price: float, years: float, frequency: int = 2) -> float:
    """Yield of a bullet bond on a coupon date, from its price, by bisection.

    Units: coupon_pct in percent a year, price per 100 of face, years in years; the result is in percent.
    Convention: the yield, compounded `frequency` times a year, at which price_from_yield equals price.
    The search runs between -5 and 100 percent and stops when the bracket is narrower than 1e-10 percent.
    Raises ValueError if the price is outside the prices at those two yields.
    Excel: =RATE(frequency*years, coupon_pct/frequency, -price, 100)*frequency, then x 100.
    """
    # the bracket, wide enough for any bond in the course
    low_pct, high_pct = -5.0, 100.0
    # refuse a price that no yield in the bracket explains
    check_price_in_bracket(coupon_pct, price, years, frequency, low_pct, high_pct)
    # search the bracket for the yield
    return bisect_yield(coupon_pct, price, years, frequency, low_pct, high_pct)


import calendar
from datetime import date


def add_months(d: date, months: int) -> date:
    """Move a date by whole months, keeping the day of the month where the month allows it.

    Units: d is a date, months a whole number (negative moves back).
    Convention: the day is clamped to the length of the new month, so 31 August minus 6 months is
    28 February (29 February in a leap year). Excel: =EDATE(d, months)
    """
    # count months from year 0 so the year and month come out of one division
    month_index = d.year * 12 + (d.month - 1) + months
    year, month_zero_based = divmod(month_index, 12)
    month = month_zero_based + 1
    # the number of days in the new month
    days_in_month = calendar.monthrange(year, month)[1]
    # keep the day, or use the last day of a shorter month
    return date(year, month, min(d.day, days_in_month))


def last_day_of_month(d: date) -> date:
    """The last day of the month that d falls in.

    Units: a date in, a date out. Excel: =EOMONTH(d, 0)
    """
    # monthrange gives the weekday of the 1st, then the number of days in the month
    days_in_month = calendar.monthrange(d.year, d.month)[1]
    return date(d.year, d.month, days_in_month)


def coupon_date_back(maturity: date, periods_back: int, frequency: int = 2) -> date:
    """The coupon date periods_back coupons before maturity, counted from maturity itself.

    Units: dates; periods_back is a whole number, 0 for maturity. Convention: Excel's month-end
    rule: if maturity is the last day of its month, the coupon date is the last day of its month.
    """
    # move back from maturity itself, so a 30th never drifts to the 28th
    coupon_date = add_months(maturity, -periods_back * (12 // frequency))
    # the month-end rule: a maturity on a month end puts every coupon on a month end
    if maturity == last_day_of_month(maturity):
        coupon_date = last_day_of_month(coupon_date)
    return coupon_date


def check_schedule_inputs(settlement: date, maturity: date, frequency: int) -> None:
    """Stop on a frequency other than 1, 2, or 4, or on a settlement on or after maturity."""
    # Excel's coupon functions take annual, semiannual, or quarterly coupons only
    if frequency not in (1, 2, 4):
        raise ValueError(f"frequency must be 1, 2, or 4, not {frequency}")
    # a bond settled on or after its maturity has no coupons left
    if settlement >= maturity:
        raise ValueError(f"settlement {settlement} must be before maturity {maturity}")


def coupon_dates(settlement: date, maturity: date, frequency: int = 2) -> list[date]:
    """The previous coupon date (the last on or before settlement), then every coupon date left.

    Units: dates, earliest first. Convention: each date from coupon_date_back (the month-end rule).
    So [0] is Excel's COUPPCD, [1] is COUPNCD, and len - 1 is COUPNUM.
    """
    check_schedule_inputs(settlement, maturity, frequency)
    # start at maturity and step back one coupon at a time until a date is on or before settlement
    dates = [maturity]
    while dates[-1] > settlement:
        # the list holds len(dates) dates, so the next one is that many coupons back from maturity
        periods_back = len(dates)
        dates.append(coupon_date_back(maturity, periods_back, frequency))
    dates.reverse()
    return dates


def is_last_day_of_february(day: date) -> bool:
    """True when day is the last day of February: the 28th, or the 29th in a leap year."""
    # monthrange gives (weekday of the 1st, days in the month); item 1 is the days
    february_days = calendar.monthrange(day.year, 2)[1]
    return day.month == 2 and day.day == february_days


def start_day_30_360(start: date) -> int:
    """D1, the start date's day number after US 30/360 rules 1 and 3."""
    # rule 1: the last day of February counts as the 30th
    if is_last_day_of_february(start):
        return 30
    # rule 3: a 31st counts as the 30th
    if start.day == 31:
        return 30
    # no rule applies: the day stands
    return start.day


def end_day_30_360(start: date, end: date) -> int:
    """D2, the end date's day number after US 30/360 rules 2 and 4."""
    # rule 2: start and end both on the last day of February
    if is_last_day_of_february(start) and is_last_day_of_february(end):
        return 30
    # rule 4: a 31st end counts as the 30th when the start date's own day is 30 or 31,
    # as Excel reads it: 28 February to a 31st keeps D2 = 31
    if end.day == 31 and start.day >= 30:
        return 30
    # no rule applies: the day stands
    return end.day


def days_30_360(start: date, end: date) -> int:
    """Days from start to end on US 30/360, as COUPDAYBS and YEARFRAC(..., 0) count them.

    Units: dates in, whole days out. Every month counts as 30 days and every year as 360.
    Excel's DAYS360 uses different February rules and is not the same count.
    """
    # D1 and D2 after the four rules
    d1 = start_day_30_360(start)
    d2 = end_day_30_360(start, end)
    # Days = 360 x (Y2 - Y1) + 30 x (M2 - M1) + (D2 - D1)
    return 360 * (end.year - start.year) + 30 * (end.month - start.month) + (d2 - d1)


def period_days_30_360(previous_coupon: date, settlement: date,
                       frequency: int) -> tuple[int, int, int]:
    """(A, E, DSC) on 30/360, in whole days."""
    # A: 30/360 days from the previous coupon to settlement (Excel COUPDAYBS)
    days_accrued = days_30_360(previous_coupon, settlement)
    # E: every period is 360 / frequency days (Excel COUPDAYS)
    # DSC: what is left of E, as PRICE uses it (COUPDAYSNC can differ near February's end)
    days_in_period = 360 // frequency
    days_to_next = days_in_period - days_accrued
    return days_accrued, days_in_period, days_to_next


def period_days_actual(previous_coupon: date, next_coupon: date,
                       settlement: date) -> tuple[int, int, int]:
    """(A, E, DSC) on actual/actual: every count is calendar days."""
    # A: previous coupon to settlement
    days_accrued = (settlement - previous_coupon).days
    # E: previous coupon to next coupon
    days_in_period = (next_coupon - previous_coupon).days
    # DSC: settlement to next coupon
    days_to_next = (next_coupon - settlement).days
    return days_accrued, days_in_period, days_to_next


def coupon_period_days(settlement: date, maturity: date, frequency: int = 2,
                       basis: str = "30/360") -> tuple[int, int, int]:
    """(A, E, DSC) for the coupon period that holds settlement, in whole days."""
    # stop on a basis the course does not use (coupon_dates checks frequency and dates)
    if basis not in ("30/360", "ACT/ACT"):
        raise ValueError(f'basis must be "30/360" or "ACT/ACT", not {basis!r}')
    # the previous and next coupon dates
    dates = coupon_dates(settlement, maturity, frequency)
    previous_coupon, next_coupon = dates[0], dates[1]
    # each basis counts the three days its own way
    if basis == "30/360":
        return period_days_30_360(previous_coupon, settlement, frequency)
    return period_days_actual(previous_coupon, next_coupon, settlement)


def accrued_interest(settlement: date, maturity: date, coupon_pct: float, frequency: int = 2,
                     basis: str = "30/360") -> float:
    """Accrued interest the buyer pays the seller, per 100 of face.

    Units: coupon_pct in percent a year; the result is per 100 of face.
    Convention: coupon_pct / frequency x A / E, with A and E from coupon_period_days.
    Excel (30/360): =100*coupon_pct/100/frequency*COUPDAYBS(...)/COUPDAYS(...)
    """
    # A and E for this settlement
    days_accrued, days_in_period, _ = coupon_period_days(settlement, maturity, frequency, basis)
    # one coupon, times the share of the period that has passed
    return coupon_pct / frequency * days_accrued / days_in_period


def periods_to_next_coupon(settlement: date, maturity: date, frequency: int = 2,
                           basis: str = "30/360") -> tuple[int, float]:
    """(coupons left, w), where w = DSC / E is the part of a period until the next coupon."""
    # the coupon dates and day counts (these check frequency, basis, and dates)
    dates = coupon_dates(settlement, maturity, frequency)
    _, days_in_period, days_to_next = coupon_period_days(settlement, maturity, frequency, basis)
    # coupons left is Excel's COUPNUM; w is DSC / E
    return len(dates) - 1, days_to_next / days_in_period


def discount_cash_flows(coupon: float, coupons_left: int, w: float, period_yield: float) -> float:
    """Dirty price per 100: every cash flow left, discounted from settlement over w + k periods.

    Convention: with one coupon left, Excel's PRICE uses simple interest over w of a period.
    """
    # final period: simple interest on the last coupon and the face
    if coupons_left == 1:
        return (100 + coupon) / (1 + w * period_yield)
    dirty = 0.0
    for k in range(coupons_left):
        # the last cash flow also returns the face
        cash_flow = coupon + 100 if k == coupons_left - 1 else coupon
        dirty += cash_flow / (1 + period_yield) ** (w + k)
    return dirty


def price(settlement: date, maturity: date, coupon_pct: float, yield_pct: float,
          frequency: int = 2, basis: str = "30/360") -> float:
    """Clean price per 100 of face, coupon and yield in percent a year: dirty less accrued.

    Excel: =PRICE(settlement, maturity, coupon_pct/100, yield_pct/100, 100, frequency, basis)
    """
    # coupons left, and the part of a period to the next coupon
    coupons_left, w = periods_to_next_coupon(settlement, maturity, frequency, basis)
    # the yield for one period, and one coupon, per 100 of face
    period_yield = yield_pct / 100 / frequency
    coupon = coupon_pct / frequency
    dirty = discount_cash_flows(coupon, coupons_left, w, period_yield)
    # the quote is clean: take off the accrued interest
    return dirty - accrued_interest(settlement, maturity, coupon_pct, frequency, basis)


def dirty_price(settlement: date, maturity: date, coupon_pct: float, yield_pct: float,
                frequency: int = 2, basis: str = "30/360") -> float:
    """Dirty (full, invoice) price per 100 of face: the clean price plus accrued interest.

    Units and convention as price(). Excel: =PRICE(...) + the accrued formula.
    """
    # clean price plus accrued interest
    return (price(settlement, maturity, coupon_pct, yield_pct, frequency, basis)
            + accrued_interest(settlement, maturity, coupon_pct, frequency, basis))


def days_to_maturity(settlement: date, maturity: date, basis: str = "30/360") -> int:
    """DSR, the days from settlement to maturity, counted on the bond's basis."""
    # 30/360 counts every month as 30 days
    if basis == "30/360":
        return days_30_360(settlement, maturity)
    # ACT/ACT counts calendar days
    return (maturity - settlement).days


def final_period_yield(settlement: date, maturity: date, coupon_pct: float, clean_price: float,
                       frequency: int = 2, basis: str = "30/360") -> float:
    """Yield in percent with one coupon left, by Excel's YIELD formula instead of a search.

    Convention: the simple return over DSR days to maturity, made annual; DSR may not be E - A.
    """
    # A and E for this settlement, and one coupon
    days_accrued, days_in_period, _ = coupon_period_days(settlement, maturity, frequency, basis)
    coupon = coupon_pct / frequency
    # the dirty price paid, and what comes back at maturity
    paid = clean_price + coupon * days_accrued / days_in_period
    received = 100 + coupon
    # the simple return over the DSR days left, made annual, in percent
    dsr = days_to_maturity(settlement, maturity, basis)
    return (received - paid) / paid * frequency * days_in_period / dsr * 100


def check_clean_price_in_bracket(settlement: date, maturity: date, coupon_pct: float,
                                 clean_price: float, frequency: int, basis: str,
                                 low_pct: float, high_pct: float) -> None:
    """Raise ValueError if no yield from low_pct to high_pct percent gives this clean price."""
    # price falls as yield rises, so the low yield gives the high price
    highest_price = price(settlement, maturity, coupon_pct, low_pct, frequency, basis)
    lowest_price = price(settlement, maturity, coupon_pct, high_pct, frequency, basis)
    if not lowest_price <= clean_price <= highest_price:
        message = (f"price {clean_price} is outside {lowest_price:.6f} to {highest_price:.6f}, "
                   f"the prices at yields of {high_pct} and {low_pct} percent")
        raise ValueError(message)


def bisect_yield_from_clean_price(settlement: date, maturity: date, coupon_pct: float,
                                  clean_price: float, frequency: int, basis: str,
                                  low_pct: float, high_pct: float) -> float:
    """Halve a bracket of yields, in percent, until it is under 1e-10 percent wide."""
    while high_pct - low_pct > 1e-10:
        # price the middle of the bracket
        mid_pct = (low_pct + high_pct) / 2
        mid_price = price(settlement, maturity, coupon_pct, mid_pct, frequency, basis)
        # too high a price at the middle: the yield is above it, so keep the upper half
        if mid_price > clean_price:
            low_pct = mid_pct
        else:
            high_pct = mid_pct
    return (low_pct + high_pct) / 2


def yield_to_maturity(settlement: date, maturity: date, coupon_pct: float, clean_price: float,
                      frequency: int = 2, basis: str = "30/360") -> float:
    """Yield in percent a year from a clean price per 100 of face, as Excel's YIELD x 100.

    Excel: =YIELD(settlement, maturity, coupon_pct/100, clean_price, 100, frequency, basis)*100
    """
    # one coupon left: Excel's YIELD uses a formula, not a search
    if len(coupon_dates(settlement, maturity, frequency)) - 1 == 1:
        return final_period_yield(settlement, maturity, coupon_pct, clean_price, frequency, basis)
    # refuse a price no yield from -5 to 100 percent explains, then search that bracket
    check_clean_price_in_bracket(settlement, maturity, coupon_pct, clean_price, frequency, basis,
                                 -5.0, 100.0)
    return bisect_yield_from_clean_price(settlement, maturity, coupon_pct, clean_price,
                                         frequency, basis, -5.0, 100.0)


def weighted_cash_flow_times(coupon: float, coupons_left: int, w: float, period_yield: float,
                             frequency: int) -> tuple[float, float]:
    """(sum of PV_k, sum of t_k x PV_k) over the cash flows left, per 100 of face."""
    total_pv, weighted_time = 0.0, 0.0
    for k in range(coupons_left):
        # the last cash flow also returns the face
        cash_flow = coupon + 100 if k == coupons_left - 1 else coupon
        # its time in years, and its present value w + k periods away
        time_years = (w + k) / frequency
        pv = cash_flow / (1 + period_yield) ** (w + k)
        # add up the values, and each time weighted by its value
        total_pv += pv
        weighted_time += time_years * pv
    return total_pv, weighted_time


def macaulay_duration(settlement: date, maturity: date, coupon_pct: float, yield_pct: float,
                      frequency: int = 2, basis: str = "30/360") -> float:
    """Macaulay duration in years, coupon and yield in percent a year: the PV-weighted mean time.

    Convention: t_k = (w + k) / frequency years; with one coupon left it is DSC / E / frequency.
    Excel: =DURATION(settlement, maturity, coupon_pct/100, yield_pct/100, frequency, basis)
    """
    # coupons left, and the part of a period to the next coupon (notebook 08)
    coupons_left, w = periods_to_next_coupon(settlement, maturity, frequency, basis)
    # the yield for one period, and one coupon, per 100 of face
    period_yield = yield_pct / 100 / frequency
    coupon = coupon_pct / frequency
    # the present values, and the times weighted by them; their ratio is the average time
    pv_sum, time_sum = weighted_cash_flow_times(coupon, coupons_left, w, period_yield, frequency)
    return time_sum / pv_sum


def modified_duration(settlement: date, maturity: date, coupon_pct: float, yield_pct: float,
                      frequency: int = 2, basis: str = "30/360") -> float:
    """Modified duration in years: the percent price change for a 100 bp change in yield.

    Convention: Macaulay duration / (1 + y / frequency), with y = yield_pct / 100.
    Excel: =MDURATION(settlement, maturity, coupon_pct/100, yield_pct/100, frequency, basis)
    """
    # Macaulay duration, in years
    macaulay = macaulay_duration(settlement, maturity, coupon_pct, yield_pct, frequency, basis)
    # divide it by one plus the period yield
    period_yield = yield_pct / 100 / frequency
    return macaulay / (1 + period_yield)


def dv01(settlement: date, maturity: date, coupon_pct: float, yield_pct: float,
         frequency: int = 2, basis: str = "30/360") -> float:
    """DV01 in price points per 100 of face: the gain on a long for a 1 bp fall in yield.

    Convention: modified duration x dirty price x 0.0001; a position's dollars = dv01 x par / 100.
    Excel: =MDURATION(...)*(PRICE(...)+accrued)/10000
    """
    # modified duration in years, and the dirty price per 100 of face
    duration_years = modified_duration(settlement, maturity, coupon_pct, yield_pct,
                                       frequency, basis)
    full_price = dirty_price(settlement, maturity, coupon_pct, yield_pct, frequency, basis)
    # one basis point is 0.0001 as a decimal
    return duration_years * full_price * 0.0001


def curvature_terms(coupon: float, coupons_left: int, w: float, period_yield: float,
                    frequency: int) -> tuple[float, float]:
    """(sum of PV_k, sum of the convexity terms), over the cash flows left, per 100 of face."""
    total_pv, curvature = 0.0, 0.0
    for k in range(coupons_left):
        # the last cash flow also returns the face
        cash_flow = coupon + 100 if k == coupons_left - 1 else coupon
        # its time in years, and its present value w + k periods away
        time_years = (w + k) / frequency
        total_pv += cash_flow / (1 + period_yield) ** (w + k)
        # its convexity term: t x (t + 1/f), discounted two periods further than its PV
        curvature += (cash_flow * time_years * (time_years + 1 / frequency)
                      / (1 + period_yield) ** (frequency * time_years + 2))
    return total_pv, curvature


def convexity(settlement: date, maturity: date, coupon_pct: float, yield_pct: float,
              frequency: int = 2, basis: str = "30/360") -> float:
    """Convexity in years squared, unscaled (not divided by 100 or 2); coupon, yield in percent.

    Convention: (1 / P) x sum of CF x t x (t + 1/f) / (1 + y/f) ** (f t + 2), P the dirty price.
    Excel has no convexity function: check it by a central difference on three PRICE cells.
    """
    # coupons left, and the part of a period to the next coupon (notebook 08)
    coupons_left, w = periods_to_next_coupon(settlement, maturity, frequency, basis)
    # the yield for one period, and one coupon, per 100 of face
    period_yield = yield_pct / 100 / frequency
    coupon = coupon_pct / frequency
    # the price, and the sum of the convexity terms: convexity is their ratio
    pv_sum, curvature_sum = curvature_terms(coupon, coupons_left, w, period_yield, frequency)
    return curvature_sum / pv_sum


def check_curve(curve_tenors: list[float], curve_yields_pct: list[float]) -> None:
    """Raise ValueError unless the curve has one yield per tenor and its tenors ascend."""
    # one yield for each tenor, and at least one point
    if len(curve_tenors) != len(curve_yields_pct) or len(curve_tenors) == 0:
        raise ValueError("curve_tenors and curve_yields_pct must be non-empty "
                         "and the same length")
    # each tenor must be longer than the one before it
    for i in range(1, len(curve_tenors)):
        previous, current = curve_tenors[i - 1], curve_tenors[i]
        if current <= previous:
            raise ValueError(f"curve tenors must ascend: {previous} then {current}")


def yield_inside_curve(tenor_years: float, curve_tenors: list[float],
                       curve_yields_pct: list[float]) -> float:
    """Yield in percent at a tenor inside the curve, on the line across its bracket."""
    # step right while the curve's tenor is still short of tenor_years
    i = 1
    while curve_tenors[i] < tenor_years:
        i += 1
    # the bracket: the two curve points either side of tenor_years
    left_tenor, right_tenor = curve_tenors[i - 1], curve_tenors[i]
    left_yield, right_yield = curve_yields_pct[i - 1], curve_yields_pct[i]
    # the rise in yield per year, times the years along from the left point
    slope = (right_yield - left_yield) / (right_tenor - left_tenor)
    return left_yield + slope * (tenor_years - left_tenor)


def interpolate_yield(tenor_years: float, curve_tenors: list[float],
                      curve_yields_pct: list[float]) -> float:
    """Yield in percent at a tenor in years: linear between points, flat past the ends.

    Raises ValueError if the lists do not pair up or the tenors do not ascend."""
    # stop on a curve the function cannot read
    check_curve(curve_tenors, curve_yields_pct)
    # flat beyond the ends, as numpy.interp: no slope is invented past the curve
    if tenor_years <= curve_tenors[0]:
        return curve_yields_pct[0]
    if tenor_years >= curve_tenors[-1]:
        return curve_yields_pct[-1]
    # inside the curve: the straight line across the bracket
    return yield_inside_curve(tenor_years, curve_tenors, curve_yields_pct)


def years_to_maturity(settlement: date, maturity: date) -> float:
    """Years from settlement to maturity on the US 30/360 basis.

    Units: dates in, years out. Convention: days_30_360(settlement, maturity) / 360, the rule the
    holdings file used to read the curve. Excel: =YEARFRAC(settlement, maturity, 0)
    """
    # stop on dates in the wrong order
    if settlement >= maturity:
        raise ValueError(f"settlement {settlement} must be before maturity {maturity}")
    # 30/360 days over a 360-day year
    return days_30_360(settlement, maturity) / 360


def spread_to_curve_bp(yield_pct: float, years: float, curve_tenors: list[float],
                       curve_yields_pct: list[float]) -> float:
    """Yield spread over a curve at the bond's own maturity, in basis points.

    Units: yield_pct and curve yields in percent, years and tenors in years; the result is in bp.
    Convention: (yield_pct - the curve interpolated at `years`) x 100. A yield spread at the same
    maturity, not an option-adjusted spread from a spot curve.
    """
    # the curve yield at the bond's maturity
    curve_yield_pct = interpolate_yield(years, curve_tenors, curve_yields_pct)
    # the gap in percent, times 100 basis points per percent
    return (yield_pct - curve_yield_pct) * 100


def bumped_prices(settlement: date, maturity: date, coupon_pct: float, yield_pct: float,
                  bump_bp: float, frequency: int = 2,
                  basis: str = "30/360") -> tuple[float, float]:
    """Clean prices per 100 with the spread bump_bp tighter and bump_bp wider; bump_bp in bp."""
    # stop on a bump that cannot measure a slope: zero would divide by zero
    if bump_bp <= 0:
        raise ValueError(f"bump_bp must be positive, not {bump_bp}")
    # the bump in percent, the unit of yield_pct: 1 bp is 0.01
    bump_pct = bump_bp / 100
    # with the curve held still, a spread move is a yield move: reprice both ways
    price_down = price(settlement, maturity, coupon_pct, yield_pct - bump_pct, frequency, basis)
    price_up = price(settlement, maturity, coupon_pct, yield_pct + bump_pct, frequency, basis)
    return price_down, price_up


def spread_duration(settlement: date, maturity: date, coupon_pct: float, yield_pct: float, frequency: int = 2,
                    basis: str = "30/360", bump_bp: float = 1.0) -> float:
    """Spread duration in years: the percent price change for a 100 bp move in the spread.

    Units: coupon and yield in percent, bump_bp in bp. Convention: a spread move is a yield move.
    Excel: =(PRICE(...,yld-0.0001,...)-PRICE(...,yld+0.0001,...))/(2*0.0001)/(PRICE(...)+accrued)
    """
    # the clean prices with the spread one bump tighter and one bump wider
    price_down, price_up = bumped_prices(settlement, maturity, coupon_pct, yield_pct, bump_bp,
                                         frequency, basis)
    # the dirty price, and the bump as a decimal: 1 bp is 0.0001
    full_price = dirty_price(settlement, maturity, coupon_pct, yield_pct, frequency, basis)
    bump_decimal = bump_bp / 10000
    # the slope of price against spread, as a share of the dirty price
    return (price_down - price_up) / (2 * bump_decimal) / full_price


def dts(spread_duration_years: float, spread_bp: float) -> float:
    """Duration times spread (DTS), a published measure of spread risk.

    Units: spread duration in years, spread in basis points; the result is in years times bp.
    Convention: spread_duration_years x spread_bp.
    """
    # the product of the two
    return spread_duration_years * spread_bp


def check_weights(values: list[float], weights: list[float]) -> None:
    """Raise ValueError unless each value has a weight and the weights add up to more than zero."""
    # one weight for each value
    if len(values) != len(weights):
        raise ValueError(f"{len(values)} values but {len(weights)} weights")
    # a group with nothing in it has no average
    if sum(weights) == 0:
        raise ValueError("the weights sum to zero")


def weighted_average(values: list[float], weights: list[float]) -> float:
    """Weighted average of values.

    Units: the result has the units of the values; weights in any one unit (market value in
    dollars for a book). Convention: sum of value x weight / sum of weights.
    Excel: =SUMPRODUCT(values, weights)/SUM(weights). Raises ValueError as check_weights does.
    """
    # stop on lists that do not line up, or weights with nothing in them
    check_weights(values, weights)
    # add up each value times its weight
    total = 0.0
    for value, weight in zip(values, weights):
        total += value * weight
    # divide by what the weights add up to
    return total / sum(weights)


def price_change_estimate(dirty_price: float, modified_duration: float, convexity: float, shift_bp: float) -> float:
    """Estimated change in price from duration and convexity, per 100 of face.

    Units: dirty_price per 100 of face, modified_duration in years, convexity in years squared,
    shift_bp in basis points (positive means yields up). The result is in price points per 100 of face.
    Convention: dirty_price x (-modified_duration x dy + 0.5 x convexity x dy ** 2), with dy = shift_bp / 10000.
    """
    # the yield change as a decimal
    dy = shift_bp / 10000
    # the duration term and the convexity term, times the price
    return dirty_price * (-modified_duration * dy + 0.5 * convexity * dy ** 2)
