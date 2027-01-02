<div align="center">

<a href="../README.md"><img src="../assets/readme/landing/course10_rag.png" width="830" alt="Python for Fixed Income. Course 10: Implementing RAG. 3 weeks, 15 notebooks, free. Stage 4 of 4, Build and ship. Created by Jeff Lenamon."></a>

[![Python](https://img.shields.io/badge/Python-3.13-17807F?style=for-the-badge&labelColor=0E1B2E&logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Google%20Colab-17807F?style=for-the-badge&labelColor=0E1B2E)](../README.md#run-in-google-colab-with-nothing-to-install)
[![Code: MIT](https://img.shields.io/badge/Code-MIT-17807F?style=for-the-badge&labelColor=0E1B2E)](../LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC_BY_4.0-17807F?style=for-the-badge&labelColor=0E1B2E)](../LICENSE-CONTENT)

**[Before you start](#before-you-start)** &nbsp;&middot;&nbsp; **[The three weeks](#the-three-weeks)** &nbsp;&middot;&nbsp; **[Course map](#course-map)** &nbsp;&middot;&nbsp; **[The capstone](#the-capstone)** &nbsp;&middot;&nbsp; **[What it uses](#what-it-uses)** &nbsp;&middot;&nbsp; **[Course 9](../course09_deployment/README.md)** &nbsp;&middot;&nbsp; **[Bonus](../course_bonus_coding_agent/README.md)** &nbsp;&middot;&nbsp; **[Series front page](../README.md)**

## Course 10: Implementing RAG

**Three weeks from five questions a model cannot answer about a 10-K to a question-answering tool over a folder of public filings, where every sentence names the document and page it came from and the tool says so when the folder does not hold the answer.**

</div>

On day one you write answer keys from a 10-K's own pages, send five debt questions to a model with no document, then again with a stricter rule, and grade every reply against its key.
Three weeks later you read the filing page by page into a table of pages and items, and split it with a splitter you write, at a size and overlap you set.
You search the chunks by meaning with one matrix product and with FAISS, and by the words they share with BM25, and fuse the two lists.
You rerank a pool of candidates with a cross-encoder, tune named settings on development questions, filter a corpus of four documents before the search, and check that every sentence of an answer cites a chunk that was sent.
You measure recall and MRR on a labelled question set, set two LLM judges beside a reviewer's labels, refresh the index when a new filing arrives, serve the search over HTTP, and price a thousand answers.
Then a colleague asks for a tool that answers questions of a filings folder with answers they can check.

**That is the course: retrieval-augmented generation built by hand on real public filings, every answer cited or refused, every step measured, and no view on any issuer or security.**

RAG means three moves: find the passages of a document that bear on a question, hand only those to a model, and ask it to answer from them with a citation after every sentence, or to say the document does not hold the answer.
The course builds each move itself, in NumPy and pandas first and the libraries second.
For most of three weeks it works on one document: Boyd Gaming's Form 10-K for fiscal 2025, printed to PDF by the course so that a page is what a citation names.
Three indentures join it in week 2, and the company's next 10-Q in week 3, for the lesson on a corpus that changes.

Each notebook is one problem worked from start to finish: a problem statement, the documents and their answer keys, the search, the answers, the checks, and what they show.
Nothing is built outside the notebook.
The few functions a day reuses from an earlier day are written out on the page under one heading, where you can read every line.

Every answer and every judge verdict in the course was sent once and is saved in the repo.
Each notebook replays the saved replies through one client cell, so no notebook needs a key.
The local-model route (a 7B model in GGUF form through `llama-cpp-python`) is shown in cells marked `t4-only`, which run on Colab's T4 GPU runtime and print one line everywhere else.

Five habits run through all of it.

| Habit | What it means |
|:---|:---|
| **Cite or refuse** | Every sentence of an answer ends with the label of a chunk that was sent, such as `[boyd10k; Item 7; p. 37; c0412]`, and the citation check rejects a sentence that has none. A question the documents do not answer gets `NOT IN CORPUS`. A request for a view is refused before anything is retrieved, and no request is sent for it. |
| **Keys first, held-out questions opened once** | The 75 questions and their answer keys were written from the documents' pages before any request. Every setting is chosen on the 25 development questions. The 20 test questions are opened once, on Week 3, Day 1, and the capstone's 25 only in the capstone. |
| **Predict, then run** | Several times a notebook stops and asks you to write down a number or sketch a result before the cell that answers it. The answer is never on the page before the question. |
| **The same answer on every run** | Each request has a fingerprint, the SHA-256 of its method, path and body, and the saved reply is filed under it, so a changed request fails at once. Seed 42, one thread for the maths libraries, every model at a pinned revision on the CPU, and one rule for breaking tied scores hold on every run. |
| **Describe, never judge** | An answer states what a filing says and the date its figure stands at. Nothing predicts, forecasts, recommends, ranks, or decides. Real issuers appear only as the authors of their public documents. |

You need Course 9, or the same ground: Course 7's sentence embeddings, EDGAR filings, first LLM request and first look at RAG; Course 8's record and replay, answer keys written first and guardrails; Course 9's FastAPI service and its test client; and the precision, recall and bootstrap of Courses 4 and 5.
Course 10 sits between Course 9 and the Bonus course in [Python for Fixed Income](../README.md).

Status: <!-- count:ready -->15<!-- /count --> of <!-- count:total -->15<!-- /count --> notebooks are ready: 14 teaching notebooks and the capstone.

> This course is educational content created in a personal capacity. Nothing here is investment advice or a recommendation to buy or sell any security. All portfolio data is synthetic.

## Before you start

Setup is on the [series front page](../README.md#start-here).
Course 10 runs in the same `.venv` as Courses 1 to 9.

| Step | What to do |
|:---|:---|
| **Install the course's packages** | With the course's `.venv` active, run the install line below. It adds `faiss-cpu` and `rank-bm25` to the libraries of the earlier courses and changes none of their versions. |
| **No key needed** | Every answer and judge verdict replays from `data/course10_rag_runs/`, so every notebook runs top to bottom with no key and no account. |
| **Going live is optional** | Week 1, Day 1's note "Your Own Key, for Live Answers" gives the short cell that makes a live client from an OpenAI key of your own in `my_bondmath\.env` or in Colab's Secrets panel, never in a cell. A live answer can differ from the saved one, and each request is billed to your own account. The course was recorded on `gpt-4.1-mini`, which OpenAI shuts down on January 14, 2027 ([deprecations page](https://developers.openai.com/api/docs/deprecations), read 2026-12-22), so the live cell sends to its named replacement, `gpt-6-luna`. The saved answers need no model and are not affected. Some later cells study the recorded answers closely and can stop with an error on a different one: leave the live cell out and run again from the top. |
| **The models** | Four models run on your CPU at pinned revisions: MiniLM, bge-small, gte-small and a cross-encoder. If an earlier course put MiniLM in your Hugging Face cache, nothing is downloaded for it; the others download once, the first time Week 1, Days 3 and 4, and Week 2, Day 2 load them. |
| **Or use Colab** | Open any notebook in the [course map](#course-map) and click the **Open in Colab** badge. In Colab the first cells install `faiss-cpu`, `rank-bm25`, `pypdf` and `openai` at the course's pins on the days that use them. The `t4-only` cells on Week 1, Day 5, on Week 3, Days 2 and 4, and in the capstone need the T4 GPU runtime (Runtime, Change runtime type, T4 GPU); the course never requires it. |

```powershell
Set-Location "$HOME\projects\python-fixed-income"
.venv\Scripts\Activate.ps1
python -m pip install -r course10_rag\requirements.txt
```

Each notebook reads its data from the repo's `data` folder, or from GitHub in Colab, and writes nothing into the repo.

Each day's folder holds three files with the same name: the notebook, a short overview PDF to read first, and a solutions notebook.
[How a day works](../README.md#how-a-day-works) explains the pattern.
Every notebook in this course follows Course 4's ladder: a problem statement (the business context, the objectives, and the data dictionary), then numbered sections from Setting Up to Insights and Conclusion, then what you can now do and the exercises, with the AI check last: an answer written in the style of an AI assistant that runs and has one bug to find.
You build it as you go: each lesson stops three or four times for you to write the next function, from a chunker's overlap to a fusion of two rankings, and checks it on the spot. In the capstone, eight steps of the tool and its report are yours.

Every step is shown, not only printed: charts and pictures on every day, among them a flatplan of the 10-K, a bin-packing diagram of chunks under their lid, heat strips of one score's 384 products, the layered graph of an approximate index, a control panel of a run's settings, an inverted index, a card catalog of four documents, a linter gutter view of cited sentences, a Swiss cheese model of the checks, fraction strips for MRR, a bitemporal diagram of two filings, a receipt for one answer, and a flow diagram of the capstone's 25 questions.
Every teaching day has a widget to move, with a still picture under it for where a widget cannot run.

## The three weeks

| Week | Theme | By the end you can |
|:---:|:---|:---|
| 1 | Documents, chunking, embeddings, and a vector store | Write answer keys from a filing's pages and grade a model's replies against them; read a PDF's text layer into a table of pages and items and tell the PDF page from the printed one; write a splitter with a size and an overlap and build a chunk table with citation labels; search chunk vectors with a matrix product and with FAISS, exact and approximate, and check committed vectors against their chunks; and run the first pipeline, retriever and labelled prompt, on five questions, tracing each miss to retrieval or to the answer |
| 2 | Retrieval quality | Score chunks with BM25 by hand and with `rank-bm25` and fuse two rankings by reciprocal rank fusion; rerank a pool of candidates with a cross-encoder and say what the pool limits; run a grid of named settings on development questions and choose by a rule written first; filter a corpus of four documents before the search; and check every sentence of an answer for its citation and refuse a request for a view before retrieval |
| 3 | Evaluation at scale, and keeping it running | Measure recall at a cutoff and MRR on a labelled set with a resampled interval and open the test questions once; set two LLM judges beside a reviewer's labels with Cohen's kappa; refresh an index when a new filing arrives and answer as of a date; serve the search over HTTP and price a thousand answers; and build and score the capstone's cited question-answering tool |

## Course map

<!-- map:start -->

### Week 1: Documents, chunking, embeddings, and a vector store

| Day | Notebook | You learn | Status |
|:---:|:---|:---|:---:|
| 1 | [Five Questions Without Retrieval](week1_first_rag_pipeline/day1_without_retrieval/01_five_questions_without_retrieval.ipynb) | Answer keys written from a 10-K's own pages before any request, five debt questions sent to a model closed book and then with a stricter rule, each returned figure measured against the page's figure, a strict grader against the keys, the prompt tokens the rule adds, and the sections and pages the replies cite | Ready |
| 2 | [A Filing as Pages and Items](week1_first_rag_pipeline/day2_pages_and_items/02_a_filing_as_pages_and_items.ipynb) | A 113-page 10-K read page by page into a table that keeps its empty page, its text checked against the filing's HTML, every page cut where an item starts and drawn on a flatplan, the printed page number told from the PDF page a citation names, what a text layer keeps of a debt table, and the course's chunks tied back to their item and page | Ready |
| 3 | [Chunking: Size and Overlap](week1_first_rag_pipeline/day3_chunking/03_chunking_size_and_overlap.ipynb) | A splitter in three short functions that cuts on a list of separators and carries an overlap, the 10-K cut at 512/64 and drawn as bins under a 512 lid, where three separator lists make their cuts, what 64 carried characters do to the open questions' key passages, each chunk's word pieces against three models' limits, and the chunk table with ids and citations proved equal to the committed file | Ready |
| 4 | [Embeddings and a Vector Index](week1_first_rag_pipeline/day4_vector_index/04_embeddings_and_a_vector_index.ipynb) | Every chunk of a 10-K scored against a debt question with one matrix product, one score taken apart into its 384 products as heat strips and a running sum, the committed vectors checked against their chunks' fingerprint and a live sample down to the last bits, a refusal for vectors made from other chunks, three embedding models compared on the key pages, FAISS's exact index set against NumPy's ranks, and an approximate HNSW index measured for the neighbours it drops | Ready |
| 5 | [Case Study: The First RAG Pipeline](week1_first_rag_pipeline/day5_case_first_pipeline/05_case_study_the_first_rag_pipeline.ipynb) | Every setting of a run kept in one frozen `RagSettings` record, a retriever and a request that labels each chunk and asks for citations or `NOT IN CORPUS`, one cited answer read against its page, then a case study: the five debt questions through the pipeline, each key's figures checked against the chunks sent, each miss traced to retrieval or to the answer, a question the filing never answers, and three stages side by side with their prompt tokens | Ready |

### Week 2: Retrieval quality

| Day | Notebook | You learn | Status |
|:---:|:---|:---|:---:|
| 1 | [BM25 and Hybrid Search](week2_better_retrieval/day1_hybrid_search/06_bm25_and_hybrid_search.ipynb) | Six strings a credit desk types searched by meaning, BM25 built by hand on three short texts with each part of one weight drawn out, an inverted index and BM25 on every chunk of the 10-K, the covenant question placed in rank space, `rank-bm25` checked against the formula and the one place its idf differs, both searches counted on 23 dev questions and who hits what, reciprocal rank fusion by hand and on the 10-K, and the fused list set beside each list alone at 3 and to 20 | Ready |
| 2 | [Reranking With a Cross-Encoder](week2_better_retrieval/day2_reranking/07_reranking_with_a_cross_encoder.ipynb) | The cash question's 20 hybrid candidates scored by a cross-encoder at its pinned revision that reads question and chunk together, each candidate's move drawn and the swapped pairs counted, a bi-encoder set beside a cross-encoder with one pair read as a row of word pieces, the model card's licence and data terms, every open question reranked and its hits counted before and after at four depths, one chunk changed four ways and word by word to see what the score responds to, raw and squeezed scores read against questions the 10-K cannot answer, and pools of 5, 10 and 20 set against their ceiling and priced in pairs | Ready |
| 3 | [Tuning the Pipeline: A Results Grid](week2_better_retrieval/day3_tuning_the_pipeline/08_tuning_the_pipeline_a_results_grid.ipynb) | Twelve named settings made from one base record with `replace` and drawn as a star around it, a missing figure traced to the chunk next door and reached by widening each chunk with its neighbours inside its item, what every setting sends counted on 23 dev questions before any request is paid for, with a slider over k and a curve of figures reached against characters sent, answers bought on six questions and read as a grade heatmap, a changed grade told from changed wording, the grid priced in US dollars, and a choosing rule written before the table is read, checked by resampling | Ready |
| 4 | [Metadata Filters and Many Documents](week2_better_retrieval/day4_metadata_filters/09_metadata_filters_and_many_documents.ipynb) | One corpus of four public documents, the desk's rate question asked of all four with no filter and traced through each step of the pipeline, each chunk's document, section, page and as-of date read as columns, `filter_chunks` as a row mask and a filter placed before the search and after it, a keyword index built on each scope's own rows, the 25 dev questions run with and without a 10-K filter, a 10-K fact and an indenture clause each sent to its own scope, a question the corpus cannot answer, and a cited answer checked against the document the question names | Ready |
| 5 | [Case Study: Prompts That Must Cite](week2_better_retrieval/day5_case_prompts_that_cite/10_case_study_prompts_that_must_cite.ipynb) | Citation labels read with a pattern, every sentence of an answer checked for its label, its chunk and its numbers, five questions sent with and without the citation rule, eight hand-written answers with one planted fault each, `refuse_first` in front of the search with every request counted, a synthetic note with an order in it followed through each stage of the search, and eleven checked answers graded against their keys and the document each question names | Ready |

### Week 3: Evaluation at scale, and keeping it running

| Day | Notebook | You learn | Status |
|:---:|:---|:---|:---:|
| 1 | [Retrieval Evaluation: Recall and MRR](week3_evaluation_and_serving/day1_recall_and_mrr/11_retrieval_evaluation_recall_and_mrr.ipynb) | Where the page that holds each answer lands in four ranked lists for 23 development questions, recall counted at cutoffs from one to 20 places, reciprocal rank and MRR worked by hand and drawn as fraction strips, the chunks a recall target would take, every miss kept in the mean, the misses read by item and down to their text, a resampled interval on a count of questions, the held-out test questions opened once for the carried setting, and the page rule set beside the figure rule | Ready |
| 2 | [LLM Judges and Their Limits](week3_evaluation_and_serving/day2_llm_judges/12_llm_judges_and_their_limits.ipynb) | 45 saved answers read back by their fingerprints and graded three ways, by a key, by the citation check and by a judge, what each checker reads drawn as an Euler diagram, a judge's instruction and JSON answer format with each verdict read by pydantic, raw agreement, chance agreement and Cohen's kappa worked by hand and in code, a second judge asked only whether an answer addresses its question, every disagreement with a reviewer's labels read beside its chunks and grouped by the reviewer's notes, verdicts from a model judging its own answers, a resampled interval on the two kappas that can move, and what a team changes to make a judge good | Ready |
| 3 | [Index Refresh and Corpus Drift](week3_evaluation_and_serving/day3_index_refresh/13_index_refresh_and_corpus_drift.ipynb) | A credit facility question answered by an index that holds only last year's 10-K, each filing's period end and signature date read from its own text, `content_hash` as a chunk's name where a chunk number is only a place, `refresh` bringing the 10-Q in by embedding only the texts the index lacks and refusing another model, a filing chosen by period end with `as_of_mask` or by filing date with `known_on`, three questions asked at three dates and the filing each answer cites, a figure only the older filing holds, saved answers flagged stale by their chunks' hashes, and the drift of the 25 development questions described | Ready |
| 4 | [Serving the Retriever and What It Costs](week3_evaluation_and_serving/day4_serving_and_cost/14_serving_the_retriever_and_what_it_costs.ipynb) | The 10-K's keyword search put behind a FastAPI `/search` route with a request model and a citation on every result, a test client reading a 422 and a 404, the installed size of a keyword server and a server that searches by meaning walked down to every distribution and set against a host's bundle limit, an `/answer` route that refuses a request for a view before anything is sent, checks its citations and prices each reply from its tokens, the bill scaled to a thousand answers and a desk's month, a break-even GPU-hour price from assumed speeds, the wait for one search, the whole 10-K in the prompt priced against three chunks, and the texts each embedding job sends | Ready |
| 5 | [Course 10 Capstone](week3_evaluation_and_serving/day5_capstone/course10_capstone.ipynb) | Five public documents stacked into one table whose vectors are checked against their texts, the scoring rule typed before 25 sealed questions are opened once, one tool built from earlier days' pieces that refuses requests for a view, scopes by a stated date, retrieves, asks with citations and checks every sentence, a cash question asked at three dates and a planted synthetic note followed into a reply, every question scored with none dropped, the score split into what the folder can and cannot answer, how often a NOT IN CORPUS reply is true, retrieval traced by document and stage by stage with recall, MRR and their bootstrap intervals, wrong answers traced to retrieval or to the grader on a flow diagram, the citation check and two judges read against the keys, the run priced in US dollars, and a one-page report that describes and never forecasts | Ready |

<!-- map:end -->

## The capstone

Week 3, Day 5 is yours.
A colleague on the desk has a folder of five public documents: Boyd Gaming's fiscal 2025 10-K, its 10-Q for the quarter ended June 30, 2026, and three indentures (Boyd Gaming's of 2021, Levi Strauss's of 2006 and Lamar Media's of 2007).
They want to ask questions of the folder and get answers they can check: every sentence naming the document it came from, `NOT IN CORPUS` when the folder does not say, no view on anything, and then how good the tool is, with numbers they can trust, and what it costs.

You stack the five documents into one table and check its vectors against their texts.
You type the scoring rule before any result exists, then open 25 questions that no notebook has read, once.
You build one tool from earlier days' pieces, a small step at a time: it refuses a request for a view, scopes the search by a date stated in the question, retrieves, asks with citations, and checks every sentence.
You score every question with none dropped, trace each wrong answer to retrieval or to generation, read the citation check and two judges against the keys, price the run in US dollars, and write the report as the notebook's Insights and Conclusion, describing and never forecasting.

| File | What it is |
|:---|:---|
| [`course10_capstone.ipynb`](week3_evaluation_and_serving/day5_capstone/course10_capstone.ipynb) | The brief, the tool built section by section, its scores and the report, then four exercises with a check line for each. A check compares a fingerprint of your answer with a stored one, so it says correct or not yet and no answer is on the page |
| [`course10_capstone_overview.pdf`](week3_evaluation_and_serving/day5_capstone/course10_capstone_overview.pdf) | The brief as slides: the scenario, the documents, the tool, and what each part of the work asks |
| [`course10_capstone_solutions.ipynb`](week3_evaluation_and_serving/day5_capstone/course10_capstone_solutions.ipynb) | The worked answers to the exercises. Open it after you finish |

The tool describes public documents.
Its figures are as of each document's date, it is not a view on any issuer or security, and it refuses to give one.

## What it uses

| Tool | Used for | First appears |
|:---|:---|:---|
| pandas, NumPy, matplotlib, and seaborn | Page and chunk tables, scores, results grids, and every chart | Week 1, Day 1 |
| ipywidgets | The widgets | Week 1, Day 1 |
| pypdf | The 10-K's pages and their text layer | Week 1, Day 1 |
| `openai` and `httpx2`, replayed | Every answer and judge verdict, sent through one client cell that replays the saved reply for each request | Week 1, Day 1 |
| BeautifulSoup | The filing's HTML, to check the PDF's text against it | Week 1, Day 2 |
| sentence-transformers and PyTorch, on the CPU | The three embedding models, then the cross-encoder | Week 1, Day 3 |
| FAISS (`faiss-cpu`) | An exact index beside NumPy's search, and an approximate HNSW index measured against it | Week 1, Day 4 |
| `llama-cpp-python` and a GGUF model, in Colab only | The local route on a T4 GPU, in `t4-only` cells | Week 1, Day 5 |
| `rank-bm25` | The check on the BM25 you write by hand, then the keyword search | Week 2, Day 1 |
| scikit-learn | Its English stop-word list, for the keyword search | Week 2, Day 1 |
| pydantic | The judges' verdicts, then the service's request models | Week 3, Day 2 |
| FastAPI and its test client | The search and answer service | Week 3, Day 4 |

Exact versions are pinned in [`requirements.txt`](requirements.txt).
The file pins only what this course's notebooks import; the series' `requirements.txt` at the top of the repo installs every course at once.

| Model | Repository and pinned revision | Licence | Used for |
|:---|:---|:---|:---|
| MiniLM | `sentence-transformers/all-MiniLM-L6-v2` at `1110a243` | Apache-2.0 | The running embedding model (384 numbers a chunk), from Course 7 |
| bge-small | `BAAI/bge-small-en-v1.5` at `5c38ec7c` | MIT | Compared on Week 1, Days 3 and 4 |
| gte-small | `thenlper/gte-small` at `17e1f347` | MIT | Compared on Week 1, Days 3 and 4 |
| Cross-encoder | `cross-encoder/ms-marco-MiniLM-L6-v2` at `233902d2` | Apache-2.0, trained on MS MARCO, whose own terms Week 2, Day 2 points you to | The reranker, from Week 2, Day 2 on |
| Local generator | `bartowski/Mistral-7B-Instruct-v0.3-GGUF`, `Mistral-7B-Instruct-v0.3-Q4_K_M.gguf`, at `61fd4167` | Apache-2.0 | The `t4-only` cells, in Colab on a T4 (4.37 GB); never downloaded on Windows or by the course's build |

| Data | Kind | Used in |
|:---|:---|:---|
| `course10_boyd_10k_2025.pdf`: Boyd Gaming Corporation's Form 10-K for fiscal 2025, printed to PDF by the course from the SEC copy, 113 pages | **Real** text, the SEC copy's, quoted for descriptive extraction only; the page layout is the course's print | Week 1, Days 1 to 3 |
| `course7_boyd_10k_2025.htm`: the same 10-K as filed (Course 7's file) | **Real**, a public record on sec.gov | Week 1, Day 2 |
| `course10_chunks_*.csv`: the course's four chunk tables, the 10-K at 512 characters with 64 of overlap (1,158 chunks) and at 1,024 with 128 (520), Boyd Gaming's 10-Q for the quarter ended June 30, 2026 (486), and the 10-K with three public indentures (3,851), each chunk with its document, item, page and citation label | Derived by the course from the public filings, which are quoted for descriptive extraction only | Week 1, Days 2 to 5; Week 2; and Week 3 |
| `course10_embeddings/`: 8 sets of vectors of the chunk tables by the three embedding models, each with a sidecar holding a fingerprint of the chunk texts | The course's own derived data, computed once on one thread at the pinned revisions; a live sample is checked against them | Week 1, Days 3 to 5; Week 2; and Week 3, Days 1, 3, and 5 |
| `course10_questions.csv`: 75 questions with answer keys, each key a quote with its page, item or section; splits `arc`, `dev`, `test` and `capstone` | The course's own, written by hand from the documents' pages before any request; MIT with the code | Every day |
| `course10_prompts.json`: the seven fixed instructions the saved requests sent | The course's own, MIT with the code | Week 1, Days 1 and 5; Week 2, Days 3 to 5; and Week 3, Days 2 to 5 |
| `course10_rag_runs/`: 352 saved requests and replies in 9 folders that count days through the course (`day08/` is Week 2, Day 3), recorded on `gpt-4.1-mini` from 2026-10-12 to 2026-12-12 | The course's own, MIT with the code; no key, no header, and no account identifier is stored | Week 1, Days 1 and 5; Week 2, Days 3 to 5; and Week 3, Days 2 to 5 |
| `course10_human_labels.csv`: a reviewer of the course's groundedness and relevance labels on Week 3, Day 2's 45 answers, made before any judge's verdict was shown | The course's own, MIT with the code | Week 3, Days 2 and 4 |

The indentures (Course 7's files) and the 10-Q as filed are in the repo too; the notebooks read them through the committed chunk tables.
No model file, FAISS index, or student's live run is in the repo: each notebook builds its index from the committed vectors.
Sources, terms, and changes for every file are in [the data page](../data/README.md).

## What comes next

[The Bonus course, Build Your Own Coding Agent](../course_bonus_coding_agent/README.md), closes the series: one notebook that writes a coding agent's functions on the page and deploys it to a private Hugging Face Space of your own.

---

<div align="center">

Created by **Jeff Lenamon**

</div>
