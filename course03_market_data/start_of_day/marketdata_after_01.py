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
