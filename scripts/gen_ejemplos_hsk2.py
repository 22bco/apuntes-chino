#!/usr/bin/env python3
"""FRASES DE EJEMPLO para la hoja de práctica (chino/ejemplos-hsk2.json): fuente de las frases escritas a mano
(no salen de las clases) para cubrir TODO el HSK 2: una frase por cada palabra que no tenía, las estructuras
gramaticales y textos cortos para leer. Genera el pinyin con pypinyin (corrigiendo 不/一, 得, 长 y el erhua).

    python3 -m venv /tmp/v && /tmp/v/bin/pip install pypinyin
    /tmp/v/bin/python scripts/gen_ejemplos_hsk2.py chino/ejemplos-hsk2.json
    python3 scripts/gen_practica.py        # las integra al corpus de la hoja

Para agregar frases: añade una tupla (palabra, frase, español) a E, G (gramática) o T (textos) y vuelve a correrlo.
OJO: son frases de Claude, no de la profe; revísalas antes de imprimirlas.
"""
import json, re, sys
from pypinyin import pinyin, Style

# (palabra clave, frase, español)   — la palabra clave debe aparecer dentro de la frase
E = [
 ("绿茶","我喜欢喝绿茶，不喜欢喝红茶。","Me gusta el té verde, no me gusta el té negro."),
 ("红茶","你喝红茶还是绿茶？","¿Tomas té negro o té verde?"),
 ("奶茶","我想喝一杯奶茶。","Quiero tomar un té con leche."),
 ("高中","他在高中学习，明年要上大学。","Estudia en la secundaria, el próximo año irá a la universidad."),
 ("前面","请问，学校前面有药店吗？","Disculpe, ¿hay una farmacia delante del colegio?"),
 ("药店","我在药店买了一些药。","Compré unos remedios en la farmacia."),
 ("跳舞","雅可喜欢跳舞，我喜欢踢足球。","A Yaco le gusta bailar y a mí jugar fútbol."),
 ("裤子","这条裤子太长了，我想买一条短的。","Estos pantalones son muy largos, quiero comprar unos más cortos."),
 ("本子","我在本子上写汉字。","Escribo caracteres en el cuaderno."),
 ("回去","太晚了，我们回去吧。","Ya es muy tarde, volvamos."),
 ("为什么","你为什么不去踢足球？","¿Por qué no vas a jugar fútbol?"),
 ("为什么","为什么你不高兴？","¿Por qué no estás contento?"),
 ("肉","我不吃肉，我喜欢吃水果和鱼。","No como carne, me gusta la fruta y el pescado."),
 ("鱼","这条鱼多少钱？","¿Cuánto cuesta este pescado?"),
 ("帮忙","请你帮忙开一下门。","Por favor, ayúdame a abrir la puerta."),
 ("帮","他不会做，我来帮他。","Él no sabe hacerlo, yo lo ayudo."),
 ("经常","他经常去图书馆看书。","Va seguido a la biblioteca a leer."),
 ("那么","今天没有昨天那么冷。","Hoy no hace tanto frío como ayer."),
 ("外国","我有一个外国朋友，他在北京工作。","Tengo un amigo extranjero que trabaja en Beijing."),
 ("白色","今天她穿白色的衣服。","Hoy ella lleva ropa blanca."),
 ("拿","请拿一下那本书。","Alcánzame ese libro, por favor."),
 ("饭馆","我们去那家饭馆吃饭吧。","Vamos a comer a ese restaurante."),
 ("爱好","你的爱好是什么？我的爱好是踢足球。","¿Cuál es tu afición? Mi afición es jugar fútbol."),
 ("不好意思","不好意思，我来晚了。","Perdón, llegué tarde."),
 ("车站","车站离这儿不远，走路十分钟。","La estación queda cerca, a diez minutos caminando."),
 ("出国","他想出国学习汉语。","Quiere ir al extranjero a estudiar chino."),
 ("出来","他从房间里出来了。","Salió de la pieza."),
 ("出门","我每天早上八点出门。","Salgo de casa todos los días a las ocho."),
 ("词","这个词是什么意思？","¿Qué significa esta palabra?"),
 ("意思","你说的是什么意思？","¿Qué quieres decir con eso?"),
 ("从小","他从小就喜欢踢足球。","Desde pequeño le gusta jugar fútbol."),
 ("打车","我们打车去机场吧。","Tomemos un taxi al aeropuerto."),
 ("打开","请打开书，看第五课。","Abran el libro, miren la lección cinco."),
 ("懂","老师说的话，我都懂。","Entiendo todo lo que dice la profe."),
 ("告诉","请你告诉我，医院在哪儿。","Dime, por favor, dónde está el hospital."),
 ("个子","阿隆索的个子很高，我的个子不太高。","Alonso es muy alto, yo no soy tan alto."),
 ("跟","我跟朋友一起去看电影。","Voy con un amigo a ver una película."),
 ("公交车","我每天坐公交车去学校。","Voy en bus al colegio todos los días."),
 ("过来","你过来一下，我有话跟你说。","Ven un momento, tengo algo que decirte."),
 ("过年","过年的时候，我们都回家。","En Año Nuevo todos volvemos a casa."),
 ("过去","你过去看看他在哪儿。","Ve a ver dónde está."),
 ("画","我妹妹喜欢画画。","A mi hermana le gusta dibujar."),
 ("机票","我已经买了去北京的机票。","Ya compré el pasaje a Beijing."),
 ("记得","你还记得他的名字吗？","¿Todavía recuerdas su nombre?"),
 ("进去","外面很冷，快进去吧。","Afuera hace frío, entra rápido."),
 ("酒店","我们住的酒店在火车站旁边。","El hotel donde nos alojamos está junto a la estación de tren."),
 ("开学","下个星期就要开学了。","La próxima semana empiezan las clases."),
 ("快乐","祝你生日快乐！","¡Feliz cumpleaños!"),
 ("快要","火车快要开了，我们快走吧。","El tren está por salir, vamos rápido."),
 ("慢","你说得太快了，请说慢一点儿。","Hablas muy rápido, habla más lento por favor."),
 ("没意思","这个电影没意思，我想睡觉。","Esta película es aburrida, quiero dormir."),
 ("有意思","这本书很有意思。","Este libro es muy interesante."),
 ("门票","公园的门票是五十块。","La entrada al parque cuesta cincuenta."),
 ("那样","你说得对，那样做很好。","Tienes razón, hacerlo así está bien."),
 ("这样","我们这样做，好不好？","¿Lo hacemos así, está bien?"),
 ("男孩儿","那个男孩儿和那个女孩儿是同学。","Ese niño y esa niña son compañeros."),
 ("女孩儿","这个女孩儿的头发很长。","Esta niña tiene el pelo largo."),
 ("票","我买了两张火车票。","Compré dos boletos de tren."),
 ("起来","太晚了，快起来吧！","¡Ya es tarde, levántate!"),
 ("让","妈妈不让我玩儿手机。","Mamá no me deja jugar con el celular."),
 ("上来","他从楼下上来了。","Subió desde el primer piso."),
 ("下来","他从二楼下来了。","Bajó del segundo piso."),
 ("下去","我们下去看看吧。","Bajemos a ver."),
 ("上网","我想上网买一本书。","Quiero comprar un libro por internet."),
 ("网上","我在网上买了一件衣服。","Compré una ropa por internet."),
 ("事情","这件事情我不知道。","No sé nada de este asunto."),
 ("书包","我的书包里有三本书。","En mi mochila hay tres libros."),
 ("虽然","虽然今天很冷，但是我想去跑步。","Aunque hoy hace frío, quiero ir a correr."),
 ("疼","我头疼，不想吃饭。","Me duele la cabeza, no quiero comer."),
 ("题","这个题我不会做。","No sé resolver este problema."),
 ("完","我写完作业了。","Terminé la tarea."),
 ("往","请往前走，医院在右边。","Siga hacia adelante, el hospital está a la derecha."),
 ("位","请问，您几位？","Disculpe, ¿cuántas personas son?"),
 ("希望","我希望明天不下雨。","Espero que mañana no llueva."),
 ("小孩儿","那个小孩儿很可爱，他在笑。","Ese niño es muy tierno, se está riendo."),
 ("笑","她一说话，大家都笑了。","Apenas habló, todos se rieron."),
 ("姓名","请在这儿写你的姓名。","Escribe aquí tu nombre completo."),
 ("爷爷","我爷爷今年七十岁了。","Mi abuelo tiene setenta años este año."),
 ("一会儿","请你等一会儿。","Espere un momento, por favor."),
 ("阴","今天是阴天，可能会下雨。","Hoy está nublado, puede que llueva."),
 ("准备","我要准备明天的考试。","Voy a preparar el examen de mañana."),
 # palabras con una sola frase en los apuntes
 ("机场","从这儿到机场要一个小时。","De aquí al aeropuerto se demora una hora."),
 ("外面","外面很冷，多穿一件衣服。","Afuera hace frío, ponte una prenda más."),
 ("就","我八点就起床了，他十点才起床。","Yo me levanté a las ocho, él recién a las diez."),
 ("不错","你的汉语说得不错！","¡Hablas bastante bien chino!"),
 ("可能","明天可能会下雨。","Mañana puede que llueva."),
 ("考试","下个星期有汉语考试。","La próxima semana hay examen de chino."),
 ("洗手间","请问，洗手间在二楼吗？","Disculpe, ¿el baño está en el segundo piso?"),
 ("次","我去过两次北京。","He ido dos veces a Beijing."),
 ("错","对不起，我写错了。","Perdón, escribí mal."),
 ("介绍","请你介绍一下你自己。","Preséntate, por favor."),
 ("进来","老师进来了，我们快坐好。","La profe entró, siéntense rápido."),
 ("进","请进，请坐。","Pase, siéntese."),
 ("考","我哥哥考上大学了。","Mi hermano entró a la universidad."),
 ("快","火车很快，两个小时就到了。","El tren es rápido, en dos horas se llega."),
 ("离","我家离学校很近。","Mi casa está cerca del colegio."),
 ("路上","在路上，我看见了一只小猫。","En el camino vi un gatito."),
 ("门","请关门，外面很冷。","Cierra la puerta, afuera hace frío."),
 ("门口","我在学校门口等你。","Te espero en la entrada del colegio."),
 ("奶奶","我奶奶今年八十岁了。","Mi abuela tiene ochenta años este año."),
 ("鸟","那只鸟在唱歌。","Ese pájaro está cantando."),
 ("上去","你先上去，我一会儿就来。","Sube tú primero, yo voy en un ratito."),
 ("万","这个手机一万块钱。","Este celular cuesta diez mil."),
 ("忘","我忘了带手机。","Me olvidé de traer el celular."),
 ("洗","吃饭以前要洗手。","Antes de comer hay que lavarse las manos."),
 ("小时候","我小时候喜欢踢足球。","De niño me gustaba jugar fútbol."),
 ("姓","您贵姓？我姓王。","¿Cuál es su apellido? Me apellido Wang."),
 ("远","学校离我家不远。","El colegio no está lejos de mi casa."),
 ("着","门开着，你进来吧。","La puerta está abierta, entra."),
 # palabras de HSK 1 y HSK 2 que no tenían ninguna frase (para el Complemento HSK 2)
 ("白天","白天我在学校，晚上在家。","De día estoy en el colegio, en la noche en casa."),
 ("大学生","我哥哥是大学生。","Mi hermano es estudiante universitario."),
 ("看病","我头疼，要去医院看病。","Me duele la cabeza, tengo que ir al hospital a consultar."),
 ("面条儿","我想吃一碗面条儿。","Quiero comer un plato de fideos."),
 ("那边","厕所在那边。","El baño está por allá."),
 ("这边","请来这边坐。","Por favor, siéntese por aquí."),
 ("听见","你听见了吗？外面有人说话。","¿Oíste? Afuera hay gente hablando."),
 ("外边","外边很冷，快进来。","Afuera hace frío, entra rápido."),
 ("问题","老师，我有一个问题。","Profe, tengo una pregunta."),
 ("小朋友","小朋友们在公园玩儿。","Los niños juegan en el parque."),
 ("小学生","小学生八点上课。","Los escolares de primaria entran a clases a las ocho."),
 ("中学生","我妹妹是中学生。","Mi hermana es estudiante de secundaria."),
 ("雪","下雪了，外面很白。","Está nevando, afuera todo está blanco."),
 ("一半","这个电影我看了一半。","Vi la mitad de esta película."),
 ("有些","有些人喜欢喝茶，有些人喜欢喝咖啡。","A algunos les gusta el té y a otros el café."),
 ("坏","我的手机坏了。","Mi celular se echó a perder."),
 ("晴","今天是晴天，天气很好。","Hoy está despejado, hace buen tiempo."),
]

# estructuras gramaticales de HSK 2 (las de hsk2/index.html §3 y las más frecuentes del examen)
G = [
 ("比","他比我高。","Él es más alto que yo."),
 ("比","今天比昨天冷。","Hoy hace más frío que ayer."),
 ("比","这件衣服比那件贵。","Esta prenda es más cara que aquella."),
 ("比","哥哥比我大三岁。","Mi hermano es tres años mayor que yo."),
 ("比","妹妹比我矮一点儿。","Mi hermana es un poco más baja que yo."),
 ("没有","我的汉语没有他好。","Mi chino no es tan bueno como el suyo."),
 ("了","我昨天买了一个新手机。","Ayer compré un celular nuevo."),
 ("了","天气热了。","Ya hace calor."),
 ("了","我吃了饭就去学校。","En cuanto como, voy al colegio."),
 ("过","你去过北京吗？","¿Has ido a Beijing?"),
 ("过","我没吃过榴莲。","Nunca he comido durián."),
 ("着","他手里拿着一本书。","Tiene un libro en la mano."),
 ("着","他在门口站着。","Está parado en la entrada."),
 ("得","他说得很好。","Él habla muy bien."),
 ("得","她唱得非常好听。","Ella canta muy lindo."),
 ("得","你跑得真快！","¡Corres muy rápido!"),
 ("得","我写得不太好。","No escribo muy bien."),
 ("得","他汉语说得比我好。","Habla chino mejor que yo."),
 ("得","他踢足球踢得很好。","Juega muy bien al fútbol."),
 ("离","公园离这儿有两公里。","El parque está a dos kilómetros de aquí."),
 ("离","医院离车站很近。","El hospital está muy cerca de la estación."),
 ("从…到","从我家到学校要二十分钟。","De mi casa al colegio se demora veinte minutos."),
 ("因为…所以","因为下雨，所以我们不去公园了。","Como llueve, no iremos al parque."),
 ("因为…所以","因为他生病了，所以没有来上课。","Como se enfermó, no vino a clases."),
 ("虽然…但是","虽然这个电影很长，但是很有意思。","Aunque la película es larga, es muy interesante."),
 ("虽然…但是","虽然我不会说，但是我听得懂。","Aunque no sé hablarlo, lo entiendo al oírlo."),
 ("快要…了","快要下雨了，我们回家吧。","Está por llover, volvamos a casa."),
 ("快要…了","他快要二十五岁了。","Está por cumplir veinticinco años."),
 ("快要…了","电影快要开始了。","La película está por empezar."),
 ("快要…了","我们快要到了。","Estamos por llegar."),
 ("来 / 去","他回家去了。","Se fue a casa."),
 ("来 / 去","他跑过来了。","Vino corriendo."),
 ("来 / 去","我们上去吧。","Subamos."),
 ("来 / 去","请进来！","¡Pase, por favor!"),
 ("一边…一边","他一边吃饭一边看电视。","Come mientras ve televisión."),
 ("先…再","你先洗手，再吃饭。","Primero lávate las manos y luego come."),
 ("又…又","这个菜又好吃又便宜。","Este plato es rico y barato."),
 ("一…就","他一回家就看电视。","Apenas llega a casa, ve televisión."),
 ("正在","他正在打电话。","Está hablando por teléfono."),
 ("别","别说话，老师来了。","No hables, viene la profe."),
 ("是…的","你是怎么来的？我是坐地铁来的。","¿Cómo viniste? Vine en metro."),
 ("能 / 会 / 可以","这里不能游泳。","Aquí no se puede nadar."),
 ("能 / 会 / 可以","我会说一点儿汉语。","Hablo un poco de chino."),
 ("能 / 会 / 可以","你可以帮我吗？","¿Me puedes ayudar?"),
 ("怎么样","你的新工作怎么样？","¿Cómo va tu trabajo nuevo?"),
]

# textos cortos para leer y copiar
T = [
 "我叫巴斯帝，我今年二十四岁。我住在智利，我在智利工作。|Me llamo Basti y tengo 24 años. Vivo en Chile y trabajo en Chile.",
 "我每天早上六点起床，七点吃早饭，八点去上班。|Todos los días me levanto a las seis, desayuno a las siete y voy a trabajar a las ocho.",
 "我们每个星期六上中文课，从十点上到十二点五十。|Cada sábado tenemos clase de chino, de diez a doce cincuenta.",
 "我很喜欢踢足球。我十一岁就开始踢了，已经踢了十年了。|Me gusta mucho jugar fútbol. Empecé a los once y ya llevo diez años jugando.",
 "今天天气很好，我和朋友去公园玩儿。我们吃了水果，还一起唱了歌。|Hoy hace buen tiempo, fui al parque con mis amigos. Comimos fruta y también cantamos juntos.",
 "我有一个妹妹，她今年十二岁。她喜欢画画，也喜欢唱歌。|Tengo una hermana de doce años. Le gusta dibujar y también cantar.",
 "昨天我给妈妈买了一个新手机。她很高兴，说：“谢谢你！”|Ayer le compré un celular nuevo a mi mamá. Estaba feliz y dijo: «¡Gracias!»",
 "老师问我：“你是什么时候开始学汉语的？”我说：“我是去年十二月开始的。”|La profe me preguntó: «¿Cuándo empezaste a estudiar chino?» Dije: «Empecé en diciembre del año pasado.»",
 "外面下雨了，我们在家看电影吧。你想看什么？|Afuera llueve, veamos una película en casa. ¿Cuál quieres ver?",
 "我的同学阿隆索个子很高，他非常喜欢运动，每个星期六都去踢足球。|Mi compañero Alonso es muy alto, le encanta el deporte y cada sábado va a jugar fútbol.",
 "A：请问，医院怎么走？B：一直往前走，就在那个商店旁边。|A: Disculpe, ¿cómo llego al hospital? B: Siga derecho, está justo al lado de esa tienda.",
 "A：你吃饭了吗？B：已经吃过了，你呢？A：我还没吃呢，我们一起去饭馆吧。|A: ¿Ya comiste? B: Sí, ya comí, ¿y tú? A: Yo todavía no, vamos juntos al restaurante.",
]

TONES = {}
def sy(text):
    out=[]; tones=[]
    for ch in text:
        if re.match(r'[㐀-鿿]', ch):
            p = pinyin(ch, style=Style.TONE3, v_to_u=True, neutral_tone_with_five=True)[0][0]
            tones.append(int(p[-1]) if p[-1].isdigit() else 5)
        else: tones.append(0)
    return tones
def py_line(text):
    M={'a':'āáǎà','e':'ēéěè','i':'īíǐì','o':'ōóǒò','u':'ūúǔù','ü':'ǖǘǚǜ'}
    def mark(s):
        t=int(s[-1]); b=s[:-1]
        if t==5: return b
        i=b.find('a')
        if i<0: i=b.find('e')
        if i<0 and 'ou' in b: i=b.find('o')
        if i<0:
            for k in range(len(b)-1,-1,-1):
                if b[k] in 'iouü': i=k; break
        return b[:i]+M[b[i]][t-1]+b[i+1:]
    P={'，':',','。':'.','！':'!','？':'?','：':':','；':';'}
    toks=[]   # (carácter, sílaba con tono numérico | None)
    for ch in text:
        if re.match(r'[\u3400-\u9fff]', ch):
            toks.append((ch, pinyin(ch, style=Style.TONE3, v_to_u=True, neutral_tone_with_five=True)[0][0]))
        else: toks.append((ch, None))
    # pinyin con contexto (heterónimos) — pypinyin decide mejor mirando la frase completa
    ctx=[x[0] for x in pinyin(text, style=Style.TONE3, v_to_u=True, neutral_tone_with_five=True, errors=lambda x: ['']*len(x))]
    k=0; syl=[]
    for ch,_ in toks:
        if re.match(r'[\u3400-\u9fff]', ch):
            syl.append((ch, ctx[k])); 
        else: syl.append((ch, None))
        k+=1
    # alinear: ctx tiene un elemento por carácter (errors devuelve '' para no-chinos)
    out=[]
    for i,(ch,s) in enumerate(syl):
        if s is None: out.append((ch,None)); continue
        nxt=next((x for c,x in syl[i+1:] if x), None)
        nt=int(nxt[-1]) if nxt and nxt[-1].isdigit() else 0
        prev = syl[i-1][0] if i else ''
        if ch=='不' and nt==4: s='bu2'
        elif ch=='一' and nxt and prev not in '十二三四五六七八九第':   # 十一, 第一: se queda yī
            s = 'yi2' if nt==4 else 'yi4'
        elif ch=='长': s='chang2'          # en estas frases 长 siempre es «largo»
        elif ch=='得': s='de5'             # partícula estructural
        out.append((ch,s))
    res=[]; cur=[]
    for i,(ch,s) in enumerate(out):
        if s and ch=='儿' and i and out[i-1][0] in '点孩会玩这那哪' and cur:
            cur[-1]+='r'; continue
        if s: cur.append(mark(s))
        else:
            if cur: res.append(' '.join(cur)); cur=[]
            if ch in P:
                if res: res[-1]+=P[ch]
            elif ch.strip() and ch not in '“”（）': res.append(ch)
    if cur: res.append(' '.join(cur))
    return ' '.join(res)

items=[]
bad=[]
for k,hz,es in E:
    if k not in hz: bad.append((k,hz))
    items.append(dict(k=k,hz=hz,py=py_line(hz),es=es))
for k,hz,es in G: items.append(dict(k=k,hz=hz,py=py_line(hz),es=es,gram=True))
for t in T:
    hz,es=t.split('|'); items.append(dict(k='',hz=hz,py=py_line(hz),es=es,text=True))
print('palabras que no aparecen en su frase:',bad)
json.dump(items,open(sys.argv[1],'w',encoding='utf-8'),ensure_ascii=False,indent=1)
for it in items[:6]+items[60:64]+items[-4:]: print(it['hz'],'|',it['py'])
print(len(items))
