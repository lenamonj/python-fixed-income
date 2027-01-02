"""The data page (data/README.md) names every file in data/ and states the counts the files really have."""

import contextlib
import io
import re
from pathlib import Path

import pandas as pd
import pytest

REPO = Path(__file__).resolve().parents[1]
DATA = REPO / "data"
PAGE = (DATA / "README.md").read_text(encoding="utf-8")
ENTRIES = sorted(p.name for p in DATA.iterdir() if p.name != "README.md" and not p.name.startswith("."))


def row_of(name):
    """The line of the page's tables that describes one file or folder."""
    rows = [line for line in PAGE.splitlines() if line.startswith(f"| `data/{name}")]
    assert len(rows) == 1, f"{name} has {len(rows)} rows on the data page"
    return rows[0]


@pytest.mark.parametrize("name", ENTRIES)
def test_every_file_is_on_the_page(name):
    assert f"`data/{name}`" in PAGE or f"`data/{name}/`" in PAGE


@pytest.mark.parametrize("folder", [
    "course7_llm_responses", "course8_agent_runs", "course10_rag_runs", "course10_rag_runs_2027",
    "bonus_agent_runs", "course9_transcripts", "bonus_transcripts",
])
def test_folder_counts(folder):
    files = [p for p in (DATA / folder).rglob("*") if p.is_file()]
    assert int(re.search(r"\| (\d+) ", row_of(folder + "/`")).group(1)) == len(files)


@pytest.mark.parametrize("name", [
    "holdings.csv", "benchmark.csv", "trade_blotter.csv", "bondmath_excel_reference.csv",
    "bondmath_excel_reference_tvm.csv", "course2_capstone_holdings.csv", "course3_synthetic_spreads.csv",
    "course3_capstone_extract.csv", "credit_card_default.csv", "fomc_statements.csv",
    "polish_bankruptcy_5year.csv", "taiwan_bankruptcy.csv", "course5c_cohort.csv",
    "course7_fomc_statements.csv", "course7_risk_factors.csv", "course7_8k_items.csv",
    "course8_eval_set.csv", "course9_request_log.csv", "course10_questions.csv",
])
def test_row_counts(name):
    rows = len(pd.read_csv(DATA / name, low_memory=False))
    assert re.search(rf"(?<![\d,]){rows:,}(?![\d,])", row_of(name + "`")), f"{name} has {rows:,} rows"


def test_portfolio_sentence_and_sample():
    book = pd.read_csv(DATA / "holdings.csv").merge(pd.read_csv(DATA / "ratings.csv"), on="rating")
    grades = book["grade"].value_counts()
    assert f"a {len(book)}-bond credit portfolio worth about {book['market_value'].sum() / 1e6:.0f} million" in PAGE
    assert (f"{grades['Investment Grade']} investment grade bonds and {grades['High Yield']} high yield bonds, "
            f"from {book['issuer'].nunique()} issuers in {book['sector'].nunique()} sectors") in PAGE
    sample = re.findall(r"^\| ([A-Z][a-z]+ [A-Z][a-z]+) \| (\S+) \| ([\d.]+) \| (\d{4}-\d\d-\d\d) "
                        r"\| ([\d.]+) \| ([\d.]+) \| (\d+) \| ([\d.]+) \| ([\d.]+) \|$", PAGE, re.M)
    assert len(sample) == 4
    for issuer, rating, coupon, maturity, *numbers in sample:
        bond = book[(book["issuer"] == issuer) & (book["maturity"] == maturity)]
        assert len(bond) == 1
        bond = bond.iloc[0]
        assert bond["rating"] == rating and bond["coupon"] == float(coupon)
        assert [float(n) for n in numbers] == [bond[c] for c in ("price", "yield_pct", "oas", "duration", "dts")]


def test_the_example_prints_what_the_page_shows():
    code, shown = re.search(r"```python\n(.*?)```\n\n```\n(.*?)```", PAGE, re.S).groups()
    web = "https://raw.githubusercontent.com/lenamonj/python-fixed-income/main/data/"
    assert web in code
    printed = io.StringIO()
    with contextlib.redirect_stdout(printed):
        exec(code.replace(web, DATA.as_posix() + "/"), {})
    assert printed.getvalue().split() == shown.split()
