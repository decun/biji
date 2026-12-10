/* Dibuja una página de estructura a partir de window.ESTRUCTURA (el datos.js de cada carpeta).
   Todas las estructuras salen con el mismo formato: fórmula, secciones con casos, notas y preguntas. */
(function () {
  const { $, el, zhLine, win, start } = window.Biji;
  const E = window.ESTRUCTURA;
  const main = $("main");
  document.title = E.han + " · " + E.es;

  /* --- fórmula --- */
  const top = win(E.han, E.py, E.es);
  const pattern = el("div", "pattern");
  for (const b of E.formula) {
    if (b.t === "comma") { const c = el("span", "comma", "，"); c.lang = "zh-Hans"; c.setAttribute("aria-hidden", "true"); pattern.append(c); continue; }
    const blk = el("div", "blk " + b.t);
    if (b.t === "key") {
      const py = el("span", "py py-hide"); py.textContent = b.py;
      const han = el("span", "han"); han.lang = "zh-Hans"; han.textContent = b.han;
      const es = el("span", "es"); es.textContent = b.es;
      blk.append(py, han, es);
    } else {
      const han = el("span", "han"); han.textContent = b.es;
      blk.append(han);
    }
    pattern.append(blk);
  }
  top.body.append(pattern);
  if (E.intro) top.body.append(el("p", "lead", E.intro));
  top.body.append(el("p", "lead", "Toca <b>tres veces</b> cualquier palabra con pinyin para verla dibujada trazo por trazo (<span lang='zh-Hans'>笔顺</span>)."));
  main.append(top.section);

  /* --- secciones con casos --- */
  for (const s of E.secciones || []) {
    const w = win(s.han, s.py, s.es);
    if (s.intro) w.body.append(el("p", "lead", s.intro));
    const list = el("ul", "cases");
    for (const c of s.casos) {
      const li = el("li", "case");
      const h = el("h3"); h.textContent = c.h;
      const tr = el("p", "tr"); tr.textContent = c.es;
      li.append(h, el("p", "why", c.why), zhLine(c.zh), tr);
      list.append(li);
    }
    w.body.append(list);
    main.append(w.section);
  }

  /* --- notas --- */
  if (E.notas && E.notas.length) {
    const w = win("注意", "zhùyì", "ojo con esto");
    const ol = el("ol", "notes");
    for (const n of E.notas) ol.append(el("li", "", n));
    w.body.append(ol);
    main.append(w.section);
  }

  /* --- preguntas --- */
  const Q = E.preguntas || [];
  if (Q.length) {
    const w = win("练习", "liànxí", "preguntas");
    const quiz = el("ol", "quiz");
    const foot = el("div", "quiz-foot");
    const score = el("span", "score");
    const again = el("button", "btn", "再来一次");
    again.type = "button";
    again.lang = "zh-Hans";
    again.setAttribute("aria-label", "Empezar de nuevo");
    again.title = "Borrar las respuestas y empezar de nuevo";
    foot.append(score, again);
    w.body.append(quiz, foot);
    main.append(w.section);

    let answered = 0, right = 0;
    const draw = () => {
      score.textContent = right + " / " + Q.length + (answered === Q.length ? (right === Q.length ? "  ·  太好了！" : "  ·  listo") : "");
    };
    const build = () => {
      answered = 0; right = 0;
      quiz.replaceChildren();
      Q.forEach((item) => {
        const li = el("li", "q");
        const opts = el("div", "opts");
        const fb = el("p", "fb");
        fb.setAttribute("aria-live", "polite");
        item.o.forEach((o, i) => {
          const b = el("button", "opt");
          b.type = "button";
          if (o[1]) {
            const han = el("span", "han"); han.lang = "zh-Hans"; han.textContent = o[0];
            const py = el("span", "py py-hide"); py.textContent = o[1];
            b.append(han, py);
          } else {
            const plain = el("span", "plain"); plain.textContent = o[0];
            b.append(plain);
          }
          b.addEventListener("click", () => {
            const good = i === item.ok;
            [...opts.children].forEach((x, n) => { x.disabled = true; if (n === item.ok) x.classList.add("right"); });
            if (!good) b.classList.add("wrong");
            fb.innerHTML = (good ? "<strong>Correcto.</strong> " : "<strong>No era esa.</strong> ") + item.fb;
            answered++; if (good) right++;
            draw();
          });
          opts.append(b);
        });
        li.append(el("h3", "", item.q), opts, fb);
        quiz.append(li);
      });
      draw();
    };
    again.addEventListener("click", () => { build(); quiz.scrollIntoView({ block: "start" }); });
    build();
  }

  start();
})();
