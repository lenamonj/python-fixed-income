<div align="center">

<a href="../README.md"><img src="../assets/readme/landing/course07_nlp_and_llms.png" width="830" alt="Python for Fixed Income. Course 7: NLP, RAG, and LLMs. 3 weeks, 16 notebooks, free. Stage 3 of 4, Language models and agents. Created by Jeff Lenamon."></a>

[![Python](https://img.shields.io/badge/Python-3.13-17807F?style=for-the-badge&labelColor=0E1B2E&logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Google%20Colab-17807F?style=for-the-badge&labelColor=0E1B2E)](../README.md#run-in-google-colab-with-nothing-to-install)
[![Code: MIT](https://img.shields.io/badge/Code-MIT-17807F?style=for-the-badge&labelColor=0E1B2E)](../LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC_BY_4.0-17807F?style=for-the-badge&labelColor=0E1B2E)](../LICENSE-CONTENT)

**[Before you start](#before-you-start)** &nbsp;&middot;&nbsp; **[Your OpenRouter key](#your-openrouter-key)** &nbsp;&middot;&nbsp; **[The three weeks](#the-three-weeks)** &nbsp;&middot;&nbsp; **[Course map](#course-map)** &nbsp;&middot;&nbsp; **[The capstone](#the-capstone)** &nbsp;&middot;&nbsp; **[What it uses](#what-it-uses)** &nbsp;&middot;&nbsp; **[Course 6](../course06_neural_networks/README.md)** &nbsp;&middot;&nbsp; **[Course 8](../course08_agentic_ai/README.md)** &nbsp;&middot;&nbsp; **[Series front page](../README.md)**

## Course 7: NLP, RAG, and LLMs

**Three weeks from a regular expression on an FOMC statement to a covenant extraction tool that reads a real indenture and checks every number it returns against the text.**

</div>

On day one you read the stated rate out of 226 FOMC statements with regular expressions, make look-alike characters plain, and find the sections and defined terms of a real high yield indenture, checking every pattern against the whole document.
Three weeks later you turn text into counts, TF-IDF weights, word vectors, and sentence embeddings, and say what each keeps and loses; classify 8-K sections by item on rows split by filing date and catch the leak a section's own heading leaves; search an indenture by meaning; read filings the way EDGAR serves them, within the SEC's rules for programs; send a request to a large language model with the key kept out of sight and the tokens priced; extract an indenture's covenants into a schema with every quote and number checked against the source; and answer questions from an indenture with citations and a judge of grounding.
Then a colleague asks for a tool that takes an indenture you have never seen and gives back its covenant terms in a table anyone can check.

**That is the course: text read, measured, and extracted with Python, every number traced back to the sentence it came from.**

Course 1 counted words in FOMC statements with regular expressions.
Course 7 turns text into numbers a model can use, runs pretrained language models on the CPU, and sends text to large language models, so it needs Course 4's pipelines and classifiers and Course 3's habits with JSON and keys.

Every piece of work on a real filing is descriptive extraction: what the document says.
Real issuers appear only as the authors of the public documents being read, with a source line beside every excerpt.
No prompt asks a model for an opinion, a rating, a ranking, or a view about the future, and the course's fixed system prompt has the model reply REFUSED to any such request.
Two indentures are compared by their numbers and their words, never by a judgement of their terms.
A classifier's output on an 8-K section is the item the model assigns, never a signal about the company, and an FOMC score is a count from a stated word list, never a reading of policy.

Each notebook is one problem worked from start to finish: a problem statement, the data, the charts, the methods, their results, and what they show.
Nothing is built outside the notebook.
The few functions a day reuses are defined on the page, where you can read every line, and a later day that needs one writes it again in one cell.

Five habits run through all of it.

| Habit | What it means |
|:---|:---|
| **Check against the source** | Every quote a model returns is searched for in the cited section of the indenture, and every number in an extracted value is searched for inside its own quote. A value that fails is kept, shown, and marked as failing, never repaired. |
| **Closed rows stay closed** | The 8-K sections are split by filing date: training 2019 to 2023, validation 2024, and the 2025 test sections opened once, on Week 2, Day 5. The FOMC classifier is scored walk-forward one calendar year at a time. The capstone's indenture is opened by no earlier notebook. |
| **Predict, then run** | Four or five times a notebook stops and asks you to write down a number or sketch a chart before the cell that answers it. The answer is never on the page before the question. |
| **The same answer on every run** | One seed, `SEED = 42`, one thread for the maths libraries and PyTorch, both models loaded at pinned revisions, and each list of texts embedded once. Week 3 replays the course's saved responses, so a run with no key prints exactly what the saved notebook shows. |
| **Describe, never judge** | Every output has a plain name, said once: the item the model assigns, a cosine, a cluster and its count, the response, the extracted value. Case studies and the capstone end with what the work shows and where it fails, not with a recommendation. |

You need three notebooks of [Course 6](../course06_neural_networks/README.md): Your First Neuron, Backpropagation by Hand, Then PyTorch, and Build a Small Transformer.
You also need Course 3's JSON, `.env` file, and Colab Secrets, Course 4's pipelines, logistic regression, the confusion matrix, walk-forward scoring, K-means, and PCA, and Course 5's class weights and bootstrap intervals.
Course 7 sits between Course 6 and Course 8 in [Python for Fixed Income](../README.md).

Status: <!-- count:ready -->16<!-- /count --> of <!-- count:total -->16<!-- /count --> notebooks are ready: 15 teaching notebooks and the capstone.

> This course is educational content created in a personal capacity. Nothing here is investment advice or a recommendation to buy or sell any security. All portfolio data is synthetic.

## Before you start

Setup is on the [series front page](../README.md#start-here).
Course 7 runs in the same `.venv` as Courses 1 to 6.

| Step | What to do |
|:---|:---|
| **Install the course's packages** | With the course's `.venv` active, run the install line below. It adds PyTorch, transformers, sentence-transformers, the `openai` package, pydantic, beautifulsoup4, pypdf, and pypdfium2 to the earlier courses' libraries. PyTorch is the large one: its Windows CPU wheel downloads from PyPI with no extra index. |
| **The Hugging Face cache** | Week 2 runs two small pretrained models on your CPU: a sentence model (`sentence-transformers/all-MiniLM-L6-v2`) and a zero-shot classifier (`MoritzLaurer/xtremedistil-l6-h256-zeroshot-v1.1-all-33`), each at a pinned revision. The first notebook that needs one downloads it from huggingface.co into the Hugging Face cache, `~\.cache\huggingface\hub` on Windows, and every later run reads it from there. Week 2, Day 1 shows where the files sit and how `hf cache ls` and `hf cache rm` list and remove them. |
| **No GPU needed** | Every model runs on the CPU, on one thread. The slow model outputs on all 5,126 8-K sections were computed once and committed; Week 2, Days 2 and 5 recompute a sample live and check it against the file before using it. |
| **A key only for live requests** | Weeks 1 and 2 need no key and no account. Week 3 replays the course's saved responses with no key; with a free OpenRouter key of your own, Week 3, Days 1 to 3 can send their requests live. See [Your OpenRouter key](#your-openrouter-key). |
| **Or use Colab** | Open any notebook in the [course map](#course-map) and click the **Open in Colab** badge. Colab has its own PyTorch: do not install the course's `torch` pin there. Colab has no pypdf or pypdfium2, so Week 3, Day 3's imports cell installs them in Colab only. Colab's library versions can differ from the pins, so a printed number may differ in its last digits. A new runtime downloads the models again. Put a key in Colab's Secrets panel, never in a cell. |

```powershell
Set-Location "$HOME\projects\python-fixed-income"
.venv\Scripts\Activate.ps1
python -m pip install -r course07_nlp_and_llms\requirements.txt
```

Each notebook reads its data from the repo's `data` folder, or from GitHub in Colab, and writes no file.
A file that is not a table (an indenture's text, a filing's HTML, the word vectors, a PDF, a saved response) is read through one short function, `data_file`, which Week 1, Day 1 explains: on your machine it returns the file's path in the repo, and in Colab it downloads the file once.

Each day's folder holds three files with the same name: the notebook, a short overview PDF to read first, and a solutions notebook.
[How a day works](../README.md#how-a-day-works) explains the pattern.
Every notebook in this course follows Course 4's ladder: a problem statement (the business context, the objectives, and the data dictionary), then numbered sections from Setting Up to Insights and Conclusion, then what you can now do and the exercises, with the AI check last: an answer written in the style of an AI assistant that runs and has one bug to find.
Every method is shown, not only printed: ten or more charts and pictures on a teaching day, among them a character strip of look-alike code points, a regular expression drawn as a railroad, statements shaded word by word by TF-IDF weight, an analogy parallelogram, a word tree of the actions statements state, a chunk ribbon along an indenture, a RadViz of zero-shot scores, a clustree, a hive plot of where three models part, a sequence diagram of a request and its replay, a quote highlighter, two indentures' baskets drawn to scale, and a fishbone diagram of where the capstone's tool fails.
Every teaching day has a slider or a dropdown to move, with a still picture under it for where a widget cannot run.

## Your OpenRouter key

Week 3 reaches large language models through [OpenRouter](https://openrouter.ai), a service that passes a request on to the company that runs the model you name.
One account and one key reach many models through the request format OpenAI's API uses, so the `openai` Python package works with it after a change of address.

| Question | Answer |
|:---|:---|
| **Do I need one?** | No. Without a key every week 3 notebook runs top to bottom in replay: each request is turned into a fingerprint, the course's saved response with that fingerprint is read from `data/course7_llm_responses/`, and the notebook prints exactly what the saved notebook shows, with "replayed (no key loaded)" in the line under each response. |
| **Where it goes** | In `my_bondmath\.env`, the file Course 3 made for your FRED key, on a line of its own: `OPENROUTER_API_KEY=` followed by the key. In Colab, in the Secrets panel under the same name. Week 3, Day 1's key cell reads it from your environment, then Colab's Secrets panel, then that file, and prints only whether a key loaded. Never in a notebook cell, a prompt, a command line, or the course repo. |
| **What a key changes** | With a key, Week 3, Days 1 to 3 send their requests live and run the same checks on what comes back, kept in memory; nothing is written to disk. A live response's text can differ from the saved one. Week 3, Day 4 and the capstone were recorded on OpenAI's `gpt-4.1-mini`, so they replay their saved responses even when a key is loaded. OpenAI shuts down `gpt-4.1-mini` on January 14, 2027 and names `gpt-6-luna` as its replacement ([deprecations page](https://developers.openai.com/api/docs/deprecations), read 2026-12-22). Those two days always replay, so the shutdown does not change them. |
| **What the free models cost** | Nothing. A model whose id ends in `:free` has a price of 0, and the course's text model is one. Week 3, Day 1 prices every request at the list price of a paid fallback, `google/gemini-2.5-flash-lite`, so Week 3, Days 1 to 3 and the capstone share one scale (Week 3, Day 4 uses the list price of the model that answered it); at that price the capstone's 15 requests come to about US$0.016. |
| **What limits them** | OpenRouter's [limits page](https://openrouter.ai/docs/api-reference/limits) caps a free model at 20 requests a minute and a daily number of requests. A cap answers with HTTP 429; Week 3, Day 1 shows the difference between waiting out the minute cap and the daily one, on a stand-in that answers 429. |
| **The OpenAI route** | Week 3, Day 1's last section moves the same request to OpenAI by changing the address and the key's name and nothing else, shown on a stand-in client. A request on that route goes to your OpenAI account, under OpenAI's prices and limits. |

## The three weeks

| Week | Theme | By the end you can |
|:---:|:---|:---|
| 1 | Text as data | Make look-alike characters plain and read numbers out of text with regular expressions, find an indenture's sections and defined terms, weight words by TF-IDF and compare documents by cosine, classify 8-K sections by item on rows split by filing date and report each item's recall, use pretrained word vectors, and describe 26 years of FOMC statement wording with a word list and a classifier scored walk-forward by year |
| 2 | Transformers on the CPU | Cut an indenture into chunks and search it by meaning with sentence embeddings, score a zero-shot classifier and an embedding classifier against TF-IDF, cluster 10-K risk factors and describe the clusters, read filings the way EDGAR serves them within the SEC's rules, and open the 8-K test sections once to compare three models with paired intervals |
| 3 | LLMs and covenant extraction | Send a request to a model from code with the key out of sight and the tokens priced, extract an indenture's covenants into a schema and check every quote and number against the text, read baskets and carve-outs and set two indentures fifteen years apart side by side, read a PDF page as text and as an image, and answer questions from an indenture with citations and a judge |

## Course map

<!-- map:start -->

### Week 1: Text as data

| Day | Notebook | You learn | Status |
|:---:|:---|:---|:---:|
| 1 | [Text in Python, From FOMC Statements to an Indenture](week1_text_as_data/day1_text_in_python/01_text_in_python_fomc_statements_and_an_indenture.ipynb) | Characters that look alike made plain with `normalize_text`, the stated rate read from every FOMC statement with named groups and turned into a number, one token pattern and its counts by date, and an indenture mapped by its sections and defined terms, each pattern checked against the whole document | Ready |
| 2 | [Bag of Words and TF-IDF](week1_text_as_data/day2_tf_idf/02_bag_of_words_and_tf_idf.ipynb) | Every FOMC statement counted into a bag of words with `CountVectorizer`, each word weighted by how rare it is with TF-IDF built by hand and matched to scikit-learn, the settings the course uses chosen one at a time, every pair of statements and of an indenture's covenant sections compared by cosine, a year's distinctive words picked from a dropdown, and two covenant sentences compared as counts of words and of word runs | Ready |
| 3 | [Classifying 8-K Items With TF-IDF](week1_text_as_data/day3_classifying_8k_items/03_classifying_8k_items_with_tf_idf.ipynb) | 8-K sections split by filing date, a baseline that reads nothing, the label a section's heading leaves in the text, a TF-IDF and logistic regression pipeline scored on eight items with macro F1 and per-item recall, its misses traced on an eight-item confusion matrix and a chord diagram, class weights and `C` turned to choose a model on validation rows, the lead over the next fits tested by resampling, and a cut-off that sends the least certain sections to a person | Ready |
| 4 | [Word Embeddings](week1_text_as_data/day4_word_embeddings/04_word_embeddings.ipynb) | Pretrained GloVe vectors loaded and compared by cosine, a desk word's nearest words listed and picked from a dropdown, 33 desk words mapped with an arrow to each one's nearest neighbour, arithmetic on vectors drawn as one arrow twice, the indenture's tokens with no vector counted by kind, each 8-K section turned into its mean vector and set on Day 3's classifier beside TF-IDF, what an average leaves out shown with a centroid, the lost score traced by taking one thing away at a time, and the indenture's own neighbours counted in a context window | Ready |
| 5 | [Case Study: FOMC Statement Tone Over Time](week1_text_as_data/day5_case_fomc_tone/05_case_study_fomc_statement_tone_over_time.ipynb) | The course's own two word lists scoring every scheduled FOMC statement per thousand tokens, the action each statement states read by a rule of six verbs and drawn as a word tree, that rule checked against the rate each statement states, the label's own sentence taken out before any model is fitted, a classifier scored walk-forward one calendar year at a time, its coefficients read and a second suspected leak tested by removing it, its score drawn by date, and the word-list score set out as a stem-and-leaf display beside it | Ready |

### Week 2: Transformers on the CPU

| Day | Notebook | You learn | Status |
|:---:|:---|:---|:---:|
| 1 | [Sentence Embeddings and Semantic Search](week2_transformers/day1_semantic_search/06_sentence_embeddings_and_semantic_search.ipynb) | A pretrained sentence model loaded at a pinned revision and found in the cache, sentences compared by cosine with a paraphrase and an opposite, attention worked out by hand on a three-word headline and read from the model's own weights, an indenture's sections cut into overlapping chunks drawn on a ribbon, every chunk embedded once and searched with a PM's questions, each desk section's rank read on a Manhattan plot along the body, each chunk's word pieces counted against the model's limit, the same questions ranked by TF-IDF alongside and asked again in the contract's own words, and what a search score is and is not shown with a question the indenture cannot answer | Ready |
| 2 | [Zero-Shot Classification Against TF-IDF](week2_transformers/day2_zero_shot_classification/07_zero_shot_classification_against_tf_idf.ipynb) | A zero-shot pipeline loaded at a pinned revision and run on one 8-K section, eight item descriptions put into a template and each score read by its label, label wordings compared on training sections only, the committed scores checked live against a sample, the model scored with macro F1 and per-item recall, the number of labelled sections it is worth counted, every section placed on a RadViz and its misses mapped on a confusion matrix and a coverage curve, a logistic regression fitted on sentence embeddings, and three models set side by side by agreement, an UpSet chart and a top-k curve | Ready |
| 3 | [Clustering 10-K Risk Factors](week2_transformers/day3_clustering_risk_factors/08_clustering_10k_risk_factors.ipynb) | The 99 risk factors of three fiscal 2025 10-Ks embedded once, the number of clusters fixed by a silhouette rule written before it runs, K-means clusters numbered by size and read through their distinctive terms and the headings nearest each centre, each cluster's counts by filing set against an even share on an association plot, fresh fits from k = 2 to 8 followed on a clustree and from ten other seeds, each filer's shared wording taken out so that a cluster follows the subject, and the clusters drawn on two PCA axes with convex hulls to show what the picture leaves out | Ready |
| 4 | [Reading EDGAR](week2_transformers/day4_reading_edgar/09_reading_edgar.ipynb) | EDGAR's addresses built from a CIK and an accession number, a fetch function that names its sender, keeps under the SEC's request rate and backs off on a refusal, tested on a stand-in session, a company's debt and operating income read from the numbers it tagged, a 10-K and an 8-K turned into one paragraph per line with inline XBRL's hidden header dropped, cut into items at headings that start a line, and each stored text checked against the document it came from | Ready |
| 5 | [Case Study: Where the Classifier and the Transformer Disagree](week2_transformers/day5_case_two_classifiers/10_case_study_where_the_classifier_and_the_transformer_disagree.ipynb) | Three models chosen on 2024's 8-K sections set side by side, the window of text each is given measured, the sections where two of them part counted and drawn on a hive plot, ten disagreements read with one TF-IDF decision split into its terms' parts on a force plot, each finding tested item by item for a mix effect, a rule for which sections a person reads, every choice written down before the 2025 sections are opened once, the three scored with macro F1 and per-item recall, and paired bootstrap intervals put on the gaps by drawing sections and then whole companies, shown as density strips | Ready |

### Week 3: LLMs and covenant extraction

| Day | Notebook | You learn | Status |
|:---:|:---|:---|:---:|
| 1 | [First LLM Request](week3_llms_and_covenants/day1_first_llm_call/11_first_llm_call.ipynb) | A request as a system prompt, a user message and five settings, a key kept out of sight, saved responses replayed by a fingerprint of the request, each answer checked against the document with code, temperature and seed, tokens and their cost, reasoning switched off, HTTP refusals in plain words, and the OpenAI route | Ready |
| 2 | [Covenants 1: The Anatomy of an Indenture](week3_llms_and_covenants/day2_indenture_anatomy/12_covenants_1_the_anatomy_of_an_indenture.ipynb) | An indenture taken apart into its parties, articles and covenant sections, the dictionary of defined terms and the ones Section 4.12 uses, every amount and ratio test read with regular expressions, a pydantic schema and a `ValidationError` read, a covenant extracted as JSON with its `finish_reason` read first, every number tested against its quote and its section, prompt changes measured one sentence at a time, and five covenants in one checked table with each rejection traced to its source | Ready |
| 3 | [Covenants 2: Baskets, Carve-Outs, and Two Vintages](week3_llms_and_covenants/day3_covenant_baskets/13_covenants_2_baskets_carve_outs_and_two_vintages.ipynb) | A covenant read as a prohibition, a ratio test, permissions and a carve-out, every dollar amount and grower basket of an indenture listed with a regular expression, three baskets of two indentures fifteen years apart drawn to scale on one US$ axis, two prompt sentences rechecked on four covenants, the 2006 indenture run through the same schema and checks with a written form of a number it needs, a rejected quote traced word by word, one comparable table, and a PDF page read as text and as an image with every row checked | Ready |
| 4 | [RAG Over an Indenture](week3_llms_and_covenants/day4_rag_over_an_indenture/14_rag_over_an_indenture.ipynb) | Write ten questions and their answer keys first, retrieve five chunks of the Boyd indenture for each, replay cited answers, judge every number against the chunks sent, and see how often the search misses the answer and when sending the whole document is the better first try | Ready |
| 4b | [Fine-Tuning With LoRA](week3_llms_and_covenants/day4b_fine_tuning_lora/14b_fine_tuning_with_lora.ipynb) | Build LoRA by hand, teach MiniLM a desk rule on your own computer, test it in new words and on its old job, see how little a few more wordings help, then save, swap and merge adapters | Ready |
| 5 | [Course 7 Capstone](week3_llms_and_covenants/day5_capstone/course7_capstone.ipynb) | A covenant tool built on the 2021 indenture from its filed HTML, Article 4 mapped by title and one checked request per covenant set beside Day 2's table, every choice written down before a 2007 indenture no notebook had opened is read by code into a key, the tool run once on it with a check widened and the prompt left alone, a request for a ranking replayed alone and with a section, the fifteen requests priced, and where the tool fails drawn on a fishbone diagram | Ready |

<!-- map:end -->

RAG, retrieval-augmented generation, runs through the course in three places.
Week 2, Day 1 cuts an indenture into chunks and searches it by meaning with sentence embeddings.
Week 3, Day 4 builds RAG over an indenture: the questions and their answer keys written first, retrieval scored with no model, a prompt that must cite a chunk after each sentence, and a judge that checks each answer's numbers against the chunks it was sent, with what that judge cannot see said plainly.
The capstone's tool finds each covenant's section in an indenture it has never seen by its title, extracts the terms, and checks every value against that section's text.
Course 10, Implementing RAG, takes the retrieval side further.

## The capstone

Week 3, Day 5 is yours.
A colleague on the desk asks for a tool that takes an indenture as filed on EDGAR and gives back its covenant terms in a table anyone can check: every number with its section and its quote, and a flag on anything the checks could not confirm.
You build the tool on the 2021 indenture that every day before this one read, from its filed HTML: a loader, a map of Article 4 by section title, one request per covenant, and a checked table, set beside Week 3, Day 2's.

Then you write down every choice before the new document is opened: Lamar Media Corp.'s 2007 indenture for its 6-5/8% Senior Subordinated Notes due 2015, Series C, which no earlier notebook opens.
You read it by code into a key before any request, run the tool on it once, and set its table against that key, widening a check where the document needs it and leaving the prompt alone.
You replay a request for a ranking, alone and with a section after it, and say how each reply is counted; you count the fifteen requests' tokens and price them; and you write down where the tool fails, drawn as a fishbone diagram.
Twenty-two questions take you through it, each with a check line.

| File | What it is |
|:---|:---|
| [`course7_capstone.ipynb`](week3_llms_and_covenants/day5_capstone/course7_capstone.ipynb) | The brief, the questions, and a check line for every answer that can be checked. A check compares a fingerprint of your answer with a stored one, so it says correct or not yet and no answer is on the page |
| [`course7_capstone_overview.pdf`](week3_llms_and_covenants/day5_capstone/course7_capstone_overview.pdf) | The brief as slides: the problem, the two indentures, and what each part of the work asks |
| [`course7_capstone_solutions.ipynb`](week3_llms_and_covenants/day5_capstone/course7_capstone_solutions.ipynb) | The worked version, with every decision stated. Open it after you finish |

The table you build describes what one public document says.
It is not a credit view on the notes or the issuer, and the tool's system prompt refuses to give one.

## What it uses

| Tool | Used for | First appears |
|:---|:---|:---|
| Python's `re`, `unicodedata`, and `collections` | Regular expressions, look-alike characters, and counting | Week 1, Day 1 |
| pandas, matplotlib, and seaborn | Tables and every chart | Week 1, Day 1 |
| ipywidgets | The sliders and dropdowns | Week 1, Day 1 |
| scikit-learn | `CountVectorizer`, `TfidfVectorizer` inside a pipeline, logistic regression, K-means, PCA, and the metrics | Week 1, Day 2 |
| PyTorch, transformers, and sentence-transformers | The sentence model and the zero-shot pipeline, on the CPU | Week 2, Day 1 |
| scipy | The convex hulls drawn around the clusters | Week 2, Day 3 |
| beautifulsoup4 | HTML to text, for EDGAR's documents | Week 2, Day 4 |
| requests | The fetch function that keeps the SEC's rules, run on a stand-in session | Week 2, Day 4 |
| `openai` and python-dotenv | Requests to OpenRouter, and the key read from your `.env` file | Week 3, Day 1 |
| pydantic | The covenant schema a response must satisfy | Week 3, Day 2 |
| pypdf and pypdfium2 | A PDF's text layer, and a page rendered as an image | Week 3, Day 3 |

Exact versions are pinned in [`requirements.txt`](requirements.txt).
The file pins only what this course's notebooks import; the series' `requirements.txt` at the top of the repo installs every course at once.
The two Hugging Face models are loaded at pinned revisions, so a later upload to their pages cannot change a notebook's numbers.
No framework and no vector database: retrieval over one indenture's 454 chunks is a matrix product on one numpy array, as Week 3, Day 4 says.

| Data | Kind | Used in |
|:---|:---|:---|
| FOMC post-meeting statements, 226 from 2000-02-02 to 2026-09-16 | Real, public: Board of Governors of the Federal Reserve System, federalreserve.gov, public domain | Week 1, Days 1, 2, and 5, and Week 3, Day 1 |
| Boyd Gaming Corporation, indenture for the 4.750% Senior Notes due 2031, Exhibit 4.1 to the 8-K filed 2021-06-08, as filed, with its text, a PDF print and a picture of one page made by the course | Real, a public record on sec.gov, quoted for descriptive extraction only | Week 1, Days 1, 2, and 4; Week 2, Days 1 and 4; Week 3, Days 1 to 4; and the capstone |
| Levi Strauss & Co., indenture for the 8-7/8% Senior Notes due 2016, Exhibit 4.1 to the 8-K filed 2006-03-17 | Real, a public record on sec.gov, quoted for descriptive extraction only | Week 3, Day 3 |
| Lamar Media Corp., indenture for the 6-5/8% Senior Subordinated Notes due 2015, Series C, Exhibit 4.1 to the 8-K filed 2007-10-16 | Real, a public record on sec.gov, quoted for descriptive extraction only | The capstone only |
| 8-K item sections: 5,126 sections of current reports filed 2019 to 2025, each labelled by the item its filer chose | Real, public records on sec.gov; a sample drawn by the course, the bodies cut at 300 words | Week 1, Days 3 and 4, and Week 2, Days 2, 4, and 5 |
| Boyd Gaming Corporation's Form 10-K for fiscal 2025, as filed, and 99 Item 1A risk factors from the fiscal 2025 10-Ks of Boyd Gaming Corporation, Levi Strauss & Co., and Lamar Media Corp. | Real, public records on sec.gov | Week 2, Days 3 and 4 |
| GloVe 6B word vectors, a subset of 44,558 words at 100 numbers each | Real, public domain: Pennington, Socher, and Manning (2014), https://nlp.stanford.edu/projects/glove/, Public Domain Dedication and License v1.0 | Week 1, Day 4 |
| The two models' outputs on the 8-K sections, and the course's saved LLM responses (66 files) | The course's own, computed once by the course and committed under its MIT license | Week 2, Days 2 and 5, and Week 3 |

The rare 8-K items are rare in the file by the course's sampling design, and the notebooks say so.
Item 5.02 sections name officers and directors; they are counted by item only and no name is printed.
Sources, terms, and changes for every file are in [the data page](../data/README.md).

## What comes next

[Course 8 is Implementing Agentic AI](../course08_agentic_ai/README.md): three weeks from one tool request sent by hand to a desk of agents that writes a morning brief, with every number traced to the tool request that produced it and every request for a view refused.
It reuses this course's first LLM request, replay, pydantic schemas, sentence embeddings, and the three indentures.

For retrieval, [Course 10 is Implementing RAG](../course10_rag/README.md), and it follows Week 3, Day 4 of this course directly: three weeks from five questions a model cannot answer about a 10-K to a question-answering tool over a folder of public filings, where every sentence names the document and page it came from.
You can take it right after this course.

---

<div align="center">

Created by **Jeff Lenamon**

</div>
