<div align="center">

<a href="../README.md"><img src="../assets/readme/landing/course06_neural_networks.png" width="830" alt="Python for Fixed Income. Course 6: Neural Networks. 3 weeks, 15 notebooks, free. Stage 2 of 4, Machine learning. Created by Jeff Lenamon."></a>

[![Python](https://img.shields.io/badge/Python-3.13-17807F?style=for-the-badge&labelColor=0E1B2E&logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Google%20Colab-17807F?style=for-the-badge&labelColor=0E1B2E)](../README.md#run-in-google-colab-with-nothing-to-install)
[![Code: MIT](https://img.shields.io/badge/Code-MIT-17807F?style=for-the-badge&labelColor=0E1B2E)](../LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC_BY_4.0-17807F?style=for-the-badge&labelColor=0E1B2E)](../LICENSE-CONTENT)

**[Before you start](#before-you-start)** &nbsp;·&nbsp; **[The three weeks](#the-three-weeks)** &nbsp;·&nbsp; **[Course map](#course-map)** &nbsp;·&nbsp; **[The capstone](#the-capstone)** &nbsp;·&nbsp; **[What it uses](#what-it-uses)** &nbsp;·&nbsp; **[Course 5](../course05_advanced_ml/README.md)** &nbsp;·&nbsp; **[Course 7](../course07_nlp_and_llms/README.md)** &nbsp;·&nbsp; **[Series front page](../README.md)**

## Course 6: Neural Networks

**Three weeks from one neuron worked out by hand to a network measured against boosting, with every gradient checked against TensorFlow, every setting chosen on rows the report never sees, and every sequence model on the Treasury curve scored on the past and described, never forecast.**

</div>

On day one you take one neuron on the card file, compute its log loss and its gradient by hand, check both against TensorFlow, and walk it downhill one step at a time to Course 4's logistic regression. Three weeks later you build and fit dense networks in Keras; show that one neuron is a logistic regression and that Excel's Solver finds the same weights; choose activations, width, depth, batch size, epochs, optimizer, learning rate, initialization, batch normalization, dropout, L2, early stopping, and class weights one setting at a time, with the seed's own spread as the yardstick; build windows of past changes on the Treasury curve and score SimpleRNN, LSTM, GRU, and one-dimensional convolutions walk-forward against carrying the last value forward; and open a set of held-out years once. Then a colleague asks whether a network beats the LightGBM model you chose on the Taiwanese companies' file, and you answer with paired folds and an interval.

**That is the course: networks fitted, tuned, and compared honestly, on data that is described, never forecast.**

Every model in this course describes a dataset. Nothing in it is a forecast, a rating, or a lending rule. A probability on the card file is a number about that file, never a credit decision about a person; a class-weighted network's output is a score, not a probability; a fitted spread is the network's spread for a bond with those characteristics, never a fair value; and a fitted change on the Treasury curve is how a rule would have scored on a past date, never a view on rates. The honest finding of week 3, that no network beat carrying the last value forward, is taught as the lesson.

Every function goes into a fifth module of your own, `netkit.py`, which imports the `mlkit.py` and `ensemblekit.py` you built in Courses 4 and 5 and never changes them, with a test file that grows every day.

Four habits run through all of it.

| Habit | What it means |
|:---|:---|
| **Closed rows stay closed** | Course 4's and Course 5's splits are rebuilt exactly, and a row an earlier course used as a test row is never scored again. Every setting is chosen on stopping rows carved from the training rows or by folds inside them; the Treasury file's held-out years, 2023 to 2026, are opened once, on day 14. |
| **Excel as the bridge** | Excel has no automatic differentiation, no network training, and no walk-forward routine, and each notebook says so plainly. Then it shows the pieces Excel can do, with the formula beside the Python: a neuron as `SUMPRODUCT` and `EXP`, a gradient step, Solver fitting one neuron, a ReLU as `MAX`, an Adam step, batch normalization by `VAR.P`, inverted dropout, an LSTM step, and a convolution as a weighted moving sum. |
| **The same answer on every run** | One seed, `SEED = 42`, set before every network is built, and one thread for TensorFlow and the maths libraries, so a rerun prints the same digits. The networks are kept small enough that a run on every core prints them too. |
| **Describe, never forecast** | Every model output has a plain name and a list of names it is never given. Case studies end with "What the model shows, and where it fails" instead of recommendations, and a sequence result's description passes a check for forecast words. |

You need Course 5, or the same ground: train, validation, and test rows, cross-validation, out-of-fold thresholds, early stopping on carved rows, class weights, bootstrap intervals, and LightGBM. Each notebook writes the reference `mlkit.py`, `ensemblekit.py`, and the `netkit.py` it starts from into its work folder, so a missing or unfinished module never stops it. This is the sixth course in [Python for Fixed Income](../README.md).

Status: <!-- count:ready -->14<!-- /count --> of <!-- count:total -->14<!-- /count --> notebooks are ready, and so is the capstone.

> This course is educational content created in a personal capacity. Nothing here is investment advice or a recommendation to buy or sell any security. All portfolio data is synthetic.

## Before you start

Setup is on the [series front page](../README.md#start-here). Course 6 runs in the same `.venv` as Courses 1 to 5.

| Step | What to do |
|:---|:---|
| **Install the course's packages** | With the course's `.venv` active, run the install line below. It adds TensorFlow, Keras, and jinja2 to Course 5's pins, and changes none of them. TensorFlow is large: the download is about 350 MB and it takes about 1.5 GB once installed, so allow time and disk space. |
| **If `import tensorflow` fails** | If the last check line below stops with an `ImportError` or `OSError` about a DLL that could not be loaded, Windows is missing the Microsoft Visual C++ runtime, which TensorFlow's files rely on and pip does not install: install the Microsoft Visual C++ Redistributable for x64, a free download from Microsoft, and run the line again. The course has not tested this on a machine without that runtime. |
| **No GPU needed** | Every notebook runs on the CPU within its time budget. TensorFlow has no GPU support on native Windows, and the notebooks say so. Colab offers GPU runtimes; the course names that switch and never requires it. |
| **No API key** | This course needs no key and no account. Every dataset is in the repo. |
| **Keep your folder** | Your `my_bondmath` folder, in your `projects` folder beside the course repo, gains `netkit.py` and its tests beside `mlkit.py` and `ensemblekit.py`. If you skipped the earlier courses, create it with the last line below. |
| **Or use Colab** | Open any notebook in the [course map](#course-map) and click the **Open in Colab** badge. Colab's library versions can differ from the pins, so a printed number may differ in its last digits; the setup cell says so when it happens. At the end of each day, download your files from the Colab file browser. |

```powershell
Set-Location "$HOME\projects\python-fixed-income"
.venv\Scripts\Activate.ps1
python -m pip install -r course06_neural_networks\requirements.txt
python -c "import tensorflow as tf; print(tf.__version__)"
New-Item -ItemType Directory -Force "$HOME\projects\my_bondmath" | Out-Null
```

Each notebook works in a fresh work folder in your temp folder, prints its name, and writes nothing into the course repo. Each day's "Bring It Home" section shows the PowerShell steps that move the day's functions and tests into `my_bondmath`, run the tests, and commit.

Each day's folder holds three files with the same name: the notebook, a short overview PDF to read first, and a solutions notebook. [How a day works](../README.md#how-a-day-works) explains the pattern. As in Courses 2 to 5, every notebook ends in the same order: Excel side by side, save the day with Git, bring it home, then the exercises, with the AI check last. Git keeps the experiment log again: each network's results are committed beside its code. Every model is shown, not only printed: a classifier's confusion matrices as heatmaps for each set of rows the day opens (fit and stopping rows, validation rows on the card file, out-of-fold rows on the bankruptcy files, never a closed test row), its ROC and precision-recall curves beside the other models' with the chosen threshold marked, every fit's loss curves on the fit and stopping rows with the early-stopping epoch marked, a regression's fitted-against-actual and residual plots in bp, starting weights as histograms and gradient norms by layer as bars, and every comparison of models, settings, folds, or seeds as a chart and a formatted table with the best value in each column marked.

## The three weeks

| Week | Theme | By the end you can |
|:---:|:---|:---|
| 1 | From one neuron to a network | Compute a log loss and its gradient by hand and check them against TensorFlow, fit one neuron and show it is a logistic regression, add hidden layers and count their weights, read a pair of loss curves and the epoch early stopping picks, measure how much the seed alone moves a network, and put a network beside logistic regression and LightGBM on the card file with intervals |
| 2 | Training | Choose a loss and a learning rate on a regression, take momentum and Adam steps by hand and match Keras, see why a network starts where it starts and what batch normalization does, make overfitting visible and brake it with L2, dropout, and early stopping, and decide on class weights for a rare outcome by numbers |
| 3 | Sequences and the capstone | Build windows of past changes with no lookahead, score dense, recurrent, and convolutional networks walk-forward on the Treasury curve against carrying the last value forward, open held-out years once, and compare a network with LightGBM on a file you know |

## Course map

<!-- map:start -->

### Week 1: From one neuron to a network

| Day | Notebook | You learn | Status |
|:---:|:---|:---|:---:|
| 1 | [Tensors and Gradients](week1/day1/01_tensors_and_gradients.ipynb) | One neuron on the card file taken apart: its output and mean log loss by hand, its gradient by hand and checked with `tf.GradientTape`, gradient descent by hand set beside Course 4's logistic regression, a learning-rate slider over the loss map, and tensors with their rank, shape and dtype | Ready |
| 2 | [One Neuron Is a Logistic Regression](week1/day2/02_one_neuron_is_a_logistic_regression.ipynb) | Write Day 1's neuron as a one-unit Keras network, watch fit retrace the hand loop, scale 19 card columns on the fit rows, and set the neuron beside scikit-learn's logistic regression weight by weight | Ready |
| 3 | [Hidden Layers and Activations](week1/day3/03_hidden_layers_and_activations.ipynb) | Compute sigmoid, tanh and ReLU and their slopes, place two hinges by hand, read what four fitted units add, count each layer's weights and biases, and keep a bigger network only when it beats the seed's range | Ready |
| 4 | [Batch Size, Epochs, and Loss Curves](week1/day4/04_batch_size_epochs_and_loss_curves.ipynb) | Count the steps in an epoch at any batch size, run Model 5 for 100 epochs and read its two loss curves, let early stopping end the fit and rewind to the best epoch, fan out batch gradients and refit four batch sizes, and measure how far the seed alone moves the score | Ready |
| 5 | [Case Study: A First Network on Credit Card Default](week1/day5/05_case_study_a_first_network_on_credit_card_default.ipynb) | Test four one-setting changes to Model 5 against the seed's own spread on a specification curve, give all 18,000 training accounts an out-of-fold output from a fold loop, set a recall-0.70 threshold without a validation account, score the network once beside the logistic regression and LightGBM with separate and paired bootstrap intervals, and find the defaults every model misses | Ready |

### Week 2: Training

| Day | Notebook | You learn | Status |
|:---:|:---|:---|:---:|
| 1 | [Loss Functions and the Learning Rate](week2/day1/06_loss_functions_and_the_learning_rate.ipynb) | Give a network one linear output and set its weights beside Course 4's line, follow the widest bond into the network and back to bp, charge each miss by the mean squared, mean absolute and Huber losses, find the usable learning rates with a range test, score three networks on five folds against the line's fold range, and read the miss against the number of training bonds | Ready |
| 2 | [Momentum, Adam, and Learning Rate Schedules](week2/day2/07_momentum_adam_and_learning_rate_schedules.ipynb) | Take plain SGD, momentum, Adam with its bias correction and RMSprop apart by hand on two weights and match each to Keras, split a momentum step into its carried part and its push, race the four rules from one start on the loss map, set momentum with a slider, then refit Model 5 with five other optimizers and an exponential-decay schedule and judge each against the seed's spread | Ready |
| 3 | [Initialization and Batch Normalization](week2/day3/08_initialization_and_batch_normalization.ipynb) | Read the Glorot and He starting weights Keras draws, start Model 5 from zeros on purpose, measure each layer's gradient in a six-layer stack, take batch normalization apart by hand, and judge six deeper networks against the seed bar | Ready |
| 4 | [Overfitting, Dropout, and Early Stopping](week2/day4/09_overfitting_dropout_and_early_stopping.ipynb) | Watch a network overfit the Polish file company by company, find the L2 penalty inside Keras's loss, write inverted dropout by hand, keep a brake only when it beats the seed's spread, and score it by five folds beside logistic regression and LightGBM | Ready |
| 5 | [Case Study: Class Weights on Bankruptcy](week2/day5/10_case_study_class_weights_on_bankruptcy.ipynb) | Balanced class weights worked out by hand and passed to `fit`, Keras's weighted loss checked against your own sum, why a weighted network's output is a score, then a case study: weights set beside a threshold on an ROC curve with iso-cost lines, three networks through five folds under a keep rule written first, four models at one recall on DET curves with paired intervals, and the bankruptcies every model misses | Ready |

### Week 3: Sequences and the capstone

| Day | Notebook | You learn | Status |
|:---:|:---|:---|:---:|
| 1 | [Windows and Walk-Forward on the Yield Curve](week3/day1/11_windows_and_walk_forward_on_the_yield_curve.ipynb) | Set the held-out years before any fit, build 20-day windows of the 10 Yr's changes and prove none holds its own date, score zero change and the training mean on five walk-forward folds, walk a small network over them, then read its saliency, a levels refit and a Taylor diagram | Ready |
| 2 | [Recurrent Networks: LSTM and GRU](week3/day2/12_recurrent_networks_lstm_and_gru.ipynb) | Carry a recurrent step along a window by hand and match Keras, open the LSTM's four blocks and the GRU's gates and count each layer's weights, send one pulse through three hand-set units, walk SimpleRNN, LSTM and GRU over Day 11's five folds against zero change, then read how far their fitted changes move, which days they lean on, and a narrower and a wider GRU | Ready |
| 3 | [One-Dimensional Convolutions and Many Tenors](week3/day3/13_one_dimensional_convolutions_and_many_tenors.ipynb) | Slide a filter along a window by hand and match Keras's Conv1D, find the desk's 5-day average inside it, measure which waves a filter keeps, count outputs for width, padding, stride and pooling, walk convolutions on the 10 Yr and on all 11 tenors forward against zero change, read which days and tenors they lean on, and see why every window stops the day before its date | Ready |
| 4 | [Case Study: Sequence Models on the Treasury Curve](week3/day4/14_case_study_sequence_models_on_the_treasury_curve.ipynb) | Write a choice rule on the development years before the held-out Treasury years are read, then open them once, score two sequence networks against zero change block by block, read the gap over every span of months, and test it against the seed and a block-resample interval | Ready |
| 5 | [Course 6 Capstone](week3/day5/course6_capstone.ipynb) | Rebuild Course 5's Taiwan training rows in code, see what each scaler hands a network, climb a ladder of one-setting changes by five folds under a rule written first, set the network beside LightGBM on three fold seeds with paired intervals, read each model's threshold for a recall of 0.70, and find the bankrupt companies both models miss. A [worked version](week3/day5/course6_capstone_solutions.ipynb) sits beside it | Ready |

<!-- map:end -->

## The capstone

Day 5 of week 3 is yours, and it is more than one sitting: plan on two or three. The colleague from Course 5's capstone comes back: you chose LightGBM on the Taiwanese companies' file, a network is what everyone asks about, so on the same rows and by the same folds, does a network do better, and how sure can anyone be? Thirty-three questions take you from your complete module to a written description. Nothing is planted in the file: its two scales, its rare outcome, and the small number of bankrupt rows in each fold are the work. Course 5's test rows stay closed: the whole comparison runs on its training rows, by cross-validation.

You hand in your module with its tests passing, a function that rebuilds Course 5's training rows and checks them, a short description of those rows, a network and its preparation chosen one setting at a time by five folds, a decision on class weights with numbers, LightGBM with Course 5's settings by the same folds, the comparison on three fold seeds with paired differences and bootstrap intervals, thresholds for a recall of 70 percent from out-of-fold outputs, a results workbook, a Git history with one commit per deliverable, a short log of any AI assistant use, and a written description of what the comparison shows and where it fails.

| File | What it is |
|:---|:---|
| [`course6_capstone.ipynb`](week3/day5/course6_capstone.ipynb) | The brief, the questions, and a check cell for every answer that can be checked. A check says correct or not yet, and never shows the answer |
| [`course6_capstone_overview.pdf`](week3/day5/course6_capstone_overview.pdf) | The brief as slides: the scenario, the rows, the deliverables, and how the checks work |
| [`course6_capstone_solutions.ipynb`](week3/day5/course6_capstone_solutions.ipynb) | The worked version, with every decision stated. Open it after you finish |

The description you write is about a historical, anonymised dataset. It is not a credit view on any company, and nothing you build is a rating, a credit decision, or a probability of default for any company going forward.

## What it uses

| Tool | Used for | First appears |
|:---|:---|:---|
| TensorFlow | Tensors, `tf.GradientTape`, and the engine Keras runs on | Week 1, Day 1 |
| Keras | Every network: dense, recurrent, and convolutional layers, optimizers, losses, and early stopping | Week 1, Day 1 |
| scikit-learn | Splits, scalers and transformers fitted on the fit rows only, folds, metrics, and logistic regression | Week 1, Day 1 |
| LightGBM | The boosting model every network is compared with | Week 1, Day 1 |
| pytest and Git | Testing `netkit.py` every day, and keeping each network's results beside its code | Week 1, Day 1 |
| pandas and matplotlib | Tables, loss curves, and charts of every dataset | Week 1, Day 1 |
| `plotkit.py` | Course 4's helper file, which every notebook writes into its work folder unchanged: the course's charts in matplotlib (confusion heatmaps, ROC and precision-recall curves, loss curves, residual plots, bars) and formatted comparison tables with pandas' Styler. You read it and use it; you do not write it, and it is not part of `netkit.py` | Week 1, Day 1 |
| jinja2 | The HTML of the formatted comparison tables (pandas' Styler, through `plotkit.py`) | Week 1, Day 1 |
| openpyxl | Writing results workbooks for Excel | Week 1, Day 5 |
| statsmodels and scipy | Not used directly; Course 4's `mlkit.py` imports them | Week 1, Day 1 |
| XGBoost, imbalanced-learn, SHAP, ipywidgets | Not used; kept from Course 5's pins so one environment runs Courses 4 to 6 | |

Exact versions are pinned in [`requirements.txt`](requirements.txt): TensorFlow 2.21.0, Keras 3.15.1, and jinja2 3.1.6 on top of Course 5's pins, among them numpy 2.5.3, pandas 3.0.6, scikit-learn 1.9.1, LightGBM 4.7.0, and pytest 9.1.1. Git is installed separately (see [Course 2](../course02_bond_math/README.md#before-you-start)).

| Data | Kind | Used in |
|:---|:---|:---|
| Default of Credit Card Clients: 30,000 accounts in Taiwan in 2005 | Real, public: Yeh, I. (2009). Default of Credit Card Clients [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C55S3H. Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | Days 1 to 5, 7, and 8 |
| The benchmark: 821 bonds of 150 issuers, with the rating scale | Synthetic: invented for this series, spreads generated by `tools/make_holdings.py` | Day 6 |
| Polish Companies Bankruptcy, 5th year: 5,910 financial statements | Real, public: Tomczak, S. (2016). Polish Companies Bankruptcy [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5F600. Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | Days 9 and 10 |
| Daily Treasury par yield curve rates, 2015-01-02 to 2026-10-02 | Real, public: U.S. Department of the Treasury, public domain | Days 11 to 14 |
| The UCI Taiwanese bankruptcy file: 6,819 rows of company financial ratios, 1999 to 2009 | Real, public: Taiwanese Bankruptcy Prediction [Dataset]. (2020). UCI Machine Learning Repository. https://doi.org/10.24432/C5004D. Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | The capstone |

Course 6 rebuilds Course 4's splits of the card, benchmark, and Polish files and Course 5's split of the Taiwanese file exactly, and never scores a row an earlier course used as a test row. On the Treasury file it sets its own development years (2015 to 2022) and held-out years (2023 to 2026-10-02) before any network is fitted, and nothing is fitted for or reported at any date after 2026-10-02. The card accounts describe people, so the four columns about them (sex, education, marriage, age) are never model features and no output is grouped by them. Consumer credit in Taiwan in 2005 differs from US credit, and the Polish and Taiwanese companies are each one market and period; every notebook that uses them says so. Course 6 adds no data file. Sources, terms, and changes for every file are in [the data page](../data/README.md).

## What comes next

[Course 7 is NLP, RAG, and LLMs](../course07_nlp_and_llms/README.md): three weeks of text read with Python, from regular expressions and TF-IDF to sentence embeddings and a zero-shot classifier on the CPU, then requests to large language models with the key kept secret, covenant extraction from real indentures with every number checked against the text, retrieval with citations, and a capstone that builds a covenant extraction tool. Your `mlkit` and Course 3's `get_secret` are imported by a new module, `textkit`, and never changed.

---

<div align="center">

Created by **Jeff Lenamon**

</div>
