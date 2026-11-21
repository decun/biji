/* Contenido de la estructura 要是…的话，就…
   Las frases se escriben compactas: palabras «汉字|pinyin» separadas por espacios (un _ es un espacio
   dentro del pinyin), «|k» al final marca las palabras de la estructura, y la puntuación va suelta. */
window.ESTRUCTURA = {
  han: "要是…的话",
  py: "yàoshi … dehuà",
  es: "si…, entonces…",

  /* La fórmula en bloques: key = palabra fija, slot = hueco que se rellena, comma = la coma. */
  formula: [
    { t: "key", han: "要是", py: "yàoshi", es: "si" },
    { t: "slot", es: "condición" },
    { t: "key", han: "的话", py: "dehuà", es: "(opcional)" },
    { t: "comma" },
    { t: "slot", es: "sujeto" },
    { t: "key", han: "就", py: "jiù", es: "entonces" },
    { t: "slot", es: "resultado" }
  ],
  intro: "Sirve para decir que algo depende de otra cosa: primero va la condición y después lo que pasa si se cumple. Es la forma más de conversación de decir «si»; entre amigos, en mensajes o hablando en clase suena natural. En textos más formales se prefiere <span lang='zh-Hans'>如果</span>, que funciona igual.",

  /* Ventanas con casos: cada caso tiene título, explicación, frase y traducción. */
  secciones: [
    { han: "用法", py: "yòngfǎ", es: "cuándo se usa",
      casos: [
  { h: "Planes que dependen de algo", why: "Lo más común: algo real que puede pasar o no.",
    zh: "要是|yàoshi|k 明天|míngtiān 下雨|xià_yǔ ， 我|wǒ 就|jiù|k 不去了|bú_qù_le 。", es: "Si mañana llueve, no voy." },
  { h: "Consejos y propuestas", why: "Con <span lang='zh-Hans'>吧</span> al final suena a sugerencia, no a orden.",
    zh: "你|nǐ 要是|yàoshi|k 累了|lèi_le ， 就|jiù|k 休息|xiūxi 吧|ba 。", es: "Si estás cansado, descansa." },
  { h: "Cosas imaginarias", why: "Para lo que no es verdad ahora. En español cambia el verbo («supiera»); en chino no cambia nada.",
    zh: "我|wǒ 要是|yàoshi|k 会|huì 说|shuō 中文|Zhōngwén ， 就|jiù|k 能|néng 认识|rènshi 很多|hěn_duō 中国|Zhōngguó 朋友|péngyou 。", es: "Si supiera hablar chino, podría conocer a muchos amigos chinos." },
  { h: "Decidir según cómo sea algo", why: "La condición puede ser solo un adjetivo, sin verbo.",
    zh: "要是|yàoshi|k 便宜|piányi 的话|dehuà|k ， 我|wǒ 就|jiù|k 买|mǎi 。", es: "Si es barato, lo compro." },
  { h: "Preguntar «¿y si…?»", why: "Se deja solo la condición y se cierra con <span lang='zh-Hans'>呢</span>.",
    zh: "要是|yàoshi|k 下雨|xià_yǔ 呢|ne ？", es: "¿Y si llueve?" }
] },
    { han: "位置", py: "wèizhi", es: "dónde va el sujeto",
      intro: "Mover el pronombre antes o después de <span lang='zh-Hans'>要是</span> no cambia el significado. Lo que sí lo cambia es <em>quién</em> aparece en cada mitad, y si la segunda mitad se queda sin sujeto.",
      casos: [
  { h: "Sujeto antes de 要是", why: "Primero dices de quién hablas y después pones la condición. Como el sujeto es el mismo en las dos mitades, se dice una sola vez.",
    zh: "他|tā 要是|yàoshi|k 身体|shēntǐ 健康|jiànkāng 的话|dehuà|k ， 就|jiù|k 能|néng 跳舞|tiàowǔ 。", es: "Si estuviera sano, podría bailar." },
  { h: "Sujeto después de 要是", why: "Significa exactamente lo mismo que la anterior. Aquí el sujeto suele repetirse en la segunda mitad.",
    zh: "要是|yàoshi|k 他|tā 身体|shēntǐ 健康|jiànkāng 的话|dehuà|k ， 他|tā 就|jiù|k 能|néng 跳舞|tiàowǔ 。", es: "Si estuviera sano, podría bailar." },
  { h: "Dos personas distintas", why: "Cada mitad lleva su propio sujeto, y <span lang='zh-Hans'>就</span> va después del segundo.",
    zh: "你|nǐ 要是|yàoshi|k 不吃|bù_chī ， 我|wǒ 就|jiù|k 吃|chī 。", es: "Si tú no comes, como yo." },
  { h: "Segunda mitad sin sujeto", why: "Si no dices quién, se entiende que es la misma persona de la primera mitad. Compárala con la anterior: solo cambia que falta <span lang='zh-Hans'>我</span>.",
    zh: "你|nǐ 要是|yàoshi|k 不吃|bù_chī ， 就|jiù|k 走|zǒu 吧|ba 。", es: "Si no vas a comer, ándate." },
  { h: "«Si yo fuera tú»", why: "Aquí el orden sí importa: el primero es quien imagina y el segundo es en quien se convierte. Al revés (<span lang='zh-Hans'>你要是我</span>) sería «si tú fueras yo».",
    zh: "我|wǒ 要是|yàoshi|k 你|nǐ 的话|dehuà|k ， 就|jiù|k 去|qù 中国|Zhōngguó 。", es: "Si yo fuera tú, iría a China." }
] }
  ],

  notas: [
    "<span lang='zh-Hans'>的话</span> es opcional. Con o sin él la frase significa lo mismo; con él suena más hablada.",
    "<span lang='zh-Hans'>就</span> va en la segunda mitad, después del sujeto y antes del verbo: <span lang='zh-Hans'>我就买</span>, nunca <span lang='zh-Hans'>就我买</span>.",
    "No se juntan <span lang='zh-Hans'>会</span> y <span lang='zh-Hans'>能</span>. <span lang='zh-Hans'>能</span> <span class='py'>(néng)</span> es poder porque las condiciones lo permiten; <span lang='zh-Hans'>会</span> <span class='py'>(huì)</span> es saber hacer algo, o que algo va a pasar.",
    "El chino no distingue «si está» de «si estuviera»: la misma frase sirve para lo posible y para lo imaginario, y el contexto decide.",
    "Para negar la condición se usa <span lang='zh-Hans'>不</span> o <span lang='zh-Hans'>没有</span> después de <span lang='zh-Hans'>要是</span>: <span lang='zh-Hans'>要是不去…</span>, <span lang='zh-Hans'>要是没有时间…</span>"
  ],

  /* Preguntas: q = enunciado; o = opciones [texto, pinyin] (sin pinyin si es español); ok = índice de la correcta; fb = explicación. */
  preguntas: [
  { q: "Completa: <span lang='zh-Hans'>要是明天下雨，___。</span> (no voy)",
    o: [["就我不去了", "jiù wǒ bú qù le"], ["我就不去了", "wǒ jiù bú qù le"], ["我不去就了", "wǒ bú qù jiù le"]], ok: 1,
    fb: "<span lang='zh-Hans'>就</span> va después del sujeto y antes del verbo: <span lang='zh-Hans'>我就不去了</span>." },
  { q: "Completa: <span lang='zh-Hans'>他要是身体健康的话，就___跳舞。</span>",
    o: [["能", "néng"], ["会能", "huì néng"], ["是", "shì"]], ok: 0,
    fb: "Depende de su salud, así que es <span lang='zh-Hans'>能</span>. <span lang='zh-Hans'>会</span> y <span lang='zh-Hans'>能</span> nunca van juntos." },
  { q: "¿Qué significa <span lang='zh-Hans'>你要是不吃，我就吃</span>?",
    o: [["Si yo no como, comes tú."], ["No comas si yo como."], ["Si tú no comes, como yo."]], ok: 2,
    fb: "Cada mitad tiene su sujeto: <span lang='zh-Hans'>你</span> en la condición y <span lang='zh-Hans'>我</span> en el resultado." },
  { q: "En <span lang='zh-Hans'>你要是累了，就休息吧</span>, ¿quién descansa?",
    o: [["Yo"], ["Tú"], ["Él"]], ok: 1,
    fb: "La segunda mitad no tiene sujeto, así que es el mismo de la primera: <span lang='zh-Hans'>你</span>." },
  { q: "¿Cuál dice «si yo fuera tú, no iría»?",
    o: [["你要是我，就不去", "nǐ yàoshi wǒ, jiù bú qù"], ["要是你去，我就不去", "yàoshi nǐ qù, wǒ jiù bú qù"], ["我要是你，就不去", "wǒ yàoshi nǐ, jiù bú qù"]], ok: 2,
    fb: "Primero va quien imagina (<span lang='zh-Hans'>我</span>) y después en quien se convierte (<span lang='zh-Hans'>你</span>)." },
  { q: "¿Cuál está bien armada?",
    o: [["要是便宜的话，我就买", "yàoshi piányi dehuà, wǒ jiù mǎi"], ["便宜要是的话，我就买", "piányi yàoshi dehuà, wǒ jiù mǎi"], ["要是的话便宜，我就买", "yàoshi dehuà piányi, wǒ jiù mǎi"]], ok: 0,
    fb: "<span lang='zh-Hans'>要是</span> abre la condición y <span lang='zh-Hans'>的话</span> la cierra, justo antes de la coma." },
  { q: "¿Cómo preguntas «¿y si llueve?»",
    o: [["要是下雨吗？", "yàoshi xià yǔ ma?"], ["下雨要是？", "xià yǔ yàoshi?"], ["要是下雨呢？", "yàoshi xià yǔ ne?"]], ok: 2,
    fb: "Solo la condición, cerrada con <span lang='zh-Hans'>呢</span>. Con <span lang='zh-Hans'>吗</span> no funciona." },
  { q: "<span lang='zh-Hans'>他要是有时间…</span> y <span lang='zh-Hans'>要是他有时间…</span>",
    o: [["significan lo mismo"], ["la primera es pasado"], ["la segunda es una pregunta"]], ok: 0,
    fb: "El sujeto puede ir antes o después de <span lang='zh-Hans'>要是</span> sin que cambie el significado." }
]
};
