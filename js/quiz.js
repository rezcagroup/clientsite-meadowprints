/* "Stitch it or print it?" method quiz */
(function () {
  const D = window.MEADOW_QUIZ;
  const root = document.getElementById("quiz");
  if (!D || !root) return;
  const stage = document.getElementById("quiz-stage");
  const bar = document.getElementById("quiz-bar");
  const count = document.getElementById("quiz-count");
  const back = document.getElementById("quiz-back");
  const Q = D.questions;
  let step = 0;
  let answers = [];

  const strip = (s) => { const t = document.createElement("div"); t.innerHTML = s; return t.textContent; };

  function progress() {
    const done = Math.min(step, Q.length);
    bar.style.width = (done / Q.length * 100) + "%";
    count.textContent = step < Q.length ? `Question ${step + 1} of ${Q.length}` : "Your result";
    back.hidden = step === 0;
  }

  function renderQuestion() {
    const q = Q[step];
    stage.innerHTML = `
      <div class="quiz-q">
        <h2 tabindex="-1" id="quiz-h">${q.q}</h2>
        <p class="quiz-help">${q.help}</p>
        <div class="quiz-opts" role="group" aria-labelledby="quiz-h">
          ${q.options.map((o, i) => `
            <button type="button" class="quiz-opt${answers[step] === i ? " is-picked" : ""}" data-i="${i}" aria-pressed="${answers[step] === i}">
              <span class="quiz-opt-mark" aria-hidden="true"></span>
              <span class="quiz-opt-text"><b>${o.label}</b><small>${o.sub}</small></span>
            </button>`).join("")}
        </div>
      </div>`;
    stage.querySelectorAll(".quiz-opt").forEach(btn => btn.addEventListener("click", () => {
      answers[step] = +btn.dataset.i;
      stage.querySelectorAll(".quiz-opt").forEach(b => { b.classList.toggle("is-picked", b === btn); b.setAttribute("aria-pressed", b === btn); });
      setTimeout(() => { step++; show(); }, 220);
    }));
  }

  function decide() {
    const sc = { E: 0, S: 0, D: 0 };
    const flags = new Set();
    answers.forEach((a, i) => {
      const o = Q[i].options[a];
      Object.entries(o.score).forEach(([k, v]) => { sc[k] += v; });
      if (o.flag) flags.add(o.flag);
    });
    if (flags.has("mix")) return { key: "SPLIT", sc };
    // ties go to the method that suits the item best (tees and hoodies print, everything else stitches)
    const lean = [0, 1].includes(answers[0]) ? "S" : "E";
    const order = Object.entries(sc).sort((a, b) => (b[1] - a[1]) || ((b[0] === lean) - (a[0] === lean)));
    return { key: order[0][0], sc };
  }

  function quoteHref(r, pick) {
    const qty = ["Under 12", "12-24", "25-49", "100-249"][answers[1]];
    const lines = Q.map((q, i) => `${strip(q.q).replace(/\?$/, "")}: ${strip(q.options[answers[i]].label)}`);
    const head = `Method quiz result: ${r.name}` + (pick ? `\nProduct: ${pick.mfr} ${pick.name} (${pick.style})` : "");
    const p = new URLSearchParams({ decoration: r.decoration, quantity: qty, notes: head + "\n" + lines.join("\n"), method: r.name, qtylabel: strip(Q[1].options[answers[1]].label) });
    if (pick) { p.set("product", pick.q); p.set("pick", `${pick.mfr} ${pick.name}`); p.set("style", pick.style); p.set("img", pick.img); }
    else { const fallback = ["T-Shirts", "Hoodies & Fleece", "Embroidered Polos", "Hats & Caps", "Jackets & Outerwear", "Not sure yet"][answers[0]]; p.set("product", fallback); }
    return "quote?" + p.toString() + "#quote-form";
  }

  function renderResult() {
    const { key } = decide();
    const r = D.results[key];
    const pk = D.picks[answers[0]];
    const extra = [];
    const a = (i) => answers[i];
    if (a(1) === 0 && key !== "D") extra.push("Small orders are welcome. We'll confirm pricing for your quantity on the quote.");
    if (a(2) === 2 && key === "E") extra.push("Photo-style art gets simplified for thread. Your free proof shows exactly how it will stitch.");
    if (a(3) === 2 && key === "E") extra.push("Large designs cost more to stitch, so we may suggest a printed back with an embroidered front.");
    if (a(2) === 3) extra.push("Not sure about colors? Send your logo and we'll count them for you.");
    stage.innerHTML = `
      <div class="quiz-result">
        <span class="eyebrow">${r.eyebrow}</span>
        <h2 tabindex="-1" id="quiz-h">We'd go with <span>${r.name}</span></h2>
        <p class="lead">${r.lead}</p>
        <ul class="checklist">${r.why.concat(extra).map(w => `<li>${w}</li>`).join("")}</ul>
        <div class="quiz-answers" aria-label="Your answers">
          ${Q.map((q, i) => `<span>${q.options[answers[i]].label}</span>`).join("")}
        </div>
        <div class="quiz-picker">
          <span class="eyebrow">Last step</span>
          <h3>Now pick your ${pk.noun}</h3>
          <p class="quiz-help">Tap one and we'll fill out your quote. You just add your name and email.</p>
          <div class="quiz-products">
            ${pk.items.map((it, i) => `
              <button type="button" class="quiz-prod" data-i="${i}">
                <span class="quiz-prod-img">${it.img ? `<img src="${it.img}" alt="" loading="lazy" width="160" height="240">` : ""}</span>
                <b>${it.name}</b><small>${it.mfr} ${it.style}</small>
              </button>`).join("")}
          </div>
          <div class="quiz-picker-links">
            <a href="${pk.browse}">${pk.browseLabel}</a>
            <a href="${quoteHref(r)}">Skip, I haven't picked a product yet</a>
          </div>
        </div>
        <div class="quiz-result-foot">
          <a href="${r.link[0]}">${r.link[1]}</a>
          <button type="button" class="quiz-retake" id="quiz-retake">Retake the quiz</button>
        </div>
      </div>`;
    stage.querySelectorAll(".quiz-prod").forEach(b => b.addEventListener("click", () => { location.href = quoteHref(r, pk.items[+b.dataset.i]); }));
    document.getElementById("quiz-retake").addEventListener("click", () => { step = 0; answers = []; show(); });
  }

  function show() {
    progress();
    stage.classList.remove("quiz-in"); void stage.offsetWidth; stage.classList.add("quiz-in");
    if (step < Q.length) renderQuestion(); else renderResult();
    const h = document.getElementById("quiz-h");
    if (h && (step > 0 || answers.length)) h.focus({ preventScroll: true });
    if (step > 0) root.scrollIntoView({ block: "start", behavior: "smooth" });
  }

  back.addEventListener("click", () => { if (step > 0) { step--; show(); } });
  show();
})();
