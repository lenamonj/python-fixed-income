<div align="center">

<a href="../README.md"><img src="../assets/readme/landing/course01b_python_tricks.png" width="830" alt="Python for Fixed Income. Bonus: Python Tricks for the Desk. 3 days, 3 notebooks, free. Stage 1 of 4, Foundations. Created by Jeff Lenamon."></a>

[![Python](https://img.shields.io/badge/Python-3.13-17807F?style=for-the-badge&labelColor=0E1B2E&logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Google%20Colab-17807F?style=for-the-badge&labelColor=0E1B2E)](../README.md#run-in-google-colab-with-nothing-to-install)
[![Code: MIT](https://img.shields.io/badge/Code-MIT-17807F?style=for-the-badge&labelColor=0E1B2E)](../LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC_BY_4.0-17807F?style=for-the-badge&labelColor=0E1B2E)](../LICENSE-CONTENT)

**[Start here](#start-here)** &nbsp;&middot;&nbsp; **[The tricks](#the-tricks)** &nbsp;&middot;&nbsp; **[Course map](#course-map)** &nbsp;&middot;&nbsp; **[What it uses](#what-it-uses)** &nbsp;&middot;&nbsp; **[Course 1](../course01_python_foundations/README.md)** &nbsp;&middot;&nbsp; **[Course 2](../course02_bond_math/README.md)** &nbsp;&middot;&nbsp; **[Series front page](../README.md)**

## Bonus: Python Tricks for the Desk

**Sixteen short blocks of Python, each one a job from a credit desk, to show what a few lines and the right library can do.**

</div>

You finished Course 1, so you can read and write Python.
This bonus shows how far a few lines of it reach.
You make a QR code for a term sheet, have the morning note read aloud, and put a chart on a PowerPoint slide.
You pull today's Treasury curve straight from treasury.gov, turn a year of curves in 3D, and reprice a bond with two sliders.
You match a misspelled issuer, find the CUSIPs in a broker's email and test their check digits, count settlement days around a holiday, make a synthetic blotter, and read the terms out of a PDF.
Then you do the Command Prompt's jobs from Python, race a loop against NumPy, and turn an FOMC statement into a word cloud.

Day 1b is the one to read before Course 4.
It teaches the Python that the later courses use and Course 1 did not need: comprehensions for dictionaries, `yield`, decorators, inheritance, dataclasses, and logging.

On Day 2 you look ahead at the rest of the series: you train a machine learning model on 150 bonds, invent a bond for it, and check an AI agent's answer.

**The point is not to master each library today. The point is to know it exists, so that the next time the desk needs the job done, you know where to look.**

Take it after [Course 1](../course01_python_foundations/README.md) and before [Course 2](../course02_bond_math/README.md): it needs nothing past Course 1.
It is one of two bonuses in [Python for Fixed Income](../README.md); the other, [Build Your Own Coding Agent](../course_bonus_coding_agent/README.md), closes the series.

Status: <!-- count:ready -->3<!-- /count --> of <!-- count:total -->3<!-- /count --> notebooks are ready.

> This course is educational content created in a personal capacity. Nothing here is investment advice or a recommendation to buy or sell any security. All portfolio data is synthetic.

## Start here

Setup is on the [series front page](../README.md#start-here).
The bonus runs in the same `.venv` as Course 1.

| Step | What to do |
|:---|:---|
| **Install the new libraries** | If you installed the series' `requirements.txt`, you are done. If you installed Course 1 alone, run the line below. |
| **No key needed** | Every source is in the repo or is a free download with no account. |
| **An internet connection** | Two tricks reach the web: today's curve from treasury.gov, and the lookup and timing of treasury.gov in section 1.5. With no connection, the curve falls back to the repo's file. |
| **Or use Colab** | Open any notebook in the [course map](#course-map) and click the **Open in Colab** badge. The first cell of Day 1 installs what Colab lacks, and the voice trick uses a free Google voice there, because Colab has no Windows voices. |

```powershell
Set-Location "$HOME\projects\python-fixed-income"
.venv\Scripts\Activate.ps1
python -m pip install -r course01b_python_tricks\requirements.txt
```

Each day folder holds three files with the same name: the notebook, a short overview PDF to read first, and a solutions notebook.
[How a day works](../README.md#how-a-day-works) explains the pattern.

## The tricks

| Section | Trick | Library |
|:---:|:---|:---|
| 1.1 Make Things | A QR code for a term sheet | `qrcode` |
| | The morning note, read aloud | `pyttsx3` on Windows, `gTTS` in Colab |
| | A chart on a finished PowerPoint slide | `python-pptx` |
| 1.2 Live Data | Today's Treasury par curve from treasury.gov | `pandas` |
| | A year of curves as a 3D surface you can turn | `plotly` |
| | A bond pricer with two sliders | `ipywidgets` |
| 1.3 Clean Text | A misspelled issuer matched to the list | `difflib` |
| | Every CUSIP pulled from a broker's email | `re` |
| | The CUSIP check digit | plain Python |
| | Numbers in words, as a trade confirm writes them | `num2words` |
| 1.4 Dates and Documents | Settlement and business days around holidays, with Excel's `WORKDAY` and `NETWORKDAYS` beside them | `holidays`, `numpy` |
| | A synthetic blotter of 500 trades | `Faker` |
| | The coupon and maturity read out of a PDF | `pypdf` |
| 1.5 Your Computer | The jobs of `systeminfo`, `nslookup`, `ping`, `tasklist`, and `ver`, done from Python | `platform`, `shutil`, `socket`, `psutil`, `subprocess` |
| 1.6 Speed and Words | A loop against NumPy on a million cash flows | `numpy`, `time` |
| | A word cloud of an FOMC statement | `wordcloud` |

Four exercises close Day 1, with the AI check last: a check-digit function written in the style of an AI assistant, with one bug to find.

## Course map

<!-- map:start -->

| Day | Notebook | You learn | Status |
|:---:|:---|:---|:---:|
| 1 | [Python Tricks for the Desk](week1_desk_tricks/day1_python_tricks/01_python_tricks_for_the_desk.ipynb) | Sixteen desk jobs in a few lines each: a QR code, a voice, a slide, a live curve, a 3D surface, a slider pricer, a fuzzy match, a CUSIP hunt and its check digit, numbers in words, settlement days, a synthetic blotter, a PDF read back, the Command Prompt's jobs, a speed race, and a word cloud | Ready |
| 1b | [The Python You Will Meet Later](week1_desk_tricks/day1b_python_you_will_meet_later/01b_the_python_you_will_meet_later.ipynb) | Six small desk jobs, each done the long way and then the short way: dictionary comprehensions, `break` and `yield`, a function that calls itself, decorators, inheritance and dataclasses, `with` and logging | Ready |
| 2 | [Where This Goes](week1_desk_tricks/day2_where_this_goes/02_where_this_goes.ipynb) | A look ahead at the later courses: a model that learns from 150 bonds, a bond you invent for it, and an AI agent whose answer you check | Ready |

<!-- map:end -->

## What it uses

| Tool | Used for |
|:---|:---|
| `qrcode`, `pyttsx3`, and `python-pptx` | A QR code, a spoken audio file, and a PowerPoint slide |
| `plotly` and `ipywidgets` | A surface you can turn, and sliders on a pricing function |
| `num2words`, `holidays`, `Faker`, and `pypdf` | Amounts in words, holiday calendars, invented trades, and text read from a PDF |
| `psutil` and `wordcloud` | What the computer is running, and a picture of a statement's words |
| scikit-learn | The model on Day 2, which learns a spread from a rating and a duration |
| pandas, NumPy, and matplotlib | The data, the arithmetic, and every chart, as in Course 1 |

Exact versions are pinned in [`requirements.txt`](requirements.txt).
The file pins only what these three notebooks import; the series' `requirements.txt` at the top of the repo installs every course at once.

| Data | Kind | Used in |
|:---|:---|:---|
| `treasury_par_yields.csv` | Public, US Treasury | The slide, the fallback curve, and the 3D surface |
| Today's Treasury par curve, read live from treasury.gov | Public, US Treasury | 1.2 |
| `issuers.csv` and `holdings.csv` | **Synthetic**: invented issuers and CUSIPs | The fuzzy match, the exercises, and Day 2 |
| `ratings.csv` | Each rating's place on a scale | Day 2 |
| A saved run from Course 8 | An AI agent's recorded steps on the synthetic holdings | Day 2 |
| `fomc_statements.csv` | Public, Federal Reserve | The word cloud |
| The broker's email, the term sheet PDF, and the blotter | **Synthetic**, written by the notebook's own cells and deleted at the end | 1.3 and 1.4 |

Sources and terms for every file are in [the data page](../data/README.md).

## What comes next

[Course 2, Bond Math](../course02_bond_math/README.md): prices, yields, duration, and DTS built by hand in your own `bondmath.py`.

---

<div align="center">

Created by **Jeff Lenamon**

</div>
