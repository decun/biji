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

  /* Tres toques seguidos sobre una palabra con pinyin → página de trazos de esa palabra. */
  function tripleToque() {
    let last = null, n = 0, t = 0;
    const back = document.querySelector("a.back");
    const root = back ? back.getAttribute("href") : "./";
    document.addEventListener("click", (e) => {
      const w = e.target.closest(".zh .w");
      if (!w) { last = null; n = 0; return; }
      const now = Date.now();
      n = (w === last && now - t < 700) ? n + 1 : 1;
      last = w; t = now;
      w.classList.add("tapping");
      setTimeout(() => { if (Date.now() - t >= 700) w.classList.remove("tapping"); }, 750);
      if (n >= 3) {
        n = 0; w.classList.remove("tapping");
        const han = w.querySelector(".rb").textContent.trim();
        if (han) location.href = root + "bishun/?zi=" + encodeURIComponent(han);
      }
    });
  }

  function start() {
    tripleToque();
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
