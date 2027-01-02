"""Write Course 10's chunk tables and fixed prompt strings as data: data/course10_chunks_*.csv and
data/course10_prompts.json.

Course 10's notebooks replay saved requests (data/course10_rag_runs/) whose user messages quote chunks byte for byte,
so every notebook after Week 1, Day 3 reads its chunks from these tables instead of re-running the chunker, and every
notebook after the day that teaches a prompt reads that prompt from the JSON. The tables are made exactly as
tools/make_course10_embeddings.py made the chunks it embedded (its chunk_sets, with the reference ragkit of
tools/course10_reference.py, from the committed documents), so they belong to the committed embeddings:

    course10_chunks_boyd10k_512_64.csv     the 10-K PDF, items from its HTML, 512 characters with 64 of overlap
    course10_chunks_boyd10k_1024_128.csv   the same at 1,024 and 128
    course10_chunks_boyd10q_512_64.csv     the 10-Q, Part I and Part II items, at 512 and 64
    course10_chunks_corpus_512_64.csv      the 10-K and the three indentures (Boyd 2021, Levi 2006, Lamar 2007)

Each table keeps the chunker's columns in its order, one row per chunk in chunk-table order. The tool refuses to write
unless the SHA-256 of a table's texts joined by "\\n" equals the chunk_text_sha256 of every embedding sidecar made
from that set (data/course10_embeddings/<set>_<model>.json), and its row count their chunk count.

course10_prompts.json keeps, in this key order: system_prompt (Course 7's, the first system message of every request),
citation_rule (Week 1, Day 5's), citation_rule_without_not_in_corpus (Week 1, Day 5's exercise: the rule with its NOT IN CORPUS
sentence removed), prompt_only_rule (Week 1, Day 1's), grounded_prompt and relevant_prompt (Week 3, Day 2's two judges),
verdict_format (the judges' response_format). The tool refuses to write unless each string is a system message, and
verdict_format the response_format, of at least one saved request.

The reference ragkit is assembled from the private build folder (instructor/_build/course10), as for
make_course10_embeddings.py; only the author runs this tool, and a student never needs it. Nothing here sends a
request, loads a model or reads a key. CSVs are written by pandas with LF line ends and UTF-8; the JSON with
json.dumps(indent=1) and LF, ASCII. Rerunning it gives the same bytes.

Usage:  .venv\\Scripts\\python.exe tools\\make_course10_chunks.py
"""
import hashlib
import json
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import course10_reference  # noqa: E402
import make_course10_embeddings  # noqa: E402

REPO = course10_reference.REPO
DATA = REPO / "data"
EMBEDDINGS = DATA / "course10_embeddings"
RUNS = DATA / "course10_rag_runs"
SETS = ("boyd10k_512_64", "boyd10k_1024_128", "boyd10q_512_64", "corpus_512_64")
NOT_IN_CORPUS_SENTENCE = " Where the rule above says NOT IN TEXT, reply exactly NOT IN CORPUS."


def text_hash(texts) -> str:
    return hashlib.sha256("\n".join(texts).encode("utf-8")).hexdigest()


def checked_table(name, chunks):
    """The chunk table, refused unless every sidecar of the set agrees with its texts and count."""
    sidecars = sorted(EMBEDDINGS.glob(f"{name}_*.json"))
    if not sidecars:
        raise SystemExit(f"{name}: no embedding sidecar to check against")
    digest = text_hash(chunks["text"])
    for path in sidecars:
        sidecar = json.loads(path.read_text(encoding="ascii"))
        if sidecar["chunk_text_sha256"] != digest or sidecar["chunks"] != len(chunks):
            raise SystemExit(f"{name}: the chunks differ from {path.name} ({len(chunks)} rows, {digest[:12]}); "
                             "nothing written")
    return chunks


def saved_requests():
    """(system texts, response formats) of every saved request."""
    systems, formats = set(), []
    for path in sorted(RUNS.glob("day*/*.json")):
        request = json.loads(path.read_text(encoding="utf-8"))["request"]
        systems.update(m["content"] for m in request["messages"] if m["role"] == "system")
        if "response_format" in request:
            formats.append(request["response_format"])
    return systems, formats


def prompts(ragkit) -> dict:
    """The fixed prompt strings, refused unless each was sent by a saved request."""
    import textkit
    rule_without = ragkit.CITATION_RULE.replace(NOT_IN_CORPUS_SENTENCE, "")
    if rule_without == ragkit.CITATION_RULE:
        raise SystemExit("the citation rule no longer holds its NOT IN CORPUS sentence")
    found = {"system_prompt": textkit.SYSTEM_PROMPT, "citation_rule": ragkit.CITATION_RULE,
             "citation_rule_without_not_in_corpus": rule_without, "prompt_only_rule": ragkit.PROMPT_ONLY_RULE,
             "grounded_prompt": ragkit.GROUNDED_PROMPT, "relevant_prompt": ragkit.RELEVANT_PROMPT,
             "verdict_format": ragkit.VERDICT_FORMAT}
    systems, formats = saved_requests()
    for key, value in found.items():
        sent = value in formats if key == "verdict_format" else value in systems
        if not sent:
            raise SystemExit(f"{key} is not in any saved request; nothing written")
    return found


def main() -> None:
    ragkit = course10_reference.ragkit()
    sets = make_course10_embeddings.chunk_sets(ragkit)
    tables = {name: checked_table(name, sets[name][0]) for name in SETS}
    strings = prompts(ragkit)
    for name, chunks in tables.items():
        path = DATA / f"course10_chunks_{name}.csv"
        chunks.to_csv(path, index=False, lineterminator="\n", encoding="utf-8")
        # a notebook reads the table with a plain pd.read_csv: its texts must come back unchanged
        if text_hash(pd.read_csv(path)["text"]) != text_hash(chunks["text"]):
            raise SystemExit(f"{path.name}: pd.read_csv does not give back the same texts")
        print(f"{path.name}: {len(chunks)} rows, {path.stat().st_size:,} bytes")
    path = DATA / "course10_prompts.json"
    path.write_text(json.dumps(strings, indent=1, ensure_ascii=True) + "\n", encoding="ascii", newline="\n")
    print(f"{path.name}: {len(strings)} strings, {path.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
