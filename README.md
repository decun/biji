# 笔记 · bǐjì

*Cuaderno de chino.* Aquí voy anotando las estructuras que aprendo, cada una con su fórmula, cuándo se usa, ejemplos con pinyin y preguntas para repasar, y también las preguntas y respuestas que estudio para los exámenes.

## Rutas

| Ruta | Qué hay |
| --- | --- |
| `/` | La portada: todas las entradas del cuaderno, por sección |
| `/danyuan/<n>/` | 单元 (dānyuán), módulos del curso Básico 3: por cada clase, las palabras nuevas con ejemplos, la gramática, los textos con pinyin y traducción, y preguntas |
| `/yufa/<estructura>/` | 语法 (yǔfǎ), gramática: una carpeta por estructura, con el nombre en pinyin |
| `/wenda/` | 问答 (wèndá), preguntas y respuestas: una sola página con el banco de preguntas para practicar hablando, cada una con tres respuestas: mínima, corta y larga |
| `/bishun/?zi=汉字` | 笔顺 (bǐshùn), orden de los trazos: cada carácter de la palabra animado trazo por trazo, para practicar con el dedo, y las palabras del cuaderno que se arman con cada carácter. Sin `?zi=` muestra el índice de todos los caracteres |

Entradas hasta ahora:

| Ruta | Entrada | Qué es |
| --- | --- | --- |
| `/danyuan/7/` | 第七课 你什么时候回来？ | clases del 29/8, 5/9, 12/9 y 26/9 |
| `/danyuan/8/` | 第八课 附近有没有银行？ | clases del 26/9, 3/10 y 10/10, más la guía del 24/10 |
| `/danyuan/9/` | 第九课 我以前养过鸟儿 | clases del 7/11, 14/11 y 21/11 |
| `/danyuan/10/` | 第十课 她去医院了 | clases del 28/11 y 5/12 |
| `/yufa/yaoshi/` | 要是…的话，就… | si…, entonces… |
| `/wenda/` | 考试问答 | 17 preguntas para el examen: 13 cortas y 4 de un minuto |
| `/bishun/` | 写汉字 | trazos de cualquier palabra; se llega también desde el infotip que abre un toque sobre una palabra en `/wenda/` o `/yufa/` |

Si más adelante hay vocabulario u otro tipo de apuntes, va en su propia sección al mismo nivel que `yufa/` y `wenda/` (por ejemplo `shengci/` para 生词, palabras nuevas).

## Cómo está armado

```
index.html            portada
indice.js             la lista de secciones y entradas que muestra la portada
assets/
  tema.css            el tema: ventanas, colores, tarjetas
  tema.js             colores, botones de pinyin y traducción, frases con pinyin
  portada.js          dibuja la portada desde indice.js
  estructura.js       dibuja una página de estructura desde su datos.js
  wenda.js            dibuja las preguntas y respuestas desde wenda/datos.js
  tema.js             también el infotip de las palabras (carga hanzi-writer y cidian.js al primer toque)
  danyuan.js          dibuja un módulo del curso desde danyuan/<n>/datos.js
  bishun.js           dibuja los trazos con Hanzi Writer y busca palabras en cidian.js
  cidian.js           词典: caracteres y palabras del cuaderno con pinyin y significado en español
  hanzi/              la librería Hanzi Writer (MIT), copiada para no depender del CDN
  zi/                 datos de trazos de los caracteres del cuaderno (Make Me a Hanzi, licencia Arphic);
                      un carácter que no esté aquí se baja del CDN de jsdelivr
yufa/
  yaoshi/
    index.html        cáscara de la página (igual para todas)
    datos.js          el contenido: fórmula, casos, notas y preguntas
wenda/
  index.html          cáscara de la página
  datos.js            las preguntas, por grupos, con sus respuestas
```

## Agregar o corregir un módulo

El contenido de los módulos se escribe en chino normal (sin pinyin) en `herramientas/build.py` (base del 7, 9 y 10) y `herramientas/modulos.py` (los completa con las clases del 26/9, 3/10, 10/10 y 21/11, las listas oficiales VOCABULARIO MÓDULO 7/8/9 y la guía de los módulos 7-8, y agrega el 8). `herramientas/pinyin_cuaderno.py` pone el pinyin (jieba + pypinyin, con lecturas corregidas a mano). Para regenerar: `pip install pypinyin jieba` y `python3 herramientas/modulos.py` desde la raíz del repo. Si una lectura sale mal, se corrige en el diccionario de frases o en `SPLITS` de `pinyin_cuaderno.py`, no en el `datos.js` generado. Lo único que falta del curso es el diálogo del texto 2 del módulo 8 (no está en los archivos de clase).

## Agregar una estructura

1. Copiar `yufa/yaoshi/` con el nombre nuevo en pinyin, por ejemplo `yufa/dui-shuxi/`.
2. Cambiar el contenido en su `datos.js`.
3. Anotarla en `indice.js` para que aparezca en la portada.
4. Sumarla a la tabla de entradas de este README.

## Agregar o cambiar preguntas

Todo está en `wenda/datos.js`. Las preguntas van en grupos (cada grupo es una ventana) y cada una lleva su traducción y tres respuestas, de la más breve a la más completa: mínima (最短), corta (短) y larga (长). Opcionalmente lleva otra respuesta posible (por ejemplo, para contestar que no) y una nota.

- Para cambiar un dato de ejemplo por el propio, se edita la palabra y su pinyin en la frase: `北京|Běijīng|k`. El `|k` final es lo que la deja marcada como dato de ejemplo; al poner el dato real se puede quitar.
- Para sumar preguntas de otro examen, se agrega otro grupo al final de `grupos`.
- La pregunta de la fecha no lleva respuestas escritas: se arman solas con el día en que se abre la página.

## Agregar palabras al diccionario

`assets/cidian.js` tiene dos listas: `ZI` (un carácter → pinyin y significado) y `CI` (una palabra → pinyin y significado). Al abrir `/bishun/?zi=好`, la página muestra todas las palabras de `CI` que contienen 好. Si agregas una palabra con un carácter nuevo, agrégalo también a `ZI` y copia su JSON de trazos a `assets/zi/` (sale de `npm pack hanzi-writer-data`); si no, igual funciona, pero lo pide al CDN.

## Botones y teclas

| Botón | Tecla | Qué hace |
| --- | --- | --- |
| 拼音 | `P` | muestra u oculta el pinyin |
| 意思 | `S` | muestra u oculta las traducciones |
| 颜色 | `C` | cambia los colores: pastel, rojo y noche |
| 答案 | `R` | en `/wenda/`: muestra u oculta las respuestas, para ensayar |
| 随机 | `A` | en `/wenda/`: salta a una pregunta al azar con la respuesta escondida |
| 生词 | `W` | en `/danyuan/<n>/`: deja solo las listas de palabras del módulo (palabra, pinyin y significado), para repasar |
| 播放 | `Espacio` | en `/bishun/`: anima todos los caracteres seguidos; en cada carácter, 播放 lo anima, 一笔 agrega un trazo y 练习 te deja dibujarlo |
| un toque | `Esc` cierra | en una palabra con pinyin de `/wenda/` o `/yufa/`: abre un infotip con los caracteres animándose, el pinyin, el significado y el enlace a `/bishun/` |
