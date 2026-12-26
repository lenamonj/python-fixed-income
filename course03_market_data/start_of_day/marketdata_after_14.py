"""marketdata: dated market series for fixed income, checked against Excel.

Written day by day in Python for Fixed Income, Course 3: Market Data and Time Series.

Conventions, the same in every function:
- A series has a DatetimeIndex named date: naive calendar dates (no time, no time zone), unique and ascending.
- Yields are in percent (5.29 means 5.29 percent), as Treasury and FRED publish them. Spreads are in basis points.
- Changes of yields and spreads are in basis points. Price changes are simple returns in percent.
- Windows are counted in observations (rows of the market calendar), trailing, and include the current row.
- A missing observation is NaN. It is dropped before any change or window is computed, never filled.
- A secret (an API key) is never printed, written to a file, or put in an error message.
"""
import os  # environment variables
from pathlib import Path  # file paths


def get_secret(name: str, env_file: str | Path) -> str:
    """Return a secret (an API key) from the environment, Colab's Secrets panel or env_file, in that
    order. Raises RuntimeError naming the places looked, never a value or a full path."""
    # 1. the environment: a variable set in PowerShell, or by the program that started Python
    value = os.environ.get(name)
    # 2. Colab's Secrets panel, then 3. the .env file, each asked only while nothing is found
    if not value:
        value = _secret_from_colab(name)
    if not value:
        value = _secret_from_env_file(name, env_file)
    if not value:
        raise RuntimeError(_not_found_message(name, env_file))
    return value


def _secret_from_colab(name: str) -> str | None:
    """Place 2: Colab's Secrets panel; None outside Colab, or for a secret missing or locked."""
    # the import works only inside Colab: anywhere else there is no panel to ask
    try:
        from google.colab import userdata
    except ImportError:
        return None
    try:
        return userdata.get(name)
    except (userdata.SecretNotFoundError, userdata.NotebookAccessError):
        return None


def _secret_from_env_file(name: str, env_file: str | Path) -> str | None:
    """Place 3: the value on the line `name=...` of the .env file at env_file, or None."""
    env_path = Path(env_file)
    if not env_path.is_file():
        return None
    # imported here, so Colab never needs python-dotenv; dotenv_values leaves os.environ alone
    from dotenv import dotenv_values
    return dotenv_values(env_path).get(name)


def _not_found_message(name: str, env_file: str | Path) -> str:
    """The error text: the secret's name and the places looked, never a value or a full path."""
    return (f"Secret {name} not found. Looked in: the environment variable {name}, "
            f"Colab's Secrets panel, and the file {Path(env_file).name} given as env_file.")


import pandas as pd  # dated series, from day 2
import requests  # HTTP, from day 2

# FRED's endpoint for the observations of one series
FRED_URL = "https://api.stlouisfed.org/fred/series/observations"


def fred_params(series_id: str, api_key: str,
                start: str | None = None, end: str | None = None) -> dict:
    """The query parameters for one request to FRED, asking for JSON. start and end are dates as
    text, YYYY-MM-DD; one left as None is not sent. Sends nothing. Holds the key: never print it."""
    # the three parameters every request needs
    params = {"series_id": series_id, "api_key": api_key, "file_type": "json"}
    # the optional date range: FRED returns the whole series when neither is sent
    if start is not None:
        params["observation_start"] = start
    if end is not None:
        params["observation_end"] = end
    return params


def parse_fred_observations(payload: dict, name: str) -> pd.Series:
    """FRED's JSON answer as a float series in FRED's units, indexed by a DatetimeIndex named date.
    The dot "." becomes NaN and is kept. Raises ValueError if there is no "observations" list."""
    # stop on an answer that is not a series/observations answer
    if "observations" not in payload:
        raise ValueError(f"the answer for {name} has no 'observations'; keys are {sorted(payload)}")
    # each date as a calendar date
    dates = pd.to_datetime([obs["date"] for obs in payload["observations"]], format="%Y-%m-%d")
    # each value as a float, the dot as NaN; then one dated series, named for what it holds
    values = [_fred_value(obs["value"]) for obs in payload["observations"]]
    series = pd.Series(values, index=dates, name=name, dtype="float64")
    series.index.name = "date"
    return series


def _fred_value(text: str) -> float:
    """One value of FRED's answer as a float. The dot marks a day with no value: NaN, never 0."""
    if text == ".":
        return float("nan")
    return float(text)


def fred_series(series_id: str, api_key: str, start: str | None = None, end: str | None = None,
                timeout: float = 30) -> pd.Series:
    """One series from FRED, "." kept as NaN. Its errors never show the key or the URL."""
    # the module's only network call; a failed request is raised without its URL
    response = _get_observations(series_id, api_key, start, end, timeout)
    # an answer other than HTTP 200 is refused with FRED's own reason
    _refuse_unless_200(response, series_id, api_key)
    # parse; FRED answers 200 with no rows for a range the series does not cover
    series = parse_fred_observations(response.json(), series_id)
    if series.empty:
        asked = f"start {start}, end {end}"
        raise RuntimeError(f"FRED returned no observations for {series_id} ({asked})")
    return series


def _get_observations(series_id: str, api_key: str, start: str | None, end: str | None,
                      timeout: float) -> requests.Response:
    """The one GET to FRED. A failed request raises RuntimeError naming only the error's class."""
    params = fred_params(series_id, api_key, start, end)
    try:
        return requests.get(FRED_URL, params=params, timeout=timeout)
    except requests.RequestException as error:
        # requests' message holds the URL and its key; from None keeps that message off screen
        raise RuntimeError(f"Request for {series_id} failed: {type(error).__name__}") from None


def _refuse_unless_200(response: requests.Response, series_id: str, api_key: str) -> None:
    """RuntimeError for any status but 200, with FRED's reason; never raise_for_status()."""
    if response.status_code == 200:
        return
    # FRED puts its reason in "error_message"; an answer that is not JSON has none
    try:
        reason = response.json().get("error_message", "no error message")
    except ValueError:
        reason = "the answer was not JSON"
    # FRED's messages do not echo the key; replace it anyway in case one ever does
    reason = reason.replace(api_key, "***")
    status = response.status_code
    raise RuntimeError(f"FRED returned HTTP {status} for {series_id}: {reason}") from None


def _check_index(index: pd.Index, what: str) -> None:
    """Stop unless `index` is a DatetimeIndex with unique dates in ascending order.

    A helper for the functions below (the leading underscore marks it as not part of the module's API).
    """
    # the index must hold dates, not row numbers or text
    if not isinstance(index, pd.DatetimeIndex):
        raise ValueError(f"{what} must have a DatetimeIndex, not {type(index).__name__}")
    # one row per date: a repeated date would count a market day twice
    if not index.is_unique:
        raise ValueError(f"{what} has repeated dates, for example {index[index.duplicated()][0].date()}")
    # oldest first, so the first date and the last date bound the span
    if not index.is_monotonic_increasing:
        raise ValueError(f"{what} dates are not in ascending order")


def missing_weekdays(index: pd.DatetimeIndex) -> pd.DatetimeIndex:
    """The weekdays from the first date to the last that have no row.

    Units: dates. Convention: a weekday is Monday to Friday; no holiday calendar is used, so the result is
    every weekday the data skipped (holidays and any other closure). Weekends are never counted.
    Raises ValueError on an index that is not unique and ascending dates.
    """
    _check_index(index, "index")
    # every Monday to Friday in the span
    weekdays = pd.bdate_range(index[0], index[-1])
    # the ones with no row
    missing = weekdays.difference(index)
    missing.name = "date"
    return missing


def _check_align_input(series: dict[str, pd.Series], how: str) -> None:
    """Stop on a join other than inner or outer, or on a series without unique ascending dates."""
    # stop on a join the course does not use
    if how not in ("inner", "outer"):
        raise ValueError(f"how must be 'inner' or 'outer', not {how!r}")
    # check each series' dates, naming the series in any error
    for name, values in series.items():
        _check_index(values.index, name)


def align(series: dict[str, pd.Series], how: str = "inner") -> pd.DataFrame:
    """Put several dated series side by side, one column each, joined on date.

    Units: each column keeps its own units. Convention: how="inner" keeps the dates every series has;
    how="outer" keeps every date any series has and leaves NaN where a series has no row. Nothing is filled.
    Raises ValueError for any other `how`, or for a series whose index is not unique ascending dates.
    """
    _check_align_input(series, how)
    # one column per series, named by its key
    frame = pd.concat(series, axis=1, join=how)
    # an outer join can mix the order of dates, so sort them
    frame = frame.sort_index()
    frame.index.name = "date"
    return frame


def _check_runs_input(series: pd.Series, min_length: int) -> None:
    """Stop unless `series` has unique ascending dates and no NaN, and min_length is 2 or more."""
    _check_index(series.index, "series")
    # a run of one row is just a value, not a run
    if min_length < 2:
        raise ValueError(f"min_length must be at least 2, not {min_length}")
    # a gap is not a run, so missing values must be dropped first
    if series.isna().any():
        raise ValueError(f"series has {series.isna().sum()} missing values; drop them first with .dropna()")


def _long_runs(series: pd.Series, run_id: pd.Series, min_length: int) -> pd.DataFrame:
    """One row per run of at least `min_length` rows, with columns start, end, length, value."""
    runs = []
    # visit each run in turn; _ sets its run number aside
    for _, run in series.groupby(run_id):
        # keep runs long enough to report
        if len(run) >= min_length:
            runs.append({"start": run.index[0], "end": run.index[-1],
                         "length": len(run), "value": run.iloc[0]})
    # naming the columns keeps them even when no run is found
    return pd.DataFrame(runs, columns=["start", "end", "length", "value"])


def stale_runs(series: pd.Series, min_length: int = 3) -> pd.DataFrame:
    """Runs of the same value repeated on consecutive observations: a sign of a value that stopped updating.

    Units: `value` has the series' units, `length` counts observations. Convention: consecutive means
    consecutive rows, whatever the calendar gap. One row per run of at least `min_length` identical values,
    with columns start, end, length, value.
    Raises ValueError if min_length is below 2, the series has missing values (drop them first), or its index
    is not unique ascending dates.
    """
    # stop on a series with gaps or a run length below 2
    _check_runs_input(series, min_length)
    # a new run starts wherever the value differs from the row before
    run_id = (series != series.shift()).cumsum()
    # one table row for each run long enough to report
    return _long_runs(series, run_id, min_length)


def _check_series(series: pd.Series, what: str) -> None:
    """Stop unless `series` has unique ascending dates and no missing values (a helper)."""
    _check_index(series.index, what)
    # a gap is dropped in a step the reader can see, never inside a function
    missing = series.isna().sum()
    if missing:
        raise ValueError(f"{what} has {missing} missing values; drop them first with .dropna()")


def _period_name(freq: str) -> str:
    """pandas' period name for one of the course's two frequencies; stop on any other."""
    # the two periods the course uses, with pandas' name for each period
    periods = {"W-FRI": "W-FRI", "ME": "M"}
    if freq not in periods:
        raise ValueError(f"freq must be 'W-FRI' or 'ME', not {freq!r}")
    return periods[freq]


def _check_dates(data: pd.Series | pd.DataFrame) -> None:
    """Stop on dates that are not unique and ascending, and on a Series with missing values."""
    # a Series must be complete; a DataFrame may hold a tenor with no value that day
    if isinstance(data, pd.Series):
        _check_series(data, "data")
    else:
        _check_index(data.index, "data")


def _last_row_positions(index: pd.DatetimeIndex, period: str) -> list[int]:
    """The position of the last row in each period, oldest period first."""
    # the period each row belongs to: 2026-09-30 is in the month 2026-09
    period_of_row = index.to_period(period)
    # each row's position: 0 for the first row, 1 for the next, and so on
    positions = pd.Series(range(len(index)), index=index)
    # the largest position in each period is that period's last row
    return positions.groupby(period_of_row).max().tolist()


def last_per_period(data: pd.Series | pd.DataFrame, freq: str) -> pd.Series | pd.DataFrame:
    """The last observation in each week or month, labelled by the date of that observation.

    Units: unchanged. Convention: freq "W-FRI" is the week ending Friday, "ME" the calendar month.
    September 2026 is labelled 2026-09-30, and Good Friday 2025's week Thursday 2025-04-17;
    pandas' resample(freq).last() labels by the period end instead.
    The last period may still be open: its row is then the latest observation, not a close.
    A Series must have no missing values; a DataFrame's empty cells stay NaN.
    Raises ValueError for any other freq, or for dates that are not unique and ascending.
    """
    # pandas' name for the period, then the checks on the dates
    period = _period_name(freq)
    _check_dates(data)
    # the last row in each period, kept with its own date
    positions = _last_row_positions(data.index, period)
    return data.iloc[positions]


def _check_as_of(series: pd.Series, as_of) -> pd.Timestamp:
    """The as-of date as a Timestamp; stop if it falls before the series' first row."""
    as_of = pd.Timestamp(as_of)
    # stop before the start: there is no value to carry
    first = series.index[0]
    if as_of < first:
        raise ValueError(f"{as_of.date()} is before the first observation, {first.date()}")
    return as_of


def value_as_of(series: pd.Series, as_of) -> tuple[pd.Timestamp, float]:
    """The date and value of the last observation on or before `as_of`.

    Units: the value has the series' units. Convention: the as-of value; on a holiday or
    weekend it is the previous market day's value. Excel: =XLOOKUP(as_of, dates, values, , -1).
    Raises ValueError if as_of is before the first observation, the series has missing values,
    or its index is not unique ascending dates.
    """
    _check_series(series, "series")
    as_of = _check_as_of(series, as_of)
    # where as_of would go among the sorted dates, after an equal one; one less is on or before it
    position = series.index.searchsorted(as_of, side="right") - 1
    return series.index[position], float(series.iloc[position])


from datetime import date, datetime  # the cache file's date, from day 5

# FRED's Treasury constant maturity series and the Treasury file's column for each
FRED_TREASURY = {
    "DGS1MO": "1 Mo", "DGS3MO": "3 Mo", "DGS6MO": "6 Mo", "DGS1": "1 Yr",
    "DGS2": "2 Yr", "DGS3": "3 Yr", "DGS5": "5 Yr", "DGS7": "7 Yr",
    "DGS10": "10 Yr", "DGS20": "20 Yr", "DGS30": "30 Yr",
}

# this course's licensed series: never cached or written; read any other series' terms yourself
LICENSED_PREFIXES = ("BAML", "BAA", "AAA", "DBAA", "DAAA")


def write_cache(series: pd.Series, cache_dir: Path) -> Path:
    """Write a series to cache_dir / "<series name>.csv" and return the path.

    Units: unchanged; every float keeps all its digits. Raises ValueError for no name or bad dates.
    """
    # stop on bad dates or a missing name before anything is written
    _check_index(series.index, "series")
    if series.name is None:
        raise ValueError("series must have a name: it becomes the file name")
    # the folder is created the first time
    Path(cache_dir).mkdir(parents=True, exist_ok=True)
    path = Path(cache_dir) / f"{series.name}.csv"
    # LF line endings, so the file is the same on Windows and in Colab
    series.to_csv(path, index_label="date", lineterminator="\n")
    return path


def read_cache(series_id: str, cache_dir: Path) -> pd.Series:
    """Read a series written by write_cache, every digit as it was written.

    Units: as written. Raises FileNotFoundError if the cache has no file for series_id.
    """
    path = Path(cache_dir) / f"{series_id}.csv"
    # stop if the cache holds no file for this series
    if not path.is_file():
        raise FileNotFoundError(f"no cache file {path.name} in the folder {Path(cache_dir).name}")
    # round_trip: the parser that gives back every digit, where pandas' default can miss the last
    frame = pd.read_csv(path, parse_dates=["date"], index_col="date", float_precision="round_trip")
    return frame[series_id].astype("float64")


def _written_today(path: Path) -> bool:
    """True if the file exists and was last written today, by the computer's own date."""
    # a file that is not there is never fresh
    if not path.is_file():
        return False
    # st_mtime is when the file was last written, in seconds; fromtimestamp makes it a date
    return datetime.fromtimestamp(path.stat().st_mtime).date() == date.today()


def cached_fred_series(series_id: str, api_key: str, cache_dir: Path, start: str | None = None) -> pd.Series:
    """A FRED series from today's cache file if there is one, otherwise from FRED, then cached.

    Units: as FRED publishes it. Raises ValueError for an ID in LICENSED_PREFIXES, never stored.
    """
    # refuse a licensed series before anything is downloaded or written
    if series_id.startswith(LICENSED_PREFIXES):
        raise ValueError(f"{series_id} is licensed data, never cached: use fred_series, in memory")
    # today's file is fresh: no request, whatever start it was first pulled with
    if _written_today(Path(cache_dir) / f"{series_id}.csv"):
        return read_cache(series_id, cache_dir)
    # otherwise one request, then save it for the rest of the day
    series = fred_series(series_id, api_key, start=start)
    write_cache(series, cache_dir)
    return series


def _check_periods(periods: int) -> None:
    """Stop unless `periods`, the number of rows back, is at least 1 (a helper)."""
    # a change from zero rows back, or from a later row, is not a change
    if periods < 1:
        raise ValueError(f"periods must be at least 1, not {periods}")


def change_bp(series: pd.Series, periods: int = 1, percent_units: bool = True) -> pd.Series:
    """Change over `periods` observations, in basis points.

    Units: bp out. percent_units=True for a yield in percent: (x_t - x_{t-k}) x 100;
    False for a spread already in bp: x_t - x_{t-k}. Never a percent change of a level.
    Convention: k rows back, whatever the calendar gap (the Tuesday after a Monday holiday
    is a change from Friday). The first `periods` values are NaN. Excel: =(B3-B2)*100.
    Raises ValueError for periods below 1, missing values, or dates not unique and ascending.
    """
    _check_series(series, "series")
    _check_periods(periods)
    # the difference from k rows back
    difference = series - series.shift(periods)
    # percent to basis points: 1 percent is 100 bp
    return difference * 100 if percent_units else difference


def return_pct(series: pd.Series, periods: int = 1) -> pd.Series:
    """Simple return over `periods` observations, in percent, for a price series.

    Units: prices in, percent out. Convention: (P_t / P_{t-k} - 1) x 100, k rows back;
    no log returns. The first `periods` values are NaN. Excel: =(C3/C2-1)*100
    Raises ValueError for periods below 1, missing values, or dates not unique and ascending.
    """
    _check_series(series, "series")
    _check_periods(periods)
    # the price now over the price k rows back
    ratio = series / series.shift(periods)
    # less one, in percent
    return (ratio - 1) * 100


def _check_since(as_of, since) -> None:
    """Stop if the start date `since` falls after the end date `as_of` (a helper)."""
    as_of = pd.Timestamp(as_of)
    since = pd.Timestamp(since)
    # a change runs forward in time, from since to as_of
    if since > as_of:
        raise ValueError(f"since ({since.date()}) must not be after as_of ({as_of.date()})")


def change_since_bp(series: pd.Series, as_of, since, percent_units: bool = True) -> float:
    """Change from the as-of value at `since` to the as-of value at `as_of`, in basis points.

    Units: bp out; percent_units as change_bp. Convention: each end is the last observation
    on or before its date (value_as_of), so a `since` on a holiday uses the market day before.
    One week back is as_of - 7 days; one month back is as_of - pd.DateOffset(months=1).
    Excel: =(XLOOKUP(as_of,A:A,B:B,,-1)-XLOOKUP(since,A:A,B:B,,-1))*100
    Raises ValueError if since is after as_of or before the first observation.
    """
    _check_since(as_of, since)
    # the as-of value at each end
    _, value_now = value_as_of(series, as_of)
    _, value_then = value_as_of(series, since)
    difference = value_now - value_then
    return difference * 100 if percent_units else difference


import math  # the annualising factor, from day 7
# the course's annualising convention for daily figures; other desks use other factors
TRADING_DAYS_PER_YEAR = 252


def _check_window(window: int) -> None:
    """Stop unless the window holds at least 2 rows (a helper)."""
    # one value has no spread around its mean: Excel's =STDEV.S(A1) gives #DIV/0!
    if window < 2:
        raise ValueError(f"window must be at least 2 rows, not {window}")


def rolling_vol_bp(changes_bp: pd.Series, window: int = 63, annualise: bool = False) -> pd.Series:
    """Volatility of daily changes in bp: their sample standard deviation over a trailing window.

    Units: bp in, bp out, per day (per year when annualise=True: times sqrt(252), a convention).
    Convention: the window ending on t holds t and the window - 1 rows before it; full windows
    only, so the first window - 1 values are NaN; ddof=1. Excel: =STDEV.S(F3:F65) filled down.
    Raises ValueError for a window below 2, missing values, or dates not unique and ascending.
    """
    _check_series(changes_bp, "changes_bp")
    _check_window(window)
    # trailing window of `window` rows, full windows only, sample standard deviation
    vol = changes_bp.rolling(window, min_periods=window).std(ddof=1)
    # per year only when asked for: times the square root of 252
    return vol * math.sqrt(TRADING_DAYS_PER_YEAR) if annualise else vol


def rolling_zscore(series: pd.Series, window: int = 252) -> pd.Series:
    """Where each value sits in its trailing window, in standard deviations from the window's mean.

    Units: none. Convention: (x_t - mean) / sample standard deviation (ddof=1), both over the
    trailing window that includes x_t; full windows only; NaN where the window is flat.
    Excel: =STANDARDIZE(B253,AVERAGE(B2:B253),STDEV.S(B2:B253)) filled down. Not a signal.
    Raises ValueError for a window below 2, missing values, or dates not unique and ascending.
    """
    _check_series(series, "series")
    _check_window(window)
    # the trailing window's mean and sample standard deviation, today included
    mean = series.rolling(window, min_periods=window).mean()
    std = series.rolling(window, min_periods=window).std(ddof=1)
    # a flat window has no spread to measure against: NaN. Its highest value equals its lowest,
    # tested at nine decimals; pandas' std of a flat window can be a speck above 0
    rows = series.round(9).rolling(window, min_periods=window)
    return (series - mean) / std.where(rows.max() != rows.min())


def _at_15_digits(series: pd.Series) -> pd.Series:
    """Each value at 15 significant digits, as Excel's COUNTIF compares numbers (a helper)."""
    # in binary arithmetic (4.13 - 3.81) x 100 is 31.999999999999986
    # and (4.12 - 3.80) x 100 is 32.00000000000003;
    # at 15 significant digits both are 32.0, a tie, as COUNTIF counts them
    return series.map(lambda value: float(f"{value:.15g}"))


def rolling_percentile_rank(series: pd.Series, window: int = 252) -> pd.Series:
    """The share of the trailing window at or below each value, in percent.

    Units: percent, above 0 up to 100. Convention: 100 x (window values at or below x_t)
    / window, over the trailing window that includes x_t; full windows only; ties count.
    Values are compared at 15 significant digits, as Excel's COUNTIF compares them.
    Excel: =COUNTIF(B2:B253,"<="&B253)/COUNT(B2:B253)*100 filled down. PERCENTRANK.INC differs.
    Raises ValueError for a window below 2, missing values, or dates not unique and ascending.
    """
    _check_series(series, "series")
    _check_window(window)
    # 15 significant digits, so noise in the last binary digit does not break a tie
    rounded = _at_15_digits(series)
    # method="max" gives each value the count at or below it; pct=True divides by the window
    return rounded.rolling(window, min_periods=window).rank(pct=True, method="max") * 100


def slope_bp(curve: pd.DataFrame, short: str, long: str) -> pd.Series:
    """A curve slope in basis points: the long tenor's yield less the short tenor's.

    Units: yields in percent in, bp out. Convention: (curve[long] - curve[short]) x 100, named short then
    long: 2s10s is slope_bp(curve, "2 Yr", "10 Yr"). Positive when the longer yield is higher.
    Excel: =(M2-I2)*100 on the Treasury file opened in Excel, with the 10 Yr in M and the 2 Yr in I.
    Raises ValueError if a tenor is not a column of curve, or the index is not unique ascending dates.
    """
    _check_index(curve.index, "curve")
    for tenor in (short, long):
        if tenor not in curve.columns:
            raise ValueError(f"{tenor!r} is not a column of curve")
    # long less short, percent to bp
    return ((curve[long] - curve[short]) * 100).rename(f"{short} to {long} slope, bp")


def butterfly_bp(curve: pd.DataFrame, short: str, belly: str, long: str) -> pd.Series:
    """A butterfly in basis points: twice the belly's yield less both wings.

    Units: yields in percent in, bp out. Convention: (2 x belly - short - long) x 100, named short, belly,
    long: 2s5s10s is butterfly_bp(curve, "2 Yr", "5 Yr", "10 Yr"). Positive when the belly yields more than
    the average of the wings. Some desks quote the opposite sign.
    Excel: =(2*K2-I2-M2)*100 on the Treasury file, with the 5 Yr in K.
    Raises ValueError if a tenor is not a column of curve, or the index is not unique ascending dates.
    """
    _check_index(curve.index, "curve")
    for tenor in (short, belly, long):
        if tenor not in curve.columns:
            raise ValueError(f"{tenor!r} is not a column of curve")
    # twice the belly, less each wing, percent to bp
    return ((2 * curve[belly] - curve[short] - curve[long]) * 100).rename(f"{short} {belly} {long} fly, bp")


def _check_dv01s(dv01_short: float, dv01_belly: float, dv01_long: float) -> None:
    """Raise ValueError for a DV01 that is not positive: it cannot be balanced (a helper)."""
    # each DV01 with its argument name, so the message says which one failed
    named = (("dv01_short", dv01_short), ("dv01_belly", dv01_belly), ("dv01_long", dv01_long))
    for label, dv01 in named:
        if dv01 <= 0:
            raise ValueError(f"{label} must be positive, not {dv01}")


def fly_weights(dv01_short: float, dv01_belly: float, dv01_long: float) -> tuple[float, float, float]:
    """Face amounts for a DV01-neutral butterfly, per 1 of belly face.

    Units: DV01s in any one unit (price points per 100 of face per bp from bondmath.dv01); weights are face
    per 1 of belly face. Convention: the belly's face is 1; each wing's face is set so its DV01 is half the
    belly's: w_short = 0.5 x dv01_belly / dv01_short and w_long = 0.5 x dv01_belly / dv01_long. With the
    belly on one side and both wings on the other, the DV01s net to zero. Arithmetic, not a position.
    Returns (w_short, 1.0, w_long). Raises ValueError if a DV01 is not positive.
    """
    # a DV01 of zero or less cannot be balanced
    _check_dv01s(dv01_short, dv01_belly, dv01_long)
    # half the belly's DV01 on each wing
    w_short = 0.5 * dv01_belly / dv01_short
    w_long = 0.5 * dv01_belly / dv01_long
    return w_short, 1.0, w_long


def _check_unit(units: dict[str, str], column: str) -> str:
    """The unit of `column`: "pct" for a series in percent, "bp" for one in bp (a helper)."""
    unit = units.get(column)
    # any other unit, or none, would leave the changes in the wrong scale
    if unit not in ("pct", "bp"):
        raise ValueError(f"units[{column!r}] must be 'pct' or 'bp', not {unit!r}")
    return unit


def _moves_bp(series: pd.Series, as_of: pd.Timestamp, percent_units: bool) -> tuple:
    """The moves over one row, one week and one month to as_of, in bp (a helper)."""
    one_day = change_bp(series, 1, percent_units).iloc[-1]
    # one week and one month back on the calendar; each end is an as-of value
    week_ago = as_of - pd.Timedelta(days=7)
    month_ago = as_of - pd.DateOffset(months=1)
    one_week = change_since_bp(series, as_of, week_ago, percent_units)
    one_month = change_since_bp(series, as_of, month_ago, percent_units)
    return one_day, one_week, one_month


def _summary_row(series: pd.Series, as_of, unit: str, window: int) -> dict:
    """One series' level, moves, z-score and rank as of one date (a helper)."""
    as_of = pd.Timestamp(as_of)
    # only what was known on the as-of date, missing values dropped
    known = series.loc[:as_of].dropna()
    _, level = value_as_of(known, as_of)
    one_day, one_week, one_month = _moves_bp(known, as_of, unit == "pct")
    # where today sits among its last `window` rows, today included
    zscore = rolling_zscore(known, window).iloc[-1]
    pct_rank = rolling_percentile_rank(known, window).iloc[-1]
    return {"unit": unit, "level": level, "chg_1d_bp": one_day, "chg_1w_bp": one_week,
            "chg_1m_bp": one_month, "zscore": zscore, "pct_rank": pct_rank}


def summary_table(data: pd.DataFrame, as_of, units: dict[str, str], window: int = 252) -> pd.DataFrame:
    """One row per column of `data`: the level and every measure as of one date.

    Units: "pct" for a yield, "bp" for a spread, slope or fly; the three changes come out in bp.
    Convention: only rows on or before as_of are read, so a later row never changes the table.
    Raises ValueError for a unit other than "pct" or "bp", or dates not unique and ascending.
    """
    _check_index(data.index, "data")
    rows = []
    for column in data.columns:
        # the unit decides whether the changes are multiplied by 100
        unit = _check_unit(units, column)
        rows.append(_summary_row(data[column], as_of, unit, window))
    # one row per series, the series' names as the index
    return pd.DataFrame(rows, index=pd.Index(data.columns, name="series"))


import sqlite3  # a database in one file, from day 11
from contextlib import closing  # closes a connection at the end of a with block, from day 11


def _check_table_name(name: str) -> None:
    """Stop unless `name` is a plain identifier: letters, digits, and underscores (a helper)."""
    # a table name goes into the SQL text itself, so any other character could start a second command
    if not name.isidentifier():
        raise ValueError(f"table name {name!r} must be letters, digits, and underscores")


def _write_table(connection: sqlite3.Connection, name: str, csv_path: Path) -> int:
    """Write one CSV file to the table `name` and return its row count, read back and checked (a helper)."""
    _check_table_name(name)
    # the file to a table, replacing any old table of that name, then saved to the database file
    frame = pd.read_csv(csv_path)
    frame.to_sql(name, connection, if_exists="replace", index=False)
    connection.commit()
    # the count read back from the database, never taken from the DataFrame
    count = connection.execute(f"SELECT COUNT(*) FROM {name}").fetchone()[0]
    # stop if the table holds more or fewer rows than the file
    if count != len(frame):
        file_name = Path(csv_path).name
        raise RuntimeError(f"table {name} has {count} rows but {file_name} has {len(frame)}")
    return count


def load_tables(db_path: Path, tables: dict[str, Path]) -> dict[str, int]:
    """Write each CSV file to a table of the SQLite database at db_path; return each table's row count.

    Units: unchanged; dates stay ISO text (YYYY-MM-DD), which SQLite sorts and compares in date order.
    Convention: tables maps a table name to a CSV path; an existing table of that name is replaced, and
    each count is read back with SELECT COUNT(*) and checked against the CSV's rows.
    Raises ValueError for a name that is not a plain identifier, RuntimeError if a count differs.
    """
    counts = {}
    # sqlite3's own `with` commits but does not close, so closing() closes the file at the end
    with closing(sqlite3.connect(db_path)) as connection:
        # each table in turn: its name checked, its file written, its count checked
        for name, csv_path in tables.items():
            counts[name] = _write_table(connection, name, csv_path)
    return counts


def run_query(db_path: Path, sql: str, params: tuple = ()) -> pd.DataFrame:
    """Run one SQL query against the SQLite database at db_path and return the result.

    Units: as stored. Convention: values go in through ? parameters (`params`), never pasted into the SQL
    text with an f-string. The connection is closed when the query is done.
    Raises FileNotFoundError if db_path does not exist (sqlite3 would otherwise create an empty database).
    """
    # connect would make a new, empty database for a missing file, so refuse first
    if not Path(db_path).is_file():
        raise FileNotFoundError(f"no database file {Path(db_path).name}")
    # open the file, run the query with its values, and close the file when the rows are back
    with closing(sqlite3.connect(db_path)) as connection:
        return pd.read_sql_query(sql, connection, params=params)


def _check_same_columns(left: pd.DataFrame, right: pd.DataFrame) -> None:
    """Stop unless the two tables have the same column names, in any order (a helper)."""
    # the names only one side has
    left_only = sorted(set(left.columns) - set(right.columns))
    right_only = sorted(set(right.columns) - set(left.columns))
    # a name on one side only is a difference
    if left_only or right_only:
        raise AssertionError(f"columns differ: left only {left_only}, right only {right_only}")


def assert_same_rows(left: pd.DataFrame, right: pd.DataFrame, sort_by: list[str]) -> None:
    """Check that two tables hold the same rows, in any order: a SQL result against its pandas equivalent.

    Units: unchanged. Convention: the same column names; both sorted by `sort_by`, index reset, columns in
    left's order; text and whole numbers equal exactly, floats within rtol=1e-12 and atol=1e-9 (SQLite and
    pandas may add in a different order). An integer column on one side may be a float column on the other.
    Raises AssertionError with pandas' message on the first difference.
    """
    _check_same_columns(left, right)
    # the same order of rows and columns on both sides
    left_sorted = left.sort_values(sort_by).reset_index(drop=True)
    right_sorted = right[list(left.columns)].sort_values(sort_by).reset_index(drop=True)
    # cell by cell; check_dtype=False lets 17 equal 17.0
    pd.testing.assert_frame_equal(left_sorted, right_sorted, check_dtype=False, rtol=1e-12, atol=1e-9)


import json  # an assistant's JSON reply, from day 13


def _read_json_object(text: str) -> dict:
    """The reply read with json.loads, stopped unless it is one JSON object (a helper).
    Raises ValueError for text that is not JSON, or for JSON that is not an object."""
    # parse the reply; a reply with prose around the JSON fails here
    try:
        reply = json.loads(text)
    except json.JSONDecodeError as error:
        where = f"at line {error.lineno}, column {error.colno}"
        raise ValueError(f"the reply is not valid JSON: {error.msg} {where}") from error
    # an object, not a list or a bare number
    if not isinstance(reply, dict):
        kind = type(reply).__name__
        raise ValueError(f"the reply is JSON but not an object: it is a {kind}")
    return reply


def parse_json_reply(text: str, required: list[str]) -> dict:
    """Read an AI assistant's reply that was asked to answer in JSON, and check it has the fields asked for.

    Units: none. Convention: the whole reply must be one JSON object (json.loads); extra fields are kept.
    Raises ValueError if the text is not JSON, is JSON but not an object, or lacks any field in `required`
    (the message names every missing field).
    """
    reply = _read_json_object(text)
    # every field asked for, named in the order asked
    missing = [field for field in required if field not in reply]
    if missing:
        raise ValueError(f"the reply is missing {', '.join(missing)}")
    return reply


import base64  # charts embedded in the HTML, from day 14
import html  # safe text in the HTML, from day 14
import io  # a chart written to memory, from day 14

from matplotlib.figure import Figure  # the type of a chart, from day 14

import bondmath  # the book section, from day 14

# the Treasury file's tenor labels and their years
TENOR_YEARS = {"1 Mo": 1 / 12, "1.5 Month": 1.5 / 12, "2 Mo": 2 / 12, "3 Mo": 0.25, "4 Mo": 4 / 12,
               "6 Mo": 0.5, "1 Yr": 1.0, "2 Yr": 2.0, "3 Yr": 3.0, "5 Yr": 5.0, "7 Yr": 7.0,
               "10 Yr": 10.0, "20 Yr": 20.0, "30 Yr": 30.0}
# the slopes (short, long) and flies (short, belly, long) on the snapshot
SLOPES = {"2s10s": ("2 Yr", "10 Yr"), "5s30s": ("5 Yr", "30 Yr"), "3m10y": ("3 Mo", "10 Yr")}
FLIES = {"2s5s10s": ("2 Yr", "5 Yr", "10 Yr"), "5s10s30s": ("5 Yr", "10 Yr", "30 Yr")}
# the fixed text on every page and workbook
DISCLAIMER = ("This course is educational content created in a personal capacity. Nothing here is "
              "investment advice or a recommendation to buy or sell any security. All portfolio "
              "data is synthetic.")
# where every number on the page comes from
SOURCES = ("Treasury yields: U.S. Department of the Treasury, Daily Treasury Par Yield Curve "
           "Rates (public domain). Credit spreads: course3_synthetic_spreads.csv, synthetic, "
           "invented for this course, not ICE, Moody's, or any index. Book: holdings.csv, a "
           "synthetic book of invented issuers.")
# the last line of every page
SYNTHETIC = "The credit spreads and the book are synthetic."


def _known_rows(market: pd.DataFrame, as_of) -> pd.DataFrame:
    """The rows of `market` on or before `as_of`, which must be a market date (a helper)."""
    # notebook 03's check: dates unique and in order
    _check_index(market.index, "market")
    as_of = pd.Timestamp(as_of)
    # a date with no row (a weekend, a holiday) is refused, never rolled back to the day before
    if as_of not in market.index:
        raise ValueError(f"{as_of.date()} is not a market date: market has no row for it")
    # only what was known on the as-of date
    return market.loc[:as_of]


def _curve_table(known: pd.DataFrame) -> pd.DataFrame:
    """Each tenor's yield on the last known row and the row before, and its change (a helper)."""
    # the Treasury tenors among the columns, as the table's index
    tenors = [column for column in known.columns if column in TENOR_YEARS]
    curve = pd.DataFrame(index=pd.Index(tenors, name="tenor"))
    # each tenor's years, then its yield in percent on the row before and on the as-of row
    curve["years"] = [TENOR_YEARS[tenor] for tenor in tenors]
    curve["previous_pct"] = known.loc[known.index[-2], tenors]
    curve["as_of_pct"] = known.loc[known.index[-1], tenors]
    # the day's change, percent to bp
    curve["chg_bp"] = (curve["as_of_pct"] - curve["previous_pct"]) * 100
    # a tenor with no value on either day is left out; the rest in order of years
    return curve.dropna().sort_values("years")


def _shapes_table(known: pd.DataFrame, window: int) -> pd.DataFrame:
    """summary_table of the slopes and flies, all in bp, as of the last known row (a helper)."""
    shapes = pd.DataFrame(index=known.index)
    # each slope, notebook 09's long less short
    for name, (short, long) in SLOPES.items():
        shapes[name] = slope_bp(known, short, long)
    # each fly, notebook 09's two bellies less the wings
    for name, (short, belly, long) in FLIES.items():
        shapes[name] = butterfly_bp(known, short, belly, long)
    # every shape is in bp
    shape_units = {name: "bp" for name in shapes.columns}
    return summary_table(shapes, known.index[-1], shape_units, window)


def _book_settlement(book: pd.DataFrame) -> date:
    """The book's one as_of_date, the settlement date for every price in it (a helper)."""
    settlement_dates = book["as_of_date"].unique()
    # one book, one pricing date
    if len(settlement_dates) != 1:
        raise ValueError(f"the book must have one as_of_date, not {len(settlement_dates)}")
    # the text YYYY-MM-DD as a date, as bondmath wants it
    return date.fromisoformat(settlement_dates[0])


def _position_dv01_usd(bond, settlement: date) -> float:
    """One bond's position DV01 in dollars per bp (a helper)."""
    maturity = date.fromisoformat(bond.maturity)
    # Course 2's DV01, per 100 of face
    dv01_per_100 = bondmath.dv01(settlement, maturity, bond.coupon, bond.yield_pct)
    # scaled to the face held
    return dv01_per_100 * bond.par_held / 100


def _what_if_usd(bond, settlement: date, curve: pd.DataFrame) -> float:
    """One bond's change in dollars if its yield moved by the day's curve change (a helper)."""
    maturity = date.fromisoformat(bond.maturity)
    # the day's change in bp at the bond's maturity, interpolated along the curve
    years = bondmath.years_to_maturity(settlement, maturity)
    shift_bp = bondmath.interpolate_yield(years, curve["years"].tolist(), curve["chg_bp"].tolist())
    # the dirty price per 100 of face at the bond's yield, then at the yield plus the shift
    before = bondmath.dirty_price(settlement, maturity, bond.coupon, bond.yield_pct)
    shifted_pct = bond.yield_pct + shift_bp / 100
    after = bondmath.dirty_price(settlement, maturity, bond.coupon, shifted_pct)
    # the price change, scaled to the face held: a what-if, not a forecast
    return (after - before) * bond.par_held / 100


def _book_positions(book: pd.DataFrame, curve: pd.DataFrame) -> pd.DataFrame:
    """One row per bond: sector, rating bucket, face, value, DV01 and what-if (a helper)."""
    settlement = _book_settlement(book)
    rows = []
    # each bond as an object: bond.coupon is its coupon
    for bond in book.itertuples():
        # BBB+, BBB and BBB- all go in the BBB bucket
        bucket = bond.rating.rstrip("+-")
        rows.append({"sector": bond.sector, "bucket": bucket, "face_usd": bond.par_held,
                     "market_value_usd": bond.market_value,
                     "dv01_usd": _position_dv01_usd(bond, settlement),
                     "mv_change_usd": _what_if_usd(bond, settlement, curve)})
    return pd.DataFrame(rows)


# each column of the book table: the column of the positions it adds up, and how
BOOK_SUMS = {"bonds": ("face_usd", "size"), "face_usd": ("face_usd", "sum"),
             "market_value_usd": ("market_value_usd", "sum"), "dv01_usd": ("dv01_usd", "sum"),
             "mv_change_usd": ("mv_change_usd", "sum")}


def _sum_by(positions: pd.DataFrame, column: str, label: str) -> pd.DataFrame:
    """The positions added up by `column`, one row a group, each labelled `label` (a helper)."""
    sums = positions.groupby(column).agg(**BOOK_SUMS)
    # the group names become a column, and the by column says what they are
    return sums.reset_index(names="group").assign(by=label)


def _book_total(positions: pd.DataFrame) -> pd.DataFrame:
    """The whole book in one row, each column added up as BOOK_SUMS says (a helper)."""
    total = {"by": "total", "group": "book"}
    # the bond count, then each dollar column summed
    for name, (column, how) in BOOK_SUMS.items():
        total[name] = positions[column].agg(how)
    return pd.DataFrame([total])


def _book_section(book: pd.DataFrame, curve: pd.DataFrame) -> pd.DataFrame:
    """The book's position DV01 and the mechanical change in market value from the day's curve
    change, by sector, by rating bucket, and in total (a helper for snapshot_tables)."""
    positions = _book_positions(book, curve)
    # by sector, then by rating bucket, then the whole book, stacked in that order
    by_sector = _sum_by(positions, "sector", "sector")
    by_bucket = _sum_by(positions, "bucket", "rating bucket")
    table = pd.concat([by_sector, by_bucket, _book_total(positions)], ignore_index=True)
    # the label columns first, then the five numbers
    return table[["by", "group"] + list(BOOK_SUMS)]


def _with_as_of(tables: dict[str, pd.DataFrame], as_of: pd.Timestamp) -> dict[str, pd.DataFrame]:
    """The tables, each with attrs["as_of"] set to the date as YYYY-MM-DD (a helper)."""
    # the writers read the date from here
    for table in tables.values():
        table.attrs["as_of"] = as_of.strftime("%Y-%m-%d")
    return tables


def snapshot_tables(market: pd.DataFrame, book: pd.DataFrame, as_of, units: dict[str, str],
                    window: int = 252) -> dict[str, pd.DataFrame]:
    """The four tables of a one-page market snapshot for `as_of`, from rows on or before it only.

    Units: yields in percent; spreads, slopes, flies and changes in bp; the book in dollars.
    Convention: levels and slopes_flies are summary_table rows; curve and book as their helpers
    say; each table's attrs["as_of"] holds the date. Raises ValueError for a non-market date.
    """
    known = _known_rows(market, as_of)
    # the curve first: the book's what-if reads the day's change from it
    curve = _curve_table(known)
    tables = {"levels": summary_table(known[list(units)], known.index[-1], units, window),
              "curve": curve, "slopes_flies": _shapes_table(known, window),
              "book": _book_section(book, curve)}
    return _with_as_of(tables, known.index[-1])


def _tables_as_of(tables: dict[str, pd.DataFrame]) -> str:
    """The as-of date the tables carry, set by snapshot_tables (a helper)."""
    # .get gives None, not an error, when the key is missing
    as_of = tables["levels"].attrs.get("as_of")
    # tables built some other way carry no date, and a page without its date is refused
    if as_of is None:
        raise ValueError("the tables carry no as-of date; build them with snapshot_tables")
    return as_of


def _page_top(title: str, as_of: str) -> list[str]:
    """The page's heading, its as-of line and the disclaimer, as HTML (a helper)."""
    # html.escape writes & as &amp; and < as &lt;, so no text can break the page
    heading = f"<h1>{html.escape(title)}</h1>"
    disclaimer = f"<p><em>{html.escape(DISCLAIMER)}</em></p>"
    return [heading, f"<p>As of {as_of}.</p>", disclaimer]


def _page_tables(tables: dict[str, pd.DataFrame]) -> list[str]:
    """Each table under its name, numbers to 2 decimals with thousands separators (a helper)."""
    parts = []
    for name, table in tables.items():
        # a heading with the table's name, then the table
        parts.append(f"<h2>{html.escape(name)}</h2>")
        # the string's format method, used as a function on each number
        parts.append(table.to_html(float_format="{:,.2f}".format))
    return parts


def _page_charts(figures: dict[str, Figure]) -> list[str]:
    """Each chart under its name, as a PNG held inside the page (a helper)."""
    parts = []
    for name, figure in figures.items():
        # the chart saved as a PNG into a file held in memory, then its bytes as plain text
        buffer = io.BytesIO()
        figure.savefig(buffer, format="png", dpi=100)
        encoded = base64.b64encode(buffer.getvalue()).decode("ascii")
        # a heading, then the picture written inside the page as a data URI
        parts.append(f"<h2>{html.escape(name)}</h2>")
        parts.append(f'<img alt="{html.escape(name)}" src="data:image/png;base64,{encoded}">')
    return parts


def _html_page(title: str, parts: list[str]) -> str:
    """The parts as the body of one HTML page, its title in the browser tab (a helper)."""
    # the page's head: its type, its language, its character set and its title
    head = '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
    head += f"<title>{html.escape(title)}</title>\n</head>\n<body>\n"
    # the parts one a line, then the page closed
    return head + "\n".join(parts) + "\n</body>\n</html>\n"


def write_snapshot_html(tables: dict[str, pd.DataFrame], figures: dict[str, Figure], path: Path,
                        title: str) -> Path:
    """Write the snapshot as one self-contained HTML file and return its path.

    Units: as in the tables, numbers to 2 decimals. Convention: the title, the as-of date, the
    disclaimer, the tables, the charts as embedded PNGs, the sources, the synthetic label.
    Raises ValueError if the tables carry no as-of date.
    """
    # top to bottom: the heading, the date and the disclaimer, then the tables and the charts
    parts = _page_top(title, _tables_as_of(tables)) + _page_tables(tables) + _page_charts(figures)
    # the sources and the synthetic label at the foot
    parts += [f"<p>{html.escape(SOURCES)}</p>", f"<p>{SYNTHETIC}</p>"]
    path = Path(path)
    path.write_text(_html_page(title, parts), encoding="utf-8", newline="\n")
    return path


def _about_sheet(as_of: str) -> pd.DataFrame:
    """The workbook's first sheet: date, sources, label and disclaimer (a helper)."""
    # one row an item, its text in the value column
    items = pd.Index(["as_of", "sources", "synthetic", "disclaimer"], name="item")
    values = [as_of, SOURCES, SYNTHETIC, DISCLAIMER]
    return pd.DataFrame({"value": values}, index=items)


def write_snapshot_excel(tables: dict[str, pd.DataFrame], path: Path) -> Path:
    """Write the snapshot tables to one Excel workbook and return its path.

    Units: as in the tables. Convention: pd.ExcelWriter with openpyxl; first an about sheet with
    the as-of date, the sources, the synthetic label and the disclaimer, then one sheet a table.
    Raises ValueError if the tables carry no as-of date.
    """
    about = _about_sheet(_tables_as_of(tables))
    path = Path(path)
    # the about sheet first, then one sheet a table, named by its key, with its index
    with pd.ExcelWriter(path, engine="openpyxl") as writer:
        about.to_excel(writer, sheet_name="about")
        for name, table in tables.items():
            table.to_excel(writer, sheet_name=name)
    return path
