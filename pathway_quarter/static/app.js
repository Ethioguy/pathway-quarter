// Pathway Quarter: small, dependency-free script. Content comes from the JSON the Python build embeds.
// Progress stays in this browser only (localStorage), never sent anywhere.
(() => {
  "use strict";
  const D = JSON.parse(document.getElementById("data").textContent);
  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const KEY = "pathway-quarter-v1";
  let st = { track: "any", custom: {}, done: {}, cur: 0 };
  try { Object.assign(st, JSON.parse(localStorage.getItem(KEY) || "{}")); } catch (e) { /* storage unavailable */ }
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(st)); } catch (e) { /* ignore */ } };
  const list = (s) => (s || "").split(",").map((x) => x.trim()).filter(Boolean);
  const ul = (a) => "<ul>" + a.map((x) => "<li>" + esc(x) + "</li>").join("") + "</ul>";

  function track() {
    if (st.track !== "custom") return D.tracks.find((t) => t.id === st.track) || D.tracks[0];
    const c = st.custom, base = D.tracks[0], win = (c.win || "").trim();
    const words = win.split(/\s+/);
    return {
      id: "custom", name: c.name || "Your own job type",
      roles: list(c.roles).length ? list(c.roles) : ["Add entry roles above"],
      keywords: list(c.keywords).length ? list(c.keywords) : ["Add keywords above"],
      where: list(c.where).length ? list(c.where) : base.where,
      ai_task: c.task || "Add a task to automate above",
      bullet: words.length > 1
        ? { action: words[0][0].toUpperCase() + words[0].slice(1), result: words.slice(1).join(" "), impact: "add the impact" }
        : base.bullet,
      story_question: list(c.keywords).length ? `Tell me about a time you used ${list(c.keywords)[0]} to solve a problem.` : base.story_question,
      intro: { role: "someone building a career in " + (c.name || "my field"), win: win || base.intro.win },
      coach_move: "Fill in the fields together; the learner owns every word.",
    };
  }

  const TIPS = {
    0: (t) => "<b>Example target</b>" + ul([`Role: ${t.roles[0]}`, `Task: ${t.ai_task}`]),
    1: (t) => "<b>Roles that may fit</b>" + ul(t.roles),
    2: (t) => "<b>Example action goal</b>" + ul([`By the end of week 4, research three employers hiring for ${t.roles[0]} and note what they ask for.`]),
    3: (t) => "<b>Where to search</b>" + ul(t.where) + "<b>Keywords to look for</b>" + ul(t.keywords),
    4: (t) => "<b>Keywords to use truthfully</b>" + ul(t.keywords),
    5: (t) => "<b>Example impact bullet</b>" + ul([`${t.bullet.action} ${t.bullet.result}, ${t.bullet.impact}.`]),
    6: (t) => "<b>Check every keyword</b>" + ul(t.keywords),
    7: (t) => "<b>Introduction starter</b>" + ul([`I'm [name], ${t.intro.role}. Recently I ${t.intro.win}.`]),
    8: (t) => "<b>Questions to ask someone in this field</b>" + ul(["What does a strong first year look like in your role?", "Which skill do you wish you'd built earlier?", `Where would you look for ${t.roles[0]} openings?`]),
    9: (t) => "<b>Headline idea</b>" + ul([`${t.roles[0]} | ${t.keywords.slice(0, 3).join(" · ")}`]),
    10: (t) => "<b>Build idea for this job type</b>" + ul([t.ai_task, "Where does a person approve before anything changes?"]),
    11: (t) => "<b>Practice question</b>" + ul([t.story_question]),
    12: (t) => "<b>Next-quarter idea</b>" + ul([`Extend your helper or start a second one for another ${t.name.toLowerCase()} task.`]),
  };

  function renderWeek(n) {
    const w = D.weeks[n], p = D.phases[w.phase], t = track(), el = $("week");
    st.cur = n; save();
    el.style.setProperty("--c", p.hex);
    el.innerHTML = `
      <div>
        <p class="kicker">Week ${w.week} · ${esc(p.name)}</p>
        <h3>${esc(w.title)}</h3>
        <p class="gain">${esc(w.gain)}</p>
        ${ul(w.points)}
        <div class="panel"><b>Your build this week:</b> ${esc(w.build)}</div>
        <div class="panel track"><p class="kicker">For ${esc(t.name)}</p>${TIPS[w.week] ? TIPS[w.week](t) : ""}<p class="small">Coach move for this job type: ${esc(t.coach_move)}</p></div>
        <p><b>Coach move:</b> ${esc(w.coach_move)}</p>
      </div>
      <div>
        <h3>Quick check</h3>
        ${w.quiz.map((q, i) => `<div class="q" data-i="${i}"><p>${esc(q.q)}</p><div class="opts">${q.options.map((o, j) => `<button type="button" data-j="${j}">${esc(o)}</button>`).join("")}</div><div class="why" aria-live="polite"></div></div>`).join("")}
        <label class="confirm"><input type="checkbox" id="doneBox" ${st.done[n] ? "checked" : ""}> I have finished this week's build. Only I can confirm this.</label>
        <div class="wnav">
          <button type="button" class="btn ghost" id="prevW" ${n === 0 ? "disabled" : ""}>Previous week</button>
          <button type="button" class="btn" id="nextW" ${n === D.weeks.length - 1 ? "disabled" : ""}>Next week</button>
        </div>
      </div>`;
    el.querySelectorAll(".q").forEach((qe) => {
      const q = w.quiz[+qe.dataset.i];
      qe.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => {
        if (qe.dataset.done) return;
        qe.dataset.done = "1";
        const j = +b.dataset.j;
        qe.querySelectorAll("button")[q.answer].classList.add("ok");
        if (j !== q.answer) b.classList.add("no");
        qe.querySelector(".why").textContent = (j === q.answer ? "Right. " : "Not quite. ") + q.why;
      }));
    });
    $("doneBox").addEventListener("change", (e) => { st.done[n] = e.target.checked; save(); paintPath(); });
    $("prevW").addEventListener("click", () => renderWeek(n - 1));
    $("nextW").addEventListener("click", () => renderWeek(n + 1));
    document.querySelectorAll(".tabs button").forEach((b) => b.setAttribute("aria-selected", String(b.dataset.phase === w.phase)));
    paintPath();
  }

  function paintPath() {
    const cells = document.querySelectorAll(".cell");
    cells.forEach((c) => {
      const n = +c.dataset.week;
      c.classList.toggle("done", !!st.done[n]);
      c.classList.toggle("current", n === st.cur);
    });
    const count = Object.values(st.done).filter(Boolean).length;
    $("progressText").textContent = `${count} of ${D.weeks.length} builds done`;
  }

  function go(n) { renderWeek(n); $("program").scrollIntoView({ behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" }); }
  document.querySelectorAll("[data-week]").forEach((el) => el.addEventListener("click", (e) => { e.preventDefault(); go(+el.dataset.week); }));
  document.querySelectorAll(".tabs button").forEach((b) => b.addEventListener("click", () => renderWeek(D.weeks.find((w) => w.phase === b.dataset.phase).week)));

  // Track picker
  const CF = { cName: "name", cRoles: "roles", cKeywords: "keywords", cWhere: "where", cTask: "task", cWin: "win" };
  function applyTrack() {
    document.querySelectorAll("#pick button").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.track === st.track)));
    $("custom").hidden = st.track !== "custom";
    const t = track();
    $("bA").placeholder = t.bullet.action; $("bR").placeholder = t.bullet.result; $("bI").placeholder = t.bullet.impact;
    $("iRole").placeholder = t.intro.role; $("iWin").placeholder = t.intro.win;
    $("sQ").textContent = "Practice question: " + t.story_question;
    tools(); renderWeek(st.cur || 0); save();
  }
  $("pick").addEventListener("click", (e) => { const b = e.target.closest("button"); if (b) { st.track = b.dataset.track; applyTrack(); } });
  Object.keys(CF).forEach((id) => {
    $(id).value = st.custom[CF[id]] || "";
    $(id).addEventListener("input", () => { st.custom[CF[id]] = $(id).value; applyTrack(); });
  });

  // Practice tools: values fall back to the track's example
  const v = (id) => $(id).value.trim() || $(id).placeholder;
  function tools() {
    $("bOut").textContent = `${v("bA")} ${v("bR")}, ${v("bI")}.`;
    const name = $("iName").value.trim() || "[your name]";
    const room = {
      interview: `Hello, I'm ${name}. I'm ${v("iRole")}, and recently I ${v("iWin")}. I'd love to bring that kind of result to this team.`,
      event: `Hi, I'm ${name}, ${v("iRole")}. One thing I'm proud of: I ${v("iWin")}. What brings you here today?`,
      advice: `Hi, I'm ${name}, ${v("iRole")}. Recently I ${v("iWin")}, and your path really interests me. Could I ask you for 20 minutes of advice?`,
    }[$("iRoom").value];
    $("iOut").textContent = room;
    const parts = [["Situation", "sS"], ["Task", "sT"], ["Action", "sAc"], ["Result", "sR"], ["Reflect", "sRe"]]
      .map(([k, id]) => `${k}: ${$(id).value.trim() || "…"}`);
    $("sOut").textContent = parts.join(" | ");
  }
  ["bA", "bR", "bI", "iName", "iRole", "iWin", "iRoom", "sS", "sT", "sAc", "sR", "sRe"].forEach((id) => $(id).addEventListener("input", tools));
  document.querySelectorAll("[data-copy]").forEach((b) => b.addEventListener("click", async () => {
    const text = $(b.dataset.copy).textContent;
    try { await navigator.clipboard.writeText(text); $("copyMsg").textContent = "Copied. Review it before you use it."; }
    catch (e) { $("copyMsg").textContent = "Copy isn't available here. Select the text and copy it yourself."; }
  }));

  applyTrack();
})();
