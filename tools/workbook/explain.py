"""A plain explanation directly under every demo code cell.

The rule (COURSE1_SPEC.md): no code cell is followed by another code cell, a new question, or a new heading before
the reader is told what it just did. The explanations are data, one JSON file a notebook in NOTES, so a rebuild puts
them back: notebook_header.apply_header calls insert() before it draws anything. Each entry names its cell by the
cell's own code, and a cell whose code changed stops the build until its explanation is rewritten.

    python tools/workbook/explain.py <notebook.ipynb> ...     put the explanations into built notebooks, with no
                                                              re-run: outputs stay, and the pictures that state
                                                              minutes (trackers, route, cover) are redrawn
"""
import json
import re
import sys
from pathlib import Path

import nbformat

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))  # tools/, for notebook_header and the prose helpers

REPO = Path(__file__).resolve().parents[2]
NOTES = REPO / "instructor" / "_build" / "cell_notes"
TAG = "cell-note"
# a markdown cell that opens on one of these moves on: it does not explain the code above it
MOVES_ON = re.compile(r"#|Q\. |!\[Section |!\[Exercises|> STORY|\*\*Predict|\*\*Quick check|\*\*Your turn", re.I)
ANSWER = re.compile(r"(?:=|\breturn)\s*\.\.\.|^\s*\.\.\.\s*(?:#.*)?$", re.M)  # a cell the student fills in


def notes_file(notebook: Path) -> Path:
    notebook = notebook.resolve()
    return NOTES / notebook.relative_to(REPO).parts[0] / f"{notebook.stem}.json"


def gaps(cells: list) -> list[int]:
    """The index of every demo code cell with no explanation under it. The exercises and the student's own cells,
    with the check cell under each, are left out."""
    found = []
    for i, cell in enumerate(cells):
        if cell.cell_type == "markdown" and re.search(r"^#+ Exercises", cell.source, re.M):
            break
        if cell.cell_type != "code" or not cell.source.strip() or ANSWER.search(cell.source):
            continue
        if i and cells[i - 1].cell_type == "code" and ANSWER.search(cells[i - 1].source):
            continue
        after = cells[i + 1] if i + 1 < len(cells) else None
        if after is None or after.cell_type == "code" or MOVES_ON.match(after.source.lstrip()):
            found.append(i)
    return found


def insert(cells: list, notebook: Path) -> int:
    """Put the notebook's explanations under their cells, in place, and return how many went in."""
    path = notes_file(notebook)
    if not path.exists():
        return 0
    entries = json.loads(path.read_text(encoding="utf-8"))
    open_cells = gaps(cells)
    if [cells[i].source for i in open_cells] != [entry["code"] for entry in entries]:
        written = {entry["code"] for entry in entries}
        there = {cells[i].source for i in open_cells}
        raise ValueError(f"{path.name} does not match the notebook's code cells. No explanation for: "
                         f"{[code[:70] for code in there - written]}. No cell for: {[code[:70] for code in written - there]}")
    for i, entry in reversed(list(zip(open_cells, entries))):
        cell = nbformat.v4.new_markdown_cell(entry["note"])
        cell.metadata["tags"] = [TAG]
        cells.insert(i + 1, cell)
    return len(entries)


def redraw(notebook: Path, draw) -> str:
    """Explain a built notebook in place, and restate its minutes on the trackers, the route, and the cover."""
    from notebook_header import HEADER_TAG, header_markdown, workbook_plan
    from plain_prose import plain_prose
    from workbook import apply as a
    from workbook import components as c
    from workbook.cells import section_minutes
    from workbook.redraw_routes import TRACKER, read_route

    plan = workbook_plan(notebook)
    if plan is None:
        raise LookupError(f"{notebook.name} has no plan in the workbook design system")
    found = read_route(notebook)
    nb = found["nb"]
    fixed_ids = all(re.fullmatch(r"cell-\d{3}", cell.id) for cell in nb.cells)
    count = insert(nb.cells, notebook)
    if not count:
        return f"{notebook.name}: nothing to insert"
    for cell in nb.cells:
        if TAG in cell.metadata.get("tags", []):
            cell.source = plain_prose(cell.source)
    minutes = list(section_minutes(nb.cells).values())
    goals = plan["goals"]
    k = 0
    for cell in nb.cells:
        if cell.cell_type == "markdown" and TRACKER.match(cell.source):
            unit = "minute" if minutes[k] == 1 else "minutes"
            alt = f"Section {k + 1} of {len(goals)}. {goals[k]} About {minutes[k]} {unit}."
            cell.source = a.as_markdown(draw.png(c.tracker(f"SECTION {k + 1} OF {len(goals)}", goals[k], minutes[k],
                                                           k + 1, len(goals)), "tracker"), alt)
            k += 1
    route = next(cell for cell in nb.cells if cell.source.startswith("## Your Route Through "))
    route.source = a.route_cell(draw, plan, found["stops"], minutes, found["label"], found["practice"],
                                found["exercises"], found["figure"])
    cover_cell(nb, notebook, plan, sum(minutes), found, draw, a, HEADER_TAG, header_markdown)
    if fixed_ids:
        for index, cell in enumerate(nb.cells):
            cell.id = f"cell-{index:03d}"
    nbformat.write(nb, notebook)
    # nbformat writes CRLF on Windows: the repo keeps notebooks with LF line endings
    notebook.write_bytes(notebook.read_bytes().replace(b"\r\n", b"\n"))
    return f"{notebook.name}: {count} explanations, {sum(minutes)} minutes"


def cover_cell(nb, notebook: Path, plan: dict, lesson: int, found: dict, draw, a, tag: str, header_markdown) -> None:
    """Redraw the cover with the lesson's new length, the way apply() draws it, and save its copy in assets/headers."""
    import base64
    import io

    from notebook_header import COURSES, HEADERS
    from PIL import Image

    cells = nb.cells
    if tag not in cells[0].metadata.get("tags", []):
        raise LookupError(f"{notebook.name}: the first cell is not the cover")
    notebook = notebook.resolve()
    course = REPO / notebook.relative_to(REPO).parts[0]
    order = a.teaching_notebooks(course)
    place = order.index(notebook)
    plate, _ = a.where(cells)
    title, _, subtitle = a.heading_of(a.title_cell(cells)).partition(": ")
    weeks = len({path.parts[-3] for path in order if path.parts[-3].startswith("week")})
    progress = place / (len(order) - 1) if len(order) > 1 else 0.0
    exercises = found["exercises"]
    total = 5 * round((lesson + found["practice"]) / 5)
    facts = (f"ABOUT {total} MIN" + (" WITH EXERCISES" if exercises else ""), f"{len(plan['goals'])} SECTIONS")
    facts += (f"{exercises} EXERCISES",) if exercises else ()
    facts = a.sitting_facts(plan["sittings"], facts) if plan.get("sittings") else facts
    first = place == 0
    png = a.cover_png(draw, a.course_line_of(course), plate, title, subtitle, a.SERIES_LINE if first else "", facts,
                      progress, weeks, not first)
    # the alt text and the layout of the cell stay as they are: only the picture's bytes change
    image = Image.open(io.BytesIO(png))
    key = next(key for key, (line, _, _) in COURSES.items() if line == a.course_line_of(course))
    saved = HEADERS / f"{COURSES[key][2]}{notebook.stem}.png"
    if not saved.exists():
        raise LookupError(f"no saved cover {saved.name}")
    image.save(saved, optimize=True)
    buffer = io.BytesIO()
    image.save(buffer, format="PNG", optimize=True)
    old = re.findall(r"data:image/png;base64,[A-Za-z0-9+/=]+", cells[0].source)
    if len(old) != 1:
        raise LookupError(f"{notebook.name}: the cover cell holds {len(old)} pictures")
    cells[0].source = cells[0].source.replace(old[0], "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode("ascii"))


def main(args: list) -> None:
    from workbook.apply import Drawer
    if not args:
        raise SystemExit(__doc__)
    failed = []
    with Drawer() as draw:
        for name in args:
            try:
                print(redraw(Path(name), draw), flush=True)
            except (ValueError, LookupError) as error:
                failed.append(f"{name}: {error}")
    if failed:
        raise SystemExit("not explained:\n" + "\n".join(failed))


if __name__ == "__main__":
    main(sys.argv[1:])
