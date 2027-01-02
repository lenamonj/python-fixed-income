"""Write data/course9_desk_snapshot.json: Course 8's capstone brief and three recorded answers, frozen as data.

Course 9 (Deployment) serves this file on Week 2, Days 3 to 5, on Week 3, Day 4, and in the capstone. It is read from Course 8's capstone
saved runs exactly as they stand at public commit f03b38e (each file read with `git show f03b38e:<path>`), so a later
re-recording or prune of Course 8's folder never changes it. Nothing here sends a request, reads a key, or imports
openai, agents or mcp: the saved runs are JSON files and are read as JSON.

What it keeps, in this key order:
    commit    the commit the saved runs are read at
    folder    the folder of saved runs at that commit
    recorded  the date every kept file was recorded on (read from the files; all must agree)
    model     the model every kept reply came from (read from the files; all must agree)
    as_of     the date the brief is written for (read from the brief's request)
    brief     the brief PM's final reply, parsed and kept as it is: macro, documents, portfolio, each with text,
              figures (every key and value unchanged) and sources
    answers   q22, q24 and q30 of data/course8_eval_set.csv (the rows that sent requests and passed Course 8's
              grade): id, the eval set's question, and the last reply's text and figures
    files     every saved file the brief and the three answers came from: name, run, sha256 of the file's bytes

Which files belong to which run, by the first user message of each saved request:
    brief           the brief request itself, or the input the brief's final exchange handed to a specialist
    covenant table  the covenant table's own extraction requests ("Extract the covenant of Section ...")
    q22, q24, q30   the eval set's question for that row, word for word

Written with json.dumps(indent=1) and LF, ASCII. Rerunning it gives the same bytes.

Usage:  .venv\\Scripts\\python.exe tools\\make_course9_desk_snapshot.py
"""
import hashlib
import json
import re
import subprocess
from pathlib import Path

import pandas as pd

REPO = Path(__file__).resolve().parent.parent
OUT = REPO / "data" / "course9_desk_snapshot.json"
COMMIT = "f03b38e"
FOLDER = "data/course8_agent_runs/day15"
# the brief PM's final reply: the brief itself
BRIEF_FILE = "7e50cc0f26dbf9eb6172acac4565bc00c69efc8afc8df9293399458a04038f76"
SPECIALISTS = {"macro", "credit_analyst", "risk"}
COVENANT_PREFIX = "Extract the covenant of Section "
ANSWER_IDS = ["q22", "q24", "q30"]


def git_bytes(*args):
    """What a git command printed, as bytes, read from the repository at REPO."""
    return subprocess.run(["git", "-C", str(REPO), *args], capture_output=True, check=True).stdout


def first_user_message(saved):
    """The first user message of a saved request."""
    for message in saved["request"]["messages"]:
        if message["role"] == "user":
            return message["content"]
    raise ValueError("a saved request with no user message")


def main():
    names = git_bytes("ls-tree", "--name-only", f"{COMMIT}:{FOLDER}").decode().split()
    blobs = {name.removesuffix(".json"): git_bytes("show", f"{COMMIT}:{FOLDER}/{name}") for name in names}
    saved = {key: json.loads(blob) for key, blob in blobs.items()}

    # the brief: its request, and every input it handed to a specialist
    final = saved[BRIEF_FILE]
    brief_request = first_user_message(final)
    handed = set()
    for message in final["request"]["messages"]:
        for tool_call in message.get("tool_calls") or []:
            if tool_call["function"]["name"] in SPECIALISTS:
                handed.add(json.loads(tool_call["function"]["arguments"])["input"])

    questions = pd.read_csv(REPO / "data" / "course8_eval_set.csv").set_index("id")["question"]
    runs = {"brief": [], "covenant table": []} | {row: [] for row in ANSWER_IDS}
    for key in sorted(saved):
        user = first_user_message(saved[key])
        if user == brief_request or user in handed:
            runs["brief"].append(key)
        elif user.startswith(COVENANT_PREFIX):
            runs["covenant table"].append(key)
        else:
            for row in ANSWER_IDS:
                if user == questions[row]:
                    runs[row].append(key)

    kept = [key for keys in runs.values() for key in keys]
    recorded = {saved[key]["recorded"] for key in kept}
    models = {saved[key]["response"]["model"] for key in kept}
    if len(recorded) != 1 or len(models) != 1:
        raise ValueError(f"the kept files disagree: recorded {sorted(recorded)}, models {sorted(models)}")
    as_of = re.search(r"desk brief for (\d{4}-\d{2}-\d{2})", brief_request).group(1)

    answers = []
    for row in ANSWER_IDS:
        # the last reply: the exchange with no tool request and the longest conversation
        replies = [key for key in runs[row] if not saved[key]["response"]["choices"][0]["message"].get("tool_calls")]
        last = max(replies, key=lambda key: len(saved[key]["request"]["messages"]))
        reply = json.loads(saved[last]["response"]["choices"][0]["message"]["content"])
        answers.append({"id": row, "question": questions[row], "text": reply["text"], "figures": reply["figures"]})

    raw = {
        "commit": COMMIT,
        "folder": FOLDER,
        "recorded": recorded.pop(),
        "model": models.pop(),
        "as_of": as_of,
        "brief": json.loads(final["response"]["choices"][0]["message"]["content"]),
        "answers": answers,
        "files": [{"name": key, "run": run, "sha256": hashlib.sha256(blobs[key]).hexdigest()}
                  for run, keys in runs.items() for key in keys],
    }
    OUT.write_text(json.dumps(raw, indent=1) + "\n", encoding="ascii", newline="\n")
    counts = ", ".join(f"{run} {len(keys)}" for run, keys in runs.items())
    print(f"wrote {OUT.relative_to(REPO).as_posix()}: {OUT.stat().st_size:,} bytes, {len(kept)} files ({counts})")


if __name__ == "__main__":
    main()
