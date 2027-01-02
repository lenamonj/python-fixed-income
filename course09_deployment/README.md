<div align="center">

<a href="../README.md"><img src="../assets/readme/landing/course09_deployment.png" width="830" alt="Python for Fixed Income. Course 9: Deployment. 3 weeks, 16 notebooks, free. Stage 4 of 4, Build and ship. Created by Jeff Lenamon."></a>

[![Python](https://img.shields.io/badge/Python-3.13-17807F?style=for-the-badge&labelColor=0E1B2E&logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Google%20Colab-17807F?style=for-the-badge&labelColor=0E1B2E)](../README.md#run-in-google-colab-with-nothing-to-install)
[![Code: MIT](https://img.shields.io/badge/Code-MIT-17807F?style=for-the-badge&labelColor=0E1B2E)](../LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC_BY_4.0-17807F?style=for-the-badge&labelColor=0E1B2E)](../LICENSE-CONTENT)

**[Before you start](#before-you-start)** &nbsp;&middot;&nbsp; **[Your accounts](#your-accounts)** &nbsp;&middot;&nbsp; **[The three weeks](#the-three-weeks)** &nbsp;&middot;&nbsp; **[Course map](#course-map)** &nbsp;&middot;&nbsp; **[The capstone](#the-capstone)** &nbsp;&middot;&nbsp; **[What it uses](#what-it-uses)** &nbsp;&middot;&nbsp; **[Course 8](../course08_agentic_ai/README.md)** &nbsp;&middot;&nbsp; **[Series front page](../README.md)**

## Course 9: Deployment

**Three weeks from a bond file on your laptop to the Course 8 desk's brief at a link a colleague can open, tested on a machine nobody owns, with no key on the server and nothing private on the way.**

</div>

On day one you give the week's bond file a repository and a remote, and scan the folder for a planted key and address before anything goes public.
Three weeks later you work on branches and review every change by its diff, have GitHub Actions test the file on two Pythons on every push, and measure what a server must install.
You put the bond math behind a FastAPI service and test it with no network, write the folder Vercel deploys, and serve the desk's recorded brief with a rule that refuses any request for a view.
You give the brief a Streamlit page and a Gradio page, write the four files of a Hugging Face Space, and write the Dockerfile that packages the service as one image.
Then you log every request without its body, read a month of requests against limits written first, keep a model as a file checked against its card, measure its inputs against its training window, keep every secret on the platform, turn strangers away before they reach the day's cap, and price a live month.
The capstone joins it all into one app for the desk head.

**That is the course: code in a public repository whose tests run on every change, and a public app that states the date of its figures, refuses a request for a view, holds no key, and costs nothing on the free tiers.**

Deployment means three moves.
Code goes from your laptop to a shared repository, is tested on a machine nobody owns, and runs on a server strangers can reach.
Every notebook runs offline.
A remote is a bare repository in a temporary work folder, a service is tested through FastAPI's test client with no port and no network, and one real server is started and stopped inside one cell.
The steps on GitHub, Vercel, Hugging Face, and Docker were run once on the course's own accounts and are shown as **recorded transcripts**: what the platform printed, with account names, addresses, and ids masked, read and never re-run.
You run the same steps yourself, on your own free accounts, from PowerShell.

Each notebook is one problem worked from start to finish: a problem statement, the files, the pictures, the checks, and what they show.
Nothing is built outside the notebook.
Every file a platform reads, a workflow, a requirements file, an `app.py`, a Space's header, a Dockerfile, is written on the page as text, where you can read every line, and checked before it would leave.
The few functions a day reuses from an earlier day are written again on the page.
Bash appears for the first time in the series, and only inside files that run on Linux: the workflow's `run:` lines and the Dockerfile.
You type PowerShell only.

Five habits run through all of it.

| Habit | What it means |
|:---|:---|
| **Nothing private goes public** | A scan runs before every push: no `.env` file, no key-like string, no personal email. A deploy folder, a Space's folder, and a Docker build each get their own check, and a secret lives in `my_bondmath\.env` or a platform's settings, read by name, never in code. |
| **Every notebook runs offline** | No saved notebook reaches GitHub, Vercel, Hugging Face, Docker Hub, or a model. Cloud steps are recorded transcripts, your own steps are PowerShell blocks under "On Your Own Account", and a live-deploy cell checks your own deployment only when you give it its address. |
| **Checked against your own numbers** | A deployment is compared with the code that made it: the service's DV01 with the bond lines on your laptop, the desk's replies with the snapshot, the Space's answers with its `app.py` run here. |
| **Predict, then run** | Four or more times a teaching notebook stops and asks you to write down a number or sketch a chart before the cell that answers it. The answer is never on the page before the question. |
| **Describe, never judge** | A service returns, refuses, and logs. Nothing deployed predicts, forecasts, recommends, or decides: the desk serves Course 8's brief as of 2026-10-02 and refuses any request for a view before anything is looked up. |

You need Course 8, or the same ground: Course 2's bond math, Course 3's `.env` file and its rule that a key is never printed, Course 4's same-day 30 Yr task, and Course 8's credit desk and its saved runs.
This is the ninth course in [Python for Fixed Income](../README.md).

Status: <!-- count:ready -->16<!-- /count --> of <!-- count:total -->16<!-- /count --> notebooks are ready: 15 teaching notebooks and the capstone.

> This course is educational content created in a personal capacity. Nothing here is investment advice or a recommendation to buy or sell any security. All portfolio data is synthetic.

## Before you start

Setup is on the [series front page](../README.md#start-here).
Course 9 runs in the same `.venv` as Courses 1 to 8.

| Step | What to do |
|:---|:---|
| **Create your Hugging Face account first** | Do it today, before Week 1, Day 1 if you can. A free account can host a Gradio app on a ZeroGPU Space only once its email is verified and it is older than 30 days. At one notebook a day, Week 2, Day 5 comes before an account opened on Week 1, Day 1 qualifies. Nothing waits on it: every notebook runs offline, and the Space steps keep until your date comes. |
| **Install the course's packages** | With the course's `.venv` active, run the install line below. It adds FastAPI, uvicorn, Streamlit, Gradio, PyYAML, joblib, and seaborn to Course 8's libraries. |
| **No key needed** | The course sends no request to a model. The desk is served from a snapshot of Course 8's saved runs, and the deployed desk holds no key. Your Hugging Face token goes in `my_bondmath\.env` as `HF_TOKEN` (Week 1, Day 1), never into a cell or a command line. |
| **Or use Colab** | Open any notebook in the [course map](#course-map) and click the **Open in Colab** badge. Colab has no Streamlit, so Week 2, Day 4 installs it there in its imports cell. Colab's library versions differ from the pins, so a size, a count, or a model file's bytes may print differently. The platform steps are typed in PowerShell on your own machine. |

```powershell
Set-Location "$HOME\projects\python-fixed-income"
.venv\Scripts\Activate.ps1
python -m pip install -r course09_deployment\requirements.txt
```

Each notebook works in a fresh work folder in your temp folder and writes nothing into the course repo.

Each day's folder holds three files with the same name: the notebook, a short overview PDF to read first, and a solutions notebook.
[How a day works](../README.md#how-a-day-works) explains the pattern.
Every notebook in this course follows Course 4's ladder: a problem statement (the business context, the objectives, and the data dictionary), then numbered sections from Setting Up to Insights and Conclusion, then what you can now do and the exercises, with the AI check last: an answer written in the style of an AI assistant that runs without an error and has one deployment bug to find.
Every step is drawn, not only printed: among the pictures are a commit graph, a file tree with every file's size, an activity diagram of a workflow, an abstract syntax tree of a file's imports, a wireframe of FastAPI's docs page, a value stream map of a deploy, a floor plan of a Space, an exploded view of a Docker image, a punch card and a status strip of a month of requests, a hex dump of a model file, and a C4 diagram of where a key's value travels.
Most teaching days have a slider to move, with a still picture under it for where a widget cannot run.

## Your accounts

Every account the course uses is free, and no lesson asks for a card.
Week 1, Day 1 read each platform's free tier on its own page on 2026-11-29; platforms change their terms, and the page wins.

| Account | Free, as read on 2026-11-29 | What the course uses it for | Never required |
|:---|:---|:---|:---|
| **GitHub** | Public repositories; GitHub Actions standard runners free in public repositories | Week 1: your public repository, pull requests, and your tests on Linux on every push; Week 3, Day 4's scheduled daily check; the capstone's repository and CI | A paid plan |
| **Vercel** (Hobby) | Free, for personal, non-commercial use; 1,000,000 function invocations and 4 CPU hours a month | Week 2, Days 2 and 3: the bond service and the desk service at a public address; the capstone, through Vercel's GitHub import | Pro |
| **Hugging Face** | The account; 2 Gradio Spaces on ZeroGPU for a free account with a verified email that is older than 30 days, with 5 GPU minutes a day | Week 1, Day 1: the account and a token that can write to your own repositories only. Week 2, Day 5: the desk's Gradio page on a Space, once your account qualifies; optional in the capstone | PRO |
| **Docker Desktop** | Docker Personal, US$0 a month, one user, on your own machine (Windows runs it through WSL 2) | Week 3, Day 1: one image of the bond service, built and run on your machine | A Docker Hub push; any paid plan |

Render (Week 3, Day 1) and Streamlit Community Cloud (Week 2, Day 4) are named as free hosts and never needed.
Deploy the course's synthetic examples only.
Deploying anything at work goes through your firm's own process: Vercel's Hobby plan is personal and non-commercial by its own terms, and Docker's own pages say when Docker Desktop needs a paid plan at work.

**What never goes public.** No `.env` file and no token, in a repository, an image, a log, or a command line; no personal email in a public commit (GitHub's noreply address, set on Week 1, Day 1); no request body, query, header, or client address in a request log; and no firm code, data, or position.

## The three weeks

| Week | Theme | By the end you can |
|:---:|:---|:---|
| 1 | Repositories, branches, and CI | Push the week's bond file to a remote after a scan proves nothing private goes with it, merge branches and settle a conflict by reading both sides, review a pull request by its diff, write a workflow that tests the file on two Pythons on every push and read its logs when it fails, list what a server must install and size it, and follow one change to DV01 from a red check to a merge and a release |
| 2 | Serving | Put the bond math behind a FastAPI service with typed requests and test it with no network, write and check the folder Vercel deploys and compare the deployment with your own numbers, serve the desk's brief from a snapshot with no key and refuse a request for a view, give it a Streamlit page and a Gradio page, and put the Gradio page on a Hugging Face Space |
| 3 | Keeping it running | Write a Dockerfile and the ignore list that keeps secrets out of the image, log every request without its body and read a month of requests against limits written first, keep a model as a file checked against its card and measure its inputs against its training window, keep secrets on the platform, price a live month, check who is asking and cap the day, then ship the desk's brief in the capstone |

## Course map

<!-- map:start -->

### Week 1: Git and GitHub in depth, and CI

| Day | Notebook | You learn | Status |
|:---:|:---|:---|:---:|
| 1 | [Deployment and Your Accounts](week1_git_github_and_ci/day1_accounts_and_first_repo/01_deployment_and_your_accounts.ipynb) | Map the four places the bond file will run, open the accounts the course uses, then give the week's bond a repository and a remote, scan the folder for a planted key and address before the first commit, see which secrets such a scan walks past, push, clone, fetch and pull one commit, and mask a log before it goes into a ticket | Ready |
| 2 | [Branches and Pull Requests](week1_git_github_and_ci/day2_branches_and_pull_requests/02_branches_and_pull_requests.ipynb) | Change the week's bond file on branches, get past a refused push with a merge commit, settle a conflict by reading both sides, run the tests after every merge and before every push, open a pull request and size it by its diff before reading its words, catch an assistant's edit that changes a default, then squash and delete the finished branches here and on the remote | Ready |
| 3 | [CI With GitHub Actions](week1_git_github_and_ci/day3_github_actions/03_ci_with_github_actions.ipynb) | Write a workflow that tests the week's bond on two Pythons on every push, read it back as YAML and as a table of steps, find the step that stopped each of the course's two red runs and time the green one, catch the values YAML reads another way, store one line ending by rule, and see what GitHub's mask hides from a run's log | Ready |
| 4 | [What the Server Installs](week1_git_github_and_ci/day4_server_requirements/04_what_the_server_installs.ipynb) | Measure the course environment from pip's own records, read a file's imports without running it and turn them into pinned requirement lines, follow one line to every distribution it installs and size the bond service and the desk, compare this laptop's sizes with a Linux server's, check a requirements file for ranges, Windows-only lines and repeats, find which libraries refuse an older Python, and choose how the desk ships against a host's limit | Ready |
| 4b | [Code Like a Professional](week1_git_github_and_ci/day4b_professional_code/04b_code_like_a_professional.ipynb) | Step through a wrong bond price with a debugger, let a linter and a formatter read a messy file, turn copied checks into one table of ten named tests, and make the file a package that any notebook can import | Ready |
| 5 | [Case Study: Bond Math Through CI](week1_git_github_and_ci/day5_case_bond_math_ci/05_case_study_bondmath_through_ci.ipynb) | Read the test repository's run history as a table and a pass rate, follow a pull request that changes DV01 from its red checks on two Pythons to the numbers in its log and its merge, price the week's bond between coupon dates to compare DV01 on the dirty and the clean price, add a test for the DV01 convention and watch it fail on the colleague's change, squash and tag v1.0, and read what a branch rule adds to a green run | Ready |

### Week 2: Serving

| Day | Notebook | You learn | Status |
|:---:|:---|:---|:---:|
| 1 | [FastAPI: A Bond Math Service](week2_serving_an_app/day1_fastapi/06_fastapi_a_bond_math_service.ipynb) | Put the bond lines behind a FastAPI service, send it requests through a test client with no network and match each answer to the laptop's, read the 422 a short body gets back and map all 32 ways to leave fields out, write five rules into the request model, read the schema and the docs page FastAPI writes from it, price five bonds of the book through the service, run one real server on this machine and stop it, and send the week's bond at yields typed in the wrong unit, then set a range that refuses them | Ready |
| 2 | [Deploying the Service to Vercel](week2_serving_an_app/day2_vercel/07_deploying_the_service_to_vercel.ipynb) | Read the course's deploy of the bond service and time each step of its build log, see what Vercel looks for in a Python folder, write the five files of a deploy folder and run its app before it leaves, run the rewritten function against the old one on 204 bonds and repair the four month ends it breaks on, check the folder and a copy with four planted mistakes, commit and push it, size a desk against the free plan's figures and read its terms, and compare the deployed DV01 with the one this notebook computes | Ready |
| 3 | [The Credit Desk as a Service](week2_serving_an_app/day3_credit_desk_service/08_the_credit_desk_as_a_service.ipynb) | Freeze the desk's recorded brief into one file, check 26 of its figures against the course's data, read the numbers in its words and find a DTS in the wrong unit, and serve it with FastAPI: a brief page, three recorded answers, a rule that refuses any request for a view before a lookup, and no key on the server | Ready |
| 4 | [Streamlit and Gradio Front Ends](week2_serving_an_app/day4_streamlit_and_gradio/09_streamlit_and_gradio_front_ends.ipynb) | Put the desk's brief on two pages over one snapshot, a Streamlit script for the analyst and a Gradio page for the PM, run the script with no browser and count its runs as sections are picked, check that both pages draw the same three tables, wire Day 1's bond lines to a Compute button after testing them as a plain function, read the history a chat hands its handler and answer follow-ups and refuse requests for a view in the chat, read in Gradio's own words who can reach a launched page, and write the page's folder for a free host | Ready |
| 5 | [Case Study: The Desk on a Hugging Face Space](week2_serving_an_app/day5_case_hugging_face_space/10_case_study_the_desk_on_a_hugging_face_space.ipynb) | Write a Hugging Face Space's README header and read each key back, build the desk's app.py from Days 1, 3 and 4 and run it here without a server, decide what its requirements.txt holds, check the folder against planted mistakes and Week 1, Day 1's scan, then follow the course's recorded Space from upload through its build log, its answers and its stage to its deletion, and weigh where a Space falls short for a desk | Ready |

### Week 3: Keeping it running

| Day | Notebook | You learn | Status |
|:---:|:---|:---|:---:|
| 1 | [Docker: One Image Everywhere](week3_keeping_it_running/day1_docker/11_docker_one_image_everywhere.ipynb) | Package the bond service as one Docker image for a colleague's own servers: read a recorded run that prices the week's bond from a Linux container on a Windows laptop, split the base image's name into its parts, write the Dockerfile line by line, time the recorded build and see which package versions it froze, work out which steps an edit runs again, list what a build sends from a folder with planted secrets and write the ignore list that keeps them out, check six planted Dockerfiles before any build, and compare the slim and full base images by size | Ready |
| 2 | [Request Logs and Monitoring](week3_keeping_it_running/day2_logs_and_monitoring/12_request_logs_and_monitoring.ipynb) | Wrap the bond service in a middleware that writes one JSON line per request on a fake clock and never keeps a body, a query or an address, read a month of synthetic requests by hour and by path, take a p95 by two methods, check every day against limits written before the data is opened and find the hour and the path behind each alert, move the limit with a slider, and read what Vercel's logs kept of the course's ten requests | Ready |
| 3 | [Model Files and Drift](week3_keeping_it_running/day3_model_files_and_drift/13_model_files_and_drift.ipynb) | Save a fitted tree as a model file and read it byte by byte, watch eighty bytes of pickle run code as they load, check the file against its card's SHA-256 before loading it, serve it behind an endpoint that names its training window, send the held-out days as requests and keep an input log beside the request log, measure the inputs' drift by a rule written first and move a slider month by month, score the error by quarter once the 30 Yr arrives, keep a deeper version beside the first, and set both beside two simpler rules and a yearly refit | Ready |
| 4 | [Secrets, Limits, and a Cost Meter](week3_keeping_it_running/day4_secrets_and_cost_limits/14_secrets_limits_and_a_cost_meter.ipynb) | Price a live desk from the tokens of its saved runs, check a caller's token before anything is counted, set Vercel's sign-in and a spend limit at the provider, cap a service's day with a middleware, list every name the code reads in .env.example, tell a setting from a secret, rotate a leaked token, and schedule a free daily check on GitHub Actions | Ready |
| 5 | [Course 9 Capstone](week3_keeping_it_running/day5_capstone/course9_capstone.ipynb) | Rebuild the desk snapshot and tie its figures to the book, join the service into one app that dates every response, test every route, scan and commit the deploy folder, read the course's recorded ship day and two logs against limits written first, and price the month | Ready |

<!-- map:end -->

## The capstone

Week 3, Day 5 is yours.
The desk head wants the morning brief at a link any colleague can open.
Each page must say which date its figures are from, show the checks the brief passed, and refuse any request for a view.
The server must hold no key, the code must sit in a public repository whose tests run on every change, every request must be logged with its latency and its errors, and someone must say what the link costs a month and where the free tier stops.

You rebuild the desk's snapshot from its file, check its figures against the book and the curve, and check its fingerprint.
You choose how the desk ships by a rule written before the four ways are measured.
You join Week 2, Day 3's service and Week 3, Day 2's request log into one app that dates every response, and test its pages, four requests for a view, a question nobody recorded, and every response for a key.
You write the deploy folder, find the fake key planted in the starter folder before the scan passes, and commit the repository with its tests for CI.
Then you read the course's own ship day from its recorded transcripts, read the app's own requests and a synthetic month against limits written first, price the month in replay and the most one copy could cost live, and write what the app shows and where it fails.

| File | What it is |
|:---|:---|
| [`course9_capstone.ipynb`](week3_keeping_it_running/day5_capstone/course9_capstone.ipynb) | The brief, the questions, and a check line for 23 answers. A check compares a fingerprint of your answer with a stored one, so it says correct or not yet and no answer is on the page |
| [`course9_capstone_overview.pdf`](week3_keeping_it_running/day5_capstone/course9_capstone_overview.pdf) | The brief as slides: the problem, the files, and what each part of the work asks |
| [`course9_capstone_solutions.ipynb`](week3_keeping_it_running/day5_capstone/course9_capstone_solutions.ipynb) | The worked version, with every decision stated and the course's own deploy read as recorded transcripts. Open it after you finish |

The app describes public documents, a public curve, and a synthetic book, as of 2026-10-02 in the course's files.
It is not a view on any security, issuer, or rate, and it refuses to give one.

## What it uses

| Tool | Used for | First appears |
|:---|:---|:---|
| pandas, matplotlib, and seaborn | Run histories, size tables, request logs, drift, and cost tables, and every chart | Week 1, Day 1 |
| ipywidgets | The sliders | Week 1, Day 1 |
| Git and GitHub | A repository, a remote, branches, merges, pull requests, and a tag, run in the notebook's work folder against a bare repository that stands in for GitHub | Week 1, Day 1 |
| PyYAML and GitHub Actions | A workflow file read the way GitHub reads it, and your tests on Linux on two Pythons on every push | Week 1, Day 3 |
| `ast` and `importlib.metadata` | A file's imports read without running it, and the installed size of every distribution | Week 1, Day 4 |
| FastAPI, pydantic, and uvicorn | The bond service, its request model and its test client, and the one real server started and stopped in a cell | Week 2, Day 1 |
| requests and python-dotenv | The one real server's request, and the live-deploy checks, which read your own deployment's address from `my_bondmath\.env` and send nothing when it is not set | Week 2, Day 1 |
| Vercel | The public address of the bond service, the desk service, and the capstone | Week 2, Day 2 |
| Streamlit and Gradio | Two pages over the same snapshot, a Streamlit script run by its test runner and a Gradio page built and never launched | Week 2, Day 4 |
| Hugging Face Spaces and `huggingface_hub` | The desk's Gradio page on a ZeroGPU Space, from a script you run at home | Week 2, Day 5 |
| Docker Desktop | One image of the bond service, built and run on your machine | Week 3, Day 1 |
| scikit-learn and joblib | Course 4's same-day 30 Yr task as a model file with its card | Week 3, Day 3 |

Exact versions are pinned in [`requirements.txt`](requirements.txt).
The file pins only what this course's notebooks import; the series' `requirements.txt` at the top of the repo installs every course at once.
A deployed folder has its own small requirements file, which each notebook writes on the page.

| Data | Kind | Used in |
|:---|:---|:---|
| `course9_transcripts/`: 75 masked transcripts in 11 folders that count days through the course (`day07/` is Week 2, Day 2), recorded 2026-10-12 | The course's own, MIT with the code: what GitHub, Vercel, Hugging Face, and Docker printed when the course ran the steps on its own accounts, with account names, addresses, and ids masked | Week 1, Days 1 to 3 and 5; Week 2, Days 2, 3, and 5; Week 3, Days 1, 2, and 4; and the capstone |
| `course9_desk_snapshot.json`: Course 8's capstone brief as of 2026-10-02, three recorded answers, and the SHA-256 of each of the 38 saved files they came from | The course's own, MIT with the code; written once from Course 8's saved runs, with no key and no request | Week 2, Days 3 to 5; Week 3, Day 4; and the capstone |
| `course9_desk_usage.json`: the tokens each of those 38 saved replies reported | The course's own, MIT with the code; counts only | Week 3, Day 4 and the capstone |
| `course9_request_log.csv`: 19,664 requests to a bond and desk service over 30 days, 2026-09-03 to 2026-10-02 UTC | **Synthetic**: invented by the course, no real service, client, or request; three features planted for the lessons, each named where it is found | Week 3, Days 2 and 4 and the capstone |
| `course8_eval_set.csv`: 30 desk questions with answer keys decided before any request | The course's own, MIT with the code (Course 8) | Week 2, Days 3 to 5 and the capstone |
| `holdings.csv`: 200 bonds as of 2026-09-30 | **Synthetic**: invented issuers and invented CUSIPs (Course 1) | Week 2, Days 1 and 3 and the capstone |
| `treasury_par_yields.csv`: 2,940 days of U.S. Treasury daily par yield curve rates, 2015-01-02 to 2026-10-02 | Real, public: U.S. Department of the Treasury, public domain | Week 2, Day 3; Week 3, Day 3; and the capstone |

No student's deployment, no request log from a real service, no model file, no Docker image, and no token is in the repo: each notebook writes its files and fits its model on the page.
Sources and terms for every file are in [the data page](../data/README.md).

## What comes next

Next comes [Course 10, Implementing RAG](../course10_rag/README.md): three weeks from questions a model cannot answer about a 10-K to a cited question-answering tool over a folder of public filings, with its retriever served behind the FastAPI pattern of this course.
After it, [the Bonus course, Build Your Own Coding Agent](../course_bonus_coding_agent/README.md) closes the series.
It deploys its app to a ZeroGPU Space of your own, with the Hugging Face account and token you set up on Week 1, Day 1 of this course, once the account is older than 30 days.

---

<div align="center">

Created by **Jeff Lenamon**

</div>
