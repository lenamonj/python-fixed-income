<div align="center">

<a href="../README.md"><img src="../assets/readme/landing/course01_python_foundations.png" width="830" alt="Python for Fixed Income. Course 1: Python Foundations. 4 weeks, 27 notebooks, free. Stage 1 of 4, Foundations. Created by Jeff Lenamon."></a>

[![Python](https://img.shields.io/badge/Python-3.13-17807F?style=for-the-badge&labelColor=0E1B2E&logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Google%20Colab-17807F?style=for-the-badge&labelColor=0E1B2E)](../README.md#run-in-google-colab-with-nothing-to-install)
[![Code: MIT](https://img.shields.io/badge/Code-MIT-17807F?style=for-the-badge&labelColor=0E1B2E)](../LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC_BY_4.0-17807F?style=for-the-badge&labelColor=0E1B2E)](../LICENSE-CONTENT)

**[Before you start](#before-you-start)** &nbsp;·&nbsp; **[The four weeks](#the-four-weeks)** &nbsp;·&nbsp; **[Course map](#course-map)** &nbsp;·&nbsp; **[The project](#the-project)** &nbsp;·&nbsp; **[What it uses](#what-it-uses)** &nbsp;·&nbsp; **[Series front page](../README.md)**

## Course 1: Python Foundations

**Four weeks from your first line of code to a month-end portfolio review you run yourself.**

</div>

On day one you store a bond: its ticker, its coupon, its maturity. Four weeks later a month-end holdings extract arrives that does not tie to its cover note. You find what is wrong with it, fix it, state every decision, and write up what the book holds and how it differs from its benchmark. The project gives you the questions. The code and the conclusion are yours.

**That is the course: from storing one bond to reviewing a whole book on your own.**

Every skill is taught on the job it does on a desk. Loops total a portfolio. Joins attach issuers and ratings to positions, with a check on the row count and the face amount around each one. Charts show where the spread and the duration sit. Your first time series is Treasury yields since 2015. Your first text analysis is on FOMC statements.

Two habits run through all of it.

| Habit | What it means |
|:---|:---|
| **The Excel bridge** | Every new idea sits beside the formula you would write today, so you are translating something you know. |
| **Check before you trust** | You work out what the answer should be before you rely on code, yours or an AI assistant's. Each day ends with code that runs cleanly and is wrong, and you find the bug. |

You need no coding experience. You do need to know what a coupon, a spread, and a duration are. This is the first course in [Python for Fixed Income](../README.md).

Status: <!-- count:ready -->26<!-- /count --> of <!-- count:total -->26<!-- /count --> notebooks are ready, and so is the course project.

> This course is educational content created in a personal capacity. Nothing here is investment advice or a recommendation to buy or sell any security. All portfolio data is synthetic.

## Before you start

Setup is on the [series front page](../README.md#start-here). Pick one of two ways to run the notebooks.

| Way | What to do |
|:---|:---|
| **Google Colab, nothing to install** | Open any notebook in the [course map](#course-map) and click the **Open in Colab** badge at the top. |
| **Your own Windows machine** | Follow the three steps on the front page. The install line for this course is below. |

```powershell
python -m pip install -r course01_python_foundations\requirements.txt
```

Each day's folder holds three files with the same name: the notebook, a short overview PDF to read first, and a solutions notebook. [How a day works](../README.md#how-a-day-works) explains the pattern.

## The four weeks

| Week | Theme | By the end you can |
|:---:|:---|:---|
| 1 | Python foundations | Write variables, loops, functions, and a class, read an error, and turn an email of holdings into a table |
| 2 | NumPy and pandas | Hold a portfolio in a table, filter and group it, and join it to issuer and rating tables with checks around each join |
| 3 | Visualization and exploratory data analysis | Draw finished charts, test a new file before trusting it, and work with a time series |
| 4 | Consumer credit, text, and the project | Analyze a yes or no outcome, turn text into numbers, keep your work in a file you can run again, and report on a month-end extract on your own |

## Course map

<!-- map:start -->

### Before week 1: Setup

| | Notebook | You learn | Status |
|:---:|:---|:---|:---:|
| Setup | [Setup: Python, VS Code, and Colab](setup/setup_your_computer.ipynb) | Step by step, with a screenshot of each step: install Python and VS Code, get the course, make the course environment, and use Colab | Ready |

### Week 1: Python foundations

| Day | Notebook | You learn | Status |
|:---:|:---|:---|:---:|
| 0 | [Start Here: Python, Notebooks, and Libraries](week1_python_basics/day0_start_here/0_start_here.ipynb) | Ground zero, for someone who has never opened a notebook: what Python is, notebooks and their code and markdown cells, `.py` files, and libraries | Ready |
| 1, Part 1 | [Introduction to Python, Part 1](week1_python_basics/day1_first_python/01_python_for_fixed_income_intro.ipynb) | Variables, f-strings, arithmetic, lists, dictionaries, strings, and working safely with an AI assistant, on four bonds | Ready |
| 1, Part 2 | [Introduction to Python, Part 2](week1_python_basics/day1_part2_loops_and_functions/01_part2_python_for_fixed_income_intro.ipynb) | Decisions, loops, list comprehensions, and functions, on the same four bonds | Ready |
| 2 | [Files and Folders](week1_python_basics/day2_files_and_folders/02_files_and_folders.ipynb) | Finding, creating, writing, and reading the desk's holdings file | Ready |
| 3 | [Debugging](week1_python_basics/day3_debugging/03_debugging.ipynb) | Reading an error, the common error types, bugs that raise no error, and checks that stop the run with `assert` | Ready |
| 4 | [Classes: A Bond Object](week1_python_basics/day4_classes/04_classes_a_bond_object.ipynb) | A bond that carries its own data and calculations | Ready |
| 5 | [Case Study: Organizing a Small Portfolio](week1_python_basics/day5_case_small_portfolio/05_case_study_a_small_portfolio.ipynb) | One job from start to finish: an email of holdings becomes a table | Ready |

### Week 2: NumPy and pandas

| Day | Notebook | You learn | Status |
|:---:|:---|:---|:---:|
| 1, Part 1 | [NumPy, Part 1](week2_numpy_and_pandas/day1_numpy_arrays/06_numpy.ipynb) | Arrays, arithmetic on a whole column at once, totals, a weighted average, and returns | Ready |
| 1, Part 2 | [NumPy, Part 2](week2_numpy_and_pandas/day1_part2_numpy_masks_and_tables/06_part2_numpy.ipynb) | Masks, a table in one array, pricing a bond from its cash flows, and saving arrays | Ready |
| 2, Part 1 | [pandas: Series and DataFrames, Part 1](week2_numpy_and_pandas/day2_pandas_dataframes/07_pandas_series_and_dataframes.ipynb) | Series, DataFrames, the holdings file, and selecting columns and rows | Ready |
| 2, Part 2 | [pandas: Series and DataFrames, Part 2](week2_numpy_and_pandas/day2_part2_pandas_filter_and_sort/07_part2_pandas_series_and_dataframes.ipynb) | Column statistics, filtering, sorting, changing data on a copy, and styled tables | Ready |
| 3, Part 1 | [pandas: Combining and Loading, Part 1](week2_numpy_and_pandas/day3_pandas_joins_and_groups/08_pandas_combining_and_loading.ipynb) | Joining tables and guarding the join, the benchmark, stacking tables, and summaries by group | Ready |
| 3, Part 2 | [pandas: Combining and Loading, Part 2](week2_numpy_and_pandas/day3_part2_pandas_pivots_and_excel/08_part2_pandas_combining_and_loading.ipynb) | Weighted averages, pivot tables, saving CSV files and Excel workbooks, and dates | Ready |
| 4 | [Case Study: A First Look at the Data](week2_numpy_and_pandas/day4_case_first_look_at_data/09_case_study_first_look_at_the_data.ipynb) | Three linked tables: positions, issuers, and ratings, checked before any join | Ready |
| 5 | [Case Study: Joining the Tables](week2_numpy_and_pandas/day5_case_joining_tables/10_case_study_joining_the_tables.ipynb) | Joining the three tables, checking each join, and answering the desk's questions from the result | Ready |

### Week 3: Visualization and exploratory data analysis

| Day | Notebook | You learn | Status |
|:---:|:---|:---|:---:|
| 1 | [Visualization](week3_charts_and_data_analysis/day1_charts/11_visualization.ipynb) | Histograms, box plots, bar charts, line plots, scatter plots, pair plots, and heatmaps, on the 200 holdings | Ready |
| 2 | [More Visualization](week3_charts_and_data_analysis/day2_more_charts/12_visualization_more.ipynb) | Regression plots, joint plots, violin, strip and swarm plots, interactive and 3D charts with plotly, and customizing a chart | Ready |
| 3 | [Exploratory Data Analysis](week3_charts_and_data_analysis/day3_exploring_data/13_exploratory_data_analysis.ipynb) | Sanity checks, missing values, distributions, outliers, and relationships, on a holdings file with problems planted in it | Ready |
| 4 | [Case Study: Treasury Yields](week3_charts_and_data_analysis/day4_case_treasury_yields/14_case_study_treasury_yields.ipynb) | A first time series: Treasury par yields by tenor and year, a spread between two tenors, and daily changes | Ready |
| 5 | [Case Study: A Trade Blotter](week3_charts_and_data_analysis/day5_case_trade_blotter/15_case_study_trade_blotter.ipynb) | The week's capstone: a month of trades checked, summarized, joined to the holdings, and reported | Ready |

### Week 4: Consumer credit, text, and the project

| Day | Notebook | You learn | Status |
|:---:|:---|:---|:---:|
| 1 | [Case Study: Consumer Credit](week4_credit_text_and_project/day1_case_consumer_credit/16_case_study_consumer_credit.ipynb) | A full analysis of a public credit card default dataset: 30,000 accounts, a yes or no outcome, and rates with their counts | Ready |
| 2, Part 1 | [Analyzing Text, Part 1](week4_credit_text_and_project/day2_analyzing_text/17_analyzing_text.ipynb) | String tools and regular expressions on an FOMC statement, bond descriptions, and CUSIPs | Ready |
| 2, Part 2 | [Analyzing Text, Part 2](week4_credit_text_and_project/day2_part2_counting_words/17_part2_analyzing_text.ipynb) | Cleaning, stopwords, stemming, and turning 46 FOMC statements into tables of counts and charts | Ready |
| 3 | [Case Study: Statement Sentiment](week4_credit_text_and_project/day3_case_statement_sentiment/18_case_study_statement_sentiment.ipynb) | Turning the wording of FOMC statements into a score with three word lists, and how far to trust it | Ready |
| 4 | [From Notebook to Module](week4_credit_text_and_project/day4_notebook_to_module/19_from_notebook_to_module.ipynb) | Putting the cleaning and checking steps into a `.py` file, importing it, and running the same lines on a second file | Ready |
| 5 | [Course Project](week4_credit_text_and_project/day5_course_project/course1_project.ipynb) | A new month-end extract, answered on your own, ending in a written picture of the book. A [worked version](week4_credit_text_and_project/day5_course_project/course1_project_solutions.ipynb) sits beside it | Ready |

<!-- map:end -->

## The project

Day 5 of week 4 is yours, and it is more than one sitting: plan on two or three. A new month-end extract arrives with a cover note, and 43 questions take you from the structure of the file to a written picture of the book. Nothing tells you what is wrong with the extract. You test it against the cover note and the desk's rules, fix what is an error, flag what you cannot fix, and keep what is real.

You hand in four things: a cleaning function with checks that stop the run, an Excel workbook with the cleaned book and its summary, a short log of any AI assistant use, and a written conclusion.

| File | What it is |
|:---|:---|
| [`course1_project.ipynb`](week4_credit_text_and_project/day5_course_project/course1_project.ipynb) | The brief, the questions, and a check cell for every answer that can be checked. A check says correct or not yet, and never shows the answer |
| [`course1_project_overview.pdf`](week4_credit_text_and_project/day5_course_project/course1_project_overview.pdf) | The brief as slides: the scenario, the files, the rules, and how the checks work |
| [`course1_project_solutions.ipynb`](week4_credit_text_and_project/day5_course_project/course1_project_solutions.ipynb) | The worked version, with every decision stated. Open it after you finish |

The conclusion you write describes the data. It never recommends, ranks, or forecasts a bond, an issuer, or a sector.

## What it uses

| Library | Used for | First appears |
|:---|:---|:---|
| NumPy | Arithmetic on whole columns at once | Week 2, Day 1 |
| pandas | Tables: loading, filtering, grouping, joining | Week 2, Day 2 |
| openpyxl | Reading and writing Excel workbooks from pandas | Week 2, Day 3 |
| matplotlib and seaborn | Charts | Week 3, Day 1 |
| plotly | Interactive and 3D charts | Week 3, Day 2 |
| nltk | Stopwords, stemming, and a published sentiment word list | Week 4, Day 2 |

Exact versions are pinned in [`requirements.txt`](requirements.txt).

| Data | Kind | Used in |
|:---|:---|:---|
| The desk's portfolio: holdings, benchmark, issuers, ratings, trades, and the project extract | Invented for this course | Weeks 1 to 3, Week 4, Day 4, and the project |
| U.S. Treasury daily par yield curve rates | Real, public | Week 3, Day 4 and Week 4, Day 3 |
| UCI Default of Credit Card Clients | Real, public, CC BY 4.0 | Week 4, Day 1 |
| FOMC post-meeting statements | Real, public | Week 4, Days 2 and 3 |

Sources and terms for every file are in [the data page](../data/README.md).

## What comes next

[Course 2 is Bond Math](../course02_bond_math/README.md): three weeks on pricing, yield, accrued interest, duration, convexity, and spread, built by hand and checked against Excel.

---

<div align="center">

Created by **Jeff Lenamon**

</div>
