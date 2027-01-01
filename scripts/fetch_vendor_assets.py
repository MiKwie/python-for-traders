"""Download the browser runtime once so the course works offline.

Fetches Pyodide, the Python wheels the lessons use, Plotly.js and CodeMirror
into app/vendor/. Wheels are checked against published SHA-256 hashes.
"""

import hashlib
import io
import json
import re
import sys
import urllib.request
import zipfile
from pathlib import Path

try:
    import truststore

    truststore.inject_into_ssl()
except ImportError:
    pass

PYODIDE = "314.0.8"
PLOTLY = "7.3.0"
CODEMIRROR = "5.65.18"
PACKAGES = ["numpy", "pandas", "matplotlib", "tzdata", "narwhals", "packaging"]

VENDOR = Path(__file__).resolve().parent.parent / "app" / "vendor"
CDN = f"https://cdn.jsdelivr.net/pyodide/v{PYODIDE}/full/"


def fetch(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=180) as r:
        return r.read()


def save(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(content)
    print(f"  {path.relative_to(VENDOR)} ({len(content) / 1e6:.1f} MB)")


def verified(url, sha256):
    content = fetch(url)
    if hashlib.sha256(content).hexdigest() != sha256:
        raise ValueError(f"checksum mismatch for {url}")
    return content


def closure(lock, names):
    seen, queue = set(), list(names)
    while queue:
        name = re.sub(r"[-_.]+", "-", queue.pop()).lower()
        if name not in seen:
            seen.add(name)
            queue += lock["packages"][name]["depends"]
    return sorted(seen)


def main():
    pyodide = VENDOR / "pyodide"
    lock_bytes = fetch(CDN + "pyodide-lock.json")
    lock = json.loads(lock_bytes)
    save(pyodide / "pyodide-lock.json", lock_bytes)
    for name in ("pyodide.js", "pyodide.asm.mjs", "pyodide.asm.js", "pyodide.asm.wasm", "python_stdlib.zip", "pyodide.mjs"):
        try:
            save(pyodide / name, fetch(CDN + name))
        except urllib.error.HTTPError as error:
            print(f"  {name}: not part of this release ({error.code})")
    for name in closure(lock, PACKAGES):
        package = lock["packages"][name]
        save(pyodide / package["file_name"], verified(CDN + package["file_name"], package["sha256"]))

    release = json.loads(fetch(f"https://pypi.org/pypi/plotly/{PLOTLY}/json"))
    wheel = next(u for u in release["urls"] if u["filename"].endswith(".whl"))
    content = verified(wheel["url"], wheel["digests"]["sha256"])
    save(VENDOR / "plotly" / wheel["filename"], content)
    # The wheel ships the exact Plotly.js build that matches its Python API.
    with zipfile.ZipFile(io.BytesIO(content)) as archive:
        save(VENDOR / "plotly" / "plotly.min.js", archive.read("plotly/package_data/plotly.min.js"))

    base = f"https://cdn.jsdelivr.net/npm/codemirror@{CODEMIRROR}/"
    for name in ("lib/codemirror.js", "lib/codemirror.css", "mode/python/python.js",
                 "addon/edit/matchbrackets.js", "addon/edit/closebrackets.js", "LICENSE"):
        save(VENDOR / "codemirror" / Path(name).name, fetch(base + name))
    print("Runtime assets ready.")


if __name__ == "__main__":
    sys.exit(main())