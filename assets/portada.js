/* Dibuja la portada a partir de window.CUADERNO (indice.js): una ventana por sección
   y una tarjeta por cada entrada, con su ruta. */
(function () {
  const { $, el, win, start } = window.Biji;
  const main = $("main");
  let total = 0;
  for (const s of window.CUADERNO) {
    const w = win(s.han, s.py, s.es);
    if (!s.entradas.length) {
      const p = el("p", "empty");
      p.textContent = "Todavía no hay nada aquí.";
      w.body.append(p);
    } else {
      const list = el("ul", "entries");
      for (const e of s.entradas) {
        const li = el("li");
        const a = el("a", "entry");
        a.href = e.ruta;
        const py = el("span", "py py-hide"); py.textContent = e.py;
        const han = el("span", "han"); han.lang = "zh-Hans"; han.textContent = e.han;
        const es = el("span", "es es-hide"); es.textContent = e.es;
        const route = el("span", "route"); route.textContent = "/" + e.ruta;
        a.append(py, han, es, route);
        li.append(a);
        list.append(li);
        total++;
      }
      w.body.append(list);
    }
    main.append(w.section);
  }
  $("count").textContent = total + " 个";
  start();
})();
