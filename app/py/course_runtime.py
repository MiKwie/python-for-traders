"""Runs and grades learner code. Used by the browser worker and by the test suite."""

import ast
import contextlib
import importlib
import io
import json
import math
import os
import sys
import traceback
import types

MAX_OUTPUT = 60_000
FILENAME = "your_code.py"

TIPS = {
    "SyntaxError": "Python could not read this line. Check for a missing colon, quote or bracket.",
    "IndentationError": "Check the spaces at the start of the line. Blocks use 4 spaces.",
    "NameError": "This name does not exist yet. Check the spelling, and that it is defined above this line.",
    "TypeError": "Two values of incompatible types were combined, or a function got the wrong arguments.",
    "ValueError": "The type is right but the value is not usable, such as float('abc').",
    "KeyError": "That key or column does not exist. Check spelling and capital letters.",
    "IndexError": "That position does not exist. Remember that counting starts at 0.",
    "ZeroDivisionError": "Something was divided by zero. Check the denominator.",
    "AttributeError": "That object has no such method or attribute. Check the spelling and the object's type.",
    "ModuleNotFoundError": "That library is not available in the browser course.",
    "FileNotFoundError": "Check the file path. Course data lives in the data/ folder.",
}


class OutputLimit(Exception):
    pass


class Capture(io.TextIOBase):
    def __init__(self):
        self.parts, self.size = [], 0

    def write(self, text):
        self.size += len(text)
        if self.size > MAX_OUTPUT:
            raise OutputLimit("Too much output. Is there a print() inside a very long loop?")
        self.parts.append(text)
        return len(text)

    def text(self):
        return "".join(self.parts)


def describe_error(error):
    name = type(error).__name__
    line = None
    if isinstance(error, SyntaxError) and error.filename == FILENAME:
        line = error.lineno
        message = error.msg
    else:
        message = str(error)
        for frame in traceback.extract_tb(error.__traceback__):
            if frame.filename == FILENAME:
                line = frame.lineno
    tip = next((TIPS[c.__name__] for c in type(error).__mro__ if c.__name__ in TIPS), "")
    return {"type": name, "message": message, "line": line, "tip": tip}


def override_inputs(tree, overrides):
    """Replace the first top-level assignment of each name, to test with new inputs."""
    remaining = dict(overrides)
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1:
            target = node.targets[0]
            if isinstance(target, ast.Name) and target.id in remaining:
                value = ast.parse(repr(remaining.pop(target.id)), mode="eval").body
                node.value = ast.copy_location(value, node.value)
    return ast.fix_missing_locations(tree)


def execute(source, overrides=None):
    """Execute source in a fresh namespace. Returns (namespace, output, error)."""
    module = types.ModuleType("__main__")
    namespace = module.__dict__
    capture = Capture()
    error = None
    previous = sys.modules.get("__main__")
    sys.modules["__main__"] = module
    _reset_plotting()
    _forget_learner_modules()
    try:
        with contextlib.redirect_stdout(capture), contextlib.redirect_stderr(capture):
            tree = ast.parse(source, FILENAME)
            if overrides:
                tree = override_inputs(tree, overrides)
            exec(compile(tree, FILENAME, "exec"), namespace)
    except KeyboardInterrupt:
        raise
    except BaseException as caught:
        error = caught
    finally:
        if previous is not None:
            sys.modules["__main__"] = previous
    return namespace, capture.text(), error


def _forget_learner_modules():
    """Let learners write, edit and import their own .py files between runs."""
    folder = os.getcwd()
    sys.dont_write_bytecode = True
    if folder not in sys.path:
        sys.path.insert(0, folder)
    for name, module in list(sys.modules.items()):
        path = getattr(module, "__file__", None)
        if path and os.path.dirname(os.path.abspath(path)) == folder:
            del sys.modules[name]
    importlib.invalidate_caches()


def _reset_plotting():
    if "logging" in sys.modules:
        root = sys.modules["logging"].getLogger()
        for handler in list(root.handlers):
            if type(handler).__module__ == "logging":
                root.removeHandler(handler)
    if "matplotlib.pyplot" in sys.modules:
        sys.modules["matplotlib.pyplot"].close("all")


def collect_charts(namespace):
    """Return matplotlib figures as PNG and top-level Plotly figures as JSON."""
    charts = []
    if "matplotlib.pyplot" in sys.modules:
        import base64

        plt = sys.modules["matplotlib.pyplot"]
        for number in plt.get_fignums():
            buffer = io.BytesIO()
            plt.figure(number).savefig(buffer, format="png", dpi=110, bbox_inches="tight")
            charts.append({"kind": "png", "data": base64.b64encode(buffer.getvalue()).decode()})
    if "plotly" in sys.modules:
        from plotly.basedatatypes import BaseFigure

        seen = set()
        for value in list(namespace.values()):
            if isinstance(value, BaseFigure) and id(value) not in seen:
                seen.add(id(value))
                charts.append({"kind": "plotly", "data": value.to_json()})
    return charts


def run(source):
    namespace, output, error = execute(source)
    charts = []
    if error is None:
        try:
            charts = collect_charts(namespace)
        except Exception as caught:
            error = caught
    return {"output": output, "error": describe_error(error) if error else None, "charts": charts}


class CheckFailed(Exception):
    pass


def same(actual, expected, tol):
    """Compare values with numeric tolerance, including pandas and NumPy containers."""
    if hasattr(expected, "to_frame") or hasattr(expected, "columns"):
        if type(actual).__name__ != type(expected).__name__ or actual.shape != expected.shape:
            return False
        if hasattr(expected, "columns"):
            return list(actual.columns) == list(expected.columns) and all(
                same(actual[c], expected[c], tol) for c in expected.columns
            )
        return list(actual.index) == list(expected.index) and all(
            same(a, b, tol) for a, b in zip(actual.tolist(), expected.tolist())
        )
    if hasattr(expected, "tolist"):
        expected = expected.tolist()
    if hasattr(actual, "tolist") and not hasattr(actual, "columns"):
        actual = actual.tolist()
    if isinstance(expected, bool) or isinstance(actual, bool):
        return type(actual) is type(expected) and actual == expected
    if isinstance(expected, (int, float)):
        if not isinstance(actual, (int, float)):
            return False
        if math.isnan(expected):
            return math.isnan(actual)
        return math.isclose(actual, expected, rel_tol=tol, abs_tol=tol)
    if isinstance(expected, (list, tuple)):
        return (
            type(actual) is type(expected)
            and len(actual) == len(expected)
            and all(same(a, b, tol) for a, b in zip(actual, expected))
        )
    if isinstance(expected, dict):
        return (
            isinstance(actual, dict)
            and actual.keys() == expected.keys()
            and all(same(actual[k], v, tol) for k, v in expected.items())
        )
    return bool(actual == expected)


def short(value):
    text = repr(value)
    return text if len(text) <= 120 else text[:117] + "..."


class Checker:
    """The `t` object passed to each lesson's check(t) function."""

    def __init__(self, source, namespace, output):
        self.source, self.ns, self.output = source, namespace, output
        self.passed = []

    def get(self, name):
        if name not in self.ns:
            raise CheckFailed(f"I can't find `{name}`. Create it with exactly that name.")
        value = self.ns[name]
        if value is None or value is Ellipsis:
            raise CheckFailed(f"`{name}` is still empty. Replace the placeholder with your own code.")
        return value

    def var(self, name, expected, hint="", tol=1e-6):
        actual = self.get(name)
        if not same(actual, expected, tol):
            raise CheckFailed(f"`{name}` is {short(actual)}, which is not right yet. {hint}".strip())
        self.passed.append(f"`{name}` is correct")

    def rerun(self, inputs, expected, hint="", tol=1e-6):
        """Re-run the learner's code with different inputs to detect typed-in answers."""
        namespace, _, error = execute(self.source, inputs)
        shown = ", ".join(f"{k} = {short(v)}" for k, v in inputs.items())
        if error:
            raise CheckFailed(f"With {shown} your code stopped with {type(error).__name__}: {error}")
        for name, value in expected.items():
            if not same(namespace.get(name), value, tol):
                raise CheckFailed(
                    f"Your code works for the original numbers, but with {shown} `{name}` came out as "
                    f"{short(namespace.get(name))}. "
                    + (hint or "Calculate it from the variables instead of typing the answer.")
                )
        self.passed.append(f"Still correct with {shown}")

    def call(self, name, args, expected, hint="", tol=1e-6, **kwargs):
        function = self.get(name)
        if not callable(function):
            raise CheckFailed(f"`{name}` should be a function. Define it with `def {name}(...):`")
        shown = ", ".join([short(a) for a in args] + [f"{k}={short(v)}" for k, v in kwargs.items()])
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                actual = function(*args, **kwargs)
        except Exception as error:
            raise CheckFailed(f"`{name}({shown})` stopped with {type(error).__name__}: {error}") from error
        if actual is None and expected is not None:
            raise CheckFailed(f"`{name}` gives back None. Did you forget `return`?")
        if not same(actual, expected, tol):
            raise CheckFailed(f"`{name}({shown})` returned {short(actual)}, which is not right yet. {hint}".strip())
        self.passed.append(f"`{name}` works for {shown if len(shown) < 90 else 'a test case'}")

    def raises(self, name, args, kind, hint=""):
        function = self.get(name)
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                function(*args)
        except kind:
            self.passed.append(f"`{name}` raises {kind.__name__} for bad input")
            return
        except Exception as error:
            raise CheckFailed(f"`{name}` raised {type(error).__name__}, but {kind.__name__} was expected.") from error
        raise CheckFailed(f"`{name}` accepted bad input {short(args)}. {hint}".strip())

    def true(self, condition, message, success="Requirement met"):
        if not bool(condition):
            raise CheckFailed(message)
        self.passed.append(success)

    def printed(self, text, message):
        self.true(text in self.output, message, f"Output contains {text!r}")


def check(source, tests_source):
    namespace, output, error = execute(source)
    if error:
        return {"passed": False, "output": output, "error": describe_error(error), "checks": [],
                "feedback": "Your code stopped with an error, so it could not be checked yet.", "charts": []}
    try:
        charts = collect_charts(namespace)
    except Exception as caught:
        return {"passed": False, "output": output, "error": describe_error(caught), "checks": [],
                "feedback": "Your chart could not be drawn.", "charts": []}
    checker = Checker(source, namespace, output)
    tests = {}
    exec(compile(tests_source, "tests.py", "exec"), tests)
    try:
        tests["check"](checker)
        passed, feedback = True, "All checks passed."
    except CheckFailed as failure:
        passed, feedback = False, str(failure)
    except Exception as failure:
        passed = False
        feedback = f"Your result has an unexpected shape or type ({type(failure).__name__}: {failure})."
    return {"passed": passed, "output": output, "error": None, "checks": checker.passed,
            "feedback": feedback, "charts": charts}


def handle(kind, source, tests_source=""):
    """JSON entry point used by the web worker."""
    return json.dumps(run(source) if kind == "run" else check(source, tests_source))