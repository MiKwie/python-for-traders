"""Real-browser check: every example runs and every solution passes in Pyodide."""
import functools
import http.server
import threading

import pytest
from lesson_workspace import ROOT, lesson_dirs, read_lesson


@pytest.mark.browser
def test_all_lessons_in_browser():
    import sys
    sys.path.insert(0, str(ROOT))
    from playwright.sync_api import sync_playwright
    from serve import Handler

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Handler, directory=str(ROOT)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    url, failures, errors = f"http://127.0.0.1:{server.server_port}/", [], []
    with sync_playwright() as p:
        page = p.chromium.launch(channel="msedge").new_page()
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(url)
        page.wait_for_selector(".days a")
        assert page.locator(".days a").count() == 100
        run = "([k,s,l]) => execute(k,s,l)"
        for folder in lesson_dirs():
            lesson = read_lesson(folder)
            r = page.evaluate(run, ["run", lesson["example"], lesson])
            if r.get("fatal") or r["error"]:
                failures.append((lesson["day"], "example", r.get("fatal") or r["error"]))
            r = page.evaluate(run, ["check", lesson["solution"], lesson])
            if not r.get("passed"):
                failures.append((lesson["day"], "solution", r.get("fatal") or r["feedback"]))
        assert not failures, failures

        page.goto(url + "#day-54")
        page.click("#run")
        page.wait_for_selector("#o1 .js-plotly-plot", timeout=60_000)
        page.evaluate("document.querySelector('#ch .CodeMirror').CodeMirror.setValue('while True: pass')")
        page.click("#try")
        page.wait_for_selector("#o2 .bad", timeout=60_000)
        assert "20 seconds" in page.inner_text("#o2")
        page.click("#run")
        page.wait_for_selector("#o1 .js-plotly-plot", timeout=60_000)
        page.click("#done")
        page.reload()
        page.wait_for_selector("#done")
        assert "undo" in page.inner_text("#done")
    server.shutdown()
    assert not errors, errors