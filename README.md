# 笔记 · bǐjì

*Cuaderno de chino.* Aquí voy anotando las estructuras que aprendo, cada una con su fórmula, cuándo se usa, ejemplos con pinyin y preguntas para repasar.

## Rutas

| Ruta | Qué hay |
| --- | --- |
| `/` | La portada: todas las entradas del cuaderno, por sección |
| `/yufa/<estructura>/` | 语法 (yǔfǎ), gramática: una carpeta por estructura, con el nombre en pinyin |

Entradas hasta ahora:

| Ruta | Estructura | Significado |
| --- | --- | --- |
| `/yufa/yaoshi/` | 要是…的话，就… | si…, entonces… |

Si más adelante hay vocabulario u otro tipo de apuntes, va en su propia sección al mismo nivel que `yufa/` (por ejemplo `shengci/` para 生词, palabras nuevas).

## Cómo está armado

```
index.html            portada
indice.js             la lista de secciones y entradas que muestra la portada
assets/
  tema.css            el tema: ventanas, colores, tarjetas
  tema.js             colores, botones de pinyin y traducción, frases con pinyin
  portada.js          dibuja la portada desde indice.js
  estructura.js       dibuja una página de estructura desde su datos.js
yufa/
  yaoshi/
    index.html        cáscara de la página (igual para todas)
    datos.js          el contenido: fórmula, casos, notas y preguntas
```

## Agregar una estructura

1. Copiar `yufa/yaoshi/` con el nombre nuevo en pinyin, por ejemplo `yufa/dui-shuxi/`.
2. Cambiar el contenido en su `datos.js`.
3. Anotarla en `indice.js` para que aparezca en la portada.
4. Sumarla a la tabla de entradas de este README.

## Botones y teclas

| Botón | Tecla | Qué hace |
| --- | --- | --- |
| 拼音 | `P` | muestra u oculta el pinyin |
| 意思 | `S` | muestra u oculta las traducciones |
| 颜色 | `C` | cambia los colores: pastel, rojo y noche |
