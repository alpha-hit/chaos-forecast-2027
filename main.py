#!/usr/bin/env python3
"""The 2027 Chaos Forecast, computed from this year's own numbers.

make.fun entry for competition
u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b.
The program reads its own repository, measures it honestly, and forecasts
the chaos of 2027 in exactly one line. The forecast is computed from real
numbers, so it is deterministic: the same repository always forecasts the
same chaos.
Writes the one-liner to /output/entry.txt and prints it.
The forecast line is original work, written for this entry.
"""

import os
from pathlib import Path


def measure(root: Path) -> dict:
    """Count the repo's Python files, lines, TODOs and comment lines."""
    py_files = sorted(
        p for p in root.rglob("*.py")
        if ".git" not in p.parts
    )
    total_lines = 0
    todos = 0
    comments = 0
    for path in py_files:
        text = path.read_text(encoding="utf-8", errors="ignore")
        lines = text.splitlines()
        total_lines += len(lines)
        todos += sum(1 for line in lines if "TODO" in line or "FIXME" in line)
        comments += sum(1 for line in lines if line.strip().startswith("#"))
    longest = 0
    for path in py_files:
        longest = max(longest, len(path.read_text(encoding="utf-8", errors="ignore").splitlines()))
    return {
        "files": len(py_files),
        "lines": total_lines,
        "todos": todos,
        "comments": comments,
        "longest": longest,
    }


def forecast(stats: dict) -> str:
    """One line: the chaos of 2027, forecast on this repo's own numbers."""
    files = stats["files"]
    lines = stats["lines"]
    todos = stats["todos"]
    chaos_index = lines // files if files else lines
    file_word = "file" if files == 1 else "files"
    todo_word = "TODO" if todos == 1 else "TODOs"
    return (
        f"In 2027, chaos arrives right on schedule at a chaos index of "
        f"{chaos_index} lines per file: {files} Python {file_word}, {lines} "
        f"lines, {todos} open {todo_word} and a {stats['longest']}-line "
        f"longest file will dress up as a plan, until the first untested "
        f"edge case of January turns the whole year into one long incident "
        f"report written in real time."
    )


def main() -> None:
    root = Path(__file__).resolve().parent
    line = forecast(measure(root))
    assert line.count("\n") == 0, "the forecast must be exactly one line"
    assert len(line) > 40, "the forecast is suspiciously short"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
