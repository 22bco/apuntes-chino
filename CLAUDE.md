# Apuntes Chino — Contexto para Claude

## 📖 PRIMERO: lee CONTEXT.md
Antes de explorar archivos, lee `CONTEXT.md` en la raíz del proyecto.
Tiene toda la info clave: estructura, convenciones HTML, sistema de audio (ElevenLabs),
deploy, preferencias del usuario, etc. **Ahorra muchísimos tokens.**

## Estado actual
**🆕 INTERMEDIO 1 (中级一) — arrancó el sábado 8 de agosto de 2026.**
Nivel nuevo en `chino/intermedio1/`. **Clase 09 ✅ CERRADA (14 de noviembre de 2026) — `chino/intermedio1/clase09.html`** (9 secciones: repaso de
送给/给…买, 长 y el dragón, 很长时间/很久/好久, 多长时间, 多 + adjetivo para medidas, 我不在阿根廷工作, repaso de 长 con el
cabello largo/corto, 两 vs 二). **Clase 08 ✅ CERRADA (24 de octubre de 2026; el 17 no hubo clase) —
`chino/intermedio1/clase08.html`**, tema «recibir / regalar»: §1 我送妈妈衣服 · 送给 · 给妹妹买 (买 no lleva doble
complemento), §2 接 (接电话, 接朋友, 我要去接朋友, 接听, par 接↔送) … hasta §13 (detalle en «Estado actual / en qué quedamos», al final). Ese día: **Pizarra v6** (`pinyinv6.html`,
predictor con `ime-dict.txt` de `scripts/gen_ime_dict.py` + traducción automática); el index enlaza la v6. **Clase 07 ✅ CERRADA (10 de octubre de 2026) — 14 secciones en
`chino/intermedio1/clase07.html`**: §1 左边的那本新书是谁的 (orden antes del sustantivo; respuesta con el
nombre 左边是巴斯帝的书 — **el nombre chino de Basti es 巴斯帝**), §2 那个/那两个是我的, §3 diálogo de la taza
(看见…了吗, 哪个 vs 那个, 给你), §4 的 a fondo (6 usos + cuándo no va + 的/得/地), §5 铅笔 y 支, §6 什么颜色的手机,
§7 我看一下 / 我问一下老师吧 / 问问, §8 verbo + 一下 con 9 verbos, §9 你真好 / 今天天气真好, §10 repaso C06 §11,
§11 palabras de 4 caracteres + 成语 爱不释手, §12 trazos 横折斜钩 (飞 风) y 弯钩 (狗 猫), §13 手/扌, §14 杯/别/刀(刂).
Al cerrarla: cards de C05-07 en `intermedio1/index.html`, árbol en `index.html`, `vocab.json` con I1 04-07
(nuevo `scripts/gen_vocab.py`, reutilizable), `hsk1/hsk2-data.json` con I1 04-07 (criterio: palabra de >1
carácter dentro de algún `.hz`, o `.hz` exacto, o entrada de vocab), tarjetas nuevas en `radicales.html`
«Visto en clase» (`#visto-en-clase`). Ese día también: `pinyinv3.html` tiene traducción al español con clic
derecho sobre la tarjeta (`card.tr`; Translator API de Chrome o glosa del diccionario), y el modal de
`radicales.html` mantiene la fila de relacionados + «Ver todos animados». **Audio pendiente** de C04-07
(sin `ELEVENLABS_API_KEY`). Próxima: Clase 08.

**Clase 03 ✅ CERRADA (5 de septiembre de 2026; el 29 de
agosto no hubo clase, profe enferma) — 12 secciones en `chino/intermedio1/clase03.html`**,
armada en vivo: §1 你要去哪儿 (要 vs 想, + 下午要去剪头发 y «me cortaron mal el pelo» 剪得不好/剪坏了,
con un `<details>` del meme de 31 Minutos sin `.hz`), §2 加油 (echar aceite, 加油站, 我会加油的;
salió porque Basti contó que su proyecto de título es este sitio), §3 我不想去 + 学校/商店/饭店/图书馆
(+ ejercicio de diapositiva 我不想学习，我想和朋友去踢足球), §4 你们班谁最高 / 我最高 / 谁的汉语最好 /
我的同学阿隆索 (Alonso = 阿隆索), §5 谁的衣服最贵 (李亮 128 · 钟鹏 110 · 王明 99 块, 一百一十), §6
你最喜欢吃什么水果 (comunes + raras: 火龙果 榴莲 荔枝 龙眼 山竹 红毛丹 杨桃 芒果 木瓜 椰子 菠萝 猕猴桃
百香果 柚子), §7 práctica de preguntas en 9 puntos (最想去哪儿, 十几个人 + 几 aproximado, 女生/男生谁最高,
车上有几个人 con 上 de lugar, 买几本书, 要不要买几个新的椅子 (个 vs 把), 你想买什么 + 一些 vs 几, 十个苹果 /
一斤, **posición de 多**: <10 → 三个多星期/五年多/六个多月, ≥10 → 十多个/二十多天 (diapositiva 语言点), 哥哥多大了
+ 二十多岁), §8 lista de palabras importantes (12 de las Clases 01-02 con link a su sección), §9 trazos
横折提 (讠 en 话/说) y 横折折折钩 (乃 en 奶/场) con **HanziWriter** (CDN jsdelivr, como radicales.html),
§10 acento 中重格式 (segunda sílaba fuerte: 冰箱 帮忙 打扰 高兴 旅游 可能 开始 考试; excepción tono neutro),
§11 起床, 吃药 vs 喝药 (sólido/líquido), 跑步, §12 生病/休息/一下 (esta última la agregó otra sesión en paralelo).
Cerrada
el 12 sep 2026: card en `intermedio1/index.html`, link desde Clase 02, `hsk1-data.json` (+61) y
`hsk2-data.json` (+22, más 生病/休息/一下 nuevas) con `intermedio1/clase03`, `vocab.json` reextraído
(116 entradas «I1 Clase 03» con `base/anchor/section`), stats regenerado. **Audio pendiente** (sin
`ELEVENLABS_API_KEY`): `python3 scripts/gen_audio.py chino/intermedio1/clase03.html` (fallback a
mapping.json; faltan MP3 de frases y de casi todas las frutas). Próxima: Clase 04.

**Buscador (5 sep 2026)**: `vocab.json` tiene backfill de B3 Clases 03-09 e I1 01-03 con `base/anchor/section`;
`buscador-core.js` expone `srcInfo/srcToUrl` (B2/B3/I1 + ancla) y `e.clases` con todas las procedencias;
`buscador.html` e `index.html` (top-8) muestran «Nivel · Clase · sección →» con link a la sección, y la
consulta del dashboard viaja a `/buscador.html?q=…`. `clase.css` tiene badge `.beyond` («más allá de HSK 2»).

**Clase 02 ✅ (22 de agosto de 2026; el 15 no
hubo clase) — 11 secciones en `chino/intermedio1/clase02.html`**, armada en vivo (Basti
dictó en pinyin) y ordenada en dos partes a pedido suyo: **Parte 1 · Repaso de la Clase
01** (§1 觉得 para opinar: 这件衣服好看 / 拉面很好吃 / 面包 / 九月去北京旅游最好, §2 想去北京
y 想 vs 觉得, §4 什么运动 con 功夫/足球 踢 vs 看/攀岩 y la escala 最喜欢›很›不太喜欢, §9
他叫什么名字 + 眼睛) y **Parte 2 · Lo nuevo** (§3 星期日有时间/没有/也没有, §5 一起 con
读课文/看书/去学校/运动/看电视/聚会 y el diálogo 下午我们一起踢足球吧→好啦, §6 我在家里, §7
要不要/不要, 要去旅游/上学 con 要 = «querer», 要不要买几把/一把新椅子 y el 几 de «unos
cuantos», §8 新的/旧的/二手, 很新/不太新, 旧 vs 老, §10 课文 del gato 桌子下面有一只猫 con
有 de existencia, 它, 漂亮, 多大了, 两个多月), §11 mapa de tonos + práctica. Los ids #s1-#s11
no siguen el orden visual (se reordenó después). `hsk1-data.json` (+46) y `hsk2-data.json`
(+29) ya tienen `intermedio1/clase02` en `clases`. **Audio pendiente** (sin
`ELEVENLABS_API_KEY` en el entorno): `python3 scripts/gen_audio.py chino/intermedio1/clase02.html`
— la clase no define `window.audioMap` (fallback a mapping.json).

**Clase 01 ✅ (12 secciones)**: §1 旅游 en
pasado (了/没) y deseo (想去…旅游, cadena deseo→movimiento→propósito), §3 el
superlativo 最 a fondo (es adverbio, no adjetivo; 最+adj / 最+verbo / 最…的+sust;
最好 = «más vale que»), 觉得 para opinar, los 12 meses (一月 vs 一个月, 上/这/下
个月) y el molde `[mes]去[lugar]旅游最好`, §7 la misma palabra como verbo y
sustantivo (我在旅游 / 旅游很好玩儿), §2 你们什么时候要孩子 (要/生/有孩子,
以后再说吧), §4 deportes con 踢 (pie) vs 打 (mano), §5 眼睛 con el clasificador
只 (el del gato) y el par 眼睛/眼镜, §6 手套 con 双 y 戴 vs 穿, §8 椅子 con 把 y
el resumen de clasificadores (只/双/把/张/件), §11 el 也 en sus dos usos
(«también», y 也不…也不… «ni… ni…»), §10 为什么…？→ 因为…所以 (gramática HSK 2),
§12 los radicales de cada carácter, §9 mapa de tonos + ejercicios. Lleva un
`<details>` escondido con la anécdota de 一般 → *jība* (sin `.hz`, para que no
entre al pipeline de audio/buscador).

La Clase 01 **no** define `window.audioMap` a propósito: `clase.js` hace fallback
a `/audio/mapping.json`, así el 🔊 funciona sin generar audio. Pendiente al
cerrar el nivel: `python3 scripts/gen_audio.py chino/intermedio1/clase01.html`
(faltan MP3 de ~15 palabras sueltas: 帽子 外套 眼镜 袜子 故宫 玩儿 戴 最贵
乒乓球 马马虎虎 紫禁城 国球…; la `ELEVENLABS_API_KEY` no está en el entorno). `scripts/gen_stats.py` ya incluye `intermedio1/` (glob de
clases, "última clase" y `words.i1` para vocab con `src` que empiece con `I1`).
Básico 3 quedó cerrado (9/9) en el dashboard.

**Básico 3 — Clase 08 (sábado 11 de julio de 2026) ✅ COMPLETA** — armada en vivo (Basti
dictó en pinyin, sección a sección). Archivo: `chino/basico3/clase08.html`.
Cubre: §1 上个星期/这个星期/下个星期 (la lógica 上/下 del tiempo que "cae"),
§2 上上个星期 (duplicar 上/下, escalera de 5 semanas, viaje a Curicó), §3
你在商场买什么了/我买了一杯咖啡 (在+lugar en pasado, 了 pegado con cantidad),
§4 我是坐飞机来的 (construcción 是…的 para enfatizar el cómo, 坐+vehículo),
§5 认识 vs 了解 (y la doble lectura de 了: le/liǎo), §6 el año dígito por
dígito con 年 (二零二六年, fecha completa 年→月→号→星期 con 星期六, nota 生日,
y 满: 明年我满十八岁), §7 你和李小姐是什么时候认识的 (是…的 con cuándo/dónde,
是 omitible en la pregunta, 小姐/什么时候/大学/同学, 这是在北京买的, negación
不是…的 con corrección, más práctica: 昨天下午/坐地铁/高楼), §8 这个汉字怎么写/
你会写吗 (会 de habilidad vs 会 futuro, escalera 认识→会读→会写). Al final hay
un `<details>` escondido con una grosería que enseñaron en broma (sin .hz a
propósito, para que no entre al pipeline de audio/buscador).

⚠️ **AUDIO PENDIENTE Clase 08**: Basti pidió "de momento sin audios". Hay ~84
textos sin MP3 (el audioMap tiene ~74 existentes). La `ELEVENLABS_API_KEY` no
estaba en el entorno de esa sesión (no existe `~/.zshenv`). Cuando haya key:
`python3 scripts/gen_audio.py chino/basico3/clase08.html`. Ojo: el regex del
script busca `const audioMap` pero las clases migradas usan `window.audioMap`
— en la sesión del 11 jul se rellenó el audioMap con un snippet Python aparte
(mismo patrón del script, apuntando a `window.audioMap`).

**Clase 07 (4 de julio) ✅ COMPLETA** (去哪儿了, 早上/上午, 买东西 y dónde va 了
con cantidad, 太…了, 啊 y sus 6 sonidos, 后 con hora exacta, 我饿了 de cambio de
estado, 16 palabras con mapa de tonos). **Clase 06 (27 de junio) ✅ COMPLETA** —
reconstruida de las diapositivas de la profe (Basti faltó; avisar siempre que el
origen es "diapositivas de la profe"). Su diálogo coincide a propósito con
Clase 07 §1/§3 (la profe repasó en vivo).

Básico 3: Clase 01 (la hora), Clase 02 (rutina del día), Clase 03 (clima, 会
futuro, 变调), Clase 04 (salud + 在…呢), Clase 05 (进行时, teléfono, 给, 没/不),
Clase 06 (了 en 3 formas, 后), Clase 07 (去哪儿了, 买东西), Clase 08 (semanas
上/下, 是…的, 认识/了解, 年, 满…岁). Próxima: Clase 09.

**Pendiente menor**: `chino/vocab.json` (corpus del buscador) quedó sin entradas
de B3 Clases 03-08 (la última src es "B3 Clase 02") — backfill pendiente si se
quiere que el buscador indexe ese vocabulario por clase.

**Nota de infraestructura**: hay un `PLAN-MEJORAS.md` en la raíz del repo con un
refactor de arquitectura en curso (CSS/JS compartido en `chino/assets/clase.css`
y `clase.js`, en vez de `<style>`/`<script>` inline por archivo). Las clases
01-05 y 07 de Básico 3 ya están migradas a ese patrón — usarlo también para
archivos nuevos (`<link rel="stylesheet" href="/assets/clase.css">` +
`<script>window.audioMap = {...};</script><script src="/assets/clase.js"></script>`
al final del body). El plan pide esperar a que cierre la Clase 07 antes de tocar
más archivos de clase — coordinar si hay otra sesión ejecutándolo en paralelo.

## Flujo de trabajo
- Basti dicta cada tema en pinyin → se arma la sección HTML siguiendo el formato.
- **Checklist al cerrar una clase**: ¿toca palabras/temas HSK 1? → actualizar
  `chino/hsk1/hsk1-data.json` (campo `clases`) y la página del tema en `chino/hsk1/`
  si aporta contenido nuevo. Ver sección "HSK 1 por temas" en CONTEXT.md.
- **Generar audio ElevenLabs (voz Lily) automáticamente para cada vocabulario nuevo,
  sin preguntar.** Script reusable: ejecutar desde la raíz del repo
  (`cd /Users/bchavez/Trabajos/apuntes-chino-1`). Extrae los `hz`, filtra contra
  `chino/audio/mapping.json`, genera los MP3 y actualiza el `audioMap` del HTML.
- **Regenerar el dashboard**: si la clase cambió `vocab.json`, `mapping.json`,
  `hsk1-data.json` o agregó una clase → correr `python3 scripts/gen_stats.py`
  (recalcula `chino/stats.json`, que alimenta el dashboard). El validador
  `check_site.py` avisa si quedó desactualizado.

## Formato
- Seguir el mismo estilo HTML de clase05.html (ver `CONTEXT.md` para detalles)
- Cada hanzi con link a dong-chinese.com
- Tablas con columnas: Hanzi | Pinyin | Español
- Pinyin toggle funcional
- Clases de color para h2: rojo default, .green, .blue, .gold, .gray
- Audio ElevenLabs (voz Lily) → ver script en CONTEXT.md

## Deploy
- Push a main despliega automáticamente a chino.basti.cl via GitHub Actions
- Los links absolutos en HTML usan `/` no `/chino/` (el root del nginx ya apunta a chino/)

## Estado actual / en qué quedamos
_Actualizado el 28 oct 2026 a partir de las sesiones del 26 sep al 24 oct 2026._

**Últimas clases de Intermedio 1** (clase los sábados, 10:00–12:50):
- **Clase 05 — sáb 26 sep 2026** ✅: 每天/每月/每年/每个 (每 + clasificador), clasificadores 本/分钟/个/家/块/年/月,
  他每天早上出去跑步，现在身体好多了; trazos 横撇弯钩 (阝: 队 阵) y 横折折撇 (及 级), origen de 生 y 高.
  Ese día también: generador de memes (`memes.html`, plantillas genéricas + chilenas de 31 Minutos) y la
  presentación motion de la Clase 04 (audio en `.m4a`).
- **Clase 06 — sáb 3 oct 2026** ✅: lugares del campus (图书馆, 体育馆, 操场, 医务室, 教学楼), 鼠标/谁的, 千,
  colores (§22, 8 colores + 还是), 课文 del cuarto rosado (§23), 办公室 (§24), 左边/右边. Nació la página
  `intermedio1/escritura.html` (escritura de caracteres, con buscador).
- **Clase 07 — sáb 10 oct 2026** ✅ cerrada y subida (commit `082f0e8`). Ese día hubo revisión multiagente
  (servidor, lingüística, auditoría técnica, code review, pedagogía) con commits `ceccf07` y `8984e89`.
- **Sáb 17 oct 2026: no hubo clase.** Se trabajó la Pizarra v4 → v5 y el CI de deploy.
- **Sáb 31 oct y 7 nov 2026:** sin clases anotadas.
- **Clase 09 — sáb 14 nov 2026** ✅ cerrada (`chino/intermedio1/clase09.html`, 9 secciones): repaso 送给/给…买, 长 y el dragón
  (排长龙), mucho tiempo (很长时间/很久/好久), 多长时间 (你在中国/智利工作多长时间了？已经三年多了), 多 + adjetivo
  (多长/多高/多大/多远), 我不在阿根廷工作, repaso de 长 con el pelo, 两 vs 二. Enlaza a `practica.html?clase=09`.
- **Clase 08 — sáb 24 oct 2026** ✅ cerrada (`chino/intermedio1/clase08.html`, 13 secciones):
  §1 送/送给/给…买, §2 接, §3 saludos según la hora (早上好/中午好/晚上好, 晚安), §4 请问·问路·问一下,
  §5 早上有你一个电话, §6 在运动场, §7 非常, §8 开始 (+ 就…了, 是…的), §9 frases útiles (公共卫生间, 演唱会,
  厕所在哪儿), §10 已经…了 / 过, §11 diálogo del fútbol (你是什么时候开始踢足球的？), §12 orden en las
  preguntas (el interrogativo va donde iría la respuesta), §13 长/短 (多长时间, 很长时间, 头发很长).

**Pizarra pinyin — versión vigente: v6** → `chino/pinyinv6.html` (https://chino.basti.cl/pinyinv6.html).
- Predictor con ~40 000 palabras (`chino/ime-dict.txt`, generado por `scripts/gen_ime_dict.py` desde
  CC-CEDICT), frases completas, iniciales (`nh` → 你好), aprende por navegador.
- Traducción automática al español: primero busca en las frases de los apuntes (`frases.json`), luego
  Translator API de Chrome / glosa del diccionario. Basti **no** quiere usar la API de Claude para traducir.
- v5 (commit `5ebc422`) sigue publicada; `pinyinv4.html` redirige a la v5. El index enlaza v2, v3 y v6.
- Modo «Pinyin flexible» (Menú, apagado por defecto: s/sh, z/zh, c/ch, n/l, an/ang…) incluido.

**Deploy (chino.basti.cl)**: push a main → GitHub Actions. Desde el 17 oct el workflow verifica sitio y
`/api/health` **desde el VPS** (Cloudflare bloquea al runner) con reintentos (`eeb5272`); la API
(`chino_api`, Docker) responde `{"ok":true}`. Último push: ver `git log` (14 nov 2026: cierre de C08-C09, HSK 2 y plataforma Fase 1).
Si el navegador muestra versión vieja: Cmd+Shift+R.

**Herramientas de HSK 2 (14 nov 2026)**: `hsk2/simulacro.html` (formato 3.0: 25 listening + 25 reading + 10 writing, banco
original de 92 preguntas en `simulacro-data.json`, audio edge-tts en `audio/hsk2/`), `intermedio1/practica.html` (hoja
imprimible de escritura, 500 palabras acumuladas + frases + gramática + textos; `ejemplos-hsk2.json` son frases de Claude,
no de la profe) y `PLAN-SIMULACRO-HSK2.md` / `PLAN-PLATAFORMA.md` (planes decididos por análisis multiagente).
**Decisiones de Basti (14 nov)**: rinde el HSK 2 en **3 a 6 semanas**, el examen es **en papel**, las palabras de clase se
etiquetan (interruptor «Solo HSK 2 oficial»), el chino nuevo lo revisan agentes + la profe, y el audio de I1 sin key usa
voces edge para las frases (Lily para palabras sueltas cuando haya key).

**Cerrar una clase (flujo vigente)**: `gen_vocab.py` → `gen_hsk_progreso.py` (progreso del HSK con criterio único; escribe
`hsk-progreso.json` y el campo `clases` de hsk1/hsk2-data) → `gen_complemento.py` (regenera el Complemento HSK 2 con lo que
las clases aún no han visto; si ya vieron una palabra, sale solo de la lista; después correr `gen_hsk_progreso.py` otra vez)
→ `gen_frases.py` → `gen_practica.py` → `gen_stats.py` → `gen_audio_edge.py` (frases; sin key; incluir el complemento) →
`check_site.py`; card en `intermedio1/index.html` y árbol de `index.html`.
**HSK en el dashboard (14 nov 2026)**: HSK 1 (300) y HSK 2 (199) 100 % «cubiertos» = en clase (278 y 132) + en el
`intermedio1/complemento-hsk2.html` (22 y 67; frases de Claude, contenido PROVISIONAL hasta que Basti revise el temario).
«Visto en clase» y «cubierto» se muestran por separado: no confundirlos.

**Pendientes / próximos pasos**
- **PLAN-PLATAFORMA.md** (14 nov): Fase 1 hecha (datos HSK honestos, cierre C08-C09, B1/B2/B3 corregidos, contraste AA,
  botón «Practicar esta clase»). Siguen Fase 2 (toggle único y tapar pinyin/español, banco de contrastes, hub de 了,
  mini-bloques de gramática HSK 2) y Fase 3 (`concept-index.json` y chips «visto en»).
- **Simulacro HSK 1** (14 nov): `hsk1/simulacro.html` (40 preguntas, misma mecánica que el de HSK 2; banco original de `scripts/gen_simulacro_hsk1_bank.py`; audio con `gen_simulacro_edge.py --nivel=1`). Frases provisionales hasta revisarlas con la profe. PDFs por nivel: `gen_practica_pdf.py --que hsk1|hsk2|hsk2f --trace`.
- **PLAN-SIMULACRO-HSK2.md**: Fase 1 hecha. Sigue la Fase 2 (ids y etiquetas en el banco, historial v2, repaso espaciado
  y modos «Hoy»/«Repasar errores») y luego el Lote 1 de ~40 preguntas (revisión de la profe).
- Estructuras de HSK 2 sin ver en clase (estudiarlas con `ejemplos-hsk2.json`): 比/更, 虽然…但是, 或者 vs 还是, 快要, 着.
  OJO: no hay sílabo oficial del HSK 3.0 nivel 2 en el repo; confirmar con el 样卷 o con la profe.
- Audio: las frases de I1 C01-C09 y del complemento ya tienen MP3 (edge-tts); faltan las palabras sueltas (Lily, cuando haya key).
- **Imprimir la hoja de práctica**: `python3 scripts/gen_practica_pdf.py` (PDFs en ~/Desktop/Practica HSK2/; opciones `--que`, `--clase`, `--trace`, `--dens d3`). Imprimir `practica.html` con cientos de ítems cuelga la vista previa de Chrome (diagnosticado el 14 nov).
- **Revisar el temario con la profe**: el Complemento HSK 2 y `ejemplos-hsk2.json` son provisionales.
- Ideas abiertas de la v6: reconocer caracteres dibujados a mano en la pizarra.
