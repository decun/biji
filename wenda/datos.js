/* Banco de preguntas y respuestas para practicar hablando (estudio para el examen).

   Las frases se escriben compactas: palabras «汉字|pinyin» separadas por espacios (un _ es un
   espacio dentro del pinyin) y la puntuación va suelta. Un «|k» al final marca un dato de
   ejemplo (un nombre, una hora, un lugar) que hay que cambiar por el propio.

   Cada pregunta lleva:
     q, qes        la pregunta y su traducción
     minima, corta, larga
                   las tres respuestas, de la más breve a la más completa; cada una { zh, es }
     otra          otra respuesta posible { cuando, zh, es }      (opcional)
     nota          un comentario en español                       (opcional)
     fecha: true   en vez de las tres respuestas: se arman solas con la fecha de hoy

   En cada grupo, «abre» dice qué respuesta se ve primero: "minima", "corta" o "larga". */
window.WENDA = {
  han: "问答",
  py: "wèndá",
  es: "preguntas y respuestas",
  intro: "Preguntas para estudiar el examen. Cada una tiene tres respuestas, de la más breve a la más completa: se elige con <span lang='zh-Hans'>最短</span>, <span lang='zh-Hans'>短</span> o <span lang='zh-Hans'>长</span>. Para ensayar, esconde las respuestas con <span lang='zh-Hans'>答案</span> o pide una pregunta al azar con <span lang='zh-Hans'>随机</span>, contesta en voz alta y después toca «ver respuesta» para comparar.",

  grupos: [
    {
      han: "短问题", py: "duǎn wèntí", es: "preguntas cortas", abre: "corta",
      preguntas: [
        {
          q: "放假|fàngjià 以后|yǐhòu 你|nǐ 打算|dǎsuàn 去|qù 哪儿|nǎr 旅行|lǚxíng ？",
          qes: "¿Adónde piensas viajar cuando salgas de vacaciones?",
          minima: {
            zh: "我|wǒ 打算|dǎsuàn 去|qù 北京|Běijīng|k 。",
            es: "Pienso ir a Pekín."
          },
          corta: {
            zh: "放假|fàngjià 以后|yǐhòu ， 我|wǒ 打算|dǎsuàn 去|qù 北京|Běijīng|k 旅行|lǚxíng 。",
            es: "Cuando salga de vacaciones, pienso viajar a Pekín."
          },
          larga: {
            zh: "放假|fàngjià 以后|yǐhòu ， 我|wǒ 打算|dǎsuàn 去|qù 北京|Běijīng|k 旅行|lǚxíng 。 我|wǒ 去过|qùguo 深圳|Shēnzhèn 和|hé 上海|Shànghǎi ， 可是|kěshì 中国|Zhōngguó 很大|hěn_dà ， 还有|hái_yǒu 很多|hěn_duō 地方|dìfang 我|wǒ 没去过|méi_qùguo 。 我|wǒ 想|xiǎng 去|qù 看看|kànkan 长城|Chángchéng|k ， 也|yě 想|xiǎng 吃|chī 北京|Běijīng|k 的|de 菜|cài 。",
            es: "Cuando salga de vacaciones, pienso viajar a Pekín. He estado en Shenzhen y en Shanghái, pero China es muy grande y todavía hay muchos lugares que no conozco. Quiero ir a ver la Gran Muralla y también probar la comida de Pekín."
          }
        },
        {
          q: "你|nǐ 去过|qùguo 中国|Zhōngguó 吗|ma ？",
          qes: "¿Has estado en China?",
          minima: {
            zh: "我|wǒ 去过|qùguo 中国|Zhōngguó 。",
            es: "He estado en China."
          },
          corta: {
            zh: "去过|qùguo ， 我|wǒ 去过|qùguo 深圳|Shēnzhèn 和|hé 上海|Shànghǎi 。",
            es: "Sí, he estado en Shenzhen y en Shanghái."
          },
          larga: {
            zh: "去过|qùguo 。 2024年|èr_líng_èr_sì_nián ， 我|wǒ 参加了|cānjiā_le 华为|Huáwéi 的|de 一个|yí_ge 项目|xiàngmù ， 所以|suǒyǐ 去了|qù_le 中国|Zhōngguó 。 我|wǒ 去过|qùguo 深圳|Shēnzhèn 和|hé 上海|Shànghǎi ， 认识了|rènshi_le 很多|hěn_duō 很好|hěn_hǎo 的|de 人|rén 。 我|wǒ 很想|hěn_xiǎng 再|zài 去|qù 一次|yí_cì 。",
            es: "Sí. En 2024 participé en un programa de Huawei, así que fui a China. Estuve en Shenzhen y en Shanghái, y conocí a mucha gente muy buena. Tengo muchas ganas de volver."
          }
        },
        {
          q: "你|nǐ 最|zuì 想|xiǎng 和|hé 谁|shéi 一起|yìqǐ 去|qù 旅行|lǚxíng ？",
          qes: "¿Con quién tienes más ganas de viajar?",
          minima: {
            zh: "和|hé 我的|wǒ_de 家人|jiārén|k 。",
            es: "Con mi familia."
          },
          corta: {
            zh: "我|wǒ 最|zuì 想|xiǎng 和|hé 我的|wǒ_de 家人|jiārén|k 一起|yìqǐ 去|qù 旅行|lǚxíng 。",
            es: "Con quien más quiero viajar es con mi familia."
          },
          larga: {
            zh: "我|wǒ 最|zuì 想|xiǎng 和|hé 我的|wǒ_de 家人|jiārén|k 一起|yìqǐ 去|qù 旅行|lǚxíng 。 和|hé 他们|tāmen 一起|yìqǐ 旅行|lǚxíng 很|hěn 开心|kāixīn ， 我们|wǒmen 可以|kěyǐ 一起|yìqǐ 吃|chī 好吃|hǎochī 的|de 东西|dōngxi ， 一起|yìqǐ 拍|pāi 照片|zhàopiàn 。 我|wǒ 想|xiǎng 带|dài 他们|tāmen 去|qù 中国|Zhōngguó|k 。",
            es: "Con quien más quiero viajar es con mi familia. Viajar con ellos me hace muy feliz: podemos comer cosas ricas y sacar fotos juntos. Quiero llevarlos a China."
          }
        },
        {
          q: "你|nǐ 养过|yǎngguo 小动物|xiǎo_dòngwù 吗|ma ？",
          qes: "¿Has tenido alguna mascota?",
          minima: {
            zh: "我|wǒ 养过|yǎngguo 一只|yì_zhī 小狗|xiǎo_gǒu|k 。",
            es: "He tenido un perrito."
          },
          corta: {
            zh: "我|wǒ 养过|yǎngguo 一只|yì_zhī 小狗|xiǎo_gǒu|k ， 它|tā 非常|fēicháng 可爱|kě'ài 。",
            es: "He tenido un perrito; era muy lindo."
          },
          larga: {
            zh: "养过|yǎngguo 。 我|wǒ 小时候|xiǎoshíhou 养过|yǎngguo 一只|yì_zhī 小狗|xiǎo_gǒu|k ， 它|tā 叫|jiào 小白|Xiǎobái|k 。 它|tā 非常|fēicháng 可爱|kě'ài ， 我|wǒ 每天|měitiān 回家|huí_jiā 的|de 时候|shíhou ， 它|tā 都|dōu 很|hěn 高兴|gāoxìng 。 我|wǒ 很|hěn 喜欢|xǐhuan 和|hé 它|tā 一起|yìqǐ 玩|wán 。",
            es: "Sí. De niño tuve un perrito que se llamaba Xiaobai. Era muy lindo: todos los días, cuando yo llegaba a casa, se ponía muy contento. Me gustaba mucho jugar con él."
          },
          otra: {
            cuando: "Si nunca has tenido una",
            zh: "我|wǒ 没|méi 养过|yǎngguo 小动物|xiǎo_dòngwù ， 可是|kěshì 我|wǒ 很|hěn 喜欢|xǐhuan 小狗|xiǎo_gǒu|k 。",
            es: "Nunca he tenido mascotas, pero me gustan mucho los perritos."
          }
        },
        {
          q: "你|nǐ 每天|měitiān 早上|zǎoshang 几点|jǐ_diǎn 起床|qǐchuáng ？",
          qes: "¿A qué hora te levantas todos los días?",
          minima: {
            zh: "我|wǒ 七点|qī_diǎn|k 起床|qǐchuáng 。",
            es: "Me levanto a las siete."
          },
          corta: {
            zh: "我|wǒ 每天|měitiān 早上|zǎoshang 七点|qī_diǎn|k 起床|qǐchuáng 。",
            es: "Me levanto todos los días a las siete."
          },
          larga: {
            zh: "我|wǒ 每天|měitiān 早上|zǎoshang 七点|qī_diǎn|k 起床|qǐchuáng 。 起床|qǐchuáng 以后|yǐhòu ， 我|wǒ 先|xiān 洗澡|xǐzǎo ， 然后|ránhòu 吃|chī 早饭|zǎofàn 。 周末|zhōumò 我|wǒ 九点|jiǔ_diǎn|k 起床|qǐchuáng ， 因为|yīnwèi 我|wǒ 想|xiǎng 多|duō 睡|shuì 一会儿|yíhuìr 。",
            es: "Me levanto todos los días a las siete. Después de levantarme, primero me ducho y luego tomo desayuno. Los fines de semana me levanto a las nueve, porque quiero dormir un poco más."
          }
        },
        {
          q: "你|nǐ 今天|jīntiān 早上|zǎoshang 吃了|chī_le 什么|shénme ？",
          qes: "¿Qué comiste esta mañana?",
          minima: {
            zh: "我|wǒ 吃了|chī_le 面包|miànbāo|k 和|hé 水果|shuǐguǒ|k 。",
            es: "Comí pan y fruta."
          },
          corta: {
            zh: "今天|jīntiān 早上|zǎoshang 我|wǒ 吃了|chī_le 面包|miànbāo|k 和|hé 水果|shuǐguǒ|k ， 还|hái 喝了|hē_le 一杯|yì_bēi 咖啡|kāfēi|k 。",
            es: "Esta mañana comí pan y fruta, y además tomé un café."
          },
          larga: {
            zh: "今天|jīntiān 早上|zǎoshang 我|wǒ 吃了|chī_le 面包|miànbāo|k 和|hé 水果|shuǐguǒ|k ， 还|hái 喝了|hē_le 一杯|yì_bēi 咖啡|kāfēi|k 。 我|wǒ 早上|zǎoshang 常常|chángcháng 没有|méiyǒu 时间|shíjiān ， 所以|suǒyǐ 吃得|chī_de 很|hěn 简单|jiǎndān 。 周末|zhōumò 我|wǒ 喜欢|xǐhuan 慢慢|mànmàn 地|de 吃|chī 早饭|zǎofàn 。",
            es: "Esta mañana comí pan y fruta, y además tomé un café. En las mañanas muchas veces no tengo tiempo, así que como algo simple. Los fines de semana me gusta desayunar con calma."
          }
        },
        {
          q: "你们|nǐmen 家|jiā 附近|fùjìn 有没有|yǒu_méiyǒu 医院|yīyuàn ？",
          qes: "¿Hay algún hospital cerca de tu casa?",
          minima: {
            zh: "有|yǒu ， 很|hěn 近|jìn 。",
            es: "Sí, queda muy cerca."
          },
          corta: {
            zh: "我们|wǒmen 家|jiā 附近|fùjìn 有|yǒu 一个|yí_ge 医院|yīyuàn ， 走路|zǒulù 十分钟|shí_fēnzhōng|k 就|jiù 到了|dào_le 。",
            es: "Cerca de mi casa hay un hospital; caminando se llega en diez minutos."
          },
          larga: {
            zh: "有|yǒu 。 我们|wǒmen 家|jiā 附近|fùjìn 有|yǒu 一个|yí_ge 医院|yīyuàn ， 走路|zǒulù 十分钟|shí_fēnzhōng|k 就|jiù 到了|dào_le 。 医院|yīyuàn 旁边|pángbiān 还有|hái_yǒu 一个|yí_ge 超市|chāoshì|k 和|hé 一个|yí_ge 公园|gōngyuán|k ， 所以|suǒyǐ 我们|wǒmen 家|jiā 附近|fùjìn 很|hěn 方便|fāngbiàn 。",
            es: "Sí. Cerca de mi casa hay un hospital; caminando se llega en diez minutos. Al lado del hospital hay además un supermercado y un parque, así que por mi casa todo queda a mano."
          },
          otra: {
            cuando: "Si no hay ninguno",
            zh: "我们|wǒmen 家|jiā 附近|fùjìn 没有|méiyǒu 医院|yīyuàn ， 医院|yīyuàn 离|lí 我们|wǒmen 家|jiā 很|hěn 远|yuǎn 。",
            es: "Cerca de mi casa no hay hospital; el hospital queda muy lejos de mi casa."
          }
        },
        {
          q: "你|nǐ 喜欢|xǐhuan 什么|shénme 颜色|yánsè ？",
          qes: "¿Qué color te gusta?",
          minima: {
            zh: "我|wǒ 喜欢|xǐhuan 蓝色|lánsè|k 。",
            es: "Me gusta el azul."
          },
          corta: {
            zh: "我|wǒ 最|zuì 喜欢|xǐhuan 蓝色|lánsè|k 。",
            es: "Mi color favorito es el azul."
          },
          larga: {
            zh: "我|wǒ 最|zuì 喜欢|xǐhuan 蓝色|lánsè|k ， 因为|yīnwèi 天|tiān 和|hé 大海|dàhǎi 都|dōu 是|shì 蓝色|lánsè|k 的|de 。 我|wǒ 有|yǒu 很多|hěn_duō 蓝色|lánsè|k 的|de 衣服|yīfu 。",
            es: "Mi color favorito es el azul, porque el cielo y el mar son azules. Tengo mucha ropa azul."
          }
        },
        {
          q: "请问|qǐngwèn 这儿|zhèr 有|yǒu 厕所|cèsuǒ 吗|ma ？",
          qes: "Disculpa, ¿hay un baño por aquí?",
          minima: {
            zh: "有|yǒu ， 在|zài 二楼|èr_lóu|k 。",
            es: "Sí, en el segundo piso."
          },
          corta: {
            zh: "有|yǒu ， 厕所|cèsuǒ 在|zài 二楼|èr_lóu|k ， 电梯|diàntī|k 的|de 旁边|pángbiān 。",
            es: "Sí, el baño está en el segundo piso, al lado del ascensor."
          },
          larga: {
            zh: "有|yǒu 。 厕所|cèsuǒ 在|zài 二楼|èr_lóu|k ， 电梯|diàntī|k 的|de 旁边|pángbiān 。 你|nǐ 从|cóng 这儿|zhèr 上楼|shàng_lóu ， 往|wǎng 右|yòu|k 走|zǒu 就|jiù 到了|dào_le 。 不远|bù_yuǎn ， 很|hěn 好找|hǎo_zhǎo 。",
            es: "Sí. El baño está en el segundo piso, al lado del ascensor. Subes por aquí, caminas hacia la derecha y ahí está. No queda lejos y es fácil de encontrar."
          }
        },
        {
          q: "你|nǐ 会|huì 骑|qí 自行车|zìxíngchē 吗|ma ？",
          qes: "¿Sabes andar en bicicleta?",
          minima: {
            zh: "我|wǒ 会|huì 骑|qí 自行车|zìxíngchē 。",
            es: "Sé andar en bicicleta."
          },
          corta: {
            zh: "我|wǒ 会|huì 骑|qí 自行车|zìxíngchē ， 我|wǒ 小时候|xiǎoshíhou 就|jiù 学会了|xuéhuì_le 。",
            es: "Sí sé andar en bicicleta; aprendí de niño."
          },
          larga: {
            zh: "会|huì 。 我|wǒ 小时候|xiǎoshíhou 就|jiù 学会了|xuéhuì_le ， 是|shì 我|wǒ 爸爸|bàba|k 教|jiāo 我|wǒ 的|de 。 现在|xiànzài 我|wǒ 不常|bù_cháng 骑|qí ， 可是|kěshì 周末|zhōumò 有时候|yǒu_shíhou 骑|qí 自行车|zìxíngchē 去|qù 公园|gōngyuán|k 。",
            es: "Sí. Aprendí de niño; me enseñó mi papá. Ahora no ando muy seguido, pero algunos fines de semana voy al parque en bicicleta."
          },
          otra: {
            cuando: "Si no sabes",
            zh: "我|wǒ 不会|bú_huì 骑|qí 自行车|zìxíngchē ， 可是|kěshì 我|wǒ 很想|hěn_xiǎng 学|xué 。",
            es: "No sé andar en bicicleta, pero tengo muchas ganas de aprender."
          },
          nota: "Aquí <span lang='zh-Hans'>会</span> es «saber» hacer algo aprendido."
        },
        {
          q: "你|nǐ 有|yǒu 时间|shíjiān 一起|yìqǐ 去|qù 喝|hē 咖啡|kāfēi 吗|ma ？",
          qes: "¿Tienes tiempo para ir a tomar un café juntos?",
          minima: {
            zh: "有|yǒu 时间|shíjiān ， 走|zǒu 吧|ba ！",
            es: "Sí tengo tiempo, ¡vamos!"
          },
          corta: {
            zh: "有|yǒu 时间|shíjiān ， 我们|wǒmen 下课|xiàkè 以后|yǐhòu 一起|yìqǐ 去|qù 吧|ba 。",
            es: "Sí tengo tiempo; vamos juntos después de clase."
          },
          larga: {
            zh: "有|yǒu 时间|shíjiān ， 我们|wǒmen 下课|xiàkè 以后|yǐhòu 一起|yìqǐ 去|qù 吧|ba 。 学校|xuéxiào 附近|fùjìn 有|yǒu 一个|yí_ge 咖啡店|kāfēidiàn ， 那儿|nàr 的|de 咖啡|kāfēi 很|hěn 好喝|hǎohē 。 今天|jīntiān 我|wǒ 请|qǐng 你|nǐ ！",
            es: "Sí tengo tiempo; vamos juntos después de clase. Cerca de la escuela hay una cafetería y el café de ahí es muy rico. ¡Hoy invito yo!"
          },
          otra: {
            cuando: "Si no puedes",
            zh: "对不起|duìbuqǐ ， 今天|jīntiān 我|wǒ 没有|méiyǒu 时间|shíjiān 。 明天|míngtiān 可以|kěyǐ 吗|ma ？",
            es: "Perdón, hoy no tengo tiempo. ¿Puede ser mañana?"
          }
        },
        {
          q: "你|nǐ 吃过|chīguo 中国菜|Zhōngguó_cài 吗|ma ？",
          qes: "¿Has comido comida china?",
          minima: {
            zh: "吃过|chīguo ， 很|hěn 好吃|hǎochī 。",
            es: "Sí, y es muy rica."
          },
          corta: {
            zh: "我|wǒ 吃过|chīguo 中国菜|Zhōngguó_cài ， 我|wǒ 最|zuì 喜欢|xǐhuan 吃|chī 饺子|jiǎozi|k 。",
            es: "Sí he comido comida china; lo que más me gusta son los jiaozi, las empanaditas chinas."
          },
          larga: {
            zh: "吃过|chīguo 。 我|wǒ 在|zài 中国|Zhōngguó 的|de 时候|shíhou 吃了|chī_le 很多|hěn_duō 中国菜|Zhōngguó_cài ， 我|wǒ 最|zuì 喜欢|xǐhuan 吃|chī 饺子|jiǎozi|k 和|hé 面条|miàntiáo|k 。 中国菜|Zhōngguó_cài 很|hěn 好吃|hǎochī ， 可是|kěshì 有的|yǒude 菜|cài 有点儿|yǒudiǎnr 辣|là 。",
            es: "Sí. Cuando estuve en China comí mucha comida china; lo que más me gusta son los jiaozi y los fideos. La comida china es muy rica, aunque algunos platos pican un poco."
          }
        },
        {
          q: "今天|jīntiān 几月|jǐ_yuè 几号|jǐ_hào ？ 星期几|xīngqī_jǐ ？",
          qes: "¿Qué fecha es hoy? ¿Qué día de la semana?",
          fecha: true,
          nota: "La fecha se arma sola con el día en que abras la página."
        }
      ]
    },
    {
      han: "一分钟问题", py: "yì fēnzhōng wèntí", es: "preguntas de un minuto", abre: "larga",
      preguntas: [
        {
          q: "请|qǐng 介绍|jièshào 一下|yíxià 你的|nǐ_de 一个|yí_ge 好|hǎo 朋友|péngyou 。",
          qes: "Presenta a un buen amigo tuyo.",
          minima: {
            zh: "我的|wǒ_de 好|hǎo 朋友|péngyou 叫|jiào 安娜|Ānnà|k 。 她|tā 很|hěn 聪明|cōngming ， 也|yě 很|hěn 热情|rèqíng 。",
            es: "Mi buena amiga se llama Ana. Es muy inteligente y también muy cálida."
          },
          corta: {
            zh: "我的|wǒ_de 好|hǎo 朋友|péngyou 叫|jiào 安娜|Ānnà|k ， 她|tā 是|shì 大学生|dàxuéshēng|k 。 她|tā 又|yòu 聪明|cōngming 又|yòu 热情|rèqíng ， 我们|wǒmen 常常|chángcháng 一起|yìqǐ 喝|hē 咖啡|kāfēi 、 看|kàn 电影|diànyǐng 。",
            es: "Mi buena amiga se llama Ana y es universitaria. Es inteligente y cálida; solemos tomar café y ver películas juntos."
          },
          larga: {
            zh: "我的|wǒ_de 好|hǎo 朋友|péngyou 叫|jiào 安娜|Ānnà|k 。 她|tā 今年|jīnnián 二十岁|èrshí_suì|k ， 是|shì 大学生|dàxuéshēng|k 。 我们|wǒmen 是|shì 在|zài 中学|zhōngxué|k 认识|rènshi 的|de ， 已经|yǐjīng 认识|rènshi 八年|bā_nián|k 了|le 。 她|tā 又|yòu 聪明|cōngming 又|yòu 热情|rèqíng ， 喜欢|xǐhuan 看书|kàn_shū|k 和|hé 听音乐|tīng_yīnyuè|k 。 周末|zhōumò 我们|wǒmen 常常|chángcháng 一起|yìqǐ 喝|hē 咖啡|kāfēi 、 看|kàn 电影|diànyǐng 。 我|wǒ 有|yǒu 问题|wèntí 的|de 时候|shíhou ， 她|tā 总是|zǒngshì 帮助|bāngzhù 我|wǒ 。 我|wǒ 很|hěn 高兴|gāoxìng 有|yǒu 这样|zhèyàng 的|de 好|hǎo 朋友|péngyou 。",
            es: "Mi buena amiga se llama Ana. Tiene veinte años y es universitaria. Nos conocimos en la secundaria, hace ya ocho años. Es inteligente y cálida, y le gusta leer y escuchar música. Los fines de semana solemos tomar café y ver películas juntos. Cuando tengo un problema, siempre me ayuda. Estoy muy contento de tener una amiga así."
          },
          nota: "Si es un amigo, cambia <span lang='zh-Hans'>她</span> por <span lang='zh-Hans'>他</span>: se pronuncian igual (tā)."
        },
        {
          q: "你|nǐ 每天|měitiān 起床|qǐchuáng 以后|yǐhòu 都|dōu 会|huì 做|zuò 些|xiē 什么|shénme ？",
          qes: "¿Qué sueles hacer cada día después de levantarte?",
          minima: {
            zh: "我|wǒ 先|xiān 洗澡|xǐzǎo ， 然后|ránhòu 吃|chī 早饭|zǎofàn 。",
            es: "Primero me ducho y después tomo desayuno."
          },
          corta: {
            zh: "我|wǒ 每天|měitiān 七点|qī_diǎn|k 起床|qǐchuáng 。 起床|qǐchuáng 以后|yǐhòu ， 我|wǒ 先|xiān 刷牙|shuāyá 、 洗澡|xǐzǎo ， 然后|ránhòu 吃|chī 早饭|zǎofàn 。 八点|bā_diǎn|k 我|wǒ 去|qù 上课|shàngkè|k 。",
            es: "Todos los días me levanto a las siete. Después de levantarme, primero me cepillo los dientes y me ducho, y luego tomo desayuno. A las ocho me voy a clases."
          },
          larga: {
            zh: "我|wǒ 每天|měitiān 早上|zǎoshang 七点|qī_diǎn|k 起床|qǐchuáng 。 起床|qǐchuáng 以后|yǐhòu ， 我|wǒ 先|xiān 刷牙|shuāyá 、 洗脸|xǐliǎn ， 然后|ránhòu 洗澡|xǐzǎo 。 洗完|xǐwán 澡|zǎo 以后|yǐhòu ， 我|wǒ 一边|yìbiān 吃|chī 早饭|zǎofàn 一边|yìbiān 看|kàn 手机|shǒujī 。 我|wǒ 常常|chángcháng 吃|chī 面包|miànbāo|k ， 喝|hē 一杯|yì_bēi 咖啡|kāfēi|k 。 吃完|chīwán 早饭|zǎofàn ， 我|wǒ 穿好|chuānhǎo 衣服|yīfu ， 准备|zhǔnbèi 书包|shūbāo 。 八点|bā_diǎn|k 我|wǒ 坐|zuò 公共汽车|gōnggòng_qìchē|k 去|qù 学校|xuéxiào|k 上课|shàngkè|k 。",
            es: "Todos los días me levanto a las siete de la mañana. Después de levantarme, primero me cepillo los dientes y me lavo la cara, y luego me ducho. Después de ducharme, tomo desayuno mientras miro el celular. Suelo comer pan y tomar un café. Cuando termino de desayunar, me visto y preparo la mochila. A las ocho tomo el bus para ir a clases."
          },
          nota: "Aquí <span lang='zh-Hans'>会</span> no es «saber»: en <span lang='zh-Hans'>都会做些什么</span> marca lo que sueles hacer."
        },
        {
          q: "你|nǐ 觉得|juéde 养|yǎng 小动物|xiǎo_dòngwù 麻烦|máfan 吗|ma ？",
          qes: "¿Te parece que tener una mascota da mucho trabajo?",
          minima: {
            zh: "有点儿|yǒudiǎnr 麻烦|máfan ， 可是|kěshì 很|hěn 有意思|yǒu_yìsi 。",
            es: "Da un poco de trabajo, pero es muy entretenido."
          },
          corta: {
            zh: "我|wǒ 觉得|juéde 有点儿|yǒudiǎnr 麻烦|máfan ， 因为|yīnwèi 每天|měitiān 要|yào 给|gěi 它|tā 吃|chī 东西|dōngxi ， 还要|hái_yào 带|dài 它|tā 出去|chūqù 散步|sànbù 。 可是|kěshì 小动物|xiǎo_dòngwù 很|hěn 可爱|kě'ài ， 所以|suǒyǐ 我|wǒ 还是|háishi 想|xiǎng 养|yǎng 。",
            es: "Creo que da un poco de trabajo, porque todos los días hay que darle de comer y además sacarla a pasear. Pero las mascotas son muy lindas, así que igual quiero tener una."
          },
          larga: {
            zh: "我|wǒ 觉得|juéde 养|yǎng 小动物|xiǎo_dòngwù 有点儿|yǒudiǎnr 麻烦|máfan ， 可是|kěshì 很|hěn 有意思|yǒu_yìsi 。 比如|bǐrú 养|yǎng 狗|gǒu ， 每天|měitiān 要|yào 给|gěi 它|tā 吃|chī 东西|dōngxi 、 喝|hē 水|shuǐ ， 还要|hái_yào 带|dài 它|tā 出去|chūqù 散步|sànbù 。 它|tā 生病|shēngbìng 的|de 时候|shíhou ， 要|yào 带|dài 它|tā 去|qù 看|kàn 医生|yīshēng ， 也|yě 要|yào 花|huā 很多|hěn_duō 钱|qián 。 去|qù 旅行|lǚxíng 的|de 时候|shíhou ， 还要|hái_yào 请|qǐng 朋友|péngyou 帮忙|bāngmáng 照顾|zhàogù 它|tā 。 可是|kěshì 小动物|xiǎo_dòngwù 很|hěn 可爱|kě'ài ， 回家|huí_jiā 看到|kàndào 它|tā ， 我|wǒ 就|jiù 很|hěn 开心|kāixīn 。 所以|suǒyǐ 虽然|suīrán 有点儿|yǒudiǎnr 麻烦|máfan ， 但是|dànshì 我|wǒ 还是|háishi 想|xiǎng 养|yǎng 。",
            es: "Creo que tener una mascota da un poco de trabajo, pero es muy entretenido. Por ejemplo, a un perro hay que darle comida y agua todos los días, y además sacarlo a pasear. Cuando se enferma hay que llevarlo al veterinario, y eso también cuesta mucho dinero. Cuando te vas de viaje, además tienes que pedirle a un amigo que lo cuide. Pero las mascotas son muy lindas: llego a casa, la veo y me pongo contento. Así que, aunque dé un poco de trabajo, igual quiero tener una."
          }
        },
        {
          q: "请|qǐng 介绍|jièshào 一个|yí_ge 你|nǐ 去过|qùguo 的|de 地方|dìfang 。",
          qes: "Presenta un lugar donde hayas estado.",
          minima: {
            zh: "我|wǒ 去过|qùguo 深圳|Shēnzhèn 。 那里|nàli 很大|hěn_dà ， 也|yě 很|hěn 漂亮|piàoliang 。",
            es: "He estado en Shenzhen. Es muy grande y también muy bonita."
          },
          corta: {
            zh: "我|wǒ 去过|qùguo 中国|Zhōngguó 的|de 深圳|Shēnzhèn 。 那里|nàli 有|yǒu 很多|hěn_duō 很高|hěn_gāo 的|de 楼|lóu ， 华为大学|Huáwéi_Dàxué 也|yě 很|hěn 漂亮|piàoliang 。 我|wǒ 很|hěn 喜欢|xǐhuan 深圳|Shēnzhèn ， 以后|yǐhòu 还|hái 想|xiǎng 再|zài 去|qù 。",
            es: "He estado en Shenzhen, en China. Ahí hay muchos edificios muy altos, y la Universidad Huawei también es muy bonita. Me gusta mucho Shenzhen y más adelante quiero volver."
          },
          larga: {
            zh: "我|wǒ 想|xiǎng 介绍|jièshào 深圳|Shēnzhèn 。 2024年|èr_líng_èr_sì_nián ， 我|wǒ 参加了|cānjiā_le 华为|Huáwéi 的|de 一个|yí_ge 项目|xiàngmù ， 所以|suǒyǐ 去了|qù_le 中国|Zhōngguó 的|de 深圳|Shēnzhèn 。 深圳|Shēnzhèn 是|shì 一个|yí_ge 很大|hěn_dà 的|de 城市|chéngshì ， 有|yǒu 很多|hěn_duō 很高|hěn_gāo 的|de 楼|lóu 。 在|zài 深圳|Shēnzhèn ， 我|wǒ 去了|qù_le 华为大学|Huáwéi_Dàxué 。 那里|nàli 很|hěn 漂亮|piàoliang ， 看起来|kàn_qǐlái 有点儿|yǒudiǎnr 像|xiàng 欧洲|Ōuzhōu 的|de 学校|xuéxiào 。 我|wǒ 还|hái 去了|qù_le 一栋|yí_dòng 很高|hěn_gāo 的|de 楼|lóu ， 从|cóng 上面|shàngmiàn 可以|kěyǐ 看到|kàndào 深圳|Shēnzhèn 。 我|wǒ 也|yě 去过|qùguo 电子|diànzǐ 市场|shìchǎng 。 在|zài 深圳|Shēnzhèn ， 我|wǒ 还|hái 认识了|rènshi_le 很多|hěn_duō 很好|hěn_hǎo 的|de 人|rén 。 我|wǒ 很|hěn 喜欢|xǐhuan 这个|zhège 城市|chéngshì ， 以后|yǐhòu 还|hái 想|xiǎng 再|zài 去|qù 一次|yí_cì 。",
            es: "Quiero presentar Shenzhen. En 2024 participé en un programa de Huawei, así que fui a Shenzhen, en China. Shenzhen es una ciudad muy grande, con muchos edificios muy altos. En Shenzhen fui a la Universidad Huawei. Es muy bonita y se parece un poco a una escuela de Europa. También fui a un edificio muy alto; desde arriba se puede ver Shenzhen. También estuve en el mercado de electrónica. En Shenzhen, además, conocí a mucha gente muy buena. Me gusta mucho esta ciudad y más adelante quiero volver."
          },
          nota: "Está armada con las frases de tu presentación del viaje a China."
        }
      ]
    }
  ]
};
