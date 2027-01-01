"""Helpers for running lessons outside the browser with the same engine and data layout."""

import contextlib
import json
import os
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CURRICULUM = ROOT / "curriculum"
sys.path.insert(0, str(ROOT / "app" / "py"))

os.environ.setdefault("MPLBACKEND", "Agg")

PROJECT_MARKER = "# --- Try it ---"


def lesson_dirs():
    return sorted(CURRICULUM.glob("module_*/day_*"))


def read_lesson(folder):
    lesson = json.loads((folder / "lesson.json").read_text(encoding="utf-8"))
    for part in ("example", "starter", "solution", "tests"):
        lesson[part] = (folder / f"{part}.py").read_text(encoding="utf-8")
    return lesson


@contextlib.contextmanager
def workspace():
    """A temporary folder with data/ laid out as in the browser."""
    previous = os.getcwd()
    folder = tempfile.mkdtemp(prefix="pft_")
    try:
        shutil.copytree(ROOT / "data" / "processed", Path(folder, "data"))
        shutil.copytree(ROOT / "data" / "metadata", Path(folder, "data", "metadata"))
        os.chdir(folder)
        yield Path(folder)
    finally:
        os.chdir(previous)
        shutil.rmtree(folder, ignore_errors=True)


def project_part(source):
    """The reusable part of a Module 10 file: no demo code and no kit imports."""
    lines = source.split(PROJECT_MARKER)[0].rstrip().splitlines()
    return "\n".join(line for line in lines if not line.startswith("from research_kit import"))