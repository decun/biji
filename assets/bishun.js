/* 笔顺 · orden de los trazos. Dibuja cada carácter de la palabra pedida (?zi=厕所) con Hanzi Writer,
   deja verlo trazo a trazo, practicarlo con el dedo, y lista qué otras palabras del cuaderno
   se arman con cada carácter. Los datos de trazos vienen del proyecto Make Me a Hanzi (CDN de jsdelivr). */
(function () {
  const { $, el, win, start } = window.Biji;
  const D = window.CIDIAN || { ZI: {}, CI: {} };
  const main = $("main");
  const HAN = /[一-鿿]/;
  const writers = [];

  /* ---------- colores del tema para los trazos ---------- */
  const cssVar = (name) => getComputedStyle(document.documentElement).getPropertyValue(name).trim();
  const alpha = (hex, a) => {
    const m = /^#([0-9a-f]{6})$/i.exec(hex);
    if (!m) return hex;
    const n = parseInt(m[1], 16);
    return `rgba(${n >> 16}, ${(n >> 8) & 255}, ${n & 255}, ${a})`;
  };
  function colors() {
    const ink = cssVar("--ink");
    return { strokeColor: ink, radicalColor: cssVar("--pinyin"), outlineColor: alpha(ink, 0.18), highlightColor: cssVar("--bar"), drawingColor: ink };
  }
  function recolor() {
    const c = colors();
    for (const w of writers) for (const k of Object.keys(c)) w.updateColor(k, c[k], { duration: 0 });
  }
  new MutationObserver(recolor).observe(document.documentElement, { attributes: true, attributeFilter: ["data-skin"] });

  /* ---------- datos de trazos: primero los del repo (assets/zi), si no, el CDN ---------- */
  const CDN = "https://cdn.jsdelivr.net/npm/hanzi-writer-data@2.0/";
  const cache = {};
  function loadZi(ch) {
    if (!cache[ch]) {
      const get = (url) => fetch(url).then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); });
      cache[ch] = get("../assets/zi/" + encodeURIComponent(ch) + ".json").catch(() => get(CDN + encodeURIComponent(ch) + ".json"));
    }
    return cache[ch];
  }
  const charDataLoader = (ch, onLoad, onErr) => loadZi(ch).then(onLoad, onErr);

  /* ---------- datos ---------- */
  function busca(word) {
    if (D.CI[word]) return { py: D.CI[word][0], es: D.CI[word][1] };
    if (word.length === 1 && D.ZI[word]) return { py: D.ZI[word][0], es: D.ZI[word][1] };
    const parts = [...word].map((ch) => D.ZI[ch]);
    if (parts.every(Boolean)) return { py: parts.map((p) => p[0].split(" / ")[0]).join(" "), es: parts.map((p) => p[1].split(";")[0]).join(" + "), guess: true };
    return null;
  }
  const conEl = (ch, except) => Object.keys(D.CI).filter((w) => w !== except && w.includes(ch)).sort((a, b) => a.length - b.length || a.localeCompare(b, "zh"));

  /* ---------- cajas de caracteres ---------- */
  function grid(size) {
    const s = document.createElementNS("http://www.w3.org/2000/svg", "svg");
    s.setAttribute("width", size); s.setAttribute("height", size);
    s.setAttribute("viewBox", `0 0 ${size} ${size}`);
    s.setAttribute("class", "mizi");
    const ln = (x1, y1, x2, y2) => {
      const l = document.createElementNS("http://www.w3.org/2000/svg", "line");
      l.setAttribute("x1", x1); l.setAttribute("y1", y1); l.setAttribute("x2", x2); l.setAttribute("y2", y2);
      s.append(l);
    };
    ln(0, 0, size, size); ln(size, 0, 0, size); ln(size / 2, 0, size / 2, size); ln(0, size / 2, size, size / 2);
    return s;
  }

  function cajaCaracter(ch, size, enlazar) {
    const card = el("div", "zi");
    const svg = grid(size);
    const box = el("div", "zi-box");
    box.append(svg);
    const head = el("div", "zi-head");
    const big = el(enlazar ? "a" : "span", "zi-han");
    big.lang = "zh-Hans"; big.textContent = ch;
    if (enlazar) { big.href = "?zi=" + encodeURIComponent(ch); big.title = "Ver solo " + ch; }
    const meta = el("div", "zi-meta");
    const info = D.ZI[ch];
    meta.append(el("span", "py", info ? info[0] : "—"));
    meta.append(el("span", "tr", info ? info[1] : "no está en el diccionario del cuaderno"));
    const count = el("span", "strokes", "…");
    meta.append(count);
    head.append(big, meta);
    const acts = el("div", "zi-acts");
    const bPlay = el("button", "btn small", "播放"); bPlay.type = "button"; bPlay.title = "Animar (play)";
    const bStep = el("button", "btn small", "一笔"); bStep.type = "button"; bStep.title = "Un trazo más";
    const bQuiz = el("button", "btn small", "练习"); bQuiz.type = "button"; bQuiz.title = "Practicar: dibuja los trazos con el dedo"; bQuiz.setAttribute("aria-pressed", "false");
    const fb = el("p", "fb", "");
    acts.append(bPlay, bStep, bQuiz);
    card.append(head, box, acts, fb);

    const c = colors();
    const w = HanziWriter.create(svg, ch, {
      width: size, height: size, padding: Math.round(size * 0.08),
      strokeAnimationSpeed: 1, delayBetweenStrokes: 350, strokeFadeDuration: 250,
      showHintAfterMisses: 2, charDataLoader, ...c,
      onLoadCharDataError: () => { count.textContent = "sin datos de trazos"; bPlay.disabled = bStep.disabled = bQuiz.disabled = true; }
    });
    writers.push(w);
    let total = 0, step = 0, quizOn = false;
    loadZi(ch).then((d) => { total = d.strokes.length; count.textContent = total + " 笔 · " + total + (total === 1 ? " trazo" : " trazos"); }).catch(() => {});

    const stopQuiz = () => { if (!quizOn) return; quizOn = false; w.cancelQuiz(); bQuiz.setAttribute("aria-pressed", "false"); fb.textContent = ""; w.showCharacter(); };
    bPlay.addEventListener("click", () => { stopQuiz(); step = 0; w.animateCharacter(); });
    bStep.addEventListener("click", () => {
      stopQuiz();
      if (step === 0 || step >= total) { step = 0; w.hideCharacter({ duration: 0 }); }
      w.animateStroke(step); step += 1;
      fb.textContent = total ? `第 ${step} 笔 · trazo ${step} de ${total}` : "";
    });
    bQuiz.addEventListener("click", () => {
      if (quizOn) { stopQuiz(); return; }
      quizOn = true; step = 0;
      bQuiz.setAttribute("aria-pressed", "true");
      fb.textContent = "Dibuja los trazos en orden, con el dedo o el mouse.";
      w.hideCharacter({ duration: 0 });
      w.quiz({
        onMistake: (s) => { fb.textContent = `✕ ese no es el trazo ${s.strokeNum + 1}. Quedan ${s.strokesRemaining}.`; },
        onCorrectStroke: (s) => { fb.textContent = `✓ trazo ${s.strokeNum + 1}. Quedan ${s.strokesRemaining}.`; },
        onComplete: (s) => { quizOn = false; bQuiz.setAttribute("aria-pressed", "false"); fb.textContent = s.totalMistakes ? `写对了 · listo, con ${s.totalMistakes} ${s.totalMistakes === 1 ? "error" : "errores"}.` : "写对了 · ¡perfecto, sin errores!"; }
      });
    });
    card.play = () => new Promise((ok) => { stopQuiz(); step = 0; w.animateCharacter({ onComplete: ok }); });
    return card;
  }

  /* ---------- lista de palabras ---------- */
  function palabraLink(wd) {
    const a = el("a", "entry word");
    a.href = "?zi=" + encodeURIComponent(wd);
    const [py, es] = D.CI[wd];
    const han = el("span", "han"); han.lang = "zh-Hans"; han.textContent = wd;
    a.append(el("span", "py", py), han, el("span", "es tr", es));
    return a;
  }

  /* ---------- buscador ---------- */
  function buscador(valor) {
    const f = el("form", "search");
    f.action = ""; f.method = "get";
    const inp = el("input"); inp.name = "zi"; inp.type = "search"; inp.lang = "zh-Hans"; inp.value = valor || "";
    inp.placeholder = "escribe una palabra en chino"; inp.setAttribute("aria-label", "Palabra en chino"); inp.autocomplete = "off";
    const b = el("button", "btn", "查"); b.type = "submit"; b.title = "Buscar";
    f.append(inp, b);
    f.addEventListener("submit", (e) => {
      const v = inp.value.trim();
      if (!HAN.test(v)) { e.preventDefault(); inp.setCustomValidity("Escribe caracteres chinos"); inp.reportValidity(); }
    });
    inp.addEventListener("input", () => inp.setCustomValidity(""));
    return f;
  }

  /* ---------- página ---------- */
  function render() {
    const q = new URLSearchParams(location.search).get("zi") || "";
    const word = [...q.normalize("NFC")].filter((c) => HAN.test(c)).join("");
    const chars = [...word];

    const top = win("笔顺", "bǐshùn", "orden de los trazos");
    top.body.append(buscador(word));
    if (!word) {
      top.body.append(el("p", "lead", "Escribe una palabra, o toca una palabra en <span lang='zh-Hans'>问答</span> o en una estructura de <span lang='zh-Hans'>语法</span> y sigue el enlace del infotip, y la verás aquí dibujada trazo por trazo."));
      main.append(top.section);
      const idx = win("索引", "suǒyǐn", "todos los caracteres del cuaderno");
      const ul = el("div", "zi-index");
      for (const ch of Object.keys(D.ZI).sort((a, b) => D.ZI[a][0].localeCompare(D.ZI[b][0]))) {
        const a = el("a", "zi-chip"); a.href = "?zi=" + encodeURIComponent(ch); a.lang = "zh-Hans"; a.textContent = ch; a.title = D.ZI[ch][0] + " · " + D.ZI[ch][1];
        ul.append(a);
      }
      idx.body.append(el("p", "lead", Object.keys(D.ZI).length + " caracteres, ordenados por pinyin. Toca uno."), ul);
      main.append(idx.section);
      document.title = "笔顺 · orden de los trazos";
      return;
    }

    document.title = word + " · 笔顺";
    const info = busca(word);
    const h = el("h1", "zi-title");
    const ruby = document.createElement("ruby"); ruby.lang = "zh-Hans";
    const rb = el("span", "rb", word); const rt = document.createElement("rt"); rt.textContent = info ? info.py : "";
    ruby.append(rb, rt);
    h.append(ruby);
    top.body.append(h);
    if (info) top.body.append(el("p", "tr lead", (info.guess ? "Carácter por carácter: " : "") + info.es));
    else top.body.append(el("p", "lead", "Esta palabra no está en el diccionario del cuaderno; igual te dibujo los trazos."));
    if (chars.length > 1) top.body.append(el("p", "lead", "Toca un carácter grande para verlo solo, con sus propias palabras."));

    const size = Math.min(240, Math.max(150, Math.floor((Math.min(window.innerWidth, 1100) - 70) / Math.min(chars.length, 3)) - 30));
    const row = el("div", "zi-row");
    const cards = chars.map((ch) => cajaCaracter(ch, size, chars.length > 1));
    cards.forEach((c) => row.append(c));
    top.body.append(row);
    main.append(top.section);

    const playAll = async () => { for (const c of cards) await c.play(); };
    $("play-all").addEventListener("click", playAll);
    document.addEventListener("keydown", (e) => { if (e.key === " " && e.target.tagName !== "INPUT") { e.preventDefault(); playAll(); } });

    for (const ch of [...new Set(chars)]) {
      const list = conEl(ch, word);
      const zi = D.ZI[ch];
      const w = win("词 · " + ch, zi ? zi[0] : "", "palabras con " + ch);
      if (zi) w.body.append(el("p", "lead", `<span lang="zh-Hans">${ch}</span> = ${zi[1]}.`));
      if (list.length) {
        const ul = el("div", "entries words");
        list.forEach((wd) => ul.append(palabraLink(wd)));
        w.body.append(el("p", "lead", list.length === 1 ? "Otra palabra del cuaderno con este carácter:" : `${list.length} palabras del cuaderno con este carácter:`), ul);
      } else {
        w.body.append(el("p", "lead", "Por ahora no hay otras palabras con este carácter en el cuaderno."));
      }
      main.append(w.section);
    }
    setTimeout(() => cards[0] && cards[0].play(), 400);
  }

  start();
  render();
})();
