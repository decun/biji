/* Lo que comparten todas las páginas del cuaderno: colores, botones de pinyin y traducción,
   atajos de teclado y los ayudantes para escribir frases con pinyin encima. */
(function () {
  const $ = (id) => document.getElementById(id);
  const el = (tag, cls, html) => {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (html != null) n.innerHTML = html;
    return n;
  };

  /* Frase compacta «汉字|pinyin 汉字|pinyin|k ，» → párrafo con el pinyin sobre cada palabra. */
  function zhLine(src) {
    const p = el("p", "zh");
    p.lang = "zh-Hans";
    let last = null;
    for (const item of src.split(" ")) {
      if (!item.includes("|")) { if (last) last.append(item); else p.append(item); continue; }
      const [han, py, key] = item.split("|");
      const w = el("span", "w" + (key ? " k" : ""));
      const ruby = document.createElement("ruby");
      const rb = el("span", "rb");
      rb.textContent = han;
      const rt = document.createElement("rt");
      rt.textContent = py.replace(/_/g, " ");
      ruby.append(rb, rt);
      w.append(ruby);
      p.append(w);
      last = w;
    }
    return p;
  }

  /* Barra de ventana con los tres puntitos, el título en chino con pinyin y el subtítulo en español. */
  function winBar(han, py, es) {
    const bar = el("div", "win-bar");
    bar.append(el("span", "dots", "<i></i><i></i><i></i>"));
    bar.firstChild.setAttribute("aria-hidden", "true");
    const title = el("span", "win-title");
    title.lang = "zh-Hans";
    title.append(han + " · ");
    const pySpan = el("span", "py");
    pySpan.textContent = py;
    title.append(pySpan);
    const sub = el("span", "win-sub");
    sub.textContent = es;
    bar.append(title, sub);
    return bar;
  }
  function win(han, py, es) {
    const section = el("section", "win");
    section.setAttribute("aria-label", es);
    const body = el("div", "win-body");
    section.append(winBar(han, py, es), body);
    return { section, body };
  }

  /* Pinyin y traducciones. */
  function toggle(cls, btnId) {
    const off = document.body.classList.toggle(cls);
    const b = $(btnId);
    if (b) b.setAttribute("aria-pressed", String(!off));
  }

  /* Colores: tres pieles; se recuerda la última en este navegador. */
  const SKINS = ["pastel", "rojo", "noche"];
  function setSkin(name) {
    if (!SKINS.includes(name)) name = "pastel";
    if (name === "pastel") document.documentElement.removeAttribute("data-skin");
    else document.documentElement.setAttribute("data-skin", name);
    document.querySelectorAll(".skin").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.skin === name)));
    try { localStorage.setItem("biji-skin", name); } catch (e) { /* sin almacenamiento: no pasa nada */ }
  }

  /* Infotip: un toque sobre una palabra con pinyin abre una tarjetita con los caracteres
     animándose, el pinyin, el significado en español y el enlace a la página de trazos. */
  const back = document.querySelector("a.back");
  const ROOT = back ? back.getAttribute("href") : "./";
  const CDN = "https://cdn.jsdelivr.net/npm/hanzi-writer-data@2.0/";
  const ziCache = {};
  function loadZi(ch) {
    if (!ziCache[ch]) {
      const get = (url) => fetch(url).then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); });
      ziCache[ch] = get(ROOT + "assets/zi/" + encodeURIComponent(ch) + ".json").catch(() => get(CDN + encodeURIComponent(ch) + ".json"));
    }
    return ziCache[ch];
  }
  const charDataLoader = (ch, ok, err) => loadZi(ch).then(ok, err);
  const scripts = {};
  function script(src) {
    if (!scripts[src]) scripts[src] = new Promise((ok, err) => { const t = document.createElement("script"); t.src = src; t.onload = ok; t.onerror = err; document.head.append(t); });
    return scripts[src];
  }
  const listo = () => Promise.all([
    window.HanziWriter ? null : script(ROOT + "assets/hanzi/hanzi-writer.min.js"),
    window.CIDIAN ? null : script(ROOT + "assets/cidian.js")
  ]);
  function significado(word) {
    const D = window.CIDIAN || { ZI: {}, CI: {} };
    if (D.CI[word]) return { py: D.CI[word][0], es: D.CI[word][1] };
    if (word.length === 1 && D.ZI[word]) return { py: D.ZI[word][0], es: D.ZI[word][1] };
    const parts = [...word].map((ch) => D.ZI[ch]);
    if (parts.every(Boolean)) return { py: parts.map((p) => p[0].split(" / ")[0]).join(" "), es: parts.map((p) => p[1].split(";")[0]).join(" + ") };
    return null;
  }
  const cssVar = (name) => getComputedStyle(document.documentElement).getPropertyValue(name).trim();
  function mizi(size) {
    const ns = "http://www.w3.org/2000/svg";
    const s = document.createElementNS(ns, "svg");
    s.setAttribute("width", size); s.setAttribute("height", size); s.setAttribute("viewBox", `0 0 ${size} ${size}`); s.setAttribute("class", "mizi");
    for (const [x1, y1, x2, y2] of [[0, 0, size, size], [size, 0, 0, size], [size / 2, 0, size / 2, size], [0, size / 2, size, size / 2]]) {
      const l = document.createElementNS(ns, "line");
      l.setAttribute("x1", x1); l.setAttribute("y1", y1); l.setAttribute("x2", x2); l.setAttribute("y2", y2);
      s.append(l);
    }
    return s;
  }

  let tip = null, tipFor = null, tipWriters = [];
  function cerrarTip() {
    if (!tip) return;
    for (const w of tipWriters) { try { w.cancelAnimation && w.cancelAnimation(); } catch (e) { /* nada */ } }
    tipWriters = [];
    tip.remove(); tip = null;
    if (tipFor) tipFor.classList.remove("open");
    tipFor = null;
  }
  function colocarTip(w) {
    const r = w.getBoundingClientRect();
    const vw = document.documentElement.clientWidth, vh = window.innerHeight;
    const tw = tip.offsetWidth, th = tip.offsetHeight;
    let left = Math.round(r.left + r.width / 2 - tw / 2);
    left = Math.max(8, Math.min(left, vw - tw - 8));
    let top = r.bottom + 10;
    if (top + th > vh - 80 && r.top - th - 10 > 8) top = r.top - th - 10;
    tip.style.left = left + "px"; tip.style.top = Math.max(8, top) + "px";
  }
  async function abrirTip(w) {
    const word = (w.querySelector(".rb") || w).textContent.trim();
    if (!word) return;
    if (tipFor === w) { cerrarTip(); return; }
    cerrarTip();
    tipFor = w; w.classList.add("open");
    tip = el("div", "tip");
    tip.setAttribute("role", "dialog"); tip.setAttribute("aria-label", "Trazos y significado de " + word);
    tip.append(el("p", "tip-wait", "…"));
    document.body.append(tip);
    colocarTip(w);
    try { await listo(); } catch (e) { tip.firstChild.textContent = "No pude cargar los trazos (sin conexión)."; return; }
    if (tipFor !== w) return;
    tip.innerHTML = "";
    const x = el("button", "tip-x", "✕"); x.type = "button"; x.setAttribute("aria-label", "Cerrar"); x.addEventListener("click", cerrarTip);
    const head = el("div", "tip-head");
    const ruby = document.createElement("ruby"); ruby.lang = "zh-Hans";
    const info = significado(word);
    ruby.append(el("span", "rb", word));
    const rt = document.createElement("rt"); rt.textContent = info ? info.py : (w.querySelector("rt") || {}).textContent || ""; ruby.append(rt);
    head.append(ruby, x);
    const row = el("div", "tip-row");
    const size = word.length > 3 ? 56 : 72;
    const ink = cssVar("--ink");
    for (const ch of word) {
      const box = el("div", "tip-box");
      const svg = mizi(size); box.append(svg); row.append(box);
      const wr = HanziWriter.create(svg, ch, { width: size, height: size, padding: 4, strokeAnimationSpeed: 1.2, delayBetweenStrokes: 250, delayBetweenLoops: 1200,
        strokeColor: ink, radicalColor: cssVar("--pinyin"), outlineColor: "rgba(128,128,128,.25)", charDataLoader,
        onLoadCharDataError: () => { box.classList.add("sin"); box.title = "sin datos de trazos"; } });
      tipWriters.push(wr);
      wr.loopCharacterAnimation();
    }
    const es = el("p", "tip-es tr", info ? info.es : "Esta palabra no está en el diccionario del cuaderno.");
    const link = el("a", "tip-link", "看笔顺 · ver trazos grandes y practicar →");
    link.lang = "es"; link.href = ROOT + "bishun/?zi=" + encodeURIComponent(word);
    tip.append(head, row, es, link);
    colocarTip(w);
  }
  function infotip() {
    document.addEventListener("click", (e) => {
      if (tip && tip.contains(e.target)) return;
      const w = e.target.closest(".zh .w");
      if (w) { e.preventDefault(); abrirTip(w); } else cerrarTip();
    });
    document.addEventListener("keydown", (e) => { if (e.key === "Escape") cerrarTip(); });
    window.addEventListener("resize", () => { if (tip && tipFor) colocarTip(tipFor); });
    window.addEventListener("scroll", () => { if (tip && tipFor) colocarTip(tipFor); }, { passive: true });
  }

  function start() {
    infotip();
    document.querySelectorAll(".skin").forEach((b) => b.addEventListener("click", () => setSkin(b.dataset.skin)));
    try { setSkin(localStorage.getItem("biji-skin") || "pastel"); } catch (e) { setSkin("pastel"); }
    if ($("pinyin")) $("pinyin").addEventListener("click", () => toggle("no-pinyin", "pinyin"));
    if ($("meaning")) $("meaning").addEventListener("click", () => toggle("no-meaning", "meaning"));
    document.addEventListener("keydown", (e) => {
      if (e.metaKey || e.ctrlKey || e.altKey) return;
      const k = e.key.toLowerCase();
      if (k === "p") toggle("no-pinyin", "pinyin");
      else if (k === "s") toggle("no-meaning", "meaning");
      else if (k === "c") {
        const now = document.documentElement.getAttribute("data-skin") || "pastel";
        setSkin(SKINS[(SKINS.indexOf(now) + 1) % SKINS.length]);
      }
    });
  }

  window.Biji = { $, el, zhLine, win, start };
})();
