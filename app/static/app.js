"use strict";

const state = { lang: localStorage.getItem("lang") || "en", meta: null, last: null };
const $ = (sel) => document.querySelector(sel);

// Safe DOM builder: all text goes through textContent / text nodes (no XSS).
function el(tag, props = {}, ...kids) {
  const node = document.createElement(tag);
  for (const [k, v] of Object.entries(props)) {
    if (k === "class") node.className = v;
    else if (k.startsWith("on")) node.addEventListener(k.slice(2), v);
    else node.setAttribute(k, v);
  }
  for (const kid of kids.flat()) {
    if (kid == null) continue;
    node.append(kid instanceof Node ? kid : document.createTextNode(String(kid)));
  }
  return node;
}

function readProfile() {
  const profile = {};
  if (!state.meta) return profile;
  for (const f of state.meta.fields) {
    const input = $("#f-" + f.key);
    if (!input || input.value === "") { profile[f.key] = null; continue; }
    if (f.type === "number") profile[f.key] = Number(input.value);
    else if (f.type === "bool") profile[f.key] = input.value === "true";
    else profile[f.key] = input.value;
  }
  return profile;
}

function showError(msg) {
  const box = $("#error");
  box.textContent = msg || "";
  box.hidden = !msg;
}

async function loadMeta() {
  const saved = readProfile();
  const res = await fetch("/api/meta?lang=" + encodeURIComponent(state.lang));
  state.meta = await res.json();
  const ui = state.meta.ui;
  document.documentElement.lang = state.meta.lang;
  document.title = ui.title;
  $("#title").textContent = ui.title;
  $("#tagline").textContent = ui.tagline;
  $("#intro").textContent = ui.intro;
  $("#btn-check").textContent = ui.check;
  $("#btn-reset").textContent = ui.reset;
  $("#privacy").textContent = ui.privacy;
  $("#disclaimer").textContent = ui.disclaimer;

  const sw = $("#lang-switch");
  sw.replaceChildren(...state.meta.languages.map((l) =>
    el("button", { type: "button", "aria-pressed": String(l.code === state.lang),
      onclick: () => setLang(l.code) }, l.label)));

  const fields = $("#fields");
  fields.replaceChildren(...state.meta.fields.map((f) => {
    const id = "f-" + f.key;
    let input;
    if (f.type === "number") {
      input = el("input", { id, type: "number", min: "0", inputmode: "numeric" });
    } else {
      input = el("select", { id },
        el("option", { value: "" }, ui.unsure),
        f.options.map((o) => el("option", { value: o.value }, o.label)));
    }
    const prev = saved[f.key];
    if (prev !== null && prev !== undefined) input.value = String(prev);
    return el("div", {}, el("label", { for: id }, f.label), input);
  }));
  if (state.last) renderResults(state.last);
}

function setLang(code) {
  state.lang = code;
  localStorage.setItem("lang", code);
  loadMeta().then(() => { if (state.last) checkSchemes(); });
}

function schemeCard(s) {
  const ui = state.meta.ui;
  const label = { eligible: ui.eligible, maybe: ui.maybe, not_eligible: ui.not_eligible }[s.status];
  const answer = el("div", { class: "answer", hidden: "" });
  const btn = el("button", { type: "button", onclick: async () => {
    btn.disabled = true; answer.hidden = false; answer.textContent = ui.loading;
    try {
      const res = await fetch("/api/explain", { method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ scheme_id: s.id, profile: state.last.profile, lang: state.lang }) });
      if (!res.ok) throw new Error(res.status);
      const data = await res.json();
      answer.replaceChildren(data.text,
        el("span", { class: "badge" }, data.source === "watsonx" ? ui.ai_badge : ui.rules_badge));
    } catch (e) { answer.textContent = ui.error; }
    btn.disabled = false;
  } }, ui.explain);

  return el("article", { class: "scheme " + s.status },
    el("span", { class: "tag" }, label),
    el("h3", {}, s.name),
    el("p", {}, s.summary),
    el("p", {}, el("strong", {}, ui.benefit + ": "), s.benefit),
    s.missing.length ? el("div", { class: "note maybe" }, el("strong", {}, ui.confirm + ": "),
      el("ul", {}, s.missing.map((m) => el("li", {}, m)))) : null,
    s.unmet.length ? el("div", { class: "note no" }, el("strong", {}, ui.unmet + ": "),
      el("ul", {}, s.unmet.map((m) => el("li", {}, m)))) : null,
    s.status !== "not_eligible" ? el("p", {}, el("strong", {}, ui.documents + ": "), s.documents.join(", ")) : null,
    el("div", { class: "row" }, btn,
      el("a", { href: s.apply_url, target: "_blank", rel: "noopener noreferrer" }, ui.apply + " ↗")),
    answer);
}

function renderResults(data) {
  const ui = state.meta.ui;
  const out = $("#results");
  const section = (key, title) => data[key].length
    ? el("div", {}, el("h2", {}, `${title} (${data[key].length})`), data[key].map(schemeCard)) : null;
  out.replaceChildren(
    section("eligible", ui.eligible),
    section("maybe", ui.maybe),
    data.not_eligible.length
      ? el("details", {}, el("summary", {}, `${ui.show_not} (${data.not_eligible.length})`),
          data.not_eligible.map(schemeCard)) : null);
}

async function checkSchemes() {
  showError("");
  try {
    const res = await fetch("/api/check", { method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ profile: readProfile(), lang: state.lang }) });
    if (!res.ok) throw new Error(res.status);
    state.last = await res.json();
    renderResults(state.last);
  } catch (e) { showError(state.meta.ui.error); }
}

$("#profile-form").addEventListener("submit", (e) => { e.preventDefault(); checkSchemes(); });
$("#btn-reset").addEventListener("click", () => {
  $("#profile-form").reset(); state.last = null; $("#results").replaceChildren(); showError("");
});
loadMeta().catch(() => showError("Could not load the app. Is the server running?"));
