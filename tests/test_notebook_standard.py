"""Every notebook follows one standard, so the series reads as one piece of work. A course joins COURSES at its pass.

The standard itself is in COURSE1_SPEC.md under "The notebook standard". Jeff, 2026-11-02: "assure there is a
standardization we are following otherwise it shows we are not professional".
"""
import re
import sys
from pathlib import Path

import nbformat
import pytest

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "tools"))
from workbook.explain import gaps  # noqa: E402

COURSES = ["course01_python_foundations", "course02_bond_math", "course03_market_data", "course04_machine_learning", "course05_advanced_ml"]
TEACHING = sorted(
    path for course in COURSES for path in (REPO / course).glob("week*/day*/*.ipynb")
    if not path.stem.endswith("_solutions")
)
SMALL_WORDS = {"a", "an", "and", "as", "at", "but", "by", "for", "in", "nor", "of", "on", "or", "per", "the", "to", "vs"}
LIBRARY_NAMES = {"os", "csv", "pathlib", "merge", "concat", "apply", "pandas", "plotly", "pivot_table", "pytest", "bp", "sqlite3", "t-SNE"}
INSTALL_HEADINGS = {"Before You Start: Install the Libraries", "Before You Start: Nothing to Install"}
LEAD_IN = "By the end of this notebook, you can:"
WITHIN_TITLE = re.compile(r"\b(with|from|into|over)\b")
# Code spans may teach f-strings, so a format code is only a fault in prose. A dictionary lookup is a fault anywhere.
CODE_TEXT = re.compile(r"```.*?```|`[^`\n]*`|<code>.*?</code>|\$\$.*?\$\$", re.S)
UNFILLED = re.compile(r"\{[A-Za-z_]\w*(?:\[|\(|!r|:[,+.0-9]*[a-z%]\})")
UNFILLED_LOOKUP = re.compile(r"\{[A-Za-z_]\w*\[['\"]")
# Jeff 2026-11-07: from Course 4 on, notebooks follow his sample template; a day joins this set when rebuilt
NEW_STYLE = {"07b_bayes_theorem", "03b_credit_var_on_the_book", "04b_pytorch_in_practice", "14b_an_agent_that_asks_first", "04b_code_like_a_professional", "12b_fewer_columns_better_model", "13a_networks_that_read_pictures", "13c_from_autoencoders_to_diffusion", "14b_learning_by_trial_and_reward", "14b_fine_tuning_with_lora", "14b_a_range_instead_of_a_number", "07a_async_python_simply", "07b_your_first_mcp_server", "course10_capstone", "14_serving_the_retriever_and_what_it_costs", "12_llm_judges_and_their_limits", "11_retrieval_evaluation_recall_and_mrr", "14_case_study_sequence_models_on_the_treasury_curve", "13_index_refresh_and_corpus_drift", "08_tuning_the_pipeline_a_results_grid", "10_case_study_prompts_that_must_cite", "13_one_dimensional_convolutions_and_many_tenors", "course6_capstone", "07_reranking_with_a_cross_encoder", "09_metadata_filters_and_many_documents", "01_build_your_own_coding_agent", "12_recurrent_networks_lstm_and_gru", "06_bm25_and_hybrid_search", "10_case_study_class_weights_on_bankruptcy", "05_case_study_the_first_rag_pipeline", "04_embeddings_and_a_vector_index", "11_windows_and_walk_forward_on_the_yield_curve", "03_chunking_size_and_overlap", "02_a_filing_as_pages_and_items", "01_five_questions_without_retrieval", "09_overfitting_dropout_and_early_stopping", "08_initialization_and_batch_normalization", "course9_capstone", "14_secrets_limits_and_a_cost_meter", "13_model_files_and_drift", "11_docker_one_image_everywhere", "12_request_logs_and_monitoring", "07_momentum_adam_and_learning_rate_schedules", "06_loss_functions_and_the_learning_rate", "10_case_study_the_desk_on_a_hugging_face_space", "09_streamlit_and_gradio_front_ends", "08_the_credit_desk_as_a_service", "07_deploying_the_service_to_vercel", "06_fastapi_a_bond_math_service", "05_case_study_bondmath_through_ci", "04_what_the_server_installs", "05_case_study_a_first_network_on_credit_card_default", "03_ci_with_github_actions", "02_branches_and_pull_requests", "04_batch_size_epochs_and_loss_curves", "01_deployment_and_your_accounts", "03_hidden_layers_and_activations", "10_case_study_where_the_classifier_and_the_transformer_disagree", "02_one_neuron_is_a_logistic_regression", "07_zero_shot_classification_against_tf_idf", "course8_capstone", "course7_capstone", "14_guardrails_and_cost_control", "08_clustering_10k_risk_factors", "13_evals", "14_rag_over_an_indenture", "12_memory_and_state", "11_an_orchestrator_and_specialists", "10_case_study_a_macro_agent_on_two_statements", "09_the_framework", "08_mcp_connecting_data_sources", "07_document_tools", "06_sentence_embeddings_and_semantic_search", "06_market_data_tools", "05_case_study_a_risk_agent_on_the_synthetic_book", "09_reading_edgar", "0_your_first_neuron", "01_tensors_and_gradients", "04_structured_answers_and_traced_numbers", "05_case_study_fomc_statement_tone_over_time", "04_word_embeddings", "13_covenants_2_baskets_carve_outs_and_two_vintages", "03_tools_from_your_toolkit", "02_the_agent_loop_by_hand", "03_classifying_8k_items_with_tf_idf", "12_covenants_1_the_anatomy_of_an_indenture", "01_what_an_agent_is", "02_bag_of_words_and_tf_idf", "11_first_llm_call", "01_text_in_python_fomc_statements_and_an_indenture", "course5c_capstone", "09_case_study_monitoring_a_credit_model", "05_case_study_hazard_models", "04_survival_curves_and_kaplan_meier", "08_population_stability_and_drift", "03_correlated_defaults_and_the_loss_distribution", "07_isolation_forest_and_local_outlier_factor", "02_historical_simulation_and_var", "06_outliers_robust_rules", "01_monte_carlo_foundations", "course5b_capstone", "09_two_series_cointegration_and_mean_reversion", "08_lag_features_and_gradient_boosting", "07_volatility_clustering_and_garch", "06_exponential_smoothing", "05_case_study_ar_and_arima_on_the_curve", "04_autocorrelation_acf_and_pacf", "03_stationarity_and_differencing", "02_frequency_lags_and_the_naive_baselines", "01_missing_data_gaps_and_corrections", "course5_capstone", "14_shap_values", "13_resampling_smote_and_class_weights", "12_feature_engineering_on_financial_ratios", "11_randomized_search_and_honest_tuning", "10_case_study_boosting_on_credit_card_default", "09_lightgbm_and_stacking", "08_xgboost_regularization_and_early_stopping", "07_gradient_boosting_from_residuals", "06_adaboost", "05_case_study_bagging_and_the_spread_cross_section", "04_impurity_and_permutation_importance", "03_random_forests", "02_bagging_and_out_of_bag_scores", "01_tree_instability_and_the_bootstrap", "course4_capstone", "14_pca_and_t_sne", "13_hierarchical_clustering_and_cluster_profiling", "12_scaling_and_k_means", "11_dated_data_and_walk_forward_validation", "10_case_study_credit_card_default", "09_decision_trees", "09b_classic_models_side_by_side", "13b_finding_groups", "03b_backpropagation_by_hand_then_pytorch", "13b_build_a_small_transformer", "01b_the_python_you_will_meet_later", "08_roc_curves_and_choosing_a_threshold", "07_confusion_matrix_precision_and_recall", "06_logistic_regression_and_odds", "05_case_study_ridge_lasso_and_the_spread_cross_section", "05b_choosing_alpha_and_the_split_by_issuer", "04_regression_assumptions_and_log_spreads", "03_coefficients_p_values_and_multicollinearity", "01_the_ml_workflow_and_simple_regression", "02_multiple_regression_and_dummy_variables", "0_start_here", "01_python_for_fixed_income_intro",
             "01_part2_python_for_fixed_income_intro", "02_files_and_folders",
             "03_debugging", "04_classes_a_bond_object", "05_case_study_a_small_portfolio",
             "06_numpy", "06_part2_numpy",
             "07_pandas_series_and_dataframes", "07_part2_pandas_series_and_dataframes",
             # the rest of Course 1, added up front (2026-11-07) so two build teams never edit this line at once
             "08_pandas_combining_and_loading", "08_part2_pandas_combining_and_loading",
             "09_case_study_first_look_at_the_data", "10_case_study_joining_the_tables",
             "11_visualization", "12_visualization_more", "13_exploratory_data_analysis",
             "14_case_study_treasury_yields", "15_case_study_trade_blotter",
             "16_case_study_consumer_credit", "17_analyzing_text", "17_part2_analyzing_text",
             "18_case_study_statement_sentiment", "19_from_notebook_to_module", "course1_project",
             # the second bonus, Python Tricks for the Desk, taken after Course 1
             "01_python_tricks_for_the_desk", "02_where_this_goes",
             # Course 2 as redesigned
             "01_time_value_of_money", "02_cash_flows_and_price_from_yield",
             "03_the_price_yield_relationship", "04_yield_from_price", "05_case_study_a_new_issue_calendar",
             "06_dates_and_coupon_schedules", "07_day_counts_and_accrued_interest", "08_clean_and_dirty_price",
             "09_duration_and_dv01", "10_case_study_convexity_and_the_september_book",
             "11_treasury_curve_interpolation", "12_spread_over_the_curve",
             "13_spread_duration_and_dts", "14_portfolio_aggregation_and_scenarios", "course2_capstone",
             # Course 3 as redesigned, a stem added as each notebook is pushed
             "01_apis_keys_and_secrets", "02_json_and_the_fred_api", "03_market_calendars_and_cleaning",
             "04_resampling_and_the_as_of_value", "05_case_study_the_market_dataset",
             "06_changes_in_bp_and_percent", "07_rolling_windows_and_volatility",
             "09_slopes_and_butterflies", "10_case_study_three_years_of_curve_and_spreads",
             "11_sql_with_sqlite3", "12_sql_joins_and_time_series", "13_working_with_an_ai_assistant",
             "14_the_daily_market_snapshot", "course3_capstone",
             "08_z_scores_and_percentile_ranks"}
# A course mid-pass joins notebook by notebook: each rebuilt notebook is held to the standard from its release
IN_PASS = ["course05b_time_series", "course05c_risk_models", "course07_nlp_and_llms", "course08_agentic_ai", "course06_neural_networks", "course09_deployment", "course10_rag", "course_bonus_coding_agent", "course01b_python_tricks"]
TEACHING += sorted(
    path for course in IN_PASS for path in (REPO / course).glob("week*/day*/*.ipynb")
    if path.stem in NEW_STYLE
)


def ids(path: Path) -> str:
    return path.stem


def is_project(path: Path) -> bool:
    return path.stem == "course1_project" or path.stem.endswith("_capstone")


def in_course_1(path: Path) -> bool:
    return "course01" in str(path)


def course_number(path: Path) -> int:
    folder = path.relative_to(REPO).parts[0]
    # the Bonus course has no number in its folder name: it follows Course 10
    if folder == "course_bonus_coding_agent":
        return 11
    return int(re.match(r"course(\d+)", folder).group(1))


def is_case_study(path: Path) -> bool:
    return "case_study" in path.stem


def new_style_ml(path: Path) -> bool:
    """Course 4 on, rebuilt on Course 4 Day 1's ladder (Jeff's sample template): case studies and the capstone too."""
    return path.stem in NEW_STYLE and course_number(path) >= 4


def number(path: Path) -> int:
    return int(re.match(r"\d+", path.stem).group())


def test_every_week_and_day_folder_names_its_topic():
    """Jeff, 2026-12-29: a student reads the folder list and knows what is inside, week2_classification/day2b_bayes_theorem."""
    folders = [folder for course in COURSES for week in (REPO / course).glob("week*") for folder in (week, *week.iterdir()) if folder.is_dir()]
    unnamed = [folder.relative_to(REPO).as_posix() for folder in folders
               if not re.fullmatch(r"(week[1-9]|day[0-9](_part2|[a-c])?)_[a-z][a-z0-9_]+", folder.name)]
    assert folders and not unnamed


def markdown(path: Path) -> list[str]:
    return [cell.source for cell in nbformat.read(path, as_version=4).cells if cell.cell_type == "markdown"]


def headings(path: Path, level: int) -> list[str]:
    return re.findall(rf"^{'#' * level} (.+)$", "\n".join(markdown(path)), re.M)


def expected_label(path: Path) -> str:
    week = re.search(r"week(\d)", str(path)).group(1)
    lettered = re.match(r"day(\d[a-c])_", path.parent.name)
    if lettered and f"Week {week}, Day {lettered[1]}." in markdown(path)[1]:
        return f"Week {week}, Day {lettered[1]}."
    day, part = re.search(r"day(\d)(_part2)?", str(path).replace("\\", "/").split("/week")[1]).groups()
    if "_part" in path.stem or "Part 1" in markdown(path)[1].split("\n")[0]:
        return f"Week {week}, Day {day}, Part {2 if part else 1}."
    # a lettered folder (day2a, day2b) that calls itself a part is the part its place among the day's folders makes it
    if re.search(rf"^Week {week}, Day {day}[,.] Part [0-9]", markdown(path)[1], re.M):
        folders = sorted(folder.name for folder in path.parents[1].glob(f"day{day}*"))
        return f"Week {week}, Day {day}, Part {folders.index(path.parent.name) + 1}."
    return f"Week {week}, Day {day}."


# lines whose days are not lessons: holidays, and the days of a 20-day window of yields in Course 6's convolution lesson
NOT_LESSONS = r"\(data:[^)]*\)|(?:Labor|Veterans) Day \d+|Days \d+ to \d+(?=: \{| Alike| are nearly identical)"


LESSONS = sorted(path for path in REPO.glob("course*/week*/day*/*.ipynb") if not path.stem.endswith("_solutions"))


@pytest.mark.parametrize("path", LESSONS, ids=lambda path: f"{path.relative_to(REPO).parts[0]}-{path.stem}")
def test_a_lesson_names_a_day_by_its_folder(path):
    """Jeff, 2026-12-30: "Technically there is no course 4 day 7 but I see it in week 2 day 2". No week has a Day 6,
    and a day of another course names its week."""
    for file in (path, path.with_name(f"{path.stem}_solutions.ipynb")):
        text = "\n".join(cell.source for cell in nbformat.read(file, as_version=4).cells)
        text = re.sub(NOT_LESSONS, "", text)
        past = re.findall(r"\bDay(?:s (?:\d+[a-c]?(?:, | and | to ))*| )(?:[6-9]|[1-9]\d)\b(?!\.\d)[^\n]{0,40}", text)
        assert not past, f"{file.name}: {past}"
        weekless = re.findall(r"\bCourse \d+[A-C]?(?:'s)?,? Days? [1-9][^\n]{0,40}", text)
        assert not weekless, f"{file.name}: {weekless}"


@pytest.mark.parametrize("page", sorted(REPO.glob("course*/README.md")), ids=lambda page: page.parent.name)
def test_a_course_page_names_a_day_by_its_folder(page):
    page = page.read_text(encoding="utf-8")
    assert not re.findall(r"\bDays? (?:\d+[a-c]?(?:,? and |, | to ))*(?:[6-9]|1\d)\b[^\n]{0,40}", page)


def title_cased(heading: str) -> bool:
    words = re.sub(r"`[^`]*`", "", heading).replace(":", " ").split()
    for word in words:
        bare = word.strip("?.,()'")
        if bare.lower() in SMALL_WORDS or bare in LIBRARY_NAMES or not bare or not bare[0].isalpha():
            continue
        if bare[0].islower():
            return False
    return True


def test_the_four_splits_are_in_place():
    stems = {path.stem for path in TEACHING}
    assert {"06_part2_numpy", "07_part2_pandas_series_and_dataframes", "08_part2_pandas_combining_and_loading",
            "17_part2_analyzing_text"} <= stems


@pytest.mark.parametrize("path", TEACHING, ids=ids)
def test_title_is_title_case(path):
    assert title_cased(headings(path, 1)[0]) and not WITHIN_TITLE.search(headings(path, 1)[0])


@pytest.mark.parametrize("path", TEACHING, ids=ids)
def test_no_builder_placeholder_reaches_the_student(path):
    for cell in markdown(path):
        prose = CODE_TEXT.sub("", cell)
        assert not UNFILLED.search(prose) and not UNFILLED_LOOKUP.search(cell), cell[:200]


@pytest.mark.parametrize("path", TEACHING, ids=ids)
def test_each_notebook_has_its_solutions_and_overview(path):
    assert path.with_name(path.stem + "_solutions.ipynb").exists()
    assert path.with_name(path.stem + "_overview.pdf").exists()


@pytest.mark.parametrize("path", TEACHING, ids=ids)
def test_opening(path):
    cells = nbformat.read(path, as_version=4).cells
    title = cells[1].source
    assert title.startswith("# ")
    assert expected_label(path) in title
    assert "educational content created in a personal capacity" in title
    assert "colab.research.google.com" in title


# Jeff, 2026-11-07: the new style has no install cell; requirements.txt and Colab cover it
@pytest.mark.parametrize("path", [p for p in TEACHING if p.stem not in NEW_STYLE], ids=ids)
def test_first_section_is_the_install_section(path):
    assert headings(path, 2)[0] in INSTALL_HEADINGS


@pytest.mark.parametrize("path", [p for p in TEACHING if not is_project(p)], ids=ids)
def test_sections_carry_the_notebook_number(path):
    for heading in headings(path, 2) + headings(path, 3):
        found = re.match(r"(\d+)\.(\d+)", heading)
        if found:
            assert int(found.group(1)) == number(path), heading
            assert found.group(2) != "0", heading


@pytest.mark.parametrize("path", TEACHING, ids=ids)
def test_headings_are_title_case(path):
    wrong = [heading for heading in headings(path, 2) + headings(path, 3) + headings(path, 4)
             if not heading.startswith("Exercise") and not title_cased(heading)]
    assert wrong == []


@pytest.mark.parametrize("path", [p for p in TEACHING if not is_project(p)], ids=ids)
def test_ending(path):
    level_two = [heading for heading in headings(path, 2) if heading != "Tidying Up"]
    assert level_two[-3:] == ["You Can Now", "Exercises", "Congratulations!"]
    if is_case_study(path) and in_course_1(path):
        assert level_two[-4] == "Summary"


@pytest.mark.parametrize("path", [p for p in TEACHING if is_project(p)], ids=ids)
def test_project_ends_on_the_closing(path):
    assert headings(path, 2)[-1] == "Congratulations!"


@pytest.mark.parametrize("path", TEACHING, ids=ids)
def test_last_cell_is_the_closing(path):
    last = nbformat.read(path, as_version=4).cells[-1]
    assert last.cell_type == "markdown" and last.source.startswith("## Congratulations!")


@pytest.mark.parametrize("path", [p for p in TEACHING if not is_project(p)], ids=ids)
def test_you_can_now_is_a_list_under_its_lead_in(path):
    cell = next(source for source in markdown(path) if source.startswith("## You Can Now"))
    assert LEAD_IN in cell
    assert len(re.findall(r"^\* ", cell, re.M)) >= 3


@pytest.mark.parametrize("path", [p for p in TEACHING if not is_project(p)], ids=ids)
def test_last_exercise_is_an_ai_check(path):
    exercises = [heading for heading in headings(path, 3) if heading.startswith("Exercise")]
    assert exercises[-1].endswith(": AI check")
    assert all(re.fullmatch(r"Exercise \d+(: AI check)?", heading) for heading in exercises)


@pytest.mark.parametrize("path", [p for p in TEACHING if is_case_study(p) and not new_style_ml(p)], ids=ids)
def test_case_study_opens_with_the_problem_definition(path):
    assert "Problem Definition" in headings(path, 2)
    level_three = headings(path, 3)
    start = level_three.index("Context")
    assert level_three[start:start + 4] == ["Context", "Objective", "The Data", "How We Will Work"]


@pytest.mark.parametrize("path", [p for p in TEACHING if not is_case_study(p) and not is_project(p) and not new_style_ml(p)],
                         ids=ids)
def test_hands_on_notebook_has_a_scenario_before_its_first_section(path):
    sources = markdown(path)
    # Courses 1 to 3 as redesigned: no install section, so the scenario sits between the title and section 1
    if path.stem in NEW_STYLE and course_number(path) <= 3:
        # sources[0] is the banner, sources[1] the title; a scenario cell sits before the first numbered section
        # (a notebook of self-contained examples starts at Example 1 instead)
        first_section = next(i for i, source in enumerate(sources)
                             if re.match(rf"## {number(path)}\.\d", source) or re.search(r"^# Example 1: ", source, re.M))
        assert sources[1].startswith("# ") and first_section >= 3, "no scenario between the title and section 1"
        return
    first_section = next(i for i, source in enumerate(sources) if re.match(rf"## {number(path)}\.\d", source))
    install = next(i for i, source in enumerate(sources) if source.startswith("## Before You Start"))
    assert first_section - install >= 2, "no scenario between the install section and section 1"


# Course 4 on, as redesigned: Day 1's ladder. The title, then # Problem Statement with Business Context, Objectives
# and Data Dictionary; unnumbered headings; no install section and no Excel; # Wrapping Up last of the # topics, over
# the ending that test_ending, test_last_exercise_is_an_ai_check and test_predict_cells_run_from_day_5 check (the
# capstone ends on its closing: test_project_ends_on_the_closing).
@pytest.mark.parametrize("path", [p for p in TEACHING if new_style_ml(p)], ids=ids)
def test_new_style_ml_follows_day_1s_ladder(path):
    sources = markdown(path)
    # sources[0] is the banner, sources[1] the title
    assert sources[1].startswith("# ") and sources[2].startswith("# Problem Statement")
    assert re.findall(r"^## (.+)$", "\n".join(sources[2:]), re.M)[:3] == ["Business Context", "Objectives", "Data Dictionary"]
    assert [h for h in headings(path, 1) + headings(path, 2) + headings(path, 3) if re.match(r"\d+\.\d", h)] == []
    assert [h for h in headings(path, 2) if h.startswith("Before You Start")] == []
    assert not re.search(r"\bExcel\b", "\n".join(sources))
    if not is_project(path):
        assert headings(path, 1)[-1] == "Wrapping Up"


@pytest.mark.parametrize("path", [p for p in TEACHING if not is_project(p)], ids=ids)
def test_questions_are_q_lines_never_bold(path):
    text = "\n".join(markdown(path))
    assert re.findall(r"^\*\*[^*\n]*\?\*\*$", text, re.M) == []
    assert len(re.findall(r"^Q\. ", text, re.M)) >= 8


@pytest.mark.parametrize("path", [p for p in TEACHING if not is_project(p) and (not in_course_1(p) or number(p) >= 5)], ids=ids)
def test_predict_cells_run_from_day_5(path):
    found = re.findall(r"^\*\*Predict (\d+)\*\*$", "\n".join(markdown(path)), re.M)
    assert len(found) >= 3
    assert [int(n) for n in found] == list(range(1, len(found) + 1))


# Jeff 2026-11-07: no Excel from Course 4 on
@pytest.mark.parametrize("path", [p for p in TEACHING if not is_project(p) and course_number(p) < 4], ids=ids)
def test_excel_comparisons_use_one_label(path):
    text = "\n".join(markdown(path))
    assert "**Excel side by side.**" in text
    assert "**Compared with Excel" not in text


@pytest.mark.parametrize("path", TEACHING, ids=ids)
def test_stories_sit_in_a_cell_of_their_own(path):
    for source in markdown(path):
        if re.search(r"^> \*{0,2}STORY", source, re.M):
            assert all(line.startswith(">") or not line.strip() for line in source.split("\n")), source[:80]


@pytest.mark.parametrize("path", TEACHING, ids=ids)
def test_every_demo_cell_is_explained_under_it(path):
    """Jeff, 2026-12-25: one plain explanation directly under each code cell, never a summary after several."""
    cells = nbformat.read(path, as_version=4).cells
    assert not [cells[i].source[:80] for i in gaps(cells)]
