"""Every example runs, every solution passes, and no untouched starter passes."""

import pytest
from lesson_workspace import lesson_dirs, project_part, read_lesson, workspace

import course_runtime

LESSONS = [read_lesson(folder) for folder in lesson_dirs()]


@pytest.fixture(scope="module", autouse=True)
def in_workspace():
    with workspace():
        yield


@pytest.mark.parametrize("lesson", LESSONS, ids=lambda x: f"day{x['day']:03d}")
def test_lesson_code(lesson):
    example = course_runtime.run(lesson["example"])
    assert example["error"] is None, example["error"]
    assert example["output"].strip() or example["charts"]

    solution = course_runtime.check(lesson["solution"], lesson["tests"])
    assert solution["passed"], (solution["feedback"], solution["error"])

    starter = course_runtime.check(lesson["starter"], lesson["tests"])
    assert not starter["passed"], "the untouched starter must not pass"


def test_typed_in_answer_is_rejected():
    source = "entry_price = 142.0\nexit_price = 136.5\nshares = 50\npnl = 275.0"
    result = course_runtime.check(source, LESSONS[0]["tests"])
    assert not result["passed"]
    assert "original numbers" in result["feedback"]


def test_output_flood_is_stopped():
    result = course_runtime.run("while True:\n    print('x' * 100)")
    assert result["error"]["type"] == "OutputLimit"


def test_error_reports_learner_line():
    error = course_runtime.run("a = 1\nb = a + missing")["error"]
    assert (error["type"], error["line"]) == ("NameError", 2)
    assert course_runtime.run("if True\n  x = 1")["error"]["line"] == 1


def test_assembled_project_runs():
    """The file learners download on Day 100 works as a standalone script."""
    parts = [project_part(x["solution"]) for x in LESSONS if 91 <= x["day"] <= 99]
    final = LESSONS[-1]["solution"]
    script = "\n\n\n".join(parts) + "\n\n\n" + "\n".join(
        line for line in final.splitlines() if not line.startswith("from research_kit import")
    )
    result = course_runtime.run(script)
    assert result["error"] is None, result["error"]
    assert result["charts"]