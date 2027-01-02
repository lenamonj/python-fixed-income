<div align="center">

<a href="../README.md"><img src="../assets/readme/landing/course06_neural_networks.png" width="830" alt="Python for Fixed Income. Course 6: Neural Networks. 3 weeks, 22 notebooks, free. Stage 2 of 4, Machine learning. Created by Jeff Lenamon."></a>

[![Python](https://img.shields.io/badge/Python-3.13-17807F?style=for-the-badge&labelColor=0E1B2E&logo=python&logoColor=white)](https://www.python.org/downloads/)
[![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Google%20Colab-17807F?style=for-the-badge&labelColor=0E1B2E)](../README.md#run-in-google-colab-with-nothing-to-install)
[![Code: MIT](https://img.shields.io/badge/Code-MIT-17807F?style=for-the-badge&labelColor=0E1B2E)](../LICENSE)
[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC_BY_4.0-17807F?style=for-the-badge&labelColor=0E1B2E)](../LICENSE-CONTENT)

**[Before you start](#before-you-start)** &nbsp;·&nbsp; **[The three weeks](#the-three-weeks)** &nbsp;·&nbsp; **[Course map](#course-map)** &nbsp;·&nbsp; **[The capstone](#the-capstone)** &nbsp;·&nbsp; **[What it uses](#what-it-uses)** &nbsp;·&nbsp; **[Course 5C](../course05c_risk_models/README.md)** &nbsp;·&nbsp; **[Course 7](../course07_nlp_and_llms/README.md)** &nbsp;·&nbsp; **[Series front page](../README.md)**

## Course 6: Neural Networks

**Three weeks from one neuron worked out by hand to recurrent and convolutional networks on the Treasury curve and a network set against boosting, every setting kept only when it beats the seed's own spread, and every result described, never forecast.**

</div>

On day one you take one neuron that reads one column of the card file, the September repayment code, and compute its output, its mean log loss, and its gradient by hand.
You check the gradient with TensorFlow's `tf.GradientTape`, walk the neuron downhill one step at a time, and set it beside Course 4's logistic regression.
Three weeks later you build dense networks in Keras and show that one neuron is a logistic regression; add hidden layers and count their weights; read loss curves and stop a fit early; measure how far a new seed alone moves a network; take SGD, momentum, Adam, and RMSprop apart by hand; read starting weights and batch normalization; brake a network with L2 and dropout; weight a rare outcome; and build windows of past changes on the 10 Yr and walk dense, recurrent, and convolutional networks forward against zero change.
Then a colleague asks whether a network ranks the Taiwanese companies of Course 5's capstone better than the LightGBM chosen there, and you answer with five folds, a rule written first, and paired intervals.

**That is the course: networks built, fitted, and compared honestly, on data that is described, never forecast.**

Course 5 boosted trees, and Course 5B scored classical models of the curve walk-forward.
Course 6 fits the same kinds of rows with neural networks, so it needs Course 4's splits and metrics, Course 5's early stopping and class weights, and Course 5B's folds on the Treasury curve.

Every model in this course describes a dataset.
A network's output on the card file is the model's probability of default in that file, never a credit decision about a person; a class-weighted network's output is the model's score, not a probability; and a fitted spread on the benchmark is the network's spread for a bond with those characteristics, never a fair value.
Textbooks call models of a dated series forecasting models; here every fitted change on the Treasury curve is for a past date, from a network fitted on earlier dates only, and never a forecast or a view on rates.

Each notebook is one problem worked from start to finish: a problem statement, the data, the charts, the networks, their scores on rows they never saw, and what they show.
Nothing is built outside the notebook.
The few functions a day reuses are defined on the page, where you can read every line.

Five habits run through all of it.

| Habit | What it means |
|:---|:---|
| **Closed rows stay closed** | Course 4's and Course 5's splits are rebuilt on screen, and a row an earlier course kept for its test is never scored. Every choice is made on stopping rows carved from the training rows or by five folds inside them, and the card file's validation accounts report once per chosen model. On the Treasury curve, Week 3, Day 1 sets the held-out years, 2023-01-03 to 2026-10-02, before any network is fitted, and Week 3, Day 4 opens them once. |
| **The seed is the yardstick** | Week 1, Day 4 measures how far a new seed alone moves a network. From then on a change is kept only when it beats the current model by more than that spread on the stopping rows. When two models are scored on the same held-out rows, the new one is kept only when the whole 95 percent interval of its paired gain sits above zero. The rule is written as a function before any change is scored. |
| **Predict, then run** | Four or five times a notebook stops and asks you to write down a number or sketch a chart before the cell that answers it. The answer is never on the page before the question. |
| **The same answer on every run** | One seed, `SEED = 42`, set again right before every network is built, and one thread for TensorFlow and the maths libraries, so a rerun prints the same digits. Every notebook was run on one thread and on every core and saved only when both printed the same digits. On Week 2, Day 5 one fold of the Polish file can still come out one of two ways from run to run, and the notebook says so. |
| **Describe, never forecast** | Every output has a plain name, said once: the model's probability of default in this file, the model's score, a fitted spread, a fitted change. Case studies end with where the networks miss, not with a recommendation. |

You need Course 5, or the same ground: train, validation, and test rows, five folds, thresholds from out-of-fold outputs, early stopping on stopping rows, class weights, bootstrap intervals, and LightGBM; and for week 3, Course 5B's development and held-out years and its walk-forward folds.
Course 6 follows Course 5C in [Python for Fixed Income](../README.md).

Status: <!-- count:ready -->21<!-- /count --> of <!-- count:total -->21<!-- /count --> notebooks and the capstone are ready.

> This course is educational content created in a personal capacity. Nothing here is investment advice or a recommendation to buy or sell any security. All portfolio data is synthetic.

## Before you start

Setup is on the [series front page](../README.md#start-here).
Course 6 runs in the same `.venv` as Courses 1 to 5C.

| Step | What to do |
|:---|:---|
| **Install the course's packages** | With the course's `.venv` active, run the install line below. It adds TensorFlow, Keras and PyTorch to Course 5's libraries and changes none of the versions they share. TensorFlow is large: the download is about 350 MB and it takes about 1.5 GB once installed, so allow time and disk space. |
| **If `import tensorflow` fails** | If the last line below stops with an `ImportError` or `OSError` about a DLL that could not be loaded, Windows is missing the Microsoft Visual C++ runtime, which TensorFlow's files rely on and pip does not install. Install the Microsoft Visual C++ Redistributable for x64, a free download from Microsoft, and run the line again. The course has not tested this on a machine without that runtime. |
| **No GPU needed** | Every notebook runs on the CPU. TensorFlow has no GPU support on native Windows, and Week 1, Day 1 says so. Colab offers a GPU runtime; Week 1, Day 1 names the switch and no notebook needs it. |
| **No API key** | This course needs no key and no account. Every dataset is in the repo. |
| **Or use Colab** | Open any notebook in the [course map](#course-map) and click the **Open in Colab** badge. Colab's library versions can differ from the pins (its Keras is a little older), so a printed number may differ in its last digits. |

```powershell
Set-Location "$HOME\projects\python-fixed-income"
.venv\Scripts\Activate.ps1
python -m pip install -r course06_neural_networks\requirements.txt
python -c "import tensorflow as tf; print(tf.__version__)"
```

Each notebook reads its data from the repo's `data` folder, or from GitHub in Colab, and writes no file.

Each day's folder holds three files with the same name: the notebook, a short overview PDF to read first, and a solutions notebook.
[How a day works](../README.md#how-a-day-works) explains the pattern.
Every notebook in this course follows Course 4's ladder: a problem statement (the business context, the objectives, and the data dictionary), then numbered sections from Setting Up to Insights and Conclusion, then what you can now do and the exercises, with the AI check last: an answer written in the style of an AI assistant that runs and has one bug to find.
Every network is shown, not only printed: ten or more charts and pictures on a teaching day, among them a computation graph of one account, a cobweb of gradient steps, a network diagram with every weight drawn, a Hinton diagram, a treemap of parameter counts, a specification curve against the seed's spread, a learning-rate range test, optimizer paths on one loss surface, gradient norms layer by layer, an unrolled recurrent cell, LSTM gate traces, a filter sliding over a window, saliency by day and tenor, and DET curves.
Every teaching day has a slider to move, with a still picture under it for where a widget cannot run.

## The three weeks

| Week | Theme | By the end you can |
|:---:|:---|:---|
| 1 | From one neuron to a network | Compute a neuron's log loss and gradient by hand and check them against TensorFlow; fit one neuron in Keras and set it beside scikit-learn's logistic regression; add hidden layers, compute activations and their slopes, and count weights and biases; read loss curves, stop a fit early, and measure the seed's spread; and put a network beside logistic regression and LightGBM with a fold loop, an out-of-fold threshold, and paired intervals |
| 2 | Training | Give a network a linear output and choose its loss and learning rate on the benchmark's spreads; take momentum, Adam, and RMSprop steps by hand and match Keras; read starting weights, gradients by layer, and batch normalization; brake a network on the Polish file with L2 and dropout; and work out class weights for a rare outcome and set them beside a threshold |
| 3 | Sequences and the capstone | Set held-out years before any fit, build windows of the days before each date and prove none holds its own date, walk dense, recurrent, and convolutional networks forward against zero change on one tenor and on 11, open the held-out years once by a rule written first, and set a network beside LightGBM on the Taiwanese companies' training rows |

## Course map

<!-- map:start -->

### Week 1: From one neuron to a network

| Day | Notebook | You learn | Status |
|:---:|:---|:---|:---:|
| 0 | [Your First Neuron](week1_neurons_and_layers/day0_your_first_neuron/0_your_first_neuron.ipynb) | The warm-up, on paper-sized numbers: a neuron that decides whether you ride your bike, a neuron that learns a line through eight bonds by gradient descent, a neuron that gives a company a chance of missing a payment, and a neuron that learns the bike decision from a diary; then twelve activation functions, from the step to Squared ReLU, drawn one by one and side by side, with softmax and SwiGLU. Each example is complete in one cell | Ready |
| 1 | [Tensors and Gradients](week1_neurons_and_layers/day1_tensors_and_gradients/01_tensors_and_gradients.ipynb) | One neuron on the card file taken apart: its output and mean log loss by hand, its gradient by hand and checked with `tf.GradientTape`, gradient descent by hand set beside Course 4's logistic regression, a learning-rate slider over the loss map, and tensors with their rank, shape and dtype | Ready |
| 2 | [One Neuron Is a Logistic Regression](week1_neurons_and_layers/day2_neuron_as_logistic/02_one_neuron_is_a_logistic_regression.ipynb) | Write Day 1's neuron as a one-unit Keras network, watch fit retrace the hand loop, scale 19 card columns on the fit rows, and set the neuron beside scikit-learn's logistic regression weight by weight | Ready |
| 3 | [Hidden Layers and Activations](week1_neurons_and_layers/day3_hidden_layers/03_hidden_layers_and_activations.ipynb) | Compute sigmoid, tanh and ReLU and their slopes, place two hinges by hand, read what four fitted units add, count each layer's weights and biases, and ask of a bigger network whether it beats the seed's range, on one run and then on the average of five | Ready |
| 3b | [Backpropagation by Hand, Then PyTorch](week1_neurons_and_layers/day3b_backpropagation/03b_backpropagation_by_hand_then_pytorch.ipynb) | Follow the blame for one wrong answer back through a hidden layer by hand, train the same kind of network in NumPy and watch its border bend, then get the same numbers from PyTorch | Ready |
| 4 | [Batch Size, Epochs, and Loss Curves](week1_neurons_and_layers/day4_epochs_and_loss_curves/04_batch_size_epochs_and_loss_curves.ipynb) | Count the steps in an epoch at any batch size, run Model 5 for 100 epochs and read its two loss curves, let early stopping end the fit and rewind to the best epoch, fan out batch gradients and refit four batch sizes, and measure how far the seed alone moves the score | Ready |
| 4b | [PyTorch in Practice](week1_neurons_and_layers/day4b_pytorch/04b_pytorch_in_practice.ipynb) | Feed a network from a `DataLoader`, score it with the right switches, keep its best epoch, save it so another program gets the same answer, pick up a stopped run, run the same code on a CPU or a GPU, and see why code at work leaves the sigmoid out of the network, with AdamW, a learning-rate schedule and gradient clipping each put in its place | Ready |
| 5 | [Case Study: A First Network on Credit Card Default](week1_neurons_and_layers/day5_case_first_network/05_case_study_a_first_network_on_credit_card_default.ipynb) | Test four one-setting changes to Model 5 against the seed's own spread on a specification curve, give all 18,000 training accounts an out-of-fold output from a fold loop, set a recall-0.70 threshold without a validation account, score the network once beside the logistic regression and LightGBM with separate and paired bootstrap intervals, and find the defaults every model misses | Ready |

### Week 2: Training

| Day | Notebook | You learn | Status |
|:---:|:---|:---|:---:|
| 1 | [Loss Functions and the Learning Rate](week2_training_networks/day1_loss_and_learning_rate/06_loss_functions_and_the_learning_rate.ipynb) | Give a network one linear output and set its weights beside Course 4's line, follow the widest bond into the network and back to bp, charge each miss by the mean squared, mean absolute and Huber losses, find the usable learning rates with a range test, test three networks against Course 4's line bond by bond, see how one column worked out from the yield would have handed a network the win, and read the miss against the number of training bonds | Ready |
| 2 | [Momentum, Adam, and Learning Rate Schedules](week2_training_networks/day2_momentum_and_adam/07_momentum_adam_and_learning_rate_schedules.ipynb) | Take plain SGD, momentum, Adam with its bias correction and RMSprop apart by hand on two weights and match each to Keras, split a momentum step into its carried part and its push, race the four rules from one start on the loss map, set momentum with a slider, then refit Model 5 with five other optimizers and an exponential-decay schedule and judge each against the seed's spread, and see why momentum wins in a long narrow valley | Ready |
| 3 | [Initialization and Batch Normalization](week2_training_networks/day3_batch_normalization/08_initialization_and_batch_normalization.ipynb) | Read the Glorot and He starting weights Keras draws, start Model 5 from zeros on purpose, measure each layer's gradient in a six-layer stack, take batch normalization apart by hand, and judge six deeper networks against the seed bar | Ready |
| 4 | [Overfitting, Dropout, and Early Stopping](week2_training_networks/day4_overfitting_and_dropout/09_overfitting_dropout_and_early_stopping.ipynb) | Watch a network overfit the Polish file company by company, find the L2 penalty inside Keras's loss, write inverted dropout by hand, keep a brake only when it beats the seed's spread, and score it by five folds beside logistic regression and LightGBM | Ready |
| 5 | [Case Study: Class Weights on Bankruptcy](week2_training_networks/day5_case_bankruptcy/10_case_study_class_weights_on_bankruptcy.ipynb) | Balanced class weights worked out by hand and passed to `fit`, Keras's weighted loss checked against your own sum, why a weighted network's output is a score, then a case study: weights set beside a threshold on an ROC curve with iso-cost lines, three networks through five folds under a keep rule written first, four models at one recall on DET curves with paired intervals, and the bankruptcies every model misses | Ready |

### Week 3: Sequences and the capstone

| Day | Notebook | You learn | Status |
|:---:|:---|:---|:---:|
| 1 | [Windows and Walk-Forward on the Yield Curve](week3_sequences_and_transformers/day1_windows_on_the_curve/11_windows_and_walk_forward_on_the_yield_curve.ipynb) | Set the held-out years before any fit, build 20-day windows of the 10 Yr's changes and prove none holds its own date, score zero change and the training mean on five walk-forward folds, walk a small network over them, then read its saliency, a levels refit and a Taylor diagram | Ready |
| 2 | [Recurrent Networks: LSTM and GRU](week3_sequences_and_transformers/day2_lstm_and_gru/12_recurrent_networks_lstm_and_gru.ipynb) | Carry a recurrent step along a window by hand and match Keras, open the LSTM's four blocks and the GRU's gates and count each layer's weights, send one pulse through three hand-set units, walk SimpleRNN, LSTM and GRU over Day 1's five folds against zero change, then read how far their fitted changes move, which days they lean on, and a narrower and a wider GRU | Ready |
| 3 | [One-Dimensional Convolutions and Many Tenors](week3_sequences_and_transformers/day3_convolutions/13_one_dimensional_convolutions_and_many_tenors.ipynb) | Slide a filter along a window by hand and match Keras's Conv1D, find the desk's 5-day average inside it, measure which waves a filter keeps, count outputs for width, padding, stride and pooling, walk convolutions on the 10 Yr and on all 11 tenors forward against zero change, read which days and tenors they lean on, and see why every window stops the day before its date | Ready |
| 3a | [Networks That Read Pictures](week3_sequences_and_transformers/day3a_reading_pictures/13a_networks_that_read_pictures.ipynb) | Type a yield curve as a table of numbers, slide a filter over it by hand, train a small convolutional network beside a dense one on drawn curves, make more pictures from the ones you have, and teach it new shapes from a few examples | Ready |
| 3b | [Build a Small Transformer](week3_sequences_and_transformers/day3b_transformer/13b_build_a_small_transformer.ipynb) | Work attention out by hand on four words, cover the future with a mask, lose the word order and get it back, then train a 10,635-weight language model on invented desk sentences and see where its two heads look | Ready |
| 3c | [From Autoencoders to Diffusion](week3_sequences_and_transformers/day3c_diffusion/13c_from_autoencoders_to_diffusion.ipynb) | Squeeze a yield curve into two numbers, draw curves nobody has seen, pull a picture out of pure noise with a small diffusion model, and check generated data before anyone uses it | Ready |
| 4 | [Case Study: Sequence Models on the Treasury Curve](week3_sequences_and_transformers/day4_case_treasury_sequences/14_case_study_sequence_models_on_the_treasury_curve.ipynb) | Write a choice rule on the development years before the held-out Treasury years are read, then open them once for two sequence networks, score both against zero change block by block and on the measure they were fitted on, read the gap over every span of months, and test it against the seed and a block-resample interval | Ready |
| 4b | [Learning by Trial and Reward](week3_sequences_and_transformers/day4b_reinforcement_learning/14b_learning_by_trial_and_reward.ipynb) | Reinforcement learning from the start: learn which dealer to call, teach a robot a floor with one update done by hand, train a small network to sell in slices, and see what a careless reward does | Ready |
| 5 | [Course 6 Capstone](week3_sequences_and_transformers/day5_capstone/course6_capstone.ipynb) | Rebuild Course 5's Taiwan training rows in code, see what each scaler hands a network, climb a ladder of one-setting changes by five folds under a rule written first, set the network beside LightGBM on three fold seeds with paired intervals, read each model's threshold for a recall of 0.70, and find the bankrupt companies both models miss. A [worked version](week3_sequences_and_transformers/day5_capstone/course6_capstone_solutions.ipynb) sits beside it | Ready |

<!-- map:end -->

## The capstone

Week 3, Day 5 is yours.
The analyst from Course 5's capstone ranked the Taiwanese companies by their risk of bankruptcy and chose LightGBM.
The PM now asks whether a neural network would rank them better, and with only 176 bankrupt companies among the 5,455 training rows, how sure anyone can be of the answer.

You rebuild Course 5's training rows in code and leave its 1,364 test rows closed.
You see what a scaler hands a network when one column holds small ratios and values in the billions, write the fold loop once as a function, and climb a ladder of one-setting changes by five folds under a keep rule written before any score is read.
Then you set the network beside LightGBM on three fold seeds with paired intervals, read each model's threshold for a recall of 0.70 from its out-of-fold outputs, and describe the bankrupt companies both models miss.

| File | What it is |
|:---|:---|
| [`course6_capstone.ipynb`](week3_sequences_and_transformers/day5_capstone/course6_capstone.ipynb) | The brief, the questions, and a check line for every answer that can be checked. A check compares a fingerprint of your answer with a stored one, so it says correct or not yet and no answer is on the page |
| [`course6_capstone_overview.pdf`](week3_sequences_and_transformers/day5_capstone/course6_capstone_overview.pdf) | The brief as slides: the problem, the rows, and what each part of the work asks |
| [`course6_capstone_solutions.ipynb`](week3_sequences_and_transformers/day5_capstone/course6_capstone_solutions.ipynb) | The worked version, with every decision stated. Open it after you finish |

What you write describes a historical, anonymised dataset of one market in one period.
It is not a credit view on any company, and nothing you build is a rating, a credit decision, or a probability of default for any company going forward.

## What it uses

| Tool | Used for | First appears |
|:---|:---|:---|
| TensorFlow | Tensors, `tf.GradientTape`, and the engine Keras runs on | Week 1, Day 1 |
| pandas, numpy, matplotlib, and seaborn | Tables, hand computations, and every chart | Week 1, Day 1 |
| scikit-learn | The splits, scalers and transformers fitted on the fit rows only, the folds, the metrics, and logistic regression | Week 1, Day 1 |
| statsmodels | Course 4's logistic regression on Week 1, Day 1 and Week 2, Day 2, and the autocorrelation of the 10 Yr's changes on Week 3, Day 1 | Week 1, Day 1 |
| ipywidgets | The sliders | Week 1, Day 1 |
| Keras | Nearly every network: dense, recurrent, and convolutional layers, losses, optimizers, schedules, and early stopping | Week 1, Day 2 |
| PyTorch | Backpropagation checked against the hand version, and the small transformer | Week 1, Day 3b |
| LightGBM | The boosting model a network is set beside | Week 1, Day 5 |
| scipy | The normal-deviate axes of the DET curves | Week 2, Day 5 |

Exact versions are pinned in [`requirements.txt`](requirements.txt), TensorFlow 2.21.0 and Keras 3.15.1 among them.
The file pins only what this course's notebooks import; the series' `requirements.txt` at the top of the repo installs every course at once.

| Data | Kind | Used in |
|:---|:---|:---|
| Default of Credit Card Clients: 30,000 accounts in Taiwan in 2005 | Real, public: Yeh, I. (2009). Default of Credit Card Clients [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C55S3H. Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | Week 1 and Week 2, Days 2 and 3 |
| The benchmark: 821 bonds of 150 issuers, with the rating scale | Synthetic: invented for this series, spreads generated by `tools/make_holdings.py` | Week 2, Day 1 |
| Polish Companies Bankruptcy, 5th year: 5,910 financial statements | Real, public: Tomczak, S. (2016). Polish Companies Bankruptcy [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5F600. Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | Week 2, Days 4 and 5 |
| Daily Treasury par yield curve rates, 2015-01-02 to 2026-10-02 | Real, public: U.S. Department of the Treasury, public domain | Week 3, Days 1 to 4 |
| The UCI Taiwanese bankruptcy file: 6,819 rows of company financial ratios, 1999 to 2009 | Real, public: Taiwanese Bankruptcy Prediction [Dataset]. (2020). UCI Machine Learning Repository. https://doi.org/10.24432/C5004D. Licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | The capstone |

Course 6 rebuilds Course 4's splits of the card, benchmark, and Polish files and Course 5's split of the Taiwanese file, and never scores a row an earlier course kept for its test.
On the Treasury file it uses Course 5B's cut: the 2,001 rows from 2015 to 2022 are the development years, where every network is fitted, scored, and chosen on five walk-forward folds of 252 dates, and the 939 rows from 2023 on are the held-out years, opened once, on Week 3, Day 4.
The card accounts describe people, so the four columns about them (sex, education, marriage, age) are never model features and no output is grouped by them.
Consumer credit in Taiwan in 2005 differs from US credit, and the Polish and Taiwanese companies are each one market and period; the notebooks that use them say so.
Course 6 adds no data file.
Sources and terms for every file are in [the data page](../data/README.md).

## What comes next

[Course 7 is NLP, RAG, and LLMs](../course07_nlp_and_llms/README.md): three weeks of text read with Python, from regular expressions and TF-IDF to sentence embeddings and a zero-shot classifier on the CPU, then requests to large language models with the key kept secret, covenant extraction from real indentures with every number checked against the text, and retrieval with citations.

---

<div align="center">

Created by **Jeff Lenamon**

</div>
