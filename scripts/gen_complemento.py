#!/usr/bin/env python3
"""Genera chino/intermedio1/complemento-hsk2.html: el «Complemento HSK 2», una página con el formato de las clases que cubre
lo que las clases todavía no han visto del examen (palabras de HSK 1 y HSK 2 + estructuras).

Lee chino/hsk-progreso.json (campo sin_clase: palabras que ninguna clase ha visto), los datos de chino/vocab_hsk1|2.json y las frases
de ejemplo de chino/ejemplos-hsk2.json (escritas por Claude, no por la profe: ver scripts/gen_ejemplos_hsk2.py).
Falla si alguna palabra de sin_clase no está asignada a una sección (para no dejar huecos al cambiar las listas).

    python3 scripts/gen_hsk_progreso.py     # (calcula sin_clase)
    python3 scripts/gen_complemento.py      # escribe la página
    python3 scripts/gen_hsk_progreso.py     # (ahora cuenta el complemento como «cubierto»)
"""
import html
import json
import os
import re
import sys

CHINO = "chino"
OUT = os.path.join(CHINO, "intermedio1", "complemento-hsk2.html")


def load(rel):
    return json.load(open(os.path.join(CHINO, rel), encoding="utf-8"))


EMO = re.compile("[\U0001F000-\U0001FAFF⌀-⏿☀-➿️‍⬀-⯿]")
esc = html.escape

# ───────── secciones de estructuras (con explicación) ─────────
GRAM = [
    dict(id="s1", color="", titulo="🆚 比 y 没有 — comparar", ks=["比", "没有"], words=[], intro="""
<div class="box structure">
  📐 <code>A + 比 + B + adjetivo</code> → <span class="hz">他比我高。</span> «Él es más alto que yo».<br>
  📐 <code>A + 没有 + B + adjetivo</code> → <span class="hz">我的汉语没有他好。</span> «Mi chino no es tan bueno como el suyo».
</div>
<div class="box warn">
  ⚠️ Con 比 el adjetivo va <strong>sin 很</strong>: ❌ <span class="hz">他比我很高</span> → ✅ <span class="hz">他比我高</span>.
  Para decir <em>cuánto</em> más, se pone detrás: <span class="hz">高一点儿</span> «un poco más» · <span class="hz">高多了</span> «muchísimo más».
</div>"""),
    dict(id="s2", color="green", titulo="🔗 虽然…但是… — aunque…, pero…", ks=["虽然…但是"], words=["虽然"], intro="""
<div class="box structure">
  📐 <code>虽然 + A，但是 + B</code> → <span class="hz">虽然今天很冷，但是我想去跑步。</span>
</div>
<div class="box note">
  📝 En español basta uno de los dos («aunque hace frío, quiero correr» <em>o</em> «hace frío, pero quiero correr»); en chino
  se ponen <strong>los dos</strong>: <span class="hz">虽然</span> al principio y <span class="hz">但是</span> antes de la segunda parte.
</div>"""),
    dict(id="s3", color="blue", titulo="⏳ 快要…了 — estar a punto de", ks=["快要…了"], words=["快要"], intro="""
<div class="box structure">
  📐 <code>快要 + verbo / número / adjetivo + 了</code> → <span class="hz">火车快要开了。</span> «El tren está por salir».
</div>
<div class="box note">
  📝 También se dice <span class="hz">要…了</span> y <span class="hz">就要…了</span> (más cercano en el tiempo). El <span class="hz">了</span> final es obligatorio:
  <span class="hz">他快要二十五岁了</span> «está por cumplir 25».
</div>"""),
    dict(id="s4", color="gold", titulo="📌 着 — estado que continúa", ks=["着"], words=["着"], intro="""
<div class="box structure">
  📐 <code>verbo + 着</code> → <span class="hz">门开着。</span> «La puerta está abierta» (quedó así y sigue así).
</div>
<div class="box warn">
  ⚠️ 着 describe un <strong>estado que se mantiene</strong> (<span class="hz">他手里拿着一本书</span> «tiene un libro en la mano»),
  <strong>no</strong> una acción que ocurre ahora: eso es <span class="hz">在</span> / <span class="hz">正在</span> (<span class="hz">他正在打电话</span>).
</div>"""),
    dict(id="s5", color="purple", titulo="↗️ Verbos de dirección con 来 / 去", ks=["来 / 去"], words=["过来", "过去", "进去", "起来", "上来", "下来", "下去"], intro="""
<div class="box structure">
  📐 <code>verbo + 来</code> = el movimiento viene <strong>hacia quien habla</strong> · <code>verbo + 去</code> = <strong>se aleja</strong> de quien habla.
</div>
<div class="box tip">
  💡 Mira la pareja: <span class="hz">上来</span> «sube (hacia mí)» ↔ <span class="hz">上去</span> «sube (alejándose)»; <span class="hz">下来</span> ↔ <span class="hz">下去</span>;
  <span class="hz">进来</span> ↔ <span class="hz">进去</span>; <span class="hz">过来</span> «ven para acá» ↔ <span class="hz">过去</span> «anda para allá».
  <span class="hz">起来</span> no es dirección: «levantarse» (<span class="hz">快起来吧</span>) o «ponerse a…».
</div>"""),
    dict(id="s6", color="gray", titulo="➡️ 往 · 跟 · 次 · 位 · 这样 / 那样", ks=[], words=["往", "跟", "次", "位", "这样", "那样"], intro="""
<div class="box grammar">
  • <span class="hz">往</span> + dirección + verbo: <span class="hz">往前走</span> «sigue hacia adelante».<br>
  • <span class="hz">跟</span> + persona: <span class="hz">跟朋友一起</span> «con un amigo»; <span class="hz">跟…说</span> «decirle a…».<br>
  • <span class="hz">次</span> es el clasificador de <strong>veces</strong>: <span class="hz">去过两次</span> «he ido dos veces» (después del verbo).<br>
  • <span class="hz">位</span> es el clasificador <strong>cortés</strong> para personas: <span class="hz">您几位？</span> «¿cuántas personas son?».<br>
  • <span class="hz">这样 / 那样</span> «así (como esto / como eso)»: <span class="hz">这样做</span>.
</div>"""),
]

# ───────── secciones de vocabulario ─────────
VOC = [
    dict(id="s7", color="", titulo="👦👧 Personas", words=["男孩儿", "女孩儿", "小孩儿", "姓", "姓名"]),
    dict(id="s8", color="green", titulo="📦 Cosas, lugares y asuntos", words=["爱好", "词", "机票", "门票", "票", "鸟", "鱼", "事情", "题", "酒店", "药店", "网上"]),
    dict(id="s9", color="blue", titulo="🏃 Acciones", words=["帮", "打开", "懂", "等", "动", "记得", "进", "考", "跑", "完", "忘", "希望", "洗", "笑", "站", "走", "上网", "出国", "出门", "打车", "开学", "过年"]),
    dict(id="s10", color="gold", titulo="🌤️ Cómo está algo", words=["坏", "近", "快", "快乐", "慢", "晴", "远", "不好意思", "没意思"]),
    dict(id="s11", color="gray", titulo="🕐 Tiempo", words=["从小", "时", "一会儿"]),
    dict(id="s12", color="purple", titulo="1️⃣ Palabras de HSK 1 que faltaban", hsk1=True, words=[
        "白天", "雪", "早", "第", "还", "有些", "一半", "外", "外边", "那边", "这边", "歌", "事", "问题", "面条儿", "看病", "听见", "玩",
        "大学生", "小朋友", "小学生", "中学生"]),
]


def main():
    prog = load("hsk-progreso.json")
    sin = {"hsk1": set(prog["hsk1"]["sin_clase"]), "hsk2": set(prog["hsk2"]["sin_clase"])}
    v1 = {w["hz"]: w for w in load("vocab_hsk1.json")}
    v2 = {w["hz"]: w for w in load("vocab_hsk2.json")}
    ej = load("ejemplos-hsk2.json")

    # todas las palabras pendientes deben tener sección
    asignadas = set()
    for sec in GRAM:
        asignadas |= set(sec["words"])
    for sec in VOC:
        asignadas |= set(sec["words"])
    pend = (sin["hsk1"] | sin["hsk2"]) - asignadas
    if pend:
        sys.exit("ERROR: palabras sin sección en gen_complemento.py: " + " ".join(sorted(pend)))
    extra = asignadas - (sin["hsk1"] | sin["hsk2"])
    if extra:
        print("aviso: ya vistas en clase (se muestran igual):", " ".join(sorted(extra)), file=sys.stderr)

    def info(hz):
        if hz in v2 and hz in sin["hsk2"]:
            return v2[hz], "hsk2", "HSK 2"
        if hz in v1:
            return v1[hz], "hsk1", "HSK 1"
        w = v2.get(hz)
        return w, "hsk2", "HSK 2"

    def ejemplos_de(sec_words, ks):
        out, vistos = [], set()
        for k in ks:                                     # frases de la estructura
            for e in ej:
                if e.get("gram") and e["k"] == k and e["hz"] not in vistos:
                    vistos.add(e["hz"]); out.append(e)
        for w in sec_words:                              # una frase por palabra
            cand = [e for e in ej if not e.get("gram") and not e.get("text") and (e["k"] == w)] or \
                   [e for e in ej if not e.get("text") and w in e["hz"]]
            for e in cand:
                if e["hz"] not in vistos:
                    vistos.add(e["hz"]); out.append(e); break
        return out

    def tabla_palabras(words):
        filas = []
        for hz in words:
            w, nivel, etiqueta = info(hz)
            es = esc(EMO.sub("", w["es"]).strip()) if w else ""
            filas.append(f'  <tr><td class="hz">{esc(hz)}</td><td class="pinyin-col">{esc(w["py"])}</td><td>{es} <span class="{nivel}">{etiqueta}</span></td></tr>')
        return '<table>\n  <tr><th>Hanzi</th><th class="pinyin-col">Pinyin</th><th>Español</th></tr>\n' + "\n".join(filas) + "\n</table>\n"

    def tabla_frases(frases):
        if not frases:
            return ""
        filas = [f'  <tr><td class="hz">{esc(e["hz"])}</td><td class="pinyin-col">{esc(e["py"])}</td><td>{esc(e["es"])}</td></tr>' for e in frases]
        return '<h3>✏️ Frases de ejemplo</h3>\n<table>\n  <tr><th>Hanzi</th><th class="pinyin-col">Pinyin</th><th>Español</th></tr>\n' + "\n".join(filas) + "\n</table>\n"

    secciones, indice = [], []
    for sec in GRAM + VOC:
        words = sec["words"]
        frases = ejemplos_de(words, sec.get("ks", []))
        cls = f' class="{sec["color"]}"' if sec["color"] else ""
        body = [f'<h2 id="{sec["id"]}"{cls}>{sec["titulo"]}</h2>']
        if sec.get("intro"):
            body.append(sec["intro"].strip())
        if words:
            body.append(tabla_palabras(words).rstrip())
        body.append(tabla_frases(frases).rstrip())
        secciones.append("\n\n".join(b for b in body if b))
        indice.append(f'    <li><a href="#{sec["id"]}">{sec["titulo"]}</a></li>')

    n1, n2 = len(sin["hsk1"]), len(sin["hsk2"])
    page = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Complemento HSK 2 · Apuntes Chino</title>
<link rel="stylesheet" href="/assets/clase.css">
</head>
<body>

<header>
  <h1>Complemento HSK 2</h1>
  <p>Lo que las clases todavía no han visto · <a href="/intermedio1/" style="color:#e74c3c">← Volver al índice</a> · <a href="/hsk2/" style="color:#e74c3c">HSK 2</a></p>
</header>

<div class="box tip" style="margin-bottom: 24px;">
  📚 <strong>Qué es esto:</strong> una página de refuerzo con <strong>{n2} palabras de HSK 2</strong> y <strong>{n1} de HSK 1</strong> que ninguna clase ha visto todavía
  (según las listas del examen nuevo: HSK 1 de 300 palabras y HSK 2 de 199), más las estructuras gramaticales que faltaban
  (比, 虽然…但是, 快要…了, 着 y los verbos de dirección). Con esto el dashboard muestra el HSK <strong>cubierto</strong>
  (clases + complemento); «visto en clase» se cuenta aparte.<br>
  ⚠️ <strong>Contenido provisional:</strong> las frases de ejemplo las escribió Claude (no la profe) y se ajustarán cuando se revise el temario.
  🖨️ <a href="/intermedio1/practica.html" style="color:#1976d2;"><strong>Hoja de práctica de escritura</strong></a> ·
  📝 <a href="/hsk2/simulacro.html" style="color:#1976d2;"><strong>Simulacro HSK 2</strong></a>
</div>

<nav>
  <h3>Índice</h3>
  <ol>
{chr(10).join(indice)}
  </ol>
</nav>

<!-- ═══════════════════════════════════════════════════════════════ -->

{chr(10).join(chr(10) + s + chr(10) for s in secciones)}
<div style="display: flex; justify-content: space-between; margin-top: 40px; padding: 16px; background: #fff; border-radius: 10px; border: 1px solid #e5e5e5;">
  <a href="/intermedio1/clase09.html" style="color: #c0392b; text-decoration: none;">← Clase 09</a>
  <a href="/intermedio1/" style="color: #c0392b; text-decoration: none;">↑ Índice</a>
  <a href="/hsk2/" style="color: #c0392b; text-decoration: none;">HSK 2 →</a>
</div>

<footer>Complemento HSK 2 · generado por scripts/gen_complemento.py · <a href="https://basti.cl" style="color:inherit">basti.cl</a></footer>

<button class="pinyin-toggle" onclick="document.body.classList.toggle('hide-pinyin'); this.textContent = document.body.classList.contains('hide-pinyin') ? '👁 Mostrar pinyin' : '🙈 Ocultar pinyin';">🙈 Ocultar pinyin</button>

<!-- Sin `window.audioMap` inline: clase.js hace fallback a /audio/mapping.json. Audio de las frases: scripts/gen_audio_edge.py.
     Los hanzi NO llevan <a> a mano: clase.js los enlaza solo a dong-chinese.com. -->
<script src="/assets/clase.js"></script>
</body>
</html>
'''
    open(OUT, "w", encoding="utf-8").write(page)
    total_filas = sum(len(s["words"]) for s in GRAM + VOC)
    print(f"{OUT}: {len(GRAM) + len(VOC)} secciones, {total_filas} palabras ({n2} HSK 2 + {n1} HSK 1 sin clase), {len(page) // 1024} KB")


if __name__ == "__main__":
    main()
