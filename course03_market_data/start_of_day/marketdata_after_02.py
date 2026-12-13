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
