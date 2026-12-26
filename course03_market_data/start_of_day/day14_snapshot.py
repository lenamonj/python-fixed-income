"""snapshot.py: write the daily market snapshot for one market date, as HTML and as Excel.

Usage, from any folder:
    python snapshot.py --as-of 2026-10-02
    python snapshot.py                      (the last date in the market data)

It reads the Treasury file, the synthetic spreads, and the synthetic book from the folder this file
is in, and writes snapshots/snapshot_YYYY-MM-DD.html and .xlsx there. It describes the data and
forecasts nothing.
"""
import argparse
from pathlib import Path

import pandas as pd
from matplotlib.figure import Figure

import marketdata as md

# the folder this file is in, whichever folder the script is started from
HERE = Path(__file__).resolve().parent
# the market columns on the levels table, and their units
UNITS = {"2 Yr": "pct", "5 Yr": "pct", "10 Yr": "pct", "30 Yr": "pct",
         "ig_spread_bp": "bp", "hy_spread_bp": "bp"}


def load_market() -> pd.DataFrame:
    """The Treasury file (percent) joined to the synthetic spreads (bp), one row a market date."""
    # the same three options for both files
    options = {"parse_dates": ["date"], "index_col": "date", "float_precision": "round_trip"}
    treasury = pd.read_csv(HERE / "treasury_par_yields.csv", **options)
    spreads = pd.read_csv(HERE / "course3_synthetic_spreads.csv", **options)
    return treasury.join(spreads, validate="one_to_one")


def curve_chart(curve: pd.DataFrame, as_of: pd.Timestamp, previous: pd.Timestamp) -> Figure:
    """The Treasury par curve on the as-of date and on the market date before it."""
    # a chart with no screen, as a script needs
    figure = Figure(figsize=(7, 3.5))
    axes = figure.subplots()
    # one line a day, a dot at each tenor
    axes.plot(curve["years"], curve["previous_pct"], marker="o", label=f"{previous:%Y-%m-%d}")
    axes.plot(curve["years"], curve["as_of_pct"], marker="o", label=f"{as_of:%Y-%m-%d}")
    axes.set_title(f"Treasury par curve, {as_of:%Y-%m-%d} and the previous market date")
    axes.set_xlabel("Tenor (years)")
    axes.set_ylabel("Yield (percent)")
    axes.legend()
    figure.tight_layout()
    return figure


def spread_chart(recent: pd.DataFrame) -> Figure:
    """The two synthetic spreads over the rows of `recent`, the last 252 market days."""
    figure = Figure(figsize=(7, 4.5))
    # one panel a spread, each on its own scale in bp
    top, bottom = figure.subplots(2, 1, sharex=True)
    top.plot(recent.index, recent["ig_spread_bp"], label="Investment grade (synthetic)")
    bottom.plot(recent.index, recent["hy_spread_bp"], label="High yield (synthetic)")
    top.set_title("Synthetic credit spreads, the last 252 market days (invented, not an index)")
    for axes in (top, bottom):
        axes.set_ylabel("Spread (bp)")
        axes.legend()
    figure.autofmt_xdate()  # the date labels tilted, so they do not overlap
    figure.tight_layout()
    return figure


def charts(tables: dict[str, pd.DataFrame], market: pd.DataFrame) -> dict[str, Figure]:
    """The page's two charts, drawn without a screen: the curve on both days, and the spreads."""
    # the date the tables carry, as a Timestamp
    as_of = pd.Timestamp(tables["levels"].attrs["as_of"])
    # the market date before the as-of date, for the curve's first line
    previous = market.loc[:as_of].index[-2]
    curve_figure = curve_chart(tables["curve"], as_of, previous)
    # the two spreads over the 252 market days up to the as-of date, never past it
    recent = market.loc[:as_of, ["ig_spread_bp", "hy_spread_bp"]].tail(252)
    spread_figure = spread_chart(recent)
    return {"Treasury curve": curve_figure, "Synthetic credit spreads": spread_figure}


def build_parser() -> argparse.ArgumentParser:
    """The command line: one option, --as-of, a market date as YYYY-MM-DD."""
    description = "Write the daily market snapshot as HTML and Excel."
    parser = argparse.ArgumentParser(description=description)
    # the hyphen in --as-of becomes an underscore in args.as_of
    parser.add_argument("--as-of", help="the market date, YYYY-MM-DD (default: the last date in "
                                        "the market data)")
    return parser


def write_files(tables: dict[str, pd.DataFrame], market: pd.DataFrame) -> None:
    """Write the date's page and workbook into snapshots/, beside this file, and say so."""
    # the date as the tables carry it, YYYY-MM-DD, names both files
    as_of = tables["levels"].attrs["as_of"]
    # the snapshots folder beside the script, made the first time
    out = HERE / "snapshots"
    out.mkdir(exist_ok=True)
    # the page with its two charts, then the workbook, then one line to say so
    title = f"Daily market snapshot, {as_of}"
    md.write_snapshot_html(tables, charts(tables, market), out / f"snapshot_{as_of}.html", title)
    md.write_snapshot_excel(tables, out / f"snapshot_{as_of}.xlsx")
    print(f"snapshot for {as_of}: wrote snapshots/snapshot_{as_of}.html and "
          f"snapshots/snapshot_{as_of}.xlsx")


def main() -> None:
    """Read --as-of from the command line, then write that date's page and workbook."""
    parser = build_parser()
    args = parser.parse_args()
    market = load_market()
    book = pd.read_csv(HERE / "holdings.csv")
    # no --as-of: the last date in the market data
    as_of = args.as_of or f"{market.index[-1]:%Y-%m-%d}"
    try:
        tables = md.snapshot_tables(market, book, as_of, UNITS)
    except ValueError as error:
        # usage, one line of error and exit code 2; a traceback would print this file's path
        parser.error(str(error))
    write_files(tables, market)


# main() runs when the file is started as a script, never when it is imported
if __name__ == "__main__":
    main()
