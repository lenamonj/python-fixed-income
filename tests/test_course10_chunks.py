"""Checks on Course 10's chunk tables and prompt strings (tools/make_course10_chunks.py).

Run with: python -m pytest

- Each file's SHA-256 as written, its line ends LF, and no key-like string in it.
- Each chunk table's row count and columns; the SHA-256 of its texts joined by "\\n" equal to the chunk_text_sha256 of
  every embedding sidecar made from the same set, and its row count their chunk count.
- course10_prompts.json's keys in order; each string a system message, and verdict_format the response_format, of
  at least one saved request in data/course10_rag_runs/.

Nothing here needs the private build folder.
"""
import hashlib
import json
import re
from pathlib import Path

import pandas as pd
import pytest

REPO = Path(__file__).resolve().parent.parent
DATA = REPO / "data"
EMBEDDINGS = DATA / "course10_embeddings"
RUNS = DATA / "course10_rag_runs"
PROMPTS = DATA / "course10_prompts.json"
COLUMNS = ["chunk_id", "doc", "item", "page", "start_char", "chars", "text", "citation"]
# set: (rows, columns, SHA-256 of the file's bytes)
TABLES = {
    "boyd10k_512_64": (1158, COLUMNS, "48900db054a3cc54984d7fd7a4a8c708ac9a513372f756ba4fb25a6202639c5d"),
    "boyd10k_1024_128": (520, COLUMNS, "649561a3f6cd03600df17f6e2d8409d3de266ef4d255c95a1c0b0e14cff4e208"),
    "boyd10q_512_64": (486, COLUMNS, "1930bb8aa983cd019793a5a81d528f89d806bf66dc362d86fd65aae4fd68ee1c"),
    "corpus_512_64": (3851, COLUMNS + ["as_of"], "ab5f1112b04f84502e4d52a7c0f9e68695ff6c376b6cec19483d27a5bc4ea642"),
}
PROMPTS_SHA256 = "bc7af1455fc5a0aed995f945505815073e0c02d9576884f8badf3aaad4797ac1"
PROMPT_KEYS = ["system_prompt", "citation_rule", "citation_rule_without_not_in_corpus", "prompt_only_rule",
               "grounded_prompt", "relevant_prompt", "verdict_format"]
KEY_LIKE = re.compile(rb"sk-or-[A-Za-z0-9-]{8,}|\bsk-[A-Za-z0-9_-]{16,}|\bBearer\s+[A-Za-z0-9._-]{8,}"
                      rb"|\bhf_[A-Za-z0-9]{16,}|\bghp_[A-Za-z0-9]{16,}|\bgithub_pat_\w{16,}")


def table_path(name: str) -> Path:
    return DATA / f"course10_chunks_{name}.csv"


@pytest.mark.parametrize("path", [table_path(name) for name in TABLES] + [PROMPTS], ids=lambda p: p.name)
def test_file_bytes(path):
    data = path.read_bytes()
    expected = PROMPTS_SHA256 if path == PROMPTS else TABLES[path.stem.removeprefix("course10_chunks_")][2]
    assert hashlib.sha256(data).hexdigest() == expected
    assert b"\r" not in data
    assert not KEY_LIKE.search(data)


@pytest.mark.parametrize("name", list(TABLES))
def test_table_matches_its_embeddings(name):
    rows, columns, _ = TABLES[name]
    chunks = pd.read_csv(table_path(name))
    assert list(chunks.columns) == columns
    assert len(chunks) == rows
    assert chunks["chunk_id"].is_unique
    digest = hashlib.sha256("\n".join(chunks["text"]).encode("utf-8")).hexdigest()
    sidecars = sorted(EMBEDDINGS.glob(f"{name}_*.json"))
    assert sidecars
    for path in sidecars:
        sidecar = json.loads(path.read_text(encoding="ascii"))
        assert sidecar["chunk_text_sha256"] == digest, path.name
        assert sidecar["chunks"] == rows, path.name


def test_prompts_were_sent():
    strings = json.loads(PROMPTS.read_text(encoding="ascii"))
    assert list(strings) == PROMPT_KEYS
    systems, formats = set(), []
    for path in RUNS.glob("day*/*.json"):
        request = json.loads(path.read_text(encoding="utf-8"))["request"]
        systems.update(m["content"] for m in request["messages"] if m["role"] == "system")
        formats.append(request.get("response_format"))
    for key in PROMPT_KEYS[:-1]:
        assert strings[key] in systems, key
    assert strings["verdict_format"] in formats
