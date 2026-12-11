# -*- coding: utf-8 -*-
"""Módulos 7, 8, 9 y 10 del curso Básico 3. Toma la base de build.py y la completa con las clases
del 26/9, 3/10, 10/10 y 21/11, las listas oficiales de vocabulario (VOCABULARIO MÓDULO 7/8/9)
y la guía de ejercicios de los módulos 7 y 8."""
import json, os
from build import M7, M9, M10, palabra, ej, linea, C
from pinyin_cuaderno import nfc

def P(zh, py, es, ejemplos=(), nota=None):  # palabra con pinyin dado por la profesora
    return palabra(zh, es, ejemplos, py=py, nota=nota)

# ============================ MÓDULO 7 (completo) ============================
M7["clases"] = ["29 de agosto", "5 de septiembre", "12 de septiembre", "26 de septiembre"]
M7["falta"] = ""
M7["shengci"] = [
  {"han": "课文一 · 生词", "es": "texto 1", "palabras": [
    P("放假", "fàngjià", "tomar vacaciones", [("我们二月放假。", "Tomamos vacaciones en febrero."), ("放假就可以去旅行。", "Con vacaciones ya se puede viajar.")]),
    P("月", "yuè", "mes", [("现在是四月。", "Ahora es abril."), ("今天几月几号？", "¿Qué fecha es hoy?")]),
    P("下旬", "xiàxún", "los últimos diez días del mes", [("四月下旬。", "A fines de abril."), ("哥哥打算七月下旬去墨西哥。", "Mi hermano piensa ir a México a fines de julio.")], nota="Los primeros diez días son 上旬 (shàngxún)."),
    P("中旬", "zhōngxún", "los diez días del medio del mes", [("五月中旬。", "A mediados de mayo."), ("我大概四月中旬有空儿。", "Más o menos a mediados de abril tengo tiempo libre.")]),
    P("以后", "yǐhòu", "después; después de…", [("放假以后。", "Después de las vacaciones."), ("来这儿以后，他在大学学习。", "Después de venir aquí, él estudia en la universidad.")]),
    P("以前", "yǐqián", "antes; antes de…", [("以前，我不会说汉语。", "Antes no sabía hablar chino."), ("我七月一号以前回来。", "Vuelvo antes del 1 de julio."), ("放假以前，我在公司工作。", "Antes de las vacaciones trabajaba en la empresa.")]),
    P("旅行", "lǚxíng", "viajar", [("我想去中国旅行。", "Quiero viajar por China."), ("你想去哪儿旅行？", "¿Adónde quieres ir de viaje?")]),
    P("或者", "huòzhě", "o (en afirmaciones)", [("茶或者咖啡，都可以。", "Té o café, cualquiera está bien."), ("我打算这个月或者下个月去中国。", "Pienso ir a China este mes o el próximo.")]),
    P("回来", "huílai", "regresar (hacia aquí)", [("你什么时候回来？", "¿Cuándo regresas?"), ("你要晚上九点以前回来。", "Tienes que volver antes de las 9 de la noche.")], nota="回 (huí) solo: 回家 volver a casa, 回学校 volver a la escuela."),
    P("号", "hào", "día del mes (fecha)", [("七月一号。", "El primero de julio."), ("今天八月二十九号。", "Hoy es 29 de agosto.")], nota="En la escritura también 日 (rì)."),
    P("可是", "kěshì", "pero", [("我想去中国，可是我的汉语不太好。", "Quiero ir a China, pero mi chino no es muy bueno."), ("我想买一台车，可是我没有钱。", "Quiero comprar un auto, pero no tengo dinero.")]),
    P("有点儿", "yǒu diǎnr", "un poco (+ adjetivo)", [("这本书有点儿贵。", "Este libro es un poco caro."), ("今天有点儿冷。", "Hoy hace un poco de frío.")]),
    P("担心", "dānxīn", "preocuparse", [("我有点儿担心。", "Estoy un poco preocupado."), ("不用担心。", "No hace falta preocuparse.")]),
    P("别", "bié", "no… (pedir que no se haga algo)", [("别担心。", "No te preocupes."), ("别想太多。", "No le des tantas vueltas.")]),
    P("帮助", "bāngzhù", "ayudar; ayuda", [("我帮助你。", "Te ayudo."), ("谢谢你的帮助。", "Gracias por tu ayuda.")]),
    P("今年", "jīnnián", "este año", [("今年是2026年。", "Este año es 2026.")]),
    P("四川", "Sìchuān", "Sichuan (provincia de China)", [("我想去四川旅行。", "Quiero viajar por Sichuan.")]),
    P("云南", "Yúnnán", "Yunnan (provincia de China)", [("我在云南有朋友。", "Tengo amigos en Yunnan.")]),
  ]},
  {"han": "课文二 · 生词", "es": "texto 2", "palabras": [
    P("进来", "jìnlai", "entrar (hacia aquí)", [("可以进来吗？", "¿Puedo entrar?"), ("进教室去。", "Entrar a la sala de clases.")]),
    P("找", "zhǎo", "buscar; querer ver a alguien", [("你找谁？", "¿A quién buscas?"), ("我找王老师。", "Busco a la profesora Wang."), ("帮我找一找吧！", "¡Ayúdame a buscar!")]),
    P("戴", "dài", "ponerse, llevar (lentes, gorro, reloj, mascarilla)", [("他不戴眼镜。", "Él no usa lentes."), ("我喜欢戴帽子。", "Me gusta usar gorro.")]),
    P("副", "fù", "clasificador de pares: lentes, guantes, aros", [("一副眼镜。", "Unos lentes."), ("一副手套。", "Un par de guantes.")]),
    P("眼镜", "yǎnjìng", "lentes", [("她戴一副眼镜。", "Ella lleva lentes."), ("因为我眼睛不好，我每天戴眼镜。", "Como tengo mala vista, uso lentes todos los días.")], nota="Ojo: 眼睛 (yǎnjing) es «ojos»; 眼镜 (yǎnjìng) es «lentes»."),
    P("每", "měi", "cada; todos", [("每个人。", "Cada persona."), ("每位老师。", "Cada profesor."), ("你每一次都迟到！", "¡Llegas tarde todas las veces!")]),
    P("瘦", "shòu", "delgado", [("她很瘦。", "Ella es muy delgada."), ("我有两只猫，一只胖胖的，一只瘦瘦的。", "Tengo dos gatos, uno gordito y uno flaquito.")]),
    P("高", "gāo", "alto", [("她高高的。", "Ella es altita."), ("小明很高，他妹妹比较矮。", "Xiaoming es alto; su hermana es más bien baja.")]),
    P("头发", "tóufa", "pelo", [("她的头发很漂亮。", "Su pelo es muy bonito."), ("她有很长的头发。", "Tiene el pelo muy largo.")]),
    P("长", "cháng", "largo", [("她的头发很长。", "Tiene el pelo muy largo."), ("她有比较短的头发。", "Tiene el pelo más bien corto.")]),
    P("穿", "chuān", "vestir, ponerse (ropa, zapatos)", [("他穿一件白衬衫。", "Él lleva una camisa blanca."), ("他穿红色的T恤。", "Lleva una polera roja.")]),
    P("牛仔裤", "niúzǎikù", "jeans", [("他穿一条牛仔裤。", "Él lleva jeans.")]),
    P("刚", "gāng", "recién; hace muy poco", [("他刚回家。", "Acaba de llegar a casa."), ("她上个月去北京了，今天早上刚回来。", "Fue a Pekín el mes pasado y volvió recién esta mañana.")]),
    P("出去", "chūqu", "salir (hacia allá)", [("他刚出去。", "Acaba de salir."), ("出门。", "Salir de casa.")]),
    P("过", "guò", "pasar (tiempo); cruzar", [("过十分钟。", "Diez minutos después."), ("过一会儿再来。", "Vuelve en un rato.")]),
    P("一会儿", "yíhuìr", "un rato", [("过一会儿。", "Un rato después."), ("一会儿见！", "¡Hasta dentro de un rato!"), ("请你等我一会儿。", "Espérame un ratito.")]),
    P("再", "zài", "otra vez; de nuevo; más (tarde)", [("我过一会儿再来。", "Vuelvo más tarde."), ("再说一遍。", "Dilo otra vez."), ("再喝一杯。", "Un vaso más.")]),
    P("上", "shàng", "subir; arriba", [("你上来！", "¡Sube (hacia aquí)!"), ("我们上去吧。", "Subamos (hacia allá).")]),
    P("下", "xià", "bajar; abajo", [("你下来！", "¡Baja (hacia aquí)!"), ("我们下去吧。", "Bajemos (hacia allá).")]),
  ]},
]
M7["yufa"].append(
  {"h": "Adjetivos repetidos: 高高的, 漂漂亮亮", "py": "AA de · AABB", "why": "Repetir un adjetivo lo hace más vivo y descriptivo. Los de una sílaba se repiten AA (高高, 长长, 红红); los de dos, AABB (高高兴兴, 漂漂亮亮). Como descripción llevan 的 y nunca van con 很.",
   "casos": [ej("她瘦瘦的、高高的、头发长长的。", "Es flaquita, altita y de pelo largo.", ("瘦瘦", "高高", "长长")), ej("她有大大的眼睛、长长的头发。", "Tiene ojos grandes y pelo largo.", ("大大", "长长")), ej("他高高兴兴去上学。", "Se fue contento a la escuela.", "高高兴兴"), ej("干干净净的房间。", "Una pieza bien limpia.", "干干净净"), ej("慢慢吃，别着急。", "Come despacio, sin apuro.", "慢慢")]})
M7["yufa"].append(
  {"h": "刚, 一会儿 y 再: recién, un rato, otra vez", "py": "gāng · yíhuìr · zài", "why": "刚 antes del verbo = «recién». 一会儿 es un rato corto; 过一会儿 = «dentro de un rato». 再 = «otra vez / más adelante», siempre para algo que todavía no pasa.",
   "casos": [ej("她刚出去。", "Acaba de salir.", "刚"), ej("他刚走了。", "Recién se fue.", "刚"), ej("你过一会儿再来看看吧。", "Vuelve a ver dentro de un rato.", ("一会儿", "再")), ej("过一会儿再来。", "Vuelve en un rato.", ("一会儿", "再")), ej("再试一试。", "Inténtalo otra vez.", "再")]})
M7["yufa"].append(
  {"h": "穿 y 戴: dos formas de «ponerse»", "py": "chuān · dài", "why": "穿 es para ropa y zapatos; 戴 para accesorios: lentes, gorro, reloj, mascarilla, aros. Los lentes se cuentan con 副 (fù).",
   "casos": [ej("她穿一条牛仔裤。", "Lleva jeans.", "穿"), ej("穿衣服、穿鞋子。", "Ponerse ropa, ponerse zapatos.", "穿"), ej("她戴一副眼镜。", "Lleva lentes.", ("戴", "副")), ej("以前去商店要戴口罩。", "Antes, para ir a la tienda había que usar mascarilla.", "戴")]})
M7["kewen"].insert(1, {"han": "课文二", "es": "texto 2 · Antonio busca a la profesora Wang", "lineas": [
  linea("安东尼奥", "请问可以进来吗？", "Disculpe, ¿puedo entrar?"),
  linea("老师", "你找谁？", "¿A quién buscas?"),
  linea("安东尼奥", "我找王老师。", "Busco a la profesora Wang."),
  linea("老师", "哪位王老师？我们这儿有两位王老师。", "¿Cuál profesora Wang? Aquí tenemos dos."),
  linea("安东尼奥", "我不知道她叫什么名字。她是女的。", "No sé cómo se llama. Es mujer."),
  linea("老师", "这儿的老师都是女的。", "Aquí todas las profesoras son mujeres."),
  linea("安东尼奥", "她戴一副眼镜。", "Usa lentes."),
  linea("老师", "在我们这儿，每位老师都戴眼镜。", "Aquí todas las profesoras usan lentes."),
  linea("安东尼奥", "她瘦瘦的、高高的、穿一条牛仔裤。", "Es flaquita, alta, y lleva jeans."),
  linea("老师", "哦，你要找王欢老师。她刚出去。", "Ah, buscas a la profesora Wang Huan. Acaba de salir."),
  linea("安东尼奥", "她大概什么时候回来？", "¿Más o menos a qué hora vuelve?"),
  linea("老师", "不知道。你过一会儿再来看看吧。", "No sé. Vuelve a ver dentro de un rato."),
]})
M7["kewen"].append({"han": "短文", "es": "lectura de la guía (módulo 7)", "lineas": [
  linea("短文", "今年六月下旬，我们学校放假。我打算七月上旬跟朋友一起去云南旅行，七月二十号以前回来。我的朋友会说一点儿汉语，可是我不太会说，所以我有点儿担心。王老师说：“别担心，我在云南有朋友，可以请他们帮助你们。”", "Este año salimos de vacaciones a fines de junio. Pienso ir a Yunnan con un amigo a principios de julio y volver antes del 20. Mi amigo habla un poco de chino, pero yo casi nada, así que estoy un poco preocupado. La profesora Wang dijo: «No te preocupes, tengo amigos en Yunnan; puedo pedirles que los ayuden»."),
  linea("短文", "今天我去找王老师。我们学校有两位王老师。我要找的王老师高高的，头发长长的，戴眼镜，穿一条牛仔裤。可是她刚出去。一位老师告诉我：“她下午三点回来，你过一会儿再来吧。”", "Hoy fui a buscar a la profesora Wang. En la escuela hay dos. La que busco es alta, de pelo largo, usa lentes y lleva jeans. Pero acababa de salir. Otra profesora me dijo: «Vuelve a las tres de la tarde; pasa de nuevo en un rato»."),
]})
M7["preguntas"] += [
  {"q": "«Ella es flaquita y alta» (adjetivos repetidos):", "o": [["她瘦瘦的、高高的。", "tā shòushòu de, gāogāo de"], ["她很瘦瘦的、很高高的。", "tā hěn shòushòu de, hěn gāogāo de"]], "ok": 0, "fb": "Los adjetivos repetidos llevan 的 y no van con 很."},
  {"q": "«Ella lleva lentes»:", "o": [["她戴一副眼镜。", "tā dài yí fù yǎnjìng"], ["她穿一副眼镜。", "tā chuān yí fù yǎnjìng"]], "ok": 0, "fb": "Los lentes se «ponen» con 戴; 穿 es para ropa y zapatos."},
  {"q": "Estoy en casa y le pregunto a alguien que está de viaje: 你什么时候 ___？", "o": [["回来", "huílái"], ["回去", "huíqù"]], "ok": 0, "fb": "Vuelve hacia donde estoy yo: 回来."},
  {"q": "«Acaba de salir; vuelve dentro de un rato»:", "o": [["她刚出去，过一会儿再来吧。", "tā gāng chūqù, guò yíhuìr zài lái ba"], ["她再出去，过一会儿刚来吧。", "tā zài chūqù, guò yíhuìr gāng lái ba"]], "ok": 0, "fb": "刚 = recién (ya pasó); 再 = otra vez (todavía no pasa)."},
]

# ============================ MÓDULO 8 ============================
M8 = {
  "num": 8, "han": "附近有没有银行？", "py": "Fùjìn yǒu méiyǒu yínháng?", "es": "¿Hay un banco cerca?",
  "clases": ["26 de septiembre", "3 de octubre", "10 de octubre", "24 de octubre (guía de ejercicios)"],
  "falta": "El diálogo del texto 2 no está en los archivos de clase (solo su vocabulario); las clases del 17 y del 31 de octubre no tienen archivo.",
  "intro": "Preguntar y dar direcciones: qué hay cerca, a qué distancia está, cómo se llega (derecho, doblar, cruzar), dónde queda algo respecto de otra cosa, y cómo moverse en metro, micro o bicicleta.",
  "shengci": [
    {"han": "课文一 · 生词", "es": "texto 1 · lugares y direcciones", "palabras": [
      P("附近", "fùjìn", "cerca; en los alrededores", [("学校在我家附近。", "La escuela está cerca de mi casa."), ("这儿附近有卫生间吗？", "¿Hay un baño por aquí cerca?"), ("你家附近有什么？", "¿Qué hay cerca de tu casa?")]),
      P("银行", "yínháng", "banco", [("我家附近有银行。", "Hay un banco cerca de mi casa."), ("学校附近有一家智利银行。", "Cerca de la escuela hay un Banco de Chile.")]),
      P("行人", "xíngrén", "peatón", [("路上有很多行人。", "Hay muchos peatones en la calle."), ("行人过斑马线。", "Los peatones cruzan por el paso de cebra.")], nota="行 se lee háng en 银行 y xíng en 行人."),
      P("离", "lí", "de, desde (para distancias)", [("中国离智利很远。", "China está lejos de Chile."), ("学校离我家很近。", "La escuela está cerca de mi casa.")]),
      P("远", "yuǎn", "lejos", [("中国很远。", "China está muy lejos."), ("你家太远了！", "¡Tu casa queda lejísimos!")]),
      P("近", "jìn", "cerca", [("我家离学校很近。", "Mi casa está muy cerca de la escuela."), ("我家不远，很近！", "Mi casa no está lejos, ¡está cerca!")]),
      P("怎么", "zěnme", "cómo", [("怎么说？", "¿Cómo se dice?"), ("怎么去？", "¿Cómo se va?"), ("他怎么了？", "¿Qué le pasa?")]),
      P("走", "zǒu", "ir, caminar; irse", [("去银行，怎么走？", "¿Cómo se va al banco?"), ("我们走吧！", "¡Vamos!")]),
      P("往", "wǎng", "hacia", [("往前走。", "Camina hacia adelante (derecho)."), ("往右边走。", "Ve hacia la derecha.")]),
      P("前面", "qiánmian", "delante; enfrente", [("银行在前面。", "El banco está adelante."), ("医院就在前面。", "El hospital está justo adelante.")], nota="También 前边 (qiánbian); 前 solo = delante de."),
      P("右面", "yòumian", "a la derecha", [("银行在右面。", "El banco está a la derecha.")], nota="También 右边 (yòubian); 右 = derecha."),
      P("拐", "guǎi", "girar, doblar", [("往右拐。", "Doblar a la derecha."), ("有的人往右拐，有的人往左拐。", "Unos doblan a la derecha, otros a la izquierda.")]),
      P("马路", "mǎlù", "calle", [("过马路。", "Cruzar la calle."), ("过马路要注意安全。", "Al cruzar la calle hay que tener cuidado.")], nota="路 (lù) = camino: 一条路."),
      P("就", "jiù", "justo, precisamente (para enfatizar)", [("银行就在前面。", "El banco está justo adelante."), ("这就是我的学校！", "¡Esta es mi escuela!")]),
      P("邮局", "yóujú", "oficina de correos", [("附近有没有邮局？", "¿Hay un correo cerca?")]),
      P("旁边", "pángbiān", "al lado", [("我家在学校旁边。", "Mi casa está al lado de la escuela."), ("别担心！我在你旁边。", "¡No te preocupes! Estoy a tu lado.")]),
      P("不客气", "bú kèqi", "de nada", [("不客气。", "De nada.")], nota="客气 (kèqi) = cortés."),
    ]},
    {"han": "课文二 · 生词", "es": "texto 2 · transporte y posiciones", "palabras": [
      P("市中心", "shì zhōngxīn", "centro de la ciudad", [("我家在市中心。", "Mi casa está en el centro."), ("我想去市中心，不过我没时间。", "Quiero ir al centro, pero no tengo tiempo.")]),
      P("告诉", "gàosu", "decir a, contar", [("他告诉我怎么去。", "Él me dijo cómo ir."), ("请你告诉我银行怎么去。", "Dime cómo se va al banco, por favor.")]),
      P("地铁", "dìtiě", "metro", [("我坐地铁去学校。", "Voy a la escuela en metro."), ("地铁站。", "Estación de metro.")]),
      P("从", "cóng", "desde", [("他刚从中国回来。", "Acaba de volver de China."), ("从学校门口坐公共汽车。", "Toma la micro desde la puerta de la escuela.")]),
      P("到", "dào", "hasta; llegar", [("从中国到智利。", "Desde China hasta Chile."), ("我刚到家。", "Acabo de llegar a casa.")]),
      P("门口", "ménkǒu", "la puerta, la entrada (de un lugar)", [("我在学校门口坐地铁。", "Tomo el metro en la puerta de la escuela."), ("学校门口。", "La entrada de la escuela.")]),
      P("公共汽车", "gōnggòng qìchē", "autobús, micro", [("坐公共汽车。", "Tomar la micro."), ("公共汽车站。", "Paradero de micros.")], nota="Coloquial: 公交车 (gōngjiāochē). 汽车 = auto; 车 = vehículo: 坐车 ir en auto, 开车 manejar."),
      P("站", "zhàn", "estación; parada", [("公共汽车站。", "Paradero."), ("坐几站？", "¿Cuántas paradas?")]),
      P("然后", "ránhòu", "después, luego", [("坐公共汽车，然后坐地铁。", "Tomar la micro y después el metro."), ("先往前走，然后往右拐。", "Primero derecho y después a la derecha.")]),
      P("换", "huàn", "cambiar; hacer transbordo", [("换2号线。", "Cambiar a la línea 2."), ("换钱。", "Cambiar dinero."), ("换工作。", "Cambiar de trabajo.")]),
      P("上车", "shàngchē", "subirse (al vehículo)", [("我们在这儿上车。", "Subimos aquí."), ("在西红门站上车，在西单下车。", "Subir en Xihongmen y bajar en Xidan.")]),
      P("下车", "xiàchē", "bajarse (del vehículo)", [("我们在这儿下车。", "Bajamos aquí."), ("下车以后，往右拐。", "Después de bajarse, doblar a la derecha.")]),
      P("骑", "qí", "montar, andar en (bici, caballo)", [("你会骑马吗？", "¿Sabes montar a caballo?"), ("骑车。", "Andar en bici.")]),
      P("自行车", "zìxíngchē", "bicicleta", [("我骑自行车去。", "Voy en bicicleta."), ("市中心离学校很远，别骑自行车来。", "El centro queda lejos de la escuela; no vengas en bici.")]),
      P("后面", "hòumian", "detrás", [("银行在商店后面。", "El banco está detrás de la tienda.")], nota="También 后边."),
      P("左面", "zuǒmian", "a la izquierda", [("邮局在商店左面。", "El correo está a la izquierda de la tienda.")], nota="También 左边 (zuǒbian); 左 = izquierda."),
      P("上面", "shàngmian", "arriba, encima", [("书在桌子上面。", "El libro está sobre la mesa.")]),
      P("下面", "xiàmian", "abajo, debajo", [("地图在桌子下面。", "El mapa está debajo de la mesa.")]),
      P("里面", "lǐmian", "dentro", [("我们在教室里面。", "Estamos dentro de la sala.")]),
      P("外面", "wàimian", "fuera", [("他们在银行外面。", "Están afuera del banco.")]),
    ]},
  ],
  "yufa": [
    {"h": "Decir dónde está algo: 在 y 有", "py": "zài · yǒu", "why": "Con 在 parto de la cosa: cosa + 在 + lugar. Con 有 parto del lugar: lugar + 有 + cosa («hay»). Se niegan con 不在 y 没有.",
     "casos": [ej("邮局在银行旁边。", "El correo está al lado del banco.", "在"), ej("我的眼镜在桌子下面。", "Mis lentes están debajo de la mesa.", "在"), ej("学校门口有一个公共汽车站。", "En la entrada de la escuela hay un paradero.", "有"), ej("附近没有邮局。", "Cerca no hay correo.", "没有"), ej("请问，附近有没有银行？", "Disculpe, ¿hay un banco cerca?", "有没有")]},
    {"h": "Posiciones: A 在 B 的 前面/后面/旁边…", "py": "A zài B de + posición", "why": "La palabra de posición va al final, después de 的 (que a veces se omite): 前面 delante, 后面 detrás, 左边 izquierda, 右边 derecha, 旁边 al lado, 上面 encima, 下面 debajo, 里面 dentro, 外面 fuera; 之间 = entre.",
     "casos": [ej("老师在胡安的前面。", "La profesora está delante de Juan.", "前面"), ej("邮局就在那个银行的旁边。", "El correo está justo al lado de ese banco.", "旁边"), ej("银行在商店后面。", "El banco está detrás de la tienda.", "后面"), ej("书在桌子上面。", "El libro está sobre la mesa.", "上面"), ej("我们在教室里面。", "Estamos dentro de la sala.", "里面")]},
    {"h": "离: la distancia entre dos lugares", "py": "lí", "why": "Lugar A + 离 + lugar B + 很远 / 很近 / 不太远. Para preguntar: 远不远？ o 近不近？",
     "casos": [ej("我家离学校很远。", "Mi casa está lejos de la escuela.", "离"), ej("银行离这儿不太远。", "El banco no está muy lejos de aquí.", "离"), ej("离这儿远不远？", "¿Está lejos de aquí?", ("离", "远不远")), ej("医院离这儿近不近？", "¿El hospital está cerca de aquí?", ("离", "近不近"))]},
    {"h": "Dar direcciones: 往 + dirección + acción", "py": "wǎng", "why": "往前走 derecho, 往左拐 / 往右拐 doblar, 过一条马路 cruzar una calle. Para ordenar los pasos: 先…然后… (primero… después…), y 就 para «y ahí está».",
     "casos": [ej("怎么走？", "¿Cómo se llega?", "怎么走"), ej("往前走一点儿，往右拐，过两条马路，就是中国银行。", "Sigue un poco derecho, dobla a la derecha, cruza dos calles y ahí está el Banco de China.", ("往", "拐", "过", "就是")), ej("先往前走，然后往右拐。", "Primero derecho y después a la derecha.", ("先", "然后")), ej("下车以后往右拐，过一条马路，就到地铁站了。", "Al bajarte dobla a la derecha, cruza una calle y llegas al metro.", ("往", "就"))]},
    {"h": "Transporte: 坐, 骑, 从…到…, 换", "py": "zuò · qí · cóng … dào … · huàn", "why": "Los vehículos donde uno va sentado se «toman» con 坐 (坐地铁, 坐公共汽车, 坐车); la bici y el caballo con 骑. 从 A 到 B marca origen y destino; 换 es hacer transbordo; 上车 / 下车 subir y bajar; 坐三站 = tres paradas.",
     "casos": [ej("我坐地铁去学校。", "Voy a la escuela en metro.", "坐"), ej("我骑自行车去。", "Voy en bicicleta.", "骑"), ej("从学校门口坐28路公共汽车，坐三站以后下车。", "Toma la micro 28 desde la puerta de la escuela y bájate después de tres paradas.", ("从", "坐", "下车")), ej("然后换地铁，坐两站，在市中心站下车。", "Después cambia al metro, dos paradas, y bájate en la estación Centro.", ("换", "下车")), ej("从中国到智利很远。", "De China a Chile es lejos.", ("从", "到"))]},
    {"h": "El tiempo va antes del verbo", "py": "", "why": "Persona + tiempo + acción, o tiempo + persona + acción. Nunca al final como en español.",
     "casos": [ej("我明天回来。", "Vuelvo mañana.", "明天"), ej("明天我回来。", "Mañana vuelvo.", "明天"), ej("我下午两点在邮局门口等你。", "Te espero a las dos en la puerta del correo.", "下午两点")]},
  ],
  "kewen": [
    {"han": "课文一", "es": "texto 1 · Juan busca un banco", "lineas": [
      linea("胡安", "请问，附近有没有银行？", "Disculpe, ¿hay un banco cerca?"),
      linea("行人", "有。附近有一个中国银行。", "Sí. Cerca hay un Banco de China."),
      linea("胡安", "离这儿远不远？", "¿Está lejos de aquí?"),
      linea("行人", "不太远。", "No mucho."),
      linea("胡安", "怎么走？", "¿Cómo se llega?"),
      linea("行人", "往前走一点儿，往右拐，过两条马路，就是中国银行。", "Sigue un poco derecho, dobla a la derecha, cruza dos calles y ahí está el Banco de China."),
      linea("胡安", "附近有没有邮局？", "¿Hay un correo cerca?"),
      linea("行人", "有。邮局就在那个银行的旁边。", "Sí. El correo está justo al lado de ese banco."),
      linea("胡安", "谢谢您。", "Gracias."),
      linea("行人", "不客气。", "De nada."),
    ]},
    {"han": "短文", "es": "lectura de la guía · cómo llegar al centro", "lineas": [
      linea("小林", "明天我们去市中心吧！从学校门口坐28路公共汽车，坐三站以后下车。下车以后往右拐，过一条马路，就到地铁站了。", "¡Mañana vamos al centro! Desde la puerta de la escuela toma la micro 28 y bájate después de tres paradas. Al bajar, dobla a la derecha, cruza una calle y llegas a la estación de metro."),
      linea("小林", "然后换地铁，坐两站，在市中心站下车。银行就在地铁站的左边，邮局在银行旁边。我下午两点在邮局门口等你。市中心离学校很远，别骑自行车来。", "Después cambia al metro, dos paradas, y bájate en la estación Centro. El banco está justo a la izquierda del metro y el correo al lado del banco. Te espero a las dos en la puerta del correo. El centro queda lejos de la escuela: no vengas en bici."),
    ]},
  ],
  "preguntas": [
    {"q": "«Hay un banco cerca»:", "o": [["附近有一个银行。", "fùjìn yǒu yí ge yínháng"], ["附近在一个银行。", "fùjìn zài yí ge yínháng"]], "ok": 0, "fb": "Lugar + 有 + cosa. 在 sería para «el banco está en…»."},
    {"q": "«El correo está al lado del banco»:", "o": [["邮局在银行旁边。", "yóujú zài yínháng pángbiān"], ["邮局有银行旁边。", "yóujú yǒu yínháng pángbiān"]], "ok": 0, "fb": "Cosa + 在 + lugar + posición."},
    {"q": "«Mi casa está lejos de la escuela»:", "o": [["我家离学校很远。", "wǒ jiā lí xuéxiào hěn yuǎn"], ["我家从学校很远。", "wǒ jiā cóng xuéxiào hěn yuǎn"]], "ok": 0, "fb": "Para distancias se usa 离; 从 es «desde» un origen."},
    {"q": "«Dobla a la derecha»:", "o": [["往右拐。", "wǎng yòu guǎi"], ["拐往右。", "guǎi wǎng yòu"]], "ok": 0, "fb": "往 + dirección + acción."},
    {"q": "«Primero derecho y después a la derecha»:", "o": [["先往前走，然后往右拐。", "xiān wǎng qián zǒu, ránhòu wǎng yòu guǎi"], ["然后往前走，先往右拐。", "ránhòu wǎng qián zǒu, xiān wǎng yòu guǎi"]], "ok": 0, "fb": "先 va con el primer paso; 然后 con el siguiente."},
    {"q": "«Voy en bicicleta»:", "o": [["我骑自行车去。", "wǒ qí zìxíngchē qù"], ["我坐自行车去。", "wǒ zuò zìxíngchē qù"]], "ok": 0, "fb": "La bici se «monta»: 骑. 坐 es para metro, micro, auto."},
    {"q": "Ordena: en la lectura de 小林, ¿qué se hace justo después de bajarse de la micro?", "o": [["往右拐，过一条马路。", "wǎng yòu guǎi, guò yì tiáo mǎlù"], ["换地铁，坐两站。", "huàn dìtiě, zuò liǎng zhàn"]], "ok": 0, "fb": "Primero doblar y cruzar la calle para llegar al metro; el transbordo viene después."},
    {"q": "«¿Está lejos de aquí?»:", "o": [["离这儿远不远？", "lí zhèr yuǎn bu yuǎn"], ["这儿离远吗？", "zhèr lí yuǎn ma"]], "ok": 0, "fb": "离 + lugar + 远不远."},
  ],
}

# ============================ MÓDULO 9 (completo) ============================
M9["clases"] = ["7 de noviembre", "14 de noviembre", "21 de noviembre"]
M9["falta"] = ""
M9["shengci"] = [
  {"han": "课文一 · 生词", "es": "texto 1 · mascotas y experiencias", "palabras": [
    P("老人家", "lǎorénjia", "señor, señora (respetuoso, para mayores)", [("老人家，您好！", "¡Hola, abuelito!"), ("老人家，您需要帮助吗？", "Señora, ¿necesita ayuda?")]),
    P("只", "zhī", "clasificador de animales (aves, gatos, perros)", [("我家有一只小狗。", "Tengo un perrito en casa."), ("我家有两只狗。", "En mi casa hay dos perros.")], nota="Los peces se cuentan con 条 (tiáo)."),
    P("狗", "gǒu", "perro", [("这只小狗真可爱。", "¡Qué lindo este perrito!")]),
    P("养", "yǎng", "criar (animales), cultivar (plantas), tener (mascota)", [("我爸爸喜欢养狗。", "A mi papá le gusta tener perros."), ("养花、养鱼、养猫、养鸟儿。", "Cultivar flores, criar peces, gatos, pájaros."), ("妈妈不让我养猫。", "Mamá no me deja tener gato.")]),
    P("过", "guo", "partícula de experiencia (haber hecho algo alguna vez)", [("我养过狗。", "He tenido perro."), ("我没有养过猫。", "Nunca he tenido gato.")]),
    P("花儿", "huār", "flor", [("我妈妈喜欢养花儿。", "A mi mamá le gusta cultivar flores.")]),
    P("鸟儿", "niǎor", "pájaro", [("我没养过鸟儿。", "Nunca he tenido pájaros."), ("爸爸喜欢养鸟儿。", "A papá le gusta tener pájaros.")]),
    P("但是", "dànshì", "pero", [("我想去，但是太远了。", "Quiero ir, pero es muy lejos."), ("我喜欢吃中国菜，但是我不会做菜。", "Me gusta la comida china, pero no sé cocinar.")]),
    P("了", "le", "partícula: cambio de situación", [("以前我不忙，现在我忙了。", "Antes no estaba ocupado; ahora sí."), ("我也养狗了。", "Yo también tengo perro ahora.")]),
    P("听说", "tīngshuō", "oí que; dicen que", [("我听说你要去中国。", "Oí que vas a ir a China."), ("听说这道菜非常好吃。", "Dicen que este plato es muy rico.")]),
    P("城市", "chéngshì", "ciudad", [("我去过很多城市。", "He estado en muchas ciudades."), ("听说在中国城市里不能养狗。", "Dicen que en las ciudades chinas no se puede tener perro.")]),
    P("有的", "yǒude", "algunos", [("有的人打球，有的人休息。", "Unos juegan a la pelota, otros descansan."), ("有的人同意，有的人不同意。", "Unos están de acuerdo y otros no.")]),
    P("猫", "māo", "gato", [("我有一只小猫。", "Tengo un gatito.")]),
    P("动物", "dòngwù", "animal", [("猫和狗都是小动物。", "El gato y el perro son animalitos."), ("动物是人类最好的朋友。", "Los animales son los mejores amigos del ser humano.")]),
    P("麻烦", "máfan", "problemático; molestar; problema", [("养小动物很麻烦。", "Tener mascotas da mucho trabajo."), ("麻烦你帮我一下。", "¿Me ayudas un momento?"), ("我有一个大麻烦。", "Tengo un gran problema.")]),
    P("时间", "shíjiān", "tiempo", [("我有时间学习汉语。", "Tengo tiempo para estudiar chino."), ("你学汉语多长时间了？", "¿Cuánto tiempo llevas estudiando chino?")]),
    P("自己", "zìjǐ", "uno mismo", [("我自己能去中国。", "Puedo ir a China yo mismo."), ("我介绍一下我自己。", "Me presento.")]),
  ]},
  {"han": "课文二 · 生词", "es": "texto 2 · viajar por China", "palabras": [
    P("办", "bàn", "hacer (trámites), gestionar", [("我去银行办一点儿事儿。", "Voy al banco a hacer unos trámites."), ("公司让我去北京办点儿事儿。", "La empresa me manda a Pekín a hacer unas gestiones.")]),
    P("对…熟悉", "duì … shúxī", "estar familiarizado con, conocer bien", [("我对圣地亚哥很熟悉。", "Conozco bien Santiago."), ("妈妈对古典音乐很熟悉。", "Mamá conoce muy bien la música clásica."), ("你对什么很熟悉？", "¿Qué es lo que conoces bien?")], nota="对 (duì) = para, hacia, con. 熟悉 solo también sirve: 我熟悉这个地方."),
    P("些", "xiē", "clasificador de plural: unos cuantos", [("这些书我都喜欢。", "Me gustan todos estos libros."), ("那些书是汉语书。", "Esos libros son de chino."), ("哪些书是汉语书？", "¿Cuáles libros son de chino?"), ("我去买一些汉语书。", "Voy a comprar unos libros de chino.")]),
    P("照片", "zhàopiàn", "foto", [("这些照片很漂亮。", "Estas fotos son muy bonitas."), ("拍了三张照片。", "Tomó tres fotos.")]),
    P("登", "dēng", "escalar, subir (una montaña); abordar", [("我喜欢登山。", "Me gusta subir cerros."), ("再五分钟就要登机。", "En cinco minutos abordamos.")]),
    P("不到长城非好汉", "bú dào Chángchéng fēi hǎohàn", "«quien no llega a la Gran Muralla no es un valiente» (dicho)", [("不到长城非好汉！", "¡Quien no llega a la Gran Muralla no es un valiente!")], nota="非 (fēi) = no ser; 好汉 (hǎohàn) = valiente, hombre de verdad."),
    P("别的", "biéde", "otro, otros", [("您还要别的吗？", "¿Algo más?"), ("别的学生、别的地方。", "Otros estudiantes, otros lugares."), ("你还去过别的城市吗？", "¿Has ido a otras ciudades?")], nota="别人 (biérén) = otras personas: 你可以问一下别人."),
    P("欢迎", "huānyíng", "dar la bienvenida", [("欢迎你来我家！", "¡Bienvenido a mi casa!"), ("欢迎光临。", "Bienvenidos (en tiendas y restaurantes).")]),
    P("要是…的话", "yàoshi … dehuà", "si…", [("要是天气好的话，我去公园。", "Si hace buen tiempo, voy al parque."), ("要是你想去的话，我陪你一起去。", "Si quieres ir, te acompaño.")], nota="Hay una página entera de esta estructura en 语法 → 要是…的话，就…"),
    P("陪", "péi", "acompañar", [("我陪妈妈一起去商店。", "Acompaño a mi mamá a la tienda."), ("哥哥陪我去医院。", "Mi hermano me acompaña al hospital.")]),
    P("得", "děi", "tener que, deber", [("我们得在家学习。", "Tenemos que estudiar en casa."), ("你得给我买机票。", "Tienes que comprarme el pasaje.")]),
    P("飞机票", "fēijī piào", "pasaje de avión", [("飞机票很贵。", "El pasaje de avión es muy caro."), ("我们坐飞机去。", "Vamos en avión.")], nota="票 (piào) = boleto: 地铁票, 公共汽车票, 火车票, 电影票."),
    P("所以", "suǒyǐ", "por eso", [("太贵了，所以我不买。", "Es muy caro, por eso no lo compro."), ("你生病了，所以你得吃药。", "Estás enfermo, por eso tienes que tomar remedios.")]),
    P("拍照", "pāizhào", "tomar fotos", [("我喜欢旅行和拍照。", "Me gusta viajar y tomar fotos."), ("你喜欢拍什么东西的照片？", "¿Qué te gusta fotografiar?")]),
    P("故宫", "Gùgōng", "la Ciudad Prohibida (Palacio Imperial)", [("我去过故宫。", "He estado en la Ciudad Prohibida.")]),
    P("颐和园", "Yíhéyuán", "el Palacio de Verano", [("我也去过颐和园。", "También he ido al Palacio de Verano.")]),
    P("长城", "Chángchéng", "la Gran Muralla", [("我没有登过长城。", "No he subido la Gran Muralla.")]),
    P("上海", "Shànghǎi", "Shanghái", [("你去过上海吗？", "¿Has estado en Shanghái?")]),
    P("西安", "Xī'ān", "Xi'an", [("你去过西安没有？", "¿Has estado en Xi'an?")], nota="Allí están los guerreros de terracota, 兵马俑 (bīngmǎyǒng)."),
    P("成都", "Chéngdū", "Chengdu", [("你去没去过成都？", "¿Has ido a Chengdu?")]),
  ]},
]
M9["yufa"] += [
  {"h": "陪, 得 y 所以", "py": "péi · děi · suǒyǐ", "why": "陪 + persona + acción = acompañar a alguien a hacer algo. 得 (děi) antes del verbo = tener que. 所以 abre la consecuencia: «por eso».",
   "casos": [ej("我陪妈妈买东西。", "Acompaño a mi mamá a comprar.", "陪"), ej("有人陪 / 没有人陪。", "Con compañía / sin nadie que acompañe.", "陪"), ej("我得自己骑自行车到学校。", "Tengo que ir solo en bici a la escuela.", "得"), ej("你得休息一下。", "Tienes que descansar un poco.", "得"), ej("妈妈不喜欢小动物，所以她不让我养猫。", "A mamá no le gustan los animales, por eso no me deja tener gato.", "所以")]},
  {"h": "¿Cómo no voy a…? 怎么能不…呢", "py": "zěnme néng bù … ne", "why": "Pregunta retórica para decir que algo es obligatorio o evidente.",
   "casos": [ej("我怎么能不登长城呢？", "¿Cómo no iba a subir la Gran Muralla?", ("怎么", "能", "不", "呢"))]},
]
M9["kewen"].insert(1, {"han": "课文二", "es": "texto 2 · Antonio vuelve a Pekín", "lineas": [
  linea("白小红", "听说，你要去北京了？", "Oí que te vas a Pekín, ¿sí?"),
  linea("安东尼奥", "对啊。公司让我去北京办点儿事儿。", "Sí. La empresa me manda a hacer unas gestiones."),
  linea("白小红", "什么时候走？", "¿Cuándo te vas?"),
  linea("安东尼奥", "下星期二。", "El martes que viene."),
  linea("白小红", "你对北京很熟悉了吧？", "Ya conoces bien Pekín, ¿no?"),
  linea("安东尼奥", "当然。你看这些照片。这是故宫，这是颐和园。", "Claro. Mira estas fotos: esta es la Ciudad Prohibida y este el Palacio de Verano."),
  linea("白小红", "你登过长城吗？", "¿Has subido la Gran Muralla?"),
  linea("安东尼奥", "“不到长城非好汉”，我怎么能不登长城呢？", "«Quien no llega a la Gran Muralla no es un valiente»: ¿cómo no iba a subirla?"),
  linea("白小红", "你还去过别的城市吗？", "¿Has ido a otras ciudades?"),
  linea("安东尼奥", "上海、西安、成都我都去过。可是，有一个地方我还没去过。", "Shanghái, Xi'an y Chengdu, a todas. Pero hay un lugar al que todavía no he ido."),
  linea("白小红", "什么地方？", "¿Cuál?"),
  linea("安东尼奥", "你的家。", "Tu casa."),
  linea("白小红", "欢迎你去呀！要是你想去的话，我陪你一起去。但是，你得给我买机票。", "¡Bienvenido! Si quieres ir, te acompaño. Pero tienes que comprarme el pasaje."),
]})
M9["preguntas"] += [
  {"q": "«Si quieres ir, te acompaño»:", "o": [["要是你想去的话，我陪你一起去。", "yàoshi nǐ xiǎng qù dehuà, wǒ péi nǐ yìqǐ qù"], ["你想去要是的话，我陪你一起去。", "nǐ xiǎng qù yàoshi dehuà, wǒ péi nǐ yìqǐ qù"]], "ok": 0, "fb": "要是 va al principio de la condición y 的话 la cierra."},
  {"q": "«Es muy caro, por eso no lo compro»:", "o": [["太贵了，所以我不买。", "tài guì le, suǒyǐ wǒ bù mǎi"], ["太贵了，因为我不买。", "tài guì le, yīnwèi wǒ bù mǎi"]], "ok": 0, "fb": "所以 = por eso (consecuencia); 因为 = porque (causa)."},
  {"q": "«¿Cuáles libros son de chino?»:", "o": [["哪些书是汉语书？", "nǎxiē shū shì Hànyǔ shū"], ["哪儿书是汉语书？", "nǎr shū shì Hànyǔ shū"]], "ok": 0, "fb": "哪些 = cuáles (plural); 哪儿 = dónde."},
]

if __name__ == "__main__":
    for M in (M7, M8, M9, M10):
        d = f"danyuan/{M['num']}"
        os.makedirs(d, exist_ok=True)
        js = "/* Módulo %d del curso Básico 3, sacado de las presentaciones de clase. Generado con herramientas/modulos.py:\n   las frases van compactas «汉字|pinyin», |k marca la palabra clave. */\nwindow.DANYUAN = " % M["num"] + json.dumps(M, ensure_ascii=False, indent=1) + ";\n"
        open(d + "/datos.js", "w", encoding="utf-8").write(nfc(js))
        print("ok", M["num"], len(js), sum(len(g["palabras"]) for g in M["shengci"]), "palabras")
