import { loadPyodide } from "../vendor/pyodide/pyodide.mjs";
const root = new URL("../../", import.meta.url).href;
const fetched = new Set();
async function text(path) {
  const r = await fetch(root + path);
  if (!r.ok) throw new Error(`${path} is missing. See README: setup.`);
  return r.text();
}
const ready = (async () => {
  const py = await loadPyodide({ indexURL: root + "app/vendor/pyodide/", env: { MPLBACKEND: "Agg", HOME: "/home/pyodide" } });
  py.FS.mkdirTree("/course");
  py.FS.mkdirTree("/home/pyodide/data/metadata");
  for (const f of ["course_runtime", "research_kit"]) py.FS.writeFile(`/course/${f}.py`, await text(`app/py/${f}.py`));
  py.runPython("import sys, os; sys.path.insert(0, '/course'); os.chdir('/home/pyodide'); import course_runtime");
  return py;
})();
onmessage = async ({ data: m }) => {
  try {
    const py = await ready;
    const names = m.packages.filter((p) => p !== "plotly");
    if (names.length) await py.loadPackage([...names, "tzdata"]);
    else if (/zoneinfo/.test(m.source)) await py.loadPackage("tzdata");
    if (m.packages.includes("plotly") && !fetched.has("plotly")) {
      await py.loadPackage(["narwhals", "packaging"]);
      await py.loadPackage(root + "app/vendor/plotly/plotly-7.3.0-py3-none-any.whl");
      fetched.add("plotly");
    }
    for (const d of m.datasets) if (!fetched.has(d)) {
      py.FS.writeFile(`/home/pyodide/data/${d}.csv`, await text(`data/processed/${d}.csv`));
      py.FS.writeFile(`/home/pyodide/data/metadata/${d}.json`, await text(`data/metadata/${d}.json`));
      fetched.add(d);
    }
    postMessage({ id: m.id, started: true });
    const handle = py.globals.get("course_runtime").handle;
    postMessage({ id: m.id, result: JSON.parse(handle(m.kind, m.source, m.tests)) });
  } catch (e) { postMessage({ id: m.id, fatal: String(e.message || e) }); }
};