"use strict";
const $ = (s, e = document) => e.querySelector(s), KEY = "pft-progress-v1", LIMIT = 20000;
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
const blank = () => ({ done: {}, results: {}, quiz: {}, code: {}, current: 1 });
const isObj = (x) => x && typeof x === "object" && !Array.isArray(x);
let P = blank(), C, days, worker, job = null, seq = 0, view = 0;
try { P = { ...P, ...JSON.parse(localStorage.getItem(KEY) || "{}") }; } catch { /* start fresh */ }
const save = () => { try { localStorage.setItem(KEY, JSON.stringify(P)); } catch { /* storage blocked */ } nav(); };
const get = async (p, json) => { const r = await fetch(p); if (!r.ok) throw Error("Cannot load " + p); return json ? r.json() : r.text(); };
const count = (list) => list.filter((d) => P.done[d.day]).length;

function md(src) {
  const inline = (s) => esc(s).split(/(`[^`]+`)/).map((x) => x[0] === "`" ? `<code>${x.slice(1, -1)}</code>` : x.replace(/\*\*(.+?)\*\*/g, "<b>$1</b>")).join("");
  return src.split(/```\n?([\s\S]*?)```/).map((part, i) => i % 2 ? `<pre>${esc(part)}</pre>` : part.split(/\n\s*\n/).map((b) => {
    let out = "", tag = "";
    for (const line of b.trim().split("\n")) {
      const m = line.match(/^(- |\d+\. )(.*)/), want = m ? (m[1] === "- " ? "ul" : "ol") : line ? "p" : "";
      if (want !== tag) { if (tag) out += `</${tag}>`; if (want) out += `<${want}>`; tag = want; }
      out += m ? `<li>${inline(m[2])}</li>` : inline(line) + " ";
    }
    return tag ? out + `</${tag}>` : out;
  }).join("")).join("");
}
function nav() {
  $("#top").textContent = `${count(days)} / 100 days`;
  const open = [...document.querySelectorAll("nav details")].map((d) => d.open);
  $("#nav").innerHTML = C.modules.map((m, i) => `<details ${open[i] || m.days.some((d) => d.day === view) ? "open" : ""}><summary>${m.number}. ${esc(m.title)} <span class="dim">${count(m.days)}/10</span></summary>${m.days.map((d) => `<a href="#day-${d.day}" class="${P.done[d.day] ? "done" : ""} ${d.day === view ? "on" : ""}">${d.day}. ${esc(d.title)}</a>`).join("")}</details>`).join("");
}
function home() {
  const n = count(days), next = days.find((d) => !P.done[d.day]) || days[99];
  $("#main").innerHTML = `<h1>100 Days of Python for Traders</h1><p>Ten minutes a day. You know markets; now learn to code them.</p>
  <section><h2>Your progress</h2><p>Current day: ${P.current} &middot; Completed: ${n} of 100 (${n}%)</p><div class="bar"><i style="width:${n}%"></i></div>
  <p>Next recommended: <a href="#day-${next.day}">Day ${next.day}: ${esc(next.title)}</a></p>
  <button id="exp">Export progress</button><button id="imp">Import progress</button><button id="reset">Reset all progress</button><input id="file" type="file" accept=".json" hidden><p id="msg" role="status"></p></section>
  <div class="grid">${C.modules.map((m) => `<section><h2>${m.number}. ${esc(m.title)}</h2><p class="dim">${esc(m.summary)}</p><div class="bar"><i style="width:${count(m.days) * 10}%"></i></div><p class="days">${m.days.map((d) => `<a href="#day-${d.day}" title="${esc(d.title)}" class="${P.done[d.day] ? "done" : ""}">${d.day}</a>`).join("")}</p></section>`).join("")}</div>
  <p class="dim">Education only, not investment advice.</p>`;
  $("#exp").onclick = () => download("python-for-traders-progress.json", JSON.stringify(P, null, 2));
  $("#imp").onclick = () => $("#file").click();
  $("#file").onchange = async (e) => {
    try {
      const d = JSON.parse(await e.target.files[0].text());
      if (!["done", "results", "quiz", "code"].every((k) => isObj(d[k]))) throw 0;
      P = { ...blank(), done: d.done, results: d.results, quiz: d.quiz, code: d.code, current: Math.min(100, Math.max(1, parseInt(d.current) || 1)) };
      save(); home(); $("#msg").textContent = "Progress imported.";
    } catch { $("#msg").textContent = "That is not a valid progress file. Nothing was changed."; }
  };
  $("#reset").onclick = () => { if (confirm("Delete all progress and saved code?")) { P = blank(); save(); home(); } };
}
function download(name, text) {
  const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([text])); a.download = name; a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}
function stop(reason) {
  if (worker) worker.terminate();
  worker = null;
  if (job) { clearTimeout(job.timer); const j = job; job = null; j.resolve({ fatal: reason }); }
}
function execute(kind, source, L) {
  if (job) stop("Stopped.");
  if (!worker) {
    worker = new Worker("app/js/worker.js", { type: "module" });
    worker.onerror = (e) => stop("Python could not start: " + (e.message || "check that app/vendor is installed (see README)."));
    worker.onmessage = ({ data: m }) => {
      if (!job || m.id !== job.id) return;
      if (m.started) { job.timer = setTimeout(() => stop("Stopped after 20 seconds. Is there an endless loop? Python will restart on your next run."), LIMIT); return; }
      clearTimeout(job.timer); const j = job; job = null; j.resolve(m.fatal ? { fatal: m.fatal } : m.result);
    };
  }
  return new Promise((resolve) => { job = { id: ++seq, resolve }; worker.postMessage({ id: seq, kind, source, tests: L.tests, packages: L.packages, datasets: L.datasets }); });
}
function show(box, r, kind) {
  let h = "";
  if (r.fatal) h = `<p class="bad">${esc(r.fatal)}</p>`;
  else {
    if (kind === "check") h += `<p class="${r.passed ? "ok" : "bad"}"><b>${r.passed ? "Correct. " : "Not yet. "}</b>${esc(r.feedback)}</p>${r.checks.length ? `<ul class="ok">${r.checks.map((c) => `<li>${esc(c)}</li>`).join("")}</ul>` : ""}`;
    if (r.output || !r.error) h += `<pre>${esc(r.output || "(no printed output)")}</pre>`;
    if (r.error) h += `<p class="bad"><b>${esc(r.error.type)}${r.error.line ? " on line " + r.error.line : ""}:</b> ${esc(r.error.message)}</p><p>${esc(r.error.tip)}</p>`;
  }
  box.innerHTML = h;
  for (const c of r.charts || []) {
    const d = document.createElement("div"); d.className = "chart"; box.append(d);
    if (c.kind === "png") d.innerHTML = `<img alt="Chart drawn by your code" src="data:image/png;base64,${c.data}">`;
    else { const f = JSON.parse(c.data); Plotly.newPlot(d, f.data, f.layout, { responsive: true, displaylogo: false }); }
  }
}
async function project() {
  const parts = [];
  for (const d of days.slice(90)) {
    const src = P.results[d.day] === "passed" && P.code[d.day] ? P.code[d.day] : await get(d.path + "/solution.py");
    parts.push((d.day < 100 ? src.split("# --- Try it ---")[0] : src).split("\n").filter((l) => !l.startsWith("from research_kit import")).join("\n").trim());
  }
  download("trading_research.py", parts.join("\n\n\n") + "\n");
}
async function lesson(n) {
  const D = days[n - 1];
  const [L, example, starter, solution, tests, expected] = await Promise.all([get(D.path + "/lesson.json", 1), ...["example.py", "starter.py", "solution.py", "tests.py", "expected_output.txt"].map((f) => get(`${D.path}/${f}`))]);
  if (view !== n) return;
  L.tests = tests; P.current = n; save();
  $("#main").innerHTML = `<p class="dim">Day ${n} &middot; Module ${L.module} &middot; about 10 minutes</p><h1>${esc(L.title)}</h1><p><b>Objective:</b> ${esc(L.objective)}</p>
  <section><h2>Python concept (2 min)</h2>${md(L.concept)}</section><section><h2>Trading example (2 min)</h2>${md(L.trading_example)}</section>
  <section><h2>Interactive code (3 min)</h2><div id="ex"></div><button class="go" id="run">Run code</button><button id="rex">Reset</button><button class="stop">Stop</button><details><summary>Expected output</summary><pre>${esc(expected)}</pre></details><div id="o1" role="status"></div></section>
  <section><h2>Coding challenge (2 min)</h2>${md(L.challenge)}<div id="ch"></div><button class="go" id="check">Check answer</button><button id="try">Run code</button><button id="hint">Hint</button><button id="sol">Show solution</button><button id="rch">Reset</button><button class="stop">Stop</button><div id="hints"></div><div id="o2" role="status"></div><div id="solution"></div></section>
  <section><h2>Knowledge check</h2>${md(L.quiz.question)}<div id="quiz">${L.quiz.options.map((o, i) => `<button data-i="${i}">${md(o).replace(/<\/?p>/g, "")}</button>`).join("")}</div><div id="qa" role="status"></div></section>
  ${L.local_exercise ? `<section><h2>On your own computer (optional)</h2>${md(L.local_exercise)}</section>` : ""}
  <section><h2>Key takeaway (1 min)</h2>${md(L.takeaway)}<button class="go" id="done"></button><button id="clear">Reset this lesson</button>${n === 100 ? '<button id="proj">Download my project</button>' : ""}</section>
  <p>${n > 1 ? `<a href="#day-${n - 1}">&larr; Previous</a>` : ""} ${n < 100 ? `<a style="float:right" href="#day-${n + 1}">Next &rarr;</a>` : ""}</p>`;
  const ed = (el, value) => CodeMirror($(el), { value, mode: "python", lineNumbers: true, indentUnit: 4, matchBrackets: true, autoCloseBrackets: true, extraKeys: { Tab: (c) => c.somethingSelected() ? c.indentSelection("add") : c.replaceSelection("    "), "Shift-Tab": "indentLess", Esc: (c) => c.getInputField().blur() } });
  const ex = ed("#ex", example), ch = ed("#ch", P.code[n] || starter);
  ch.on("change", () => { P.code[n] = ch.getValue(); if (P.results[n] === "passed") P.results[n] = "edited"; try { localStorage.setItem(KEY, JSON.stringify(P)); } catch { /* storage blocked */ } });
  const go = async (kind, e, box) => {
    box.innerHTML = '<p class="dim">Running. The first run loads Python and can take a while.</p>';
    const r = await execute(kind, e.getValue(), L);
    if (kind === "check" && !r.fatal) { P.results[n] = r.passed ? "passed" : "failed"; save(); }
    if (box.isConnected) show(box, r, kind);
  };
  const mark = () => { $("#done").textContent = P.done[n] ? "Completed (undo)" : "Mark complete"; };
  mark();
  $("#run").onclick = () => go("run", ex, $("#o1")); $("#try").onclick = () => go("run", ch, $("#o2")); $("#check").onclick = () => go("check", ch, $("#o2"));
  document.querySelectorAll(".stop").forEach((b) => { b.onclick = () => stop("Stopped."); });
  $("#rex").onclick = () => ex.setValue(example); $("#rch").onclick = () => ch.setValue(starter);
  let h = 0; $("#hint").onclick = () => { if (h < L.hints.length) $("#hints").innerHTML += `<div><b>Hint ${++h}</b>${md(L.hints[h - 1])}</div>`; };
  $("#sol").onclick = () => { $("#solution").innerHTML = `<pre>${esc(solution)}</pre>${md(L.solution_explanation)}`; };
  $("#quiz").onclick = (e) => { const b = e.target.closest("button"); if (!b) return; const ok = +b.dataset.i === L.quiz.answer; P.quiz[n] = ok; save(); $("#qa").innerHTML = `<p class="${ok ? "ok" : "bad"}">${ok ? "Correct." : "Not quite. Try again."}</p>${ok ? md(L.quiz.explanation) : ""}`; };
  $("#done").onclick = () => { if (P.done[n]) delete P.done[n]; else P.done[n] = true; save(); mark(); };
  $("#clear").onclick = () => { for (const k of ["done", "results", "quiz", "code"]) delete P[k][n]; save(); lesson(n); };
  if (n === 100) $("#proj").onclick = project;
}
async function route() {
  const m = location.hash.match(/^#day-(\d+)$/); view = m && m[1] >= 1 && m[1] <= 100 ? +m[1] : 0;
  if (job) stop("Stopped.");
  if (innerWidth <= 1000) document.body.classList.remove("closed");
  nav(); scrollTo(0, 0);
  try { if (view) await lesson(view); else home(); } catch (e) { $("#main").innerHTML = `<p class="bad">${esc(e.message)}</p>`; }
}
$("#menu").onclick = () => document.body.classList.toggle("closed");
get("curriculum/curriculum.json", 1).then((c) => { C = c; days = c.modules.flatMap((m) => m.days); addEventListener("hashchange", route); route(); }).catch((e) => { $("#main").innerHTML += `<p class="bad">${esc(e.message)}</p>`; });