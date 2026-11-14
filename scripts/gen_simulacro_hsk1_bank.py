#!/usr/bin/env python3
"""Escribe chino/hsk1/simulacro-data.json: banco ORIGINAL del simulacro HSK 1 (vocabulario HSK 1; mismas partes que el de HSK 2).
Las frases son de Claude, provisionales hasta que Basti las revise con la profe.
    python3 scripts/gen_simulacro_hsk1_bank.py
"""
import json, os
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'chino', 'hsk1', 'simulacro-data.json')

def pic(*o): return [list(x) for x in o]

l1 = [  # oración → imagen
 ("我喝水。", "Bebo agua.", [("💧","agua"),("🍚","arroz"),("📖","libro")], 0),
 ("这是我的书。", "Este es mi libro.", [("📖","libro"),("🐱","gato"),("🚗","coche")], 0),
 ("我有一只猫。", "Tengo un gato.", [("🐶","perro"),("🐱","gato"),("🐟","pez")], 1),
 ("我想吃苹果。", "Quiero comer una manzana.", [("🍎","manzana"),("🍞","pan"),("🍵","té")], 0),
 ("他在看电视。", "Él está viendo televisión.", [("📺","televisión"),("📱","teléfono"),("💻","computador")], 0),
 ("我坐出租车去学校。", "Voy a la escuela en taxi.", [("🚕","taxi"),("✈️","avión"),("🚲","bicicleta")], 0),
 ("今天下雨。", "Hoy llueve.", [("🌧️","lluvia"),("☀️","sol"),("❄️","nieve")], 0),
 ("我喜欢这个杯子。", "Me gusta este vaso.", [("🥛","vaso"),("🍚","arroz"),("👕","ropa")], 0),
 ("她是我的老师。", "Ella es mi profesora.", [("👩‍🏫","profesora"),("👨‍⚕️","médico"),("👨‍🍳","cocinero")], 0),
 ("我在商店买东西。", "Compro cosas en la tienda.", [("🛒","tienda"),("🏫","escuela"),("🏥","hospital")], 0),
]
l2 = [  # diálogo → imagen
 ([("男","你喝什么？"),("女","我喝茶。")], "—¿Qué tomas? —Té.", [("🍵","té"),("🥛","leche"),("☕","café")], 0),
 ([("女","你吃米饭吗？"),("男","不吃，我想吃面条。")], "—¿Comes arroz? —No, quiero fideos.", [("🍜","fideos"),("🍚","arroz"),("🍞","pan")], 0),
 ([("男","你们去哪儿？"),("女","我们去医院。")], "—¿Adónde van? —Al hospital.", [("🏥","hospital"),("🏫","escuela"),("🛒","tienda")], 0),
 ([("女","你有猫吗？"),("男","没有，我有一只狗。")], "—¿Tienes gato? —No, tengo un perro.", [("🐶","perro"),("🐱","gato"),("🐟","pez")], 0),
 ([("男","你怎么去学校？"),("女","我坐公共汽车。")], "—¿Cómo vas a la escuela? —En bus.", [("🚌","bus"),("🚕","taxi"),("🚲","bicicleta")], 0),
 ([("女","今天天气怎么样？"),("男","很热。")], "—¿Cómo está el clima? —Hace calor.", [("☀️","calor"),("❄️","frío"),("🌧️","lluvia")], 0),
 ([("男","你在做什么？"),("女","我在看书。")], "—¿Qué haces? —Leo un libro.", [("📖","leer"),("📺","ver tele"),("🛏️","dormir")], 0),
 ([("女","你想买什么？"),("男","我想买一个杯子。")], "—¿Qué quieres comprar? —Un vaso.", [("🥛","vaso"),("👕","ropa"),("📱","teléfono")], 0),
 ([("男","你妈妈做什么工作？"),("女","她是医生。")], "—¿En qué trabaja tu mamá? —Es médica.", [("👩‍⚕️","médica"),("👩‍🏫","profesora"),("👩‍🍳","cocinera")], 0),
 ([("女","现在几点？"),("男","现在三点。")], "—¿Qué hora es? —Las tres.", [("🕒","3:00"),("🕕","6:00"),("🕘","9:00")], 0),
]
l3 = [  # diálogo + pregunta
 ([("男","你好，你叫什么名字？"),("女","我叫李明。")], "女的叫什么？", "—¿Cómo te llamas? —Li Ming.", ["李明","王明","小明"], 0),
 ([("女","你家有几口人？"),("男","四口人。")], "他家有几口人？", "—¿Cuántas personas hay en tu casa? —Cuatro.", ["四口","三口","五口"], 0),
 ([("男","明天星期几？"),("女","明天星期五。")], "明天星期几？", "—¿Qué día es mañana? —Viernes.", ["星期五","星期四","星期六"], 0),
 ([("女","这个多少钱？"),("男","二十块。")], "这个多少钱？", "—¿Cuánto cuesta? —Veinte yuanes.", ["二十块","十二块","两块"], 0),
 ([("男","你在哪儿工作？"),("女","我在医院工作。")], "女的在哪儿工作？", "—¿Dónde trabajas? —En el hospital.", ["医院","学校","商店"], 0),
 ([("女","你会说汉语吗？"),("男","会，我说得不太好。")], "男的汉语怎么样？", "—¿Hablas chino? —Sí, no muy bien.", ["说得不太好","说得很好","不会说"], 0),
 ([("男","你爸爸在家吗？"),("女","不在，他在学校。")], "爸爸在哪儿？", "—¿Tu papá está en casa? —No, está en la escuela.", ["学校","家","商店"], 0),
 ([("女","你喜欢什么水果？"),("男","我喜欢苹果。")], "男的喜欢什么？", "—¿Qué fruta te gusta? —Las manzanas.", ["苹果","西瓜","水"], 0),
 ([("男","今天几月几号？"),("女","今天十月五号。")], "今天几号？", "—¿Qué fecha es hoy? —5 de octubre.", ["五号","十号","十五号"], 0),
 ([("女","你想喝点儿什么？"),("男","一杯水，谢谢。")], "男的想喝什么？", "—¿Qué quieres beber? —Un vaso de agua, gracias.", ["水","茶","咖啡"], 0),
]
r1 = [
 ("我喝一杯茶。", "Tomo una taza de té.", [("🍵","té"),("🍎","manzana"),("📖","libro"),("🐱","gato")], 0),
 ("我家有一只小狗。", "En mi casa hay un perrito.", [("🐶","perro"),("🐱","gato"),("🍚","arroz"),("🚗","coche")], 0),
 ("他在打电话。", "Él está llamando por teléfono.", [("📞","llamar"),("📺","ver tele"),("🛏️","dormir"),("🍚","comer")], 0),
 ("我们坐飞机去北京。", "Vamos a Beijing en avión.", [("✈️","avión"),("🚌","bus"),("🚲","bicicleta"),("🚕","taxi")], 0),
 ("今天很冷。", "Hoy hace mucho frío.", [("❄️","frío"),("☀️","calor"),("🌧️","lluvia"),("🍎","manzana")], 0),
 ("我在看书。", "Estoy leyendo.", [("📖","leer"),("🍜","comer fideos"),("🛏️","dormir"),("⚽","fútbol")], 0),
 ("我想吃米饭。", "Quiero comer arroz.", [("🍚","arroz"),("🍞","pan"),("🍵","té"),("🥛","leche")], 0),
 ("她是医生。", "Ella es médica.", [("👩‍⚕️","médica"),("👩‍🏫","profesora"),("👩‍🍳","cocinera"),("👧","niña")], 0),
]
r2 = [
 ("我（　）学生。", "Soy estudiante.", ["是","有","在","吗"], 0),
 ("你（　）什么名字？", "¿Cómo te llamas?", ["叫","是","好","大"], 0),
 ("他不（　）家。", "Él no está en casa.", ["在","有","是","去"], 0),
 ("我家（　）四口人。", "En mi casa somos cuatro.", ["有","是","在","很"], 0),
 ("你喝茶（　）？", "¿Tomas té?", ["吗","呢","的","了"], 0),
 ("这是我（　）书。", "Este es mi libro.", ["的","吗","了","不"], 0),
 ("今天天气（　）好。", "Hoy el clima está muy bueno.", ["很","是","有","在"], 0),
 ("我们明天（　）学校。", "Mañana vamos a la escuela.", ["去","是","有","好"], 0),
 ("我（　）汉语。", "Hablo chino.", ["说","看","吃","坐"], 0),
 ("你想（　）什么？", "¿Qué quieres comer?", ["吃","有","在","大"], 0),
]
r3 = [
 ("你好吗？", "¿Cómo estás?", ["我很好，谢谢。","我是学生。","我在家。","我叫王明。"], 0),
 ("你叫什么名字？", "¿Cómo te llamas?", ["我叫小李。","我是中国人。","我很好。","我二十岁。"], 0),
 ("你是哪国人？", "¿De qué país eres?", ["我是智利人。","我在学校。","我很好。","我不去。"], 0),
 ("你家有几口人？", "¿Cuántos son en tu casa?", ["我家有三口人。","我有三个。","我三岁。","我在家。"], 0),
 ("现在几点？", "¿Qué hora es?", ["现在八点。","今天八号。","八个人。","八块钱。"], 0),
 ("这个多少钱？", "¿Cuánto cuesta?", ["五块。","五个人。","五点。","五号。"], 0),
 ("你在哪儿工作？", "¿Dónde trabajas?", ["我在学校工作。","我是医生。","我很忙。","我不会。"], 0),
 ("你喜欢吃什么？", "¿Qué te gusta comer?", ["我喜欢吃面条。","我喜欢你。","我在吃饭。","我是老师。"], 0),
 ("你会说汉语吗？", "¿Hablas chino?", ["会，一点儿。","是，我是。","在，他在。","有，我有。"], 0),
 ("明天星期几？", "¿Qué día es mañana?", ["明天星期三。","明天三点。","三个人。","三块钱。"], 0),
]
r4 = [
 ("我叫小明，我是中国人。我家有四口人：爸爸、妈妈、姐姐和我。爸爸是医生，妈妈是老师。", "★ 小明的妈妈是：", "Me llamo Xiao Ming… Mi papá es médico, mi mamá es profesora.", ["老师","医生","学生"], 0),
 ("今天星期六，天气很好。我和朋友去商店买东西。我买了一个杯子和两个苹果。", "★ 我买了：", "Hoy es sábado… compré un vaso y dos manzanas.", ["杯子和苹果","书和水","衣服和茶"], 0),
 ("我现在在北京学习汉语。我很喜欢中国菜，我爱吃米饭和面条。", "★ 我在哪儿学习汉语？", "Ahora estudio chino en Beijing… me encantan arroz y fideos.", ["北京","学校","家"], 0),
 ("明天是我的生日。我想请朋友来我家吃饭。妈妈做饭，爸爸买水果。", "★ 谁做饭？", "Mañana es mi cumpleaños… mamá cocina, papá compra fruta.", ["妈妈","爸爸","朋友"], 0),
 ("我有一只小猫，它很喜欢睡觉。它不吃米饭，它吃鱼。", "★ 小猫喜欢：", "Tengo un gatito que ama dormir; no come arroz, come pescado.", ["睡觉","看书","喝茶"], 0),
 ("现在是下午三点。爸爸在家看电视，妈妈在商店，我在学校。", "★ 爸爸在做什么？", "Son las tres de la tarde… papá ve tele en casa.", ["看电视","工作","买东西"], 0),
]
w1 = [  # (carácter, componente dado, opciones, idx, es)
 ("好","女",["子","日","口","木"],0,"bueno"),("明","日",["月","目","田","白"],0,"claro; mañana"),
 ("休","亻",["木","水","火","土"],0,"descansar"),("请","讠",["青","月","日","田"],0,"por favor"),
 ("妈","女",["马","口","小","大"],0,"mamá"),("河","氵",["可","日","木","火"],0,"río"),
 ("饭","饣",["反","木","石","月"],0,"comida; arroz"),("喝","口",["曷","日","月","木"],0,"beber"),
 ("你","亻",["尔","木","日","口"],0,"tú"),("她","女",["也","日","口","木"],0,"ella"),
]
w2 = [  # (texto con hueco, pinyin, carácter, es)
 ("我（　）中国人。","shì","是","Soy chino."),("你（　）什么名字？","jiào","叫","¿Cómo te llamas?"),
 ("我（　）五口人。","yǒu","有","Tengo cinco en mi familia."),("今天天（　）很好。","qì","气","Hoy el clima está muy bueno."),
 ("我想（　）水。","hē","喝","Quiero beber agua."),("他在（　）校学习。","xué","学","Estudia en la escuela."),
 ("我们去商（　）。","diàn","店","Vamos a la tienda."),("谢谢，不客（　）。","qì","气","Gracias, de nada."),
 ("我爱我的（　）妈。","mā","妈","Quiero a mi mamá."),("明天（　）见！","zài","再","¡Hasta mañana!"),
]
bank = {
 'l1':[dict(say=s,es=e,opts=pic(*o),ans=a) for s,e,o,a in l1],
 'l2':[dict(say=[list(x) for x in s],es=e,opts=pic(*o),ans=a) for s,e,o,a in l2],
 'l3':[dict(say=[list(x) for x in s],q=q,es=e,opts=o,ans=a) for s,q,e,o,a in l3],
 'r1':[dict(text=t,es=e,opts=pic(*o),ans=a) for t,e,o,a in r1],
 'r2':[dict(text=t,es=e,opts=o,ans=a) for t,e,o,a in r2],
 'r3':[dict(text=t,es=e,opts=o,ans=a) for t,e,o,a in r3],
 'r4':[dict(text=t,star=s,es=e,opts=o,ans=a) for t,s,e,o,a in r4],
 'w1':[dict(char=c,given=g,opts=o,ans=a,es=e) for c,g,o,a,e in w1],
 'w2':[dict(text=t,py=p,ans=a,es=e) for t,p,a,e in w2],
}
json.dump(bank, open(O,'w',encoding='utf-8'), ensure_ascii=False, indent=1)
print({k:len(v) for k,v in bank.items()})
