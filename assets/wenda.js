/* Dibuja el banco de preguntas y respuestas a partir de window.WENDA (wenda/datos.js).
   Cada pregunta es una tarjeta con tres respuestas: mínima, corta y larga. Para ensayar se pueden
   esconder todas las respuestas y pedir una pregunta al azar. */
(function () {
  const { $, el, zhLine, win, start } = window.Biji;
  const W = window.WENDA;
  const main = $("main");
  document.title = W.han + " · " + W.es;

  /* --- la fecha en chino, para la pregunta «今天几月几号？» --- */
  const CIFRA = ["", "一", "二", "三", "四", "五", "六", "七", "八", "九"];
  const CIFRA_PY = ["líng", "yī", "èr", "sān", "sì", "wǔ", "liù", "qī", "bā", "jiǔ"];
  const DIAS = [
    ["星期天", "xīngqītiān", "domingo"], ["星期一", "xīngqīyī", "lunes"], ["星期二", "xīngqī'èr", "martes"],
    ["星期三", "xīngqīsān", "miércoles"], ["星期四", "xīngqīsì", "jueves"], ["星期五", "xīngqīwǔ", "viernes"],
    ["星期六", "xīngqīliù", "sábado"]
  ];
  const MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"];

  /* Número del 1 al 31 → [汉字, pinyin]. El apóstrofo separa una sílaba que empieza con vocal: shí'èr. */
  function numero(n) {
    const d = Math.floor(n / 10), u = n % 10, sil = [];
    let han = "";
    if (d > 1) { han += CIFRA[d]; sil.push(CIFRA_PY[d]); }
    if (d > 0) { han += "十"; sil.push("shí"); }
    if (u > 0) { han += CIFRA[u]; sil.push(CIFRA_PY[u]); }
    return [han, sil.map((s, i) => (i > 0 && s === "èr" ? "'" : "") + s).join("")];
  }
  function fecha(d) {
    const [mh, mp] = numero(d.getMonth() + 1), [dh, dp] = numero(d.getDate()), w = DIAS[d.getDay()];
    return {
      zh: mh + "月|" + mp + "_yuè " + dh + "号|" + dp + "_hào ， " + w[0] + "|" + w[1],
      dia: d.getDate() + " de " + MESES[d.getMonth()],
      sem: w[2]
    };
  }
  function respuestasDeFecha(hoy) {
    const man = new Date(hoy.getFullYear(), hoy.getMonth(), hoy.getDate() + 1);
    const a = fecha(hoy), b = fecha(man);
    const anio = String(hoy.getFullYear());
    const anioPy = [...anio].map((c) => CIFRA_PY[Number(c)]).join("_") + "_nián";
    return {
      minima: { zh: a.zh + " 。", es: a.dia + ", " + a.sem + "." },
      corta: { zh: "今天|jīntiān " + a.zh + " 。", es: "Hoy es " + a.dia + ", " + a.sem + "." },
      larga: {
        zh: "今天|jīntiān 是|shì " + anio + "年|" + anioPy + " " + a.zh + " 。 明天|míngtiān 是|shì " + b.zh + " 。",
        es: "Hoy es " + a.dia + " de " + anio + ", " + a.sem + ". Mañana es " + b.dia + ", " + b.sem + "."
      }
    };
  }

  /* --- piezas de una tarjeta --- */
  /* Los tres largos de respuesta: clave en los datos, nombre en chino, en español y en plural. */
  const LARGOS = [["minima", "最短", "mínima", "mínimas"], ["corta", "短", "corta", "cortas"], ["larga", "长", "larga", "largas"]];
  const cards = [];
  let n = 0;

  /* Frase en chino con su traducción debajo. */
  function bloque(cls, r) {
    const box = el("div", cls);
    const tr = el("p", "tr");
    tr.textContent = r.es;
    box.append(zhLine(r.zh), tr);
    return box;
  }
  /* Botón con la palabra en chino y, al lado, lo mismo en español. */
  function boton(cls, han, es) {
    const b = el("button", cls);
    b.type = "button";
    const h = el("span");
    h.lang = "zh-Hans";
    h.textContent = han;
    const e = el("span", "es");
    e.textContent = es;
    b.append(h, " ", e);
    return b;
  }
  /* Deja a la vista una de las respuestas de una tarjeta, si la tarjeta la tiene. */
  function elegir(card, kind) {
    if (!card.querySelector('.ans[data-kind="' + kind + '"]')) return;
    card.querySelectorAll(".tab").forEach((t) => t.setAttribute("aria-pressed", String(t.dataset.kind === kind)));
    card.querySelectorAll(".ans").forEach((a) => { a.hidden = a.dataset.kind !== kind; });
  }

  function tarjeta(p, abre) {
    n++;
    const r = p.fecha ? respuestasDeFecha(new Date()) : p;
    const card = el("li", "qa");

    const head = el("div", "qa-head");
    const num = el("span", "qa-num");
    num.textContent = n;
    const qbox = el("div", "qa-q");
    const qes = el("p", "tr");
    qes.textContent = p.qes;
    qbox.append(zhLine(p.q), qes);
    head.append(num, qbox);

    const body = el("div", "qa-body");
    const tabs = el("div", "qa-tabs");
    tabs.setAttribute("role", "group");
    tabs.setAttribute("aria-label", "Largo de la respuesta");
    body.append(tabs);
    for (const [kind, han, es] of LARGOS) {
      if (!r[kind]) continue;
      const t = boton("tab", han, es);
      t.dataset.kind = kind;
      t.addEventListener("click", () => elegir(card, kind));
      tabs.append(t);
      const a = bloque("ans", r[kind]);
      a.dataset.kind = kind;
      body.append(a);
    }
    if (p.otra) {
      const alt = bloque("alt", p.otra);
      const when = el("p", "when");
      when.textContent = p.otra.cuando + ":";
      alt.prepend(when);
      body.append(alt);
    }
    if (p.nota) body.append(el("p", "qa-note", p.nota));

    /* Solo se ven al ensayar, con las respuestas escondidas. */
    const actions = el("div", "qa-actions");
    const reveal = boton("btn qa-reveal", "看答案", "ver respuesta");
    const next = boton("btn qa-next", "下一个", "otra al azar");
    reveal.addEventListener("click", () => { card.classList.add("open"); next.focus({ preventScroll: true }); });
    next.addEventListener("click", alAzar);
    actions.append(reveal, next);

    card.append(head, body, actions);
    elegir(card, abre);
    if (!card.querySelector('.tab[aria-pressed="true"]')) elegir(card, card.querySelector(".tab").dataset.kind);
    cards.push(card);
    return card;
  }

  /* --- ventana de arriba: cómo se usa y el cambio de todas las respuestas a la vez --- */
  const top = win(W.han, W.py, W.es);
  top.body.append(el("p", "lead", W.intro));
  top.body.append(el("p", "lead", "Lo que va marcado <span class='swap'>así</span> es un dato de ejemplo (un nombre, una hora, un lugar): cámbialo por el tuyo."));
  top.body.append(el("p", "lead", "Toca <b>tres veces</b> cualquier palabra con pinyin para verla dibujada trazo por trazo (<span lang='zh-Hans'>笔顺</span>)."));
  const tools = el("div", "qa-tools");
  tools.append(el("span", "label", "<span lang='zh-Hans'>全部</span> todas:"));
  const todas = el("div", "qa-tabs");
  todas.setAttribute("role", "group");
  todas.setAttribute("aria-label", "Cambiar todas las respuestas");
  for (const [kind, han, , plural] of LARGOS) {
    const b = boton("tab", han, plural);
    b.addEventListener("click", () => cards.forEach((c) => elegir(c, kind)));
    todas.append(b);
  }
  tools.append(todas);
  top.body.append(tools);
  main.append(top.section);

  /* --- una ventana por grupo de preguntas --- */
  for (const g of W.grupos) {
    const w = win(g.han, g.py, g.es);
    const list = el("ol", "qa-list");
    for (const p of g.preguntas) list.append(tarjeta(p, g.abre || "corta"));
    w.body.append(list);
    main.append(w.section);
  }

  /* --- ensayar: esconder las respuestas y sacar preguntas al azar --- */
  const ensayando = () => document.body.classList.contains("no-answers");
  function mostrarRespuestas(si) {
    document.body.classList.toggle("no-answers", !si);
    $("answers").setAttribute("aria-pressed", String(si));
    cards.forEach((c) => c.classList.remove("open", "pick"));
  }
  /* Las preguntas salen de una bolsa revuelta: no se repite ninguna hasta que pasan todas. */
  let bolsa = [], ultima = null;
  function alAzar() {
    if (!ensayando()) mostrarRespuestas(false);
    if (!bolsa.length) {
      bolsa = cards.slice();
      for (let i = bolsa.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [bolsa[i], bolsa[j]] = [bolsa[j], bolsa[i]];
      }
      const fin = bolsa.length - 1;
      if (fin > 0 && bolsa[fin] === ultima) [bolsa[0], bolsa[fin]] = [bolsa[fin], bolsa[0]];
    }
    const card = bolsa.pop();
    ultima = card;
    cards.forEach((c) => c.classList.remove("pick"));
    card.classList.remove("open");
    card.classList.add("pick");
    const calma = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    card.scrollIntoView({ block: "start", behavior: calma ? "auto" : "smooth" });
    card.querySelector(".qa-reveal").focus({ preventScroll: true });
  }
  $("answers").addEventListener("click", () => mostrarRespuestas(ensayando()));
  $("random").addEventListener("click", alAzar);
  document.addEventListener("keydown", (e) => {
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    const k = e.key.toLowerCase();
    if (k === "r") mostrarRespuestas(ensayando());
    else if (k === "a") alAzar();
  });

  start();
})();
