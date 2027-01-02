"""Write data/course9_desk_usage.json: the tokens each saved file of the desk snapshot used.

Course 9's Week 3, Day 4 and its capstone price a live desk from these counts. The file sits beside
data/course9_desk_snapshot.json and leaves that file's bytes alone: it takes the snapshot's `files` rows (name, run)
and adds the usage each saved reply reported, read from Course 8's capstone saved runs exactly as they stand at the
snapshot's commit (each file read with `git show <commit>:<path>`). Nothing here sends a request or reads a key.

What it keeps, in this key order:
    commit    the commit the saved runs are read at (the snapshot's)
    folder    the folder of saved runs at that commit (the snapshot's)
    model     the model every reply came from (the snapshot's)
    files     one row per saved file, in the snapshot's order: name, run, prompt_tokens, completion_tokens,
              cached_tokens (the part of prompt_tokens read from the cache; 0 where the reply reports none)

Written with json.dumps(indent=1) and LF, ASCII. Rerunning it gives the same bytes.

Usage:  .venv\\Scripts\\python.exe tools\\make_course9_desk_usage.py
"""
import json
import subprocess
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SNAPSHOT = REPO / "data" / "course9_desk_snapshot.json"
OUT = REPO / "data" / "course9_desk_usage.json"


def saved_usage(commit, folder, name):
    """The usage block of one saved reply, read from the repository at a commit."""
    shown = subprocess.run(["git", "-C", str(REPO), "show", f"{commit}:{folder}/{name}.json"],
                           capture_output=True, check=True).stdout
    return json.loads(shown)["response"]["usage"]


def main():
    snapshot = json.loads(SNAPSHOT.read_text(encoding="ascii"))
    rows = []
    for row in snapshot["files"]:
        usage = saved_usage(snapshot["commit"], snapshot["folder"], row["name"])
        details = usage.get("prompt_tokens_details") or {}
        rows.append({"name": row["name"], "run": row["run"],
                     "prompt_tokens": usage["prompt_tokens"],
                     "completion_tokens": usage["completion_tokens"],
                     "cached_tokens": details.get("cached_tokens") or 0})
    raw = {"commit": snapshot["commit"], "folder": snapshot["folder"], "model": snapshot["model"], "files": rows}
    OUT.write_text(json.dumps(raw, indent=1) + "\n", encoding="ascii", newline="\n")
    print(f"wrote {OUT.relative_to(REPO).as_posix()}: {OUT.stat().st_size:,} bytes, {len(rows)} files")
    for run in dict.fromkeys(row["run"] for row in rows):
        mine = [row for row in rows if row["run"] == run]
        print(f"  {run}: {len(mine)} requests, {sum(r['prompt_tokens'] for r in mine):,} prompt, "
              f"{sum(r['completion_tokens'] for r in mine):,} completion, "
              f"{sum(r['cached_tokens'] for r in mine):,} cached")


if __name__ == "__main__":
    main()
