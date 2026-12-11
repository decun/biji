/* Dibuja la página de un módulo del curso a partir de window.DANYUAN (danyuan/<n>/datos.js):
   palabras nuevas con ejemplos, puntos de gramática, los textos con pinyin y traducción, y preguntas. */
(function () {
  const { $, el, zhLine, win, start } = window.Biji;
  const M = window.DANYUAN;
  const main = $("main");
  document.title = "第" + M.num + "课 · " + M.es;

  const zh = (han, cls) => { const s = el("span", cls || ""); s.lang = "zh-Hans"; s.textContent = han; return s; };

  /* --- cabecera --- */
  const top = win("第" + M.num + "课", M.py, "módulo " + M.num);
  const h = el("h1", "zi-title");
  const ruby = document.createElement("ruby"); ruby.lang = "zh-Hans";
  ruby.append(el("span", "rb", M.han));
  const rt = document.createElement("rt"); rt.textContent = M.py; ruby.append(rt);
  h.append(ruby);
  top.body.append(h, el("p", "tr lead", M.es));
  if (M.intro) top.body.append(el("p", "lead", M.intro));
  top.body.append(el("p", "lead", "Clases: " + M.clases.join(", ") + "."));
  if (M.falta) top.body.append(el("p", "lead falta", "⚠ " + M.falta));
  top.body.append(el("p", "lead", "Toca cualquier palabra con pinyin: verás cómo se escribe, su significado y un enlace para practicar los trazos."));
  main.append(top.section);

  /* --- palabras nuevas --- */
  for (const g of M.shengci || []) {
    const w = win(g.han, "shēngcí", g.es);
    w.section.classList.add("shengci");
    const grid = el("div", "vocab");
    for (const p of g.palabras) {
      const card = el("div", "voc");
      const head = el("div", "voc-head");
      const a = el("a", "voc-han"); a.lang = "zh-Hans"; a.textContent = p.zh; a.href = "../../bishun/?zi=" + encodeURIComponent(p.zh); a.title = "Ver los trazos de " + p.zh;
      const py = el("span", "py py-hide", p.py);
      head.append(a, py);
      card.append(head, el("p", "tr voc-es", p.es));
      if (p.nota) card.append(el("p", "voc-nota", p.nota));
      if (p.ej && p.ej.length) {
        const ul = el("ul", "voc-ej");
        for (const e of p.ej) {
          const li = el("li");
          const line = zhLine(e.zh); line.classList.add("small");
          const tr = el("p", "tr"); tr.textContent = e.es;
          li.append(line, tr);
          ul.append(li);
        }
        card.append(ul);
      }
      grid.append(card);
    }
    w.body.append(grid);
    main.append(w.section);
  }

  /* --- gramática --- */
  if (M.yufa && M.yufa.length) {
    const w = win("语法", "yǔfǎ", "gramática del módulo");
    const list = el("ul", "cases");
    for (const g of M.yufa) {
      const li = el("li", "case");
      const t = el("h3"); t.append(g.h); if (g.py) { t.append(" "); t.append(el("span", "py py-hide", g.py)); }
      li.append(t, el("p", "why", g.why));
      for (const c of g.casos) {
        const tr = el("p", "tr"); tr.textContent = c.es;
        li.append(zhLine(c.zh), tr);
      }
      list.append(li);
    }
    w.body.append(list);
    main.append(w.section);
  }

  /* --- textos --- */
  for (const k of M.kewen || []) {
    const w = win(k.han, "kèwén", k.es);
    const dl = el("div", "dialog");
    for (const l of k.lineas) {
      const row = el("div", "line");
      const who = el("span", "who"); who.lang = "zh-Hans"; who.textContent = l.who;
      const body = el("div", "line-body");
      const tr = el("p", "tr"); tr.textContent = l.es;
      body.append(zhLine(l.zh), tr);
      row.append(who, body);
      dl.append(row);
    }
    w.body.append(dl);
    main.append(w.section);
  }

  /* --- preguntas (mismo formato que las estructuras) --- */
  const Q = M.preguntas || [];
  if (Q.length) {
    const w = win("练习", "liànxí", "preguntas");
    const quiz = el("ol", "quiz");
    const foot = el("div", "quiz-foot");
    const score = el("span", "score");
    const again = el("button", "btn", "再来一次"); again.type = "button"; again.lang = "zh-Hans"; again.title = "Empezar de nuevo";
    foot.append(score, again);
    w.body.append(quiz, foot);
    main.append(w.section);
    let answered = 0, right = 0;
    const draw = () => { score.textContent = right + " / " + Q.length + (answered === Q.length ? (right === Q.length ? "  ·  太好了！" : "  ·  listo") : ""); };
    const build = () => {
      answered = 0; right = 0; quiz.replaceChildren();
      Q.forEach((item) => {
        const li = el("li", "q");
        const opts = el("div", "opts");
        const fb = el("p", "fb"); fb.setAttribute("aria-live", "polite");
        item.o.forEach((o, i) => {
          const b = el("button", "opt"); b.type = "button";
          const han = el("span", "han"); han.lang = "zh-Hans"; han.textContent = o[0];
          b.append(han);
          if (o[1]) b.append(el("span", "py py-hide", o[1]));
          b.addEventListener("click", () => {
            const good = i === item.ok;
            [...opts.children].forEach((x, n) => { x.disabled = true; if (n === item.ok) x.classList.add("right"); });
            if (!good) b.classList.add("wrong");
            fb.innerHTML = (good ? "<strong>Correcto.</strong> " : "<strong>No era esa.</strong> ") + item.fb;
            answered++; if (good) right++; draw();
          });
          opts.append(b);
        });
        const q = el("h3"); q.append(zh(item.q)); li.append(q, opts, fb);
        quiz.append(li);
      });
      draw();
    };
    again.addEventListener("click", () => { build(); quiz.scrollIntoView({ block: "start" }); });
    build();
  }

  /* --- solo palabras: esconde todo menos las listas, y en ellas solo deja palabra, pinyin y significado --- */
  const onlyWords = () => {
    const on = document.body.classList.toggle("solo-shengci");
    const b = $("words"); if (b) b.setAttribute("aria-pressed", String(on));
    if (on) window.scrollTo({ top: 0 });
  };
  if ($("words")) $("words").addEventListener("click", onlyWords);
  document.addEventListener("keydown", (e) => { if (!e.metaKey && !e.ctrlKey && !e.altKey && e.key.toLowerCase() === "w" && e.target.tagName !== "INPUT") onlyWords(); });

  start();
})();
