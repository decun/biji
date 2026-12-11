# -*- coding: utf-8 -*-
"""Contenido de los módulos del curso Básico 3 (clases de los sábados), sacado de las
presentaciones de la profesora. Genera biji/danyuan/<n>/datos.js con el pinyin ya puesto."""
import json, sys
from pinyin_cuaderno import compact, nfc

def C(zh, keys=()):  # frase compacta con pinyin
    return compact(zh, keys if isinstance(keys, (tuple, list, set)) else (keys,))

def ej(zh, es, keys=()): return {"zh": C(zh, keys), "es": es}
def linea(who, zh, es): return {"who": who, "zh": C(zh), "es": es}
def palabra(zh, es, ejemplos=(), py=None, nota=None):
    d = {"zh": zh, "py": py or C(zh).split("|")[1].split(" ")[0], "es": es, "ej": [ej(*e) for e in ejemplos]}
    if nota: d["nota"] = nota
    return d

# ============================ MÓDULO 7 ============================
M7 = {
  "num": 7, "han": "你什么时候回来？", "py": "Nǐ shénme shíhou huílái?", "es": "¿Cuándo vuelves?",
  "clases": ["29 de agosto", "5 de septiembre", "12 de septiembre"],
  "falta": "Del texto 2 solo quedó la lista de palabras del 12 de septiembre; el diálogo, su gramática y los ejercicios no están en los archivos. Tampoco hay archivos del 26 de septiembre al 31 de octubre.",
  "intro": "Hablar de fechas y de planes: cuándo salimos de vacaciones, qué vamos a hacer antes y después, y cómo decir «o», «pero», «un poco» y «no te preocupes».",
  "shengci": [
    {"han": "生词（1）", "es": "texto 1, primera parte", "palabras": [
      palabra("月", "mes", [("今天几月几号？", "¿Qué fecha es hoy?"), ("我们十二月放假。", "Salimos de vacaciones en diciembre.")]),
      palabra("号", "día del mes", [("今天8月29号。", "Hoy es 29 de agosto."), ("我打算七月一号以前回来。", "Pienso volver antes del 1 de julio.")], nota="En la escritura también se usa 日 (rì); al hablar, 号."),
      palabra("中旬", "los diez días del medio del mes (del 11 al 20)", [("我大概四月中旬有空儿。", "Más o menos a mediados de abril tengo tiempo libre."), ("姐姐打算七月中旬去旅行。", "Mi hermana piensa ir de viaje a mediados de julio.")]),
      palabra("下旬", "los últimos diez días del mes", [("哥哥打算七月下旬去墨西哥。", "Mi hermano piensa ir a México a fines de julio."), ("我们八月下旬开始上课。", "Empezamos las clases a fines de agosto.")], nota="Los primeros diez días son 上旬 (shàngxún)."),
      palabra("以前", "antes", [("放假以前，我每天工作，我很累。", "Antes de las vacaciones trabajo todos los días; estoy muy cansado."), ("以前，我不会说汉语。", "Antes no sabía hablar chino.")]),
      palabra("以后", "después", [("放假以后，我可以休息。", "Después de las vacaciones puedo descansar."), ("来这儿以后，他在大学学习。", "Después de venir aquí, él estudia en la universidad.")]),
      palabra("放假", "salir de vacaciones; tener vacaciones", [("我们什么时候放假？", "¿Cuándo salimos de vacaciones?"), ("放假就可以去旅行。", "Con vacaciones ya se puede viajar.")]),
      palabra("旅行", "viajar; viaje", [("我想去中国旅行。", "Quiero ir a viajar a China."), ("你想去哪儿旅行？", "¿Adónde quieres ir de viaje?")]),
    ]},
    {"han": "生词（2）", "es": "texto 1, segunda parte", "palabras": [
      palabra("或者", "o (en frases que no son preguntas)", [("茶或者咖啡，我都喜欢。", "Té o café, me gustan los dos."), ("我打算这个月或者下个月去中国。", "Pienso ir a China este mes o el próximo.")]),
      palabra("回来", "volver (hacia donde está el que habla)", [("你什么时候回来？", "¿Cuándo vuelves?"), ("你要晚上9点以前回来。", "Tienes que volver antes de las 9 de la noche.")]),
      palabra("可是", "pero", [("我想去中国旅行，可是我不会说汉语。", "Quiero viajar a China, pero no sé hablar chino."), ("我想买一台车，可是我没有钱。", "Quiero comprar un auto, pero no tengo dinero.")]),
      palabra("有点儿", "un poco (algo que no gusta)", [("妈妈有点儿担心。", "Mamá está un poco preocupada."), ("今天有点儿冷。", "Hoy hace un poco de frío.")]),
      palabra("担心", "preocuparse; preocupado", [("我有点儿担心。", "Estoy un poco preocupado."), ("不用担心。", "No hace falta preocuparse.")]),
      palabra("别", "no (para pedir que alguien no haga algo)", [("别担心。", "No te preocupes."), ("别想太多。", "No le des tantas vueltas.")]),
      palabra("帮助", "ayudar; ayuda", [("请帮助我。", "Ayúdame, por favor."), ("他给我很多帮助。", "Él me ayuda mucho.")]),
    ]},
    {"han": "课文二 · 生词", "es": "texto 2 (solo la lista; falta el diálogo)", "palabras": [
      palabra("找", "buscar", [("你找谁？", "¿A quién buscas?"), ("帮我找一找吧！", "¡Ayúdame a buscar!")]),
      palabra("每", "cada", [("每个人", "cada persona"), ("我每天学习汉语。", "Estudio chino todos los días."), ("你每一次都迟到！", "¡Llegas tarde todas las veces!")]),
      palabra("戴", "ponerse, llevar (accesorios: lentes, gorro, mascarilla)", [("你看！那只狗戴眼镜！", "¡Mira! ¡Ese perro lleva lentes!"), ("我喜欢戴帽子。", "Me gusta usar gorro.")], nota="La ropa y los zapatos se «ponen» con 穿 (chuān): 穿衣服, 穿牛仔裤, 穿鞋子."),
      palabra("眼镜", "lentes, anteojos", [("以前去商店要戴口罩。", "Antes, para ir a la tienda había que usar mascarilla.")]),
      palabra("牛仔裤", "jeans", [("穿牛仔裤", "ponerse jeans")]),
      palabra("头发", "pelo (de la cabeza)", [("她以前是长头发。", "Antes ella tenía el pelo largo.")]),
      palabra("长", "largo", [], py="cháng", nota="Con otra lectura, zhǎng, significa crecer."),
      palabra("瘦", "delgado; flaco", []),
      palabra("高", "alto", []),
      palabra("刚", "recién; hace un momento", [("我刚吃了一个包子。", "Recién me comí un baozi.")]),
      palabra("再", "otra vez; de nuevo", [("我很想再一次去。", "Tengo muchas ganas de ir otra vez.")]),
      palabra("一会儿", "un ratito", []),
    ]},
  ],
  "yufa": [
    {"h": "Las fechas: 月 y 号", "py": "yuè · hào", "why": "Los meses son número + 月 (一月 enero … 十二月 diciembre) y el día es número + 号. El orden siempre es mes y después día. Para preguntar: 几月几号.",
     "casos": [ej("今天几月几号？", "¿Qué fecha es hoy?", ("月", "号")), ej("今天八月二十九号。", "Hoy es 29 de agosto.", ("月", "号")), ej("我打算七月一号以前回来。", "Pienso volver antes del 1 de julio.", ("月", "号"))]},
    {"h": "Partes del mes: 上旬, 中旬, 下旬", "py": "shàngxún · zhōngxún · xiàxún", "why": "Cada mes se parte en tres: los primeros diez días (上旬), los del medio (中旬) y los últimos (下旬). Sirven para hablar de planes sin dar el día exacto.",
     "casos": [ej("胡安四月下旬放假。", "Juan sale de vacaciones a fines de abril.", "下旬"), ej("五月中旬或者下旬去。", "Va a mediados o a fines de mayo.", ("中旬", "下旬")), ej("我们八月下旬开始上课。", "Empezamos las clases a fines de agosto.", "下旬")]},
    {"h": "以前 y 以后: antes y después", "py": "yǐqián · yǐhòu", "why": "Van <em>después</em> de la hora, del momento o de la acción, al revés que en español: 吃饭以前 = antes de comer. Solos al principio de la frase significan «antes (en el pasado)» y «después (en el futuro)».",
     "casos": [ej("我们十点以前见面。", "Nos vemos antes de las diez.", "以前"), ej("吃饭以前我们要洗手。", "Antes de comer hay que lavarse las manos.", "以前"), ej("睡觉以前我们要刷牙。", "Antes de dormir hay que lavarse los dientes.", "以前"), ej("上课以后我们出去玩儿。", "Después de clase salimos a pasear.", "以后"), ej("来这儿以前，他在北京工作。", "Antes de venir aquí, él trabajaba en Pekín.", "以前"), ej("以后，我想去北京工作。", "Más adelante quiero ir a trabajar a Pekín.", "以后"), ej("两天以后", "dentro de dos días", "以后"), ej("一个星期以前", "hace una semana", "以前")]},
    {"h": "或者 y 还是: dos formas de decir «o»", "py": "huòzhě · háishi", "why": "还是 se usa en preguntas (elige una); 或者 en frases afirmativas o negativas (da lo mismo cuál).",
     "casos": [ej("你想喝茶还是咖啡？", "¿Quieres té o café?", "还是"), ej("我们今天还是明天去？", "¿Vamos hoy o mañana?", "还是"), ej("茶或者咖啡，我都喜欢。", "Té o café, me gustan los dos.", "或者"), ej("今天或者明天去我都可以。", "Hoy o mañana, puedo ir cualquiera de los dos.", "或者"), ej("我弟弟五月中旬或者下旬放假。", "Mi hermano sale de vacaciones a mediados o a fines de mayo.", "或者")]},
    {"h": "Verbos de dirección: V + 来 / 去", "py": "lái · qù", "why": "来 es hacia donde está el que habla; 去 es alejándose del que habla. Se pegan a 进 (entrar), 出 (salir), 上 (subir), 下 (bajar), 过 (pasar) y 回 (volver): 进来 entra (hacia mí), 进去 entra (hacia allá).",
     "casos": [ej("你几点回来？", "¿A qué hora vuelves (aquí)?", "回来"), ej("我三点回去。", "Vuelvo (allá) a las tres.", "回去"), ej("请进来。", "Pasa (entra hacia aquí).", "进来"), ej("他出去了。", "Él salió.", "出去"), ej("你上来吧。", "Sube (hacia donde estoy).", "上来"), ej("我们过去看看。", "Vamos para allá a mirar.", "过去")]},
    {"h": "有点儿, 一点儿 y 一下", "py": "yǒudiǎnr · yìdiǎnr · yíxià", "why": "有点儿 va antes de un adjetivo o verbo y suena a queja (un poco frío, un poco caro). 一点儿 va después del verbo con un sustantivo (un poco de arroz) o después de un adjetivo para comparar (un poco más barato). 一下 va después del verbo y lo hace breve o suave (echa un vistazo, espera un momento).",
     "casos": [ej("今天有点儿冷。", "Hoy hace un poco de frío.", "有点儿"), ej("我有点儿不喜欢他。", "Él no me cae muy bien.", "有点儿"), ej("我会说一点儿汉语。", "Sé hablar un poco de chino.", "一点儿"), ej("我要一点儿米饭。", "Quiero un poco de arroz.", "一点儿"), ej("小一点儿、便宜一点儿。", "Un poco más chico, un poco más barato.", "一点儿"), ej("我们看一下地图。", "Miremos un momento el mapa.", "一下"), ej("请等一下。", "Espera un momento, por favor.", "一下")]},
    {"h": "别: pedir que no se haga algo", "py": "bié", "why": "别 + verbo es «no…» como orden o consejo. Es más directo que 不要.",
     "casos": [ej("你别担心。", "No te preocupes.", "别"), ej("别说话。", "No hables.", "别"), ej("别想太多。", "No le des tantas vueltas.", "别")]},
    {"h": "什么 + sustantivo: preguntar «qué» con detalle", "py": "shénme", "why": "什么 solo pregunta «qué»; con un sustantivo después pregunta «qué tipo de»: 什么茶 = qué té.",
     "casos": [ej("你叫什么名字？", "¿Cómo te llamas?", "什么"), ej("你喜欢什么茶？", "¿Qué té te gusta?", "什么"), ej("放假以后你打算干什么？", "¿Qué piensas hacer después de las vacaciones?", "什么")]},
  ],
  "kewen": [
    {"han": "课文一", "es": "texto 1 · Juan planea su viaje", "lineas": [
      linea("丁汉生", "你们什么时候放假？", "¿Cuándo salen de vacaciones?"),
      linea("胡安", "四月下旬。", "A fines de abril."),
      linea("丁汉生", "放假以后你打算干什么？", "¿Qué piensas hacer después de las vacaciones?"),
      linea("胡安", "我想去中国旅行。", "Quiero ir a viajar a China."),
      linea("丁汉生", "要去很多地方吧？", "Vas a ir a muchos lugares, ¿no?"),
      linea("胡安", "是啊，北京、上海、四川、云南……", "Sí: Pekín, Shanghái, Sichuan, Yunnan…"),
      linea("丁汉生", "什么时候去？", "¿Cuándo vas?"),
      linea("胡安", "五月中旬或者下旬。", "A mediados o a fines de mayo."),
      linea("丁汉生", "什么时候回来？", "¿Cuándo vuelves?"),
      linea("胡安", "我打算七月一号以前回来。", "Pienso volver antes del 1 de julio."),
      linea("丁汉生", "你一个人去吗？", "¿Vas solo?"),
      linea("胡安", "不，跟我的女朋友一起去，可是，我们的汉语不太好，我有点儿担心。", "No, voy con mi novia; pero nuestro chino no es muy bueno y estoy un poco preocupado."),
      linea("丁汉生", "你别担心，我在北京、上海、四川都有朋友，可以请他们帮助你。", "No te preocupes: tengo amigos en Pekín, Shanghái y Sichuan; puedo pedirles que te ayuden."),
    ]},
    {"han": "常用句", "es": "frases de la clase", "lineas": [
      linea("老师", "大家好！今天怎么样？", "¡Hola a todos! ¿Qué tal?"),
      linea("老师", "我们现在上课。", "Empezamos la clase."),
      linea("老师", "我们休息一下。", "Descansamos un momento."),
      linea("老师", "我们下课。", "Terminamos la clase."),
      linea("老师", "有问题吗？", "¿Hay preguntas?"),
      linea("学生", "老师，我有一个问题。", "Profe, tengo una pregunta."),
      linea("大家", "我们一起加油！", "¡Vamos con todo!"),
    ]},
  ],
  "preguntas": [
    {"q": "你喜欢这只狗 ___ 那只狗？", "o": [["还是", "háishi"], ["或者", "huòzhě"]], "ok": 0, "fb": "Es una pregunta en la que hay que elegir: 还是."},
    {"q": "星期一 ___ 星期二，我都没有空儿。", "o": [["还是", "háishi"], ["或者", "huòzhě"]], "ok": 1, "fb": "No es pregunta, y 都 dice que da lo mismo cuál: 或者."},
    {"q": "我们可以坐汽车 ___ 坐火车。", "o": [["还是", "háishi"], ["或者", "huòzhě"]], "ok": 1, "fb": "Afirmación con dos opciones posibles: 或者."},
    {"q": "你是高中生 ___ 大学生？", "o": [["还是", "háishi"], ["或者", "huòzhě"]], "ok": 0, "fb": "Pregunta para elegir una: 还是."},
    {"q": "这件衬衫 ___ 贵，我不想买。", "o": [["有点儿", "yǒudiǎnr"], ["一点儿", "yìdiǎnr"], ["一下", "yíxià"]], "ok": 0, "fb": "Antes de un adjetivo y con tono de queja («un poco caro»): 有点儿."},
    {"q": "我会说 ___ 汉语。", "o": [["有点儿", "yǒudiǎnr"], ["一点儿", "yìdiǎnr"], ["一下", "yíxià"]], "ok": 1, "fb": "Verbo + 一点儿 + sustantivo: una cantidad pequeña de algo."},
    {"q": "请等 ___，老师还没来。", "o": [["有点儿", "yǒudiǎnr"], ["一点儿", "yìdiǎnr"], ["一下", "yíxià"]], "ok": 2, "fb": "Verbo + 一下: hacer algo un momento."},
    {"q": "这条裤子 ___ 大，有没有小 ___ 的？", "o": [["有点儿 … 一点儿", "yǒudiǎnr … yìdiǎnr"], ["一点儿 … 有点儿", "yìdiǎnr … yǒudiǎnr"], ["一下 … 一下", "yíxià … yíxià"]], "ok": 0, "fb": "Primero la queja (有点儿大) y después la comparación (小一点儿)."},
    {"q": "我们休息 ___ 吧。", "o": [["有点儿", "yǒudiǎnr"], ["一点儿", "yìdiǎnr"], ["一下", "yíxià"]], "ok": 2, "fb": "休息一下: descansar un momento."},
    {"q": "«Antes de dormir hay que lavarse los dientes» es…", "o": [["睡觉以前我们要刷牙。", "shuìjiào yǐqián wǒmen yào shuāyá"], ["以前睡觉我们要刷牙。", "yǐqián shuìjiào wǒmen yào shuāyá"]], "ok": 0, "fb": "以前 va después de la acción: 睡觉以前."},
    {"q": "Tu amigo está en la casa y tú afuera. Él te dice «entra»:", "o": [["进来", "jìnlái"], ["进去", "jìnqù"]], "ok": 0, "fb": "Entrar hacia donde está el que habla: 进来."},
  ],
}

# ============================ MÓDULO 9 ============================
M9 = {
  "num": 9, "han": "我以前养过鸟儿", "py": "Wǒ yǐqián yǎngguo niǎor", "es": "Antes tuve pájaros",
  "clases": ["7 de noviembre", "14 de noviembre"],
  "falta": "Del texto 2 solo están las palabras nuevas de la clase del 14 de noviembre; el diálogo no está en los archivos. El 21 de noviembre fueron las presentaciones «una foto, una experiencia».",
  "intro": "Contar experiencias del pasado con 过, decir que algo cambió con 了, comparar antes y ahora, y hablar de mascotas.",
  "shengci": [
    {"han": "课文一 · 生词", "es": "texto 1", "palabras": [
      palabra("养", "criar (animales); cultivar (plantas); tener (mascota)", [("我家养花儿。", "En mi casa cultivamos flores."), ("爸爸喜欢养鸟。", "A papá le gusta tener pájaros."), ("妈妈不让我养猫。", "Mamá no me deja tener gato.")]),
      palabra("老人家", "señor, señora (respetuoso, para abuelitos)", [("老人家，您好吗？", "Señor, ¿cómo está usted?"), ("老人家，您需要帮助吗？", "Señora, ¿necesita ayuda?")]),
      palabra("动物", "animal", [("我很喜欢小动物。", "Me gustan mucho los animalitos."), ("猫和狗都是动物。", "Los gatos y los perros son animales.")]),
      palabra("只", "clasificador de animales (perro, gato, pájaro)", [("这只小狗很可爱！", "¡Este perrito es muy lindo!"), ("我家有两只狗。", "En mi casa hay dos perros.")], py="zhī", nota="Los peces se cuentan con 条 (tiáo): 一条鱼."),
      palabra("过", "partícula de experiencia: haber hecho algo alguna vez", [("我去过中国。", "He ido a China."), ("哥哥养过狗。", "Mi hermano ha tenido perro."), ("我没有养过猫。", "Nunca he tenido gato.")], py="guo"),
      palabra("但是", "pero", [("我喜欢吃中国菜，但是我不会做菜。", "Me gusta la comida china, pero no sé cocinar."), ("弟弟想养小鸟，但是妈妈不让他养。", "Mi hermano quiere tener un pajarito, pero mamá no lo deja.")]),
      palabra("听说", "dicen que; oí que", [("我听说他下个月要出国。", "Oí que el próximo mes se va al extranjero."), ("听说这道菜非常好吃。", "Dicen que este plato es muy rico.")]),
      palabra("有的", "algunos", [("有的人看书，有的人听音乐。", "Algunos leen, otros escuchan música."), ("有的人同意，有的人不同意。", "Algunos están de acuerdo y otros no.")]),
      palabra("麻烦", "molesto, problemático; molestar", [("养小动物很麻烦。", "Tener mascotas da mucho trabajo."), ("麻烦你帮我一下。", "¿Me ayudas un momento? (disculpa la molestia)")]),
      palabra("时间", "tiempo", [("你学汉语多长时间了？", "¿Cuánto tiempo llevas estudiando chino?"), ("对不起，我明天没有时间。", "Perdón, mañana no tengo tiempo.")]),
      palabra("自己", "uno mismo", [("我自己骑自行车到市中心。", "Voy yo mismo en bicicleta al centro."), ("我介绍一下我自己。", "Me presento."), ("妹妹能自己吃饭。", "Mi hermanita puede comer sola.")]),
    ]},
    {"han": "课文二 · 生词", "es": "texto 2 (solo la lista; falta el diálogo)", "palabras": [
      palabra("办", "hacer (un trámite), gestionar", [("妈妈出门办事。", "Mamá salió a hacer un trámite."), ("办公室", "oficina")]),
      palabra("熟悉", "conocer bien, estar familiarizado con (对…很熟悉)", [("我对中国非常熟悉。", "Conozco muy bien China."), ("妈妈对古典音乐很熟悉。", "Mamá conoce muy bien la música clásica."), ("我们不熟悉这个地方。", "No conocemos este lugar."), ("你对什么很熟悉？", "¿Qué es lo que conoces bien?")]),
      palabra("些", "algunos; unos cuantos (clasificador de plural)", [("这些花儿真漂亮。", "Estas flores son preciosas."), ("你想买哪些衣服？", "¿Qué ropa quieres comprar?"), ("你去过哪些地方？", "¿Qué lugares has visitado?")]),
      palabra("登", "subir, escalar (una montaña); abordar", [("我喜欢登山。", "Me gusta subir cerros."), ("再五分钟就要登机。", "En cinco minutos más abordamos."), ("不到长城非好汉。", "Quien no llega a la Gran Muralla no es un valiente (dicho).")]),
    ]},
  ],
  "yufa": [
    {"h": "Verbo + 过: experiencias", "py": "guo", "why": "过 después del verbo dice que algo pasó alguna vez en la vida (he ido, he comido). Se niega con 没(有) y la partícula se queda: 没养过. Para preguntar: V过…吗, V没V过, o V过…没有.",
     "casos": [ej("他来过我家。", "Él ha venido a mi casa.", "过"), ej("哥哥没学过汉语。", "Mi hermano nunca ha estudiado chino.", ("没", "过")), ej("你吃过什么中国菜？", "¿Qué comida china has probado?", "过"), ej("你去没去过中国？", "¿Has ido a China?", ("去没去过",)), ej("你看过这部电影没有？", "¿Has visto esta película?", ("过", "没有")), ej("你养过什么动物？", "¿Qué animales has tenido?", "过")]},
    {"h": "了 al final: algo cambió", "py": "le", "why": "了 al final de la frase marca una situación nueva: ya llegó, ya se durmió, ahora también tengo perro. No es solo «pasado».",
     "casos": [ej("爸爸回来了。", "Papá ya volvió.", "了"), ej("我要回家了。", "Ya me voy a casa.", "了"), ej("我现在很忙，没有时间看电视了。", "Ahora estoy ocupado; ya no tengo tiempo de ver tele.", "了"), ej("春天来了。", "Llegó la primavera.", "了"), ej("要下雨了。", "Va a llover.", "了"), ej("我也养狗了。", "Yo también tengo perro ahora.", "了")]},
    {"h": "了 y 过: ¿cuál va?", "py": "le · guo", "why": "了 cuenta un hecho concreto que pasó (ayer comí un pastel); 过 cuenta una experiencia (alguna vez he comido ese pastel). Compáralos en pares.",
     "casos": [ej("爸爸回来了。", "Papá volvió.", "了"), ej("爸爸回来过。", "Papá ha vuelto alguna vez.", "过"), ej("他去了北京。", "Él fue a Pekín.", "了"), ej("他去过北京。", "Él ha estado en Pekín.", "过"), ej("我昨天吃了一块蛋糕。", "Ayer me comí un pastel.", "了"), ej("我昨天吃过这块蛋糕。", "Ayer probé este pastel.", "过"), ej("他们唱了一首歌。", "Cantaron una canción.", "了"), ej("他们唱过这首歌。", "Han cantado esa canción.", "过")]},
    {"h": "以前…现在…: antes y ahora", "py": "yǐqián … xiànzài …", "why": "Para comparar cómo era algo antes con cómo es ahora. En la segunda mitad suele ir 了, porque hay un cambio.",
     "casos": [ej("我以前喜欢吃面包，现在不喜欢吃了。", "Antes me gustaba el pan; ahora ya no.", ("以前", "现在")), ej("她以前是长头发，现在剪短了。", "Antes tenía el pelo largo; ahora se lo cortó.", ("以前", "现在")), ej("以前不行，现在可以了。", "Antes no se podía; ahora sí.", ("以前", "现在"))]},
    {"h": "有的…有的…: unos… otros…", "py": "yǒude … yǒude …", "why": "Se repite 有的 para repartir un grupo: algunos hacen una cosa, otros otra. Para el último grupo se puede decir 还有的.",
     "casos": [ej("有的人往右拐，有的人往左拐。", "Unos doblan a la derecha, otros a la izquierda.", "有的"), ej("有的人喜欢养狗，有的人喜欢养猫，还有的人喜欢养鱼。", "A unos les gusta tener perros, a otros gatos, y a otros peces.", ("有的", "还有"))]},
    {"h": "听说: «oí que», «dicen que»", "py": "tīngshuō", "why": "Va al principio, con o sin 我. Para preguntar a quién se lo oíste: 你听谁说…?",
     "casos": [ej("听说在中国城市里不能养狗，是吗？", "Oí que en las ciudades chinas no se puede tener perro, ¿es así?", "听说"), ej("我听说你会说日语，是吗？", "Oí que hablas japonés, ¿cierto?", "听说"), ej("你听谁说我会说日语？", "¿Quién te dijo que hablo japonés?", ("听", "说"))]},
  ],
  "kewen": [
    {"han": "课文一", "es": "texto 1 · un abuelito y su perrito", "lineas": [
      linea("胡安", "老人家，这只小狗真可爱。", "Señor, este perrito es muy lindo."),
      linea("老人", "是啊。我以前养过花儿，养过鸟儿，但是不喜欢养狗。来这儿以后，这儿的人都喜欢养狗，我也养狗了。", "Sí. Antes tuve flores y pájaros, pero no me gustaba tener perro. Desde que llegué aquí, como a todos les gustan los perros, yo también tengo uno."),
      linea("胡安", "听说在中国城市里不能养狗，是吗？", "Oí que en las ciudades de China no se puede tener perro, ¿es cierto?"),
      linea("老人", "以前不行，现在可以了。有的人喜欢养狗，有的人喜欢养猫，有的人喜欢养鸟儿，还有的人喜欢养鱼……你也喜欢养小动物？", "Antes no; ahora sí. A unos les gusta tener perro, a otros gato, a otros pájaros, y a otros peces… ¿A ti también te gustan las mascotas?"),
      linea("胡安", "我喜欢小动物，但是不养小动物。", "Me gustan los animalitos, pero no tengo."),
      linea("老人", "为什么？是不是太麻烦？", "¿Por qué? ¿Es mucho trabajo?"),
      linea("胡安", "不是。因为我没有时间，也没有钱。我只能养我自己。", "No. Es que no tengo tiempo ni dinero. Solo puedo mantenerme a mí mismo."),
    ]},
    {"han": "一张照片，一次经历", "es": "ejemplos para la presentación del 21 de noviembre", "lineas": [
      linea("例子一", "我家养过不少小动物。现在养两只猫和两只狗。它们非常可爱。它们都十多岁。以前我很担心它们老，但是现在它们特别好，每天开心。所以我不担心了。", "En mi casa hemos tenido hartos animalitos. Ahora tenemos dos gatos y dos perros. Son muy lindos y todos tienen más de diez años. Antes me preocupaba que envejecieran, pero ahora están muy bien y felices cada día. Así que ya no me preocupo."),
      linea("例子二", "我以前去过上海。上海有很多漂亮的地方。我去了外滩、豫园、迪士尼。我最喜欢外滩和迪士尼。在上海和朋友一起吃了很多好吃的东西。我以前很担心中国太远、太不一样了，但是去了以后我很想再一次去。", "He estado en Shanghái. Tiene muchos lugares bonitos: fui al Bund, al jardín Yu y a Disney; el Bund y Disney fueron mis favoritos. Comí muchas cosas ricas con amigos. Antes me preocupaba que China fuera muy lejos y muy distinta, pero después de ir tengo muchas ganas de volver."),
    ]},
  ],
  "preguntas": [
    {"q": "«He ido a China» es…", "o": [["我去过中国。", "wǒ qùguo Zhōngguó"], ["我去了中国。", "wǒ qù le Zhōngguó"]], "ok": 0, "fb": "Experiencia de vida: 过. Con 了 sería «fui a China» (un hecho concreto)."},
    {"q": "«Nunca he tenido gato» es…", "o": [["我不养过猫。", "wǒ bù yǎngguo māo"], ["我没养过猫。", "wǒ méi yǎngguo māo"]], "ok": 1, "fb": "过 se niega con 没, y 过 no se quita."},
    {"q": "«Ya llegó la primavera»:", "o": [["春天来了。", "chūntiān lái le"], ["春天来过。", "chūntiān láiguo"]], "ok": 0, "fb": "Es una situación nueva: 了."},
    {"q": "Preguntar «¿has visto esta película?» con V没V过:", "o": [["你看没看过这部电影？", "nǐ kàn méi kànguo zhè bù diànyǐng"], ["你没看过这部电影吗？", "nǐ méi kànguo zhè bù diànyǐng ma"]], "ok": 0, "fb": "La forma V没V过 repite el verbo: 看没看过."},
    {"q": "«Conozco muy bien Shanghái»:", "o": [["我对上海很熟悉。", "wǒ duì Shànghǎi hěn shúxī"], ["我很熟悉对上海。", "wǒ hěn shúxī duì Shànghǎi"]], "ok": 0, "fb": "La estructura es 对 + lugar/cosa + 很熟悉."},
    {"q": "Para contar peces se usa…", "o": [["只", "zhī"], ["条", "tiáo"]], "ok": 1, "fb": "Los peces (y las cosas largas) van con 条; perros, gatos y pájaros con 只."},
    {"q": "«Antes no sabía chino; ahora un poco»:", "o": [["我以前不会汉语，现在会一点儿了。", "wǒ yǐqián bú huì Hànyǔ, xiànzài huì yìdiǎnr le"], ["我现在不会汉语，以前会一点儿了。", "wǒ xiànzài bú huì Hànyǔ, yǐqián huì yìdiǎnr le"]], "ok": 0, "fb": "以前… 现在… + 了 para el cambio."},
  ],
}

# ============================ MÓDULO 10 ============================
CUERPO = [("头", "cabeza"), ("头发", "pelo"), ("眼睛", "ojos"), ("眉毛", "cejas"), ("睫毛", "pestañas"), ("耳朵", "orejas"), ("鼻子", "nariz"), ("牙", "dientes"), ("舌头", "lengua"), ("嗓子", "garganta"),
          ("脖子", "cuello"), ("肩膀", "hombros"), ("胳膊", "brazo"), ("肘", "codo"), ("手", "mano"), ("背", "espalda"), ("腰", "cintura"), ("肚子", "barriga, estómago"), ("屁股", "trasero"), ("腿", "pierna"), ("膝盖", "rodilla"), ("脚", "pie")]
M10 = {
  "num": 10, "han": "她去医院了", "py": "Tā qù yīyuàn le", "es": "Ella fue al hospital",
  "clases": ["28 de noviembre", "5 de diciembre"],
  "falta": "",
  "intro": "Suponer dónde está alguien (可能 / 肯定), decir qué está pasando ahora (正在), qué ya pasó y qué todavía no (已经 / 还没), y contar que uno está enfermo.",
  "shengci": [
    {"han": "课文一 · 生词", "es": "texto 1", "palabras": [
      palabra("大家", "todos", [("大家好！", "¡Hola a todos!"), ("大家都在教室。", "Todos están en la sala.")]),
      palabra("住", "vivir (en un lugar)", [("你住在哪儿？", "¿Dónde vives?"), ("她住学生宿舍。", "Ella vive en la residencia de estudiantes.")]),
      palabra("宿舍", "residencia, dormitorio de estudiantes", [("她住学生宿舍。", "Ella vive en la residencia.")]),
      palabra("餐厅", "comedor; restaurante", [("每天在学校餐厅吃早饭。", "Desayuna todos los días en el comedor de la escuela.")], nota="El casino de una escuela también se llama 食堂 (shítáng)."),
      palabra("起床", "levantarse", [("她肯定已经起床了。", "Seguro que ya se levantó.")]),
      palabra("睡觉", "dormir", [("大概还在睡觉呢。", "Seguramente todavía está durmiendo.")]),
      palabra("可能", "posiblemente; quizás (cuando no estás seguro)", [("他可能在餐厅。", "Puede que esté en el comedor."), ("他今天没有去学校，可能病了。", "Hoy no fue a la escuela; quizás está enfermo.")]),
      palabra("肯定", "seguro que (cuando hay certeza)", [("明天肯定下雨。", "Mañana seguro llueve."), ("太晚了！爸爸肯定在睡觉。", "¡Es tardísimo! Papá seguro está durmiendo.")]),
      palabra("已经", "ya", [("我已经知道了。", "Ya lo sé."), ("他可能已经吃饭了。", "Puede que ya haya comido.")]),
      palabra("还", "todavía; aún", [("她还没告诉你吗？", "¿Todavía no te lo ha dicho?"), ("你还想买什么？", "¿Qué más quieres comprar?")], py="hái"),
      palabra("正在", "estar (haciendo algo ahora)", [("他正在工作。", "Está trabajando."), ("妈妈正在上厕所。", "Mamá está en el baño.")]),
      palabra("没", "no (para 还没 y para 过)", [("她还没告诉我。", "Todavía no me lo ha dicho."), ("我还没有去过中国。", "Todavía no he ido a China.")]),
      palabra("舒服", "cómodo; sentirse bien", [("这个沙发真舒服。", "Este sofá es muy cómodo."), ("我有点儿不舒服。", "No me siento muy bien.")]),
      palabra("病", "enfermedad; enfermarse", [("她病了。", "Se enfermó."), ("我的病好了。", "Ya me mejoré.")]),
      palabra("错", "equivocado; mal", [("对不起，我错了。", "Perdón, me equivoqué."), ("我们说错了。", "Lo dijimos mal."), ("不错！", "¡Nada mal!")]),
    ]},
    {"han": "课文二 · 生词", "es": "texto 2", "palabras": [
      palabra("医生", "médico", [("这是一位医生。他在哪儿工作？", "Este es un médico. ¿Dónde trabaja?")]),
      palabra("医院", "hospital", [("我今天不舒服，得去医院看病。", "Hoy no me siento bien; tengo que ir al hospital.")]),
      palabra("疼", "doler", [("医生，我肚子疼。", "Doctor, me duele la barriga.")]),
      palabra("肚子", "barriga, estómago", [("我肚子疼。", "Me duele el estómago.")]),
      palabra("片", "rebanada, lámina (clasificador)", [("几片面包", "unas rebanadas de pan"), ("生鱼片", "pescado crudo en láminas (sashimi)")], py="piàn"),
      palabra("面包", "pan", [("你一般早饭吃几块面包？", "¿Cuántos panes comes normalmente al desayuno?")]),
      palabra("新鲜", "fresco", [("很新鲜的鱼", "pescado muy fresco"), ("可能生鱼片不太新鲜。", "Puede que el pescado crudo no estuviera muy fresco.")]),
      palabra("干净", "limpio", [("那边的厕所很干净。", "El baño de allá está muy limpio."), ("你是不是吃了不干净的东西？", "¿Comiste algo que no estaba limpio?")], nota="Lo contrario: 脏 (zāng) sucio, 乱 (luàn) desordenado."),
      palabra("厕所", "baño", [("对不起，厕所在哪儿？", "Perdón, ¿dónde está el baño?")], nota="Más suaves: 卫生间 (wèishēngjiān) y 洗手间 (xǐshǒujiān)."),
      palabra("请客", "invitar (pagar por los demás)", [("今天晚上我请客！", "¡Esta noche invito yo!"), ("明天是我生日，你请客吧。", "Mañana es mi cumpleaños; invita tú.")]),
      palabra("不过", "pero (más suave que 但是)", [("我想去中国，不过我没有钱。", "Quiero ir a China, pero no tengo dinero."), ("弟弟想出去玩儿，不过他得写作业。", "Mi hermano quiere salir a jugar, pero tiene que hacer las tareas.")]),
      palabra("着急", "tener prisa; estar preocupado, ansioso", [("别着急！", "¡Tranquilo!"), ("爸爸还没回家，妈妈很着急。", "Papá todavía no llega y mamá está preocupada.")]),
      palabra("完", "terminar (después de un verbo: V完)", [("我们说完了。", "Terminamos de hablar."), ("你看完了吗？", "¿Terminaste de leerlo?")]),
      palabra("药", "medicina, remedio", [("吃药", "tomar remedios"), ("你得吃药。", "Tienes que tomar remedios.")]),
      palabra("得", "tener que", [("我今天不舒服，得去医院看病。", "Hoy no me siento bien; tengo que ir al médico.")], py="děi", nota="Es el mismo carácter de 觉得 (de), pero aquí se lee děi."),
    ]},
    {"han": "身体", "es": "partes del cuerpo (para decir qué te duele: X 疼)", "palabras": [palabra(zh, es, []) for zh, es in CUERPO]},
  ],
  "yufa": [
    {"h": "可能 y 肯定: suponer", "py": "kěnéng · kěndìng", "why": "Los dos van antes del verbo. 可能 cuando no estás seguro («puede que»); 肯定 cuando lo das por hecho («seguro que»).",
     "casos": [ej("他可能在餐厅。", "Puede que esté en el comedor.", "可能"), ej("我今天很忙，可能没时间陪你去吃饭。", "Hoy estoy muy ocupado; puede que no tenga tiempo de acompañarte a comer.", "可能"), ej("这不可能！", "¡Eso es imposible!", "可能"), ej("你肯定喜欢。", "Seguro que te gusta.", "肯定"), ej("他没有去学校，肯定病了。", "No fue a la escuela: seguro que está enfermo.", "肯定")]},
    {"h": "正在 + verbo: ahora mismo", "py": "zhèngzài", "why": "Marca una acción que está ocurriendo en este momento. También sirve 在 solo (他在睡觉) y 呢 al final (还在睡觉呢).",
     "casos": [ej("他正在工作。", "Está trabajando.", "正在"), ej("医生正在忙。", "El médico está ocupado ahora.", "正在"), ej("现在她可能正在吃早饭。", "Ahora puede que esté desayunando.", "正在"), ej("他们正在做什么？", "¿Qué están haciendo?", "正在")]},
    {"h": "已经…了 y 还没…: ya y todavía no", "py": "yǐjīng … le · hái méi …", "why": "已经 va con 了 al final («ya»). Lo contrario es 还没(有) + verbo («todavía no»), sin 了.",
     "casos": [ej("他肯定已经起床了。", "Seguro que ya se levantó.", ("已经", "了")), ej("我已经知道了。", "Ya lo sé.", ("已经", "了")), ej("王英还没来。", "Wang Ying todavía no llega.", ("还", "没")), ej("我还没说完呢。", "Todavía no termino de hablar.", ("还", "没")), ej("我还没有去过中国。", "Todavía no he ido a China.", ("还", "没有"))]},
    {"h": "Verbo + 了: lo que pasó", "py": "le", "why": "了 justo después del verbo, con un objeto con cantidad, cuenta lo que se hizo: comí unas rebanadas, tomé un vaso.",
     "casos": [ej("今天早上吃了什么？", "¿Qué comiste esta mañana?", "了"), ej("吃了几片面包，喝了一杯牛奶。", "Comí unas rebanadas de pan y tomé un vaso de leche.", "了"), ej("我吃了很多生鱼片。", "Comí mucho pescado crudo.", "了"), ej("王英去医院了。", "Wang Ying fue al hospital.", "了")]},
    {"h": "Verbo + 完: terminar de", "py": "wán", "why": "完 pegado al verbo dice que la acción se completó. Se niega con 没: 没说完.",
     "casos": [ej("我们的课上完了。", "Se terminó la clase.", "完"), ej("你看完了吗？", "¿Terminaste de leer?", "完"), ej("别着急，我还没说完呢。", "Tranquilo, todavía no termino de hablar.", "完")]},
    {"h": "得: tener que", "py": "děi", "why": "得 (děi) antes del verbo es obligación. Para seguir una lista de obligaciones: 还得.",
     "casos": [ej("你得吃药，还得休息。", "Tienes que tomar remedios y además descansar.", ("得", "还")), ej("我得去医院看病。", "Tengo que ir al médico.", "得"), ej("他得写作业。", "Tiene que hacer las tareas.", "得")]},
    {"h": "¿Qué le pasa? 怎么了 y X疼", "py": "zěnme le · téng", "why": "怎么了 pregunta qué pasa o qué le pasa a alguien. Para el dolor: parte del cuerpo + 疼, sin verbo «tener».",
     "casos": [ej("她怎么了？", "¿Qué le pasa?", "怎么了"), ej("王英怎么啦？", "¿Qué le pasó a Wang Ying?", "怎么啦"), ej("我肚子疼。", "Me duele la barriga.", "疼"), ej("我头疼。", "Me duele la cabeza.", "疼")]},
  ],
  "kewen": [
    {"han": "课文一", "es": "texto 1 · ¿dónde está Wang Ying?", "lineas": [
      linea("老师", "大家都来了吗？", "¿Llegaron todos?"),
      linea("塞萨尔", "王英还没来，别的同学都来了。", "Wang Ying todavía no; los demás compañeros sí."),
      linea("老师", "王英怎么啦？", "¿Qué le pasó a Wang Ying?"),
      linea("塞萨尔", "不知道。", "No sé."),
      linea("里奇", "她住学生宿舍，每天在学校餐厅吃早饭。", "Vive en la residencia y desayuna todos los días en el comedor de la escuela."),
      linea("田中", "我想，现在她可能正在吃早饭。", "Creo que ahora puede que esté desayunando."),
      linea("金容南", "大概还在睡觉呢。", "Seguramente todavía está durmiendo."),
      linea("里奇", "不可能，她肯定已经起床了。", "Imposible: seguro que ya se levantó."),
      linea("张园园", "你们都错了。王英去医院了。", "Están todos equivocados. Wang Ying fue al hospital."),
      linea("老师", "怎么，她病了吗？", "¿Cómo? ¿Está enferma?"),
      linea("张园园", "有点儿不舒服。", "No se siente muy bien."),
    ]},
    {"han": "课文二", "es": "texto 2 · en el hospital", "lineas": [
      linea("王英", "医生，我肚子疼。", "Doctor, me duele la barriga."),
      linea("医生", "你是不是吃了不干净的东西？", "¿Comiste algo que no estaba limpio?"),
      linea("王英", "没有啊。", "No…"),
      linea("医生", "今天早上吃了什么？", "¿Qué comiste esta mañana?"),
      linea("王英", "吃了几片面包，喝了一杯牛奶。不过，昨天晚上朋友请客，我们去了学校附近的一个饭店，我吃了很多生鱼片。", "Unas rebanadas de pan y un vaso de leche. Pero anoche un amigo invitó: fuimos a un restaurante cerca de la escuela y comí mucho pescado crudo."),
      linea("医生", "可能生鱼片不太新鲜。你得吃药，还得……", "Puede que el pescado no estuviera muy fresco. Tienes que tomar remedios, y además…"),
      linea("王英", "对不起……", "Perdón…"),
      linea("医生", "别着急，我还没说完呢。你得吃药，还得……", "Tranquila, todavía no termino. Tienes que tomar remedios, y además…"),
      linea("王英", "对不起，厕所在哪儿？", "Perdón, ¿dónde está el baño?"),
    ]},
  ],
  "preguntas": [
    {"q": "她没有接电话，___ 在睡觉。 (no estás seguro)", "o": [["可能", "kěnéng"], ["肯定", "kěndìng"]], "ok": 0, "fb": "Es una suposición sin certeza: 可能."},
    {"q": "太晚了！爸爸 ___ 在睡觉。 (lo das por hecho)", "o": [["可能", "kěnéng"], ["肯定", "kěndìng"]], "ok": 1, "fb": "Con certeza: 肯定."},
    {"q": "«Todavía no he terminado de hablar»:", "o": [["我还没说完呢。", "wǒ hái méi shuōwán ne"], ["我已经没说完了。", "wǒ yǐjīng méi shuōwán le"]], "ok": 0, "fb": "«Todavía no» es 还没, sin 了."},
    {"q": "«Seguro que ya se levantó»:", "o": [["她肯定已经起床了。", "tā kěndìng yǐjīng qǐchuáng le"], ["她肯定还起床了。", "tā kěndìng hái qǐchuáng le"]], "ok": 0, "fb": "已经 + verbo + 了."},
    {"q": "«Está desayunando ahora»:", "o": [["她正在吃早饭。", "tā zhèngzài chī zǎofàn"], ["她吃早饭了。", "tā chī zǎofàn le"]], "ok": 0, "fb": "Acción en curso: 正在. Con 了 sería «ya desayunó»."},
    {"q": "«Me duele la cabeza»:", "o": [["我头疼。", "wǒ tóu téng"], ["我有头疼。", "wǒ yǒu tóu téng"]], "ok": 0, "fb": "Parte del cuerpo + 疼, sin 有."},
    {"q": "«Tienes que tomar remedios»:", "o": [["你得吃药。", "nǐ děi chī yào"], ["你的吃药。", "nǐ de chī yào"]], "ok": 0, "fb": "得 (děi) = tener que. 的 es la partícula de posesión."},
    {"q": "«Quiero ir, pero no tengo tiempo» con 不过:", "o": [["我想去，不过我没时间。", "wǒ xiǎng qù, búguò wǒ méi shíjiān"], ["我不过想去，我没时间。", "wǒ búguò xiǎng qù, wǒ méi shíjiān"]], "ok": 0, "fb": "不过 va al principio de la segunda mitad, como 但是."},
  ],
}

if __name__ == "__main__":
    import os
    for M in (M7, M9, M10):
        d = f"/home/claude/biji/danyuan/{M['num']}"
        os.makedirs(d, exist_ok=True)
        js = "/* Módulo %d del curso Básico 3, sacado de las presentaciones de clase. Generado con clases/build.py:\n   las frases van compactas «汉字|pinyin», |k marca la palabra clave. */\nwindow.DANYUAN = " % M["num"] + json.dumps(M, ensure_ascii=False, indent=1) + ";\n"
        open(d + "/datos.js", "w", encoding="utf-8").write(nfc(js))
        print("ok", M["num"], len(js))
