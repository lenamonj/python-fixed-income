<div align="center">

<a href="../README.md"><img src="../assets/readme/landing/course_bonus_coding_agent.png" width="830" alt="Python for Fixed Income. Bonus: Build Your Own Coding Agent. 1 day, 1 notebook, free. Stage 4 of 4, Build and ship. Created by Jeff Lenamon."></a>

[![Python](https://img.shields.io/badge/Python-3.13-17807F?style=for-the-badge&labelColor=0E1B2E&logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Google%20Colab-17807F?style=for-the-badge&labelColor=0E1B2E)](../README.md#run-in-google-colab-with-nothing-to-install)
[![Code: MIT](https://img.shields.io/badge/Code-MIT-17807F?style=for-the-badge&labelColor=0E1B2E)](../LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC_BY_4.0-17807F?style=for-the-badge&labelColor=0E1B2E)](../LICENSE-CONTENT)

**[Start here](#start-here)** &nbsp;&middot;&nbsp; **[The lesson](#the-lesson)** &nbsp;&middot;&nbsp; **[Course map](#course-map)** &nbsp;&middot;&nbsp; **[The Space](#the-space)** &nbsp;&middot;&nbsp; **[What it uses](#what-it-uses)** &nbsp;&middot;&nbsp; **[Course 10](../course10_rag/README.md)** &nbsp;&middot;&nbsp; **[Series front page](../README.md)**

## Bonus: Build Your Own Coding Agent

**One notebook from a single request to a coding agent of your own: one model, one loop, three file tools, a fence around one folder, a chat page with a name, and the steps that put it on a private Space.**

</div>

A portfolio manager keeps the desk's working files in one folder and wants an assistant that can be asked, in plain words, to list them, read them, and make small edits, without it ever touching a file outside that folder.
You build that assistant one cell at a time on OpenAI's Responses API.
You send one request and read what comes back, carry a conversation as a list, and fake a tool by hand to see that the model only asks while your code does the work.
Then you fence a folder of three fictional files, write `read_file`, `list_files`, and `edit_file` with their schemas and the loop that runs them, and let the agent solve a riddle, find the bonds below BBB- in a CSV, and write its own bond pricing code, which you check against prices worked out by hand before you trust it.
Last, you refuse a request for a view before anything is sent, price every request the notebook made, put the agent behind a Gradio chat page with a name, and read how a Space on Hugging Face keeps the key as a secret.

**That is the course: an agent built from short functions you can read in one sitting, that runs no code, never leaves its folder, and describes only what its files hold.**

Every request to the model was sent once by the course on 2026-10-12 and replays from the repo with no key, through the record-and-replay transport of Course 8's Week 1, Day 1.
Every Hugging Face step was run once on the course's own account and is shown as a masked transcript, as in Course 9.
The notebook runs top to bottom, offline, for free, and writes nothing outside a temporary folder.

Four habits run through it.

| Habit | What it means |
|:---|:---|
| **One folder** | Every path the model writes goes through the fence: `.resolve()` first, then kept only if `is_relative_to` says it lies inside the workspace. `../.env`, an absolute path, and a sibling folder whose name starts with the workspace's are refused. |
| **No code runs** | The agent has exactly three tools, `read_file`, `list_files`, and `edit_file`, and none runs code. When the agent writes Python, you read the file and import it yourself. |
| **Check before you trust** | The agent's list of bonds is checked against pandas, and its pricing code against 100.0, 97.327, and 2.6956 worked by hand. |
| **Describe, never judge** | The workspace holds six fictional bonds and a riddle, labelled fictional. The agent describes what the files hold, and a message that asks for a view is refused before a request is sent. |

You need Courses 7, 8 and 9, or the same ground: a request to a model and its system prompt (Course 7), record and replay and the agent loop on Chat Completions (Course 8), and a Gradio page and a Space on Hugging Face (Course 9).
This is the Bonus course of [Python for Fixed Income](../README.md), and the series' last notebook.

Status: <!-- count:ready -->1<!-- /count --> of <!-- count:total -->1<!-- /count --> notebook is ready.

> This course is educational content created in a personal capacity. Nothing here is investment advice or a recommendation to buy or sell any security. All portfolio data is synthetic.

## Start here

Setup is on the [series front page](../README.md#start-here).
The Bonus course runs in the same `.venv` as Courses 1 to 10.

| Step | What to do |
|:---|:---|
| **Nothing new to install** | Every library this notebook uses is already in Course 9's environment. If you installed Course 9, you are done. If not, run the install line below. |
| **No key needed** | Every request replays the course's saved response, and no cell reads a key. |
| **Your OpenAI key, to go live** | The notebook's section "Your Own Key, for Live Answers" gives the two lines that make a live client from `my_bondmath\.env` or from Colab's Secrets panel. A live answer can differ from the saved one, and each request is billed to your own account. |
| **Your Hugging Face account** | The one from Course 9's Week 1, Day 1, with its token in `my_bondmath\.env`. The Space is the last step, typed on your own machine, and nothing else in the notebook needs the account. |
| **Or use Colab** | Open the notebook in the [course map](#course-map) and click the **Open in Colab** badge. Colab's Gradio version can differ from the pin, so the chat page's parts may differ there. |

```powershell
Set-Location "$HOME\projects\python-fixed-income"
.venv\Scripts\Activate.ps1
python -m pip install -r course_bonus_coding_agent\requirements.txt
```

The day folder holds three files with the same name: the notebook, a short overview PDF to read first, and a solutions notebook.
[How a day works](../README.md#how-a-day-works) explains the pattern.
The notebook follows Course 4's ladder: a problem statement (the business context, the objectives, and the data dictionary), then numbered sections from Setting Up to Insights and Conclusion, then what you can now do and four exercises, with the AI check last: a shorter fence written in the style of an AI assistant that runs and has one bug to find.
Every step is shown, not only printed: charts and pictures among them a trust boundary drawn between the desk's machine and the model, the stack of functions a tool request passes through, the agent's bond prices on their curve, a polar chart of the bill, and a Space's stages poll by poll.

## The lesson

| Section | What you do |
|:---:|:---|
| 1 | Setting up: the libraries, the course's saved files, the model replayed, and the two lines that make it live with your own key |
| 2 | One request on the Responses API, and the items and token counts that come back |
| 3 | Two requests that forget each other, a conversation kept as a list, and a tool faked by hand |
| 4 | The desk's three fictional files, and the fence tried on five paths |
| 5 | `read_file`, one door for every tool that turns each failure into a sentence, the schema the model reads, the system prompt, and the loop by hand, then wrapped |
| 6 | `list_files`, two turns on the bond file, and the agent's answer checked with pandas |
| 7 | `edit_file`; the agent creates a pricing file and extends it, and you run its code against hand prices |
| 8 | A request for the key file, three requests for a view refused before they are sent, and what each request carried |
| 9 | A chat page: the handler, the page built, an optional step that opens it on your own machine, and the agent renamed |
| 10 | The bill for every request at the recording day's prices |
| 11 | A Space on Hugging Face: the secret and two variables, the ZeroGPU placeholder, and the stage poll by poll |
| 12 | Insights and conclusion |

## Course map

<!-- map:start -->

| Day | Notebook | You learn | Status |
|:---:|:---|:---|:---:|
| 1 | [Build Your Own Coding Agent](week1_coding_agent/day1_build_your_agent/01_build_your_own_coding_agent.ipynb) | A coding agent built cell by cell on the Responses API: a conversation carried as a list, a fence around one folder, three file tools and the loop that runs them, bond math the agent writes checked against prices worked by hand, a refusal rule that acts before anything is sent, the bill for every request, a chat page, and how a private ZeroGPU Space keeps the key as a secret | Ready |

<!-- map:end -->

## The Space

The notebook builds the chat page and drives its handler as a plain function, so it runs unattended.
An optional step shows the one line that opens the page on your own machine, where the riddle request is answered from the saved run with no key.
The Space's steps are Python in the notebook's text, typed on your own machine with your own token: create a private Gradio Space on ZeroGPU, hand it your OpenAI key as a secret, set the agent's name and the model as two variables, and upload the folder.
The course ran those steps once on its own account and deleted the Space the same day; the notebook shows what Hugging Face printed, masked.
That run also showed that a ZeroGPU Space with no `@spaces.GPU` function stops at startup, so the app keeps a placeholder.

| Item | What it is |
|:---|:---|
| [`deploy/`](deploy/) | The three files a Space receives: [`app.py`](deploy/app.py) (the placeholder, a fuller version of the notebook's agent as one file, and the launch lines), [`requirements.txt`](deploy/requirements.txt) (`openai==3.26.0` alone; the Space installs Gradio from its README), and [`README.md`](deploy/README.md) (the Space's configuration, with no key in it) |
| Its name | Desk Coder in the notebook, renamed Coupon Clerk to show that the name lives in the system prompt and the page's title. Asked what powers it, the agent says it runs on an OpenAI model |
| Your Space | Private, on your own account, with the key in a secret that only the running app can read. Free hardware sleeps when unused, its disk is not kept, and every visitor shares one workspace |

## What it uses

| Tool | Used for |
|:---|:---|
| `openai` and the Responses API | Every request to the model, with tools in the flat Responses shape, `store` false, and one tool request at a time |
| Gradio | The chat page, built in a cell and driven as a function; opening it on your own machine is optional |
| pandas, matplotlib, and seaborn | The usage log and the bill as tables, the agent's answer checked, and every chart |
| `huggingface_hub` and `python-dotenv` | The Space's steps, shown as text you run on your own machine |

Exact versions are pinned in [`requirements.txt`](requirements.txt): openai 3.26.0 and gradio 6.30.0 among them.
The file pins only what this notebook imports; the series' `requirements.txt` at the top of the repo installs every course at once.

| Data | Kind | Used in |
|:---|:---|:---|
| The workspace: `README.txt`, `desk_riddle.txt`, and `bonds.csv` with 6 bonds, written by the notebook's cells into a temporary folder | **Fictional**, labelled fictional in the folder: six invented issuers from Alpha Rail to Foxtrot Steel, no CUSIP, no real issuer | Every section |
| `bonus_agent_runs/`: 29 saved exchanges with OpenAI's Responses API on `gpt-6.1-sol`, recorded 2026-10-12 | The course's own, MIT with the code: every request the two notebooks send and its response, replayed with no key; no key, no header, and no account identifier stored | The notebook and its solutions |
| `bonus_transcripts/`: 7 masked transcripts, recorded 2026-10-12 | The course's own, MIT with the code: what Hugging Face printed when the course created its private Space, built it, ran it once without the placeholder, and deleted it, with account names, addresses, and ids masked | Section 11 |

No workspace, no Space, no key, and no `.env` is in the repo.
Sources and terms for every file are in [the data page](../data/README.md).

## Credit

The three tools come from Thorsten Ball, ["How to Build an Agent"](https://ampcode.com/notes/how-to-build-an-agent) (15 April 2025), which builds the same agent in Go.
This course writes every sentence and every cell fresh, in Python, on OpenAI's Responses API.

## What comes next

The series ends here: from a first line of Python to an agent of your own, and every lesson a fixed income problem.
[Course 10, Implementing RAG](../course10_rag/README.md), comes just before this course, and the [series front page](../README.md) lists every course.

---

<div align="center">

Created by **Jeff Lenamon**

</div>
