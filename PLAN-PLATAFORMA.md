# Plan de mejora de la plataforma de apuntes de chino (B1, B2, B3, I1)

Síntesis de 12 especialistas, 4 enriquecedores por nivel, 3 diseñadores y 2 jueces. Todo sale de los informes de los agentes. Lo que ninguno verificó está marcado en la sección 8.

## 1. Visión

Queremos una plataforma que funcione como un curso conectado y no como 38 páginas sueltas. Cada concepto (了, 会/能/可以, 要/想, clasificadores, tiempo) tiene un recorrido visible B1→I1, con chips «visto en / se retoma en» generados desde un `concept-index.json`.

Cada clase se puede usar como autoevaluación: tapar pinyin, español o hanzi, y un botón «Practica esta clase». Hay un repaso espaciado sobre todo lo visto.

El dashboard dice la verdad sobre el HSK 2: qué palabras y estructuras ya se vieron y cuáles faltan. Con el examen a 3-6 semanas, primero va lo que sube la nota (datos correctos, práctica activa, huecos de gramática) y después la estética.

## 2. Hallazgos transversales (verificados por los agentes)

**Datos que mienten**
- `stats.json` marca HSK 1 = 150/150 (100%) y HSK 2 = 103/202 (51%). `hsk1-data.json` tiene 150 de las 300 palabras de `vocab_hsk1.json`. El campo `clases` de `hsk2-data.json` solo contiene Intermedio 1 (cuenta I1: 204).
- Hay 99 palabras HSK 2 con `clases` vacío, varias ya enseñadas: 已经, 长, 过, 离, 跟.
- `hsk1/hsk2-data` y `vocab.json` no tienen I1 C08-C09. `intermedio1/index.html` y el árbol de `index.html` llegan solo a clase07. El audio de I1 está en ~22% de los `.hz` (88/385 en C08, 34/131 en C09).
- El criterio de «visto» no está unificado. Los especialistas obtuvieron 154, 125 o 163 según el método, y la cifra de 162 incluye falsos positivos de caracteres sueltos. Un agente estima ~125-130 con el criterio estricto. Es una estimación, no una medición.
- Las insignias HSK de I1 son incoherentes con las listas: 觉得, 件, 可以 llevan «HSK 2» pero están en `vocab_hsk1`. B2 y B3 tienen 0 insignias.

**Contradicciones**
- B1 `cap08` l.70-74: «Yī qiān / Yī wàn / Yībǎi wàn» (debería ser yì/yí). También `cap05` l.56 (yí gè), `cap06` l.52 (yì běn) y `cap03` l.67 (bú yào). B2, B3 e I1 aplican bien el sandhi (un agente no encontró errores).
- B1 `cap08` dice «二万» frente a 两千/两万 en I1 C06 §8.
- Enlaces rotos: I1 C01 ~l.355 («变调 del 一») e I1 C02 l.1081 (不 neutro) apuntan a B3 C03 §13, que solo trata 3+3 y 不, no el 一 ni el 不 neutro.
- 只 se explica distinto en B2 C06 («pares») y en I1 C01 (media pareja frente a 双).
- Publicado a medias: B2 C08 §8 («Sección por completar»: 店 习 同). Hay voseo reportado en B2 C08/C09 (memorizá, sabés, podés).

**Repeticiones sin puente**
- 会/能/可以: ~8 secciones. La mejor definición es B2 C08 §7, e I1 C04 (~l.402) no la enlaza.
- 要/想: B1 cap03, B2 C06 §8, I1 C02 §7, I1 C03 §1.
- Progresivo 在/正在/呢: B2 C07 §5, B3 C04 §14, B3 C05 §1. I1 no lo retoma.
- 了: B1 cap07/cap09, B3 C03 §9, C06, C07 §7, C08 §5, I1 C04, C08 §10. Solo B3 C09 §13 resume y solo cubre «pasado». B3 C03 §9 usa el marco por función y C06/C07 el marco por posición.
- Edad: 4 lugares (B1 cap09, B2 C06 §10, B3 C08, I1 C04). Fechas: B2 C03 §8-10 repetido casi literal en C04 §1-5. Regla 个 con tiempo: I1 C05 §1 y C09 con ejemplos distintos.

**Huecos para el HSK 2** (sin sílabo local, ver sección 8)
- 0 apariciones en las clases de: 更, 越来越, 虽然, 如果, 应该, 需要, 或者, 其实, 快要.
- 比 comparativo solo está anunciado en I1 C01 l.305-306. 把 estructura solo está anunciada en I1 C03 l.128-129.
- 着, 又 y 一直 aparecen en 1-2 frases sueltas. 过 solo en I1 C08 §10 (en tablas, no en diálogo). 离 solo en un ejemplo de I1 C09.
- 小时 se usa sin definir (I1 C02 ~l.1020). No hay tabla «punto (点) vs duración (小时)».
- Funciones comunicativas: 点菜, 菜单, 买单, 左转, 右转, 生日快乐, 邀请 con 0 apariciones. 不好意思 y 麻烦 con 0 en las clases (el resto de la cortesía está en B1 cap02).
- 或者 aparece como distractor en `simulacro-data.json` sin haberse enseñado.

**Conexión y herramientas**
- B2 tiene 0 enlaces a otros niveles. B3 C02/C03/C04/C06 también 0. Los enlaces de I1 miran solo hacia atrás.
- `practica.html` lee `?clase=` pero solo I1 C09 enlaza a ella. `flashcards.html` tiene 3 mazos incrustados (56 tarjetas). `lluvia` y `typing` usan solo `vocab_hsk1.json`. `listening` usa `vocab_listening.json` (346 ítems, sin nivel).
- B1 no está en `practica-data.json`, el buscador, listening ni flashcards.
- El toggle de pinyin está copiado inline en cada página. No oculta el pinyin de los diálogos, que van mezclados con el español en `<em>pinyin — español</em>` (626 de 640 líneas).
- No hay modo oscuro. Fallan AA: h2.green 2.87, h2.gold 3.0, h2.blue 4.3, nav h3 2.85, footer 1.84, .beyond 4.04.
- `radicales.json` no tiene 礻/示 aunque B2 C09 §9 los enseña. `charRads` omite ~184 caracteres practicados (的 了 年 用 电 面 新…). `escritura-data.json` llega solo a I1 C07.

## 3. Decisiones tomadas

| Decisión | Opción | Razón | Origen |
|---|---|---|---|
| ¿Migrar B1 a clase.css? | No. Corregir contenido, añadir enlaces hacia adelante; puente CSS mínimo después. | Contenido cerrado, formato distinto, riesgo de regresión sin ganancia para el examen. | Ambos jueces, nivel B1 |
| Enlaces cruzados | Generados por `clase.js` desde `concept-index.json` curado a mano, validado en `check_site.py`. Los manuales de I1 se conservan. | A mano se desactualiza. Los roles pedagógicos no se derivan solos. | Ambos jueces |
| Fuente de datos | `practica-data.json` (con id `nivel/claseNN` y B1) más `concept-index.json` y `clases.json`. El resto se deriva por script. | Evita las cuatro fuentes con criterios distintos. | Ambos jueces |
| Listas canónicas HSK | 3.0: `vocab_hsk1` (300) + `vocab_hsk2` (199). `hsk1-data` queda como legado 2.0. | El examen es 3.0. | Juez impacto, especialista de vocabulario |
| Criterio de «visto» | Multicarácter por subcadena de `.hz`; monocarácter por `.hz` exacto o entrada de vocab. | Evita falsos positivos. | Especialista de vocabulario |
| Desacuerdo: V01 (tokens y modo oscuro) | Ahora, solo los 6 contrastes y `:focus-visible`. Tokens y modo oscuro después. | El juez de viabilidad lo puso «ya» y el de impacto «después». Lo que no es contraste o foco no mueve el examen. | Resolución mía |
| Desacuerdo: V02/V03 (toggle y tapar) | Toggle único en `clase.js` y tapar sobre tablas: ahora. Migración de diálogos: piloto en 2-3 clases y luego generalizar. | Ambos jueces dicen alto valor. La migración tiene riesgo (` — ` múltiples). | Síntesis |
| Desacuerdo: audio sin key (edge) | No decidir yo. Pasa a Basti (sección 9). | Mezcla de voces frente a la regla de Lily. | Juez viabilidad |
| Desacuerdo: tablas acumuladas | Páginas delgadas. Ampliar `hsk1/07` y `hsk1/08`, hub de 了 antes del examen. | Evita una tercera fuente de verdad. | Ambos jueces |
| Progreso del alumno | `progreso.js` en `localStorage` con try/catch y exportar/importar JSON, solo cuando haya una herramienta que lo consuma. | El estado es por dispositivo. | Ambos jueces |
| Estructuras HSK 2 | Presentarlas como «probables» y verificarlas con el 样卷 antes de dedicarles tiempo. | No hay sílabo oficial en el repo. | Especialista de currículo |
| Cambios estructurales | Fases pequeñas, commits separados, piloto en B2 C06, B3 C05, I1 C08, scripts idempotentes con `--dry-run`. Commitear lo pendiente antes. | Un error en el CSS/JS compartido se propaga a 27 páginas. | Juez viabilidad |

## 4. Interpolación de contenido

| Qué se conecta | Cómo | Ejemplo concreto |
|---|---|---|
| Mapa de conceptos | `chino/concept-index.json` con ~28 conceptos y `recorrido:[{c, sec, rol}]` | 会: B2 C01 §1 → B2 C03 §5 → B2 C08 §7 (canónica) → B3 C03 §6 (futuro) → I1 C04 |
| Chips «visto en / se retoma en» | `clase.js` los inyecta tras el h2, con color por nivel | En B2 C06 §8 (要 vs 想): «continúa en B3 C04 §3 · I1 C03 §1» |
| Hub de 了 | Una página con 5 usos y enlaces a cada sección | Completada, cambio de estado, con cantidad, 太…了/不…了, 已经…了 |
| Modales y futuro | Tabla única 想 → 要 → 会 con el mismo verbo | 去北京 en las tres columnas; I1 C04 se vuelve un repaso con enlace |
| Progresivo | Tabla 正在 / 在…呢 / 呢 / 没在 | Enlazar B3 C05 de vuelta a B2 C07 §5 |
| Clasificadores | Ampliar `hsk1/07` con «visto en clase», 双/把/张/支/份 y regla de decisión | Resumen único en lugar de las tres tablas parciales |
| Tiempo y números | Tabla «punto / duración / frecuencia» y tabla de 个 con unidades de tiempo | 七点 / 七个小时; 天·年 sin 个, 月·星期·小时 con 个; definir 小时 |
| Números | «Escalera de números» con la regla 二/两 | 两千, 两万, 一百一十, yì/yí |
| Cambios de tono | Una página con 3+3, 不, 一 y neutro (léxico, de uso, gramatical) | Se arregla el enlace roto de I1 C01 |
| Fechas y edad | Ficha de fechas y «hilo de la edad» desplegable | Fusiona B2 C03 §8-10 con C04 §1-5; 几岁 → 多大 → 二十多岁 → 满十八岁 |
| Partículas | Ampliar `hsk1/08` con 吧, 啊, 过, 着 | Marcar 着 y 过 como «más allá de HSK 2» con `.beyond` |
| Datos HSK | `clases` regeneradas con todos los niveles y tres estados por palabra | Vista en clase · solo ejemplo de `ejemplos-hsk2.json` · pendiente |
| Radicales | Familias por radical entre niveles; añadir 示/礻 | 礼 社 祖 祝 福 神 desde B2 C09 |

## 5. Mejoras visuales y de aprendizaje

**Visuales**

| Mejora | Impacto/Esfuerzo | Archivos |
|---|---|---|
| Corregir 6 contrastes AA y `:focus-visible` | 4/1 | `assets/clase.css` |
| Tokens CSS y modo oscuro (V01 completo) | 5/3 | `clase.css`, `clase-b1.css` |
| Chips «visto en» (V05/N5) | 5/3 | `clase.js`, `clase.css`, `concept-index.json` |
| Navegación: breadcrumb, TOC sticky, anterior/siguiente (V04/N2) | 4/3 | `clase.js`, `clases.json` |
| `.box.cultura` y `.box.recap` | 4/2 | `clase.css`, `scripts/migrate_cultura.py` |
| Badges HSK generados (V08) | 4/3 | `scripts/gen_badges.py` |
| Moldes coloreados `.molde` y `.box.contraste` | 3/2 | `clase.css` |
| Tarjeta de palabra y «palabras de esta clase» (V09) | 4/3 | `clase.js`, `practica-data.json` |
| Barra de cobertura HSK 2 en `hsk2/index.html` y dashboard | 4/2 | `hsk2/index.html`, `index.html` |

**Aprendizaje**

| Mejora | Impacto/Esfuerzo | Archivos |
|---|---|---|
| Datos HSK honestos (N1 + N7) | 5/1-3 | `gen_vocab.py`, `gen_hsk_progreso.py`, `gen_stats.py`, `hsk*-data.json` |
| Toggle único y tapar pinyin/español/hanzi (P1/V02/V03) | 5/3 | `clase.js`, `clase.css`, `scripts/migrar_dialogos.py` |
| Banco de contrastes (P4), ~80 ítems curados | 5/3 | `contrastes.html`, `contrastes.json` |
| Repaso SRS unificado (P3) sobre `progreso.js` (P2) | 5/4 | `repaso.html`, `assets/progreso.js` |
| Mini-bloques de gramática HSK 2 en las próximas clases | 5/3 | clases nuevas, `ejemplos-hsk2.json` |
| «Practica esta clase» (P5) | 4/2 | `clase.js` |
| Listening y flashcards desde `practica-data` + `mapping.json` (P6) | 4/3 | `listening.html`, `flashcards.html` |
| Escritura activa con HanziWriter quiz (P9) | 4/4 | `escritura.html`, `gen_escritura.py` |
| Tonos por patrón y pares mínimos (P7) | 4/3 | `tonos.html` |

## 6. Mejora por nivel y clase

**B1** (cerrado; no migrar)
1. Corregir pinyin de 一/不 y 二万 → 两万.
2. Convertir `capapendice` en la hoja de gramática B1→I1 con «dónde se amplía».
3. Enlaces hacia adelante y chips en cap03, 05, 06, 07, 09; luego incorporar B1 al corpus.
- Ganan más: **cap08** (contradicciones), **cap07** (origen de 了/的/在/也), **capapendice** (semilla del cheat sheet).

**B2**
1. Cerrar B2 C08 §8, añadir 示/礻 y quitar el voseo.
2. Fusionar fechas (C03 §8-10, C04 §1-5, C05 §6-7) en una ficha enlazada.
3. Declarar C08 §7 como definición canónica de 会/能/可以 y añadir enlaces hacia adelante en las 9 clases.
- Ganan más: **C08**, **C06** (clasificadores, 二/两, cajas culturales, índice largo), **C03/C04** (fechas), **C09** (示/礻, 囗).

**B3**
1. Hub de 了 y puentes en C03 §9, C07 §7, C09 §13.
2. Completar C03 §13 con el 一 y el 不 neutro, que arregla los enlaces rotos de I1.
3. Tablas de modales y progresivo, y enlaces cruzados (C02, C03, C04 y C06 con 0).
- Ganan más: **C03**, **C06/C07** (了), **C01** (小时, punto vs duración), **C08/C09** (audio de frases: 1/37 y 0/48).

**I1**
1. Cerrar C08 y C09 en el pipeline.
2. Cubrir 比/更, 着, 离, 或者 vs 还是 y 虽然…但是 en las próximas clases.
3. Poner en I1 las cajas canónicas y enlazar desde las demás en lugar de redefinir; mapa de tonos desde C04.
- Ganan más: **C08** (sin pipeline; §10 sin diálogo), **C06** (24 secciones, bloques, 囗 a repaso), **C01** (cumplir lo anunciado de 比), **C04** (能/可以/会 a repaso) y **escritura.html** (C08-C09).

## 7. Hoja de ruta por fases

Las horas son estimaciones mías, no medidas por los agentes. Antes de cualquier fase: commitear lo pendiente del repo.

**Fase 1 (una sesión, ~5-6 h): datos honestos y correcciones**
| Tarea | Criterio de aceptación |
|---|---|
| Cerrar I1 C08-C09: `gen_vocab.py`, cards en `intermedio1/index.html`, árbol de `index.html`, `hsk1/hsk2-data` | Buscador encuentra 已经 y 长. Las cards existen. |
| `gen_hsk_progreso.py`: `clases` con todos los niveles y denominadores 300/199 | Dashboard HSK 1 ≠ 100%. 已经, 长, 过, 离 con clases. Cálculo documentado. |
| Correcciones de contenido: B1 一/不, 二万, B2 C08 §8, voseo, 示/礻 en `radicales.json`, regla del 一 y 不 neutro en B3 C03 §13 | grep de «Yī qiān» da 0. Los enlaces de I1 C01/C02 llegan a una sección que lo explica. |
| Contraste AA (6 pares) y `:focus-visible` | Los pares ≥ 4.5:1. |
| Botón «Practica esta clase» en `clase.js` | Enlaza a `practica.html?clase=…` en B2/B3/I1. |
| Ejecutar `gen_stats.py` y `check_site.py` | Sin avisos de desactualizado. |

**Fase 2 (~8-10 h): práctica activa**
- Toggle único en `clase.js` y tapar sobre tablas (CSS). Piloto de migración de diálogos en B3 C02/C04 con `--dry-run` y reporte de fallos.
  - Aceptación: con «sin pinyin» los diálogos piloto lo ocultan. Imprimir muestra todo.
- Banco de contrastes (~80 ítems, con enlace a la sección).
  - Aceptación: cada error muestra explicación y enlace.
- Hub de 了 y ficha «punto/duración» (con 小时 definido).
- Mini-bloques HSK 2 (比/更, 或者 vs 还是, 虽然…但是, 快要…了, 离/从/往, 着/过), una por sábado, tras confirmar con el 样卷.

**Fase 3 (~10-12 h): conexión**
- `concept-index.json` con script semilla, roles a mano y validación en `check_site.py`.
- Chips en B2 y B3 C01-C06 primero. Tablas acumuladas (clasificadores, modales, progresivo, tonos). `temas.html` opcional.

**Fase 4 (~10-14 h, si queda tiempo): SRS y escucha**
- `progreso.js` y `repaso.html` (versión mínima: HSK 2 pendiente + clase actual, con exportar JSON).
- Listening y flashcards desde `practica-data`. Escritura activa y `escritura-data` con C08-C09.

**Fase 5 (después del examen)**
- Tokens y modo oscuro completos, navegación unificada, badges generados, cultura, P7, puente CSS de B1, buscador por sección.

**Cierre de clase (checklist nuevo)**
- `gen_vocab` → `gen_practica` → `gen_hsk_progreso` → `gen_stats` → `check_site`.
- Añadir la clase a `concept-index.json` y `clases.json`, y regenerar `escritura-data`.
- Anotar una anécdota ancla.
- Nota: `gen_frases` se mencionó en el encargo, pero ningún agente verificó cómo se integra. Hay que revisarlo al implementar.

## 8. Qué se descarta, riesgos y qué no se verificó

**Descartado**
- Migrar B1 completo: costoso y riesgoso sobre contenido cerrado.
- Grafo visual de conceptos, mapa de calor, burbujas A/B, reloj SVG, tooltips de sandhi: poco retorno de aprendizaje antes del examen.
- Línea de tiempo de clases (N8) y marcas «repasada» (P8): poco valor para un solo alumno y dependen de `localStorage`.
- Reescribir ejemplos de B2/B3 con los personajes de Basti. Fichas de personajes, diario de clase, álbum de 成语, página «Situaciones»: curación continua con poco efecto en el examen. Se rescata lo barato: una anécdota ancla por clase.

**Riesgos y mitigación**
- Un cambio en `clase.css` o `clase.js` rompe las 27 clases: pilotos en 3 clases, commits separados y revertibles.
- La migración de diálogos falla con ` — ` múltiples: script idempotente con informe y revisión manual de los casos.
- `localStorage` puede estar vacío o ser por dispositivo: try/catch y exportar/importar.
- El chip depende de `fetch`: si el JSON falla, la página se ve igual sin chips. Mapear por id de h2, no por texto.
- Falsos positivos al calcular «visto»: criterio estricto y cálculo visible.
- Enseñar estructuras que no caen en el examen: verificar contra el 样卷.
- Ya hay cambios sin commitear en el repo (C08, C09, pizarra, simulacro).

**No verificado por ningún agente**
- No hay sílabo oficial HSK 3.0 nivel 2 en el repo. La lista de estructuras (比/更, 虽然, 快要, 或者, 离/从/往, 着, 过) y los caracteres que se piden escribir se basan en la tradición HSK, no en una fuente cargada.
- La fecha del examen no está registrada. La pregunta «¿Cuándo rinde?» sigue abierta en `PLAN-SIMULACRO-HSK2.md` l.145.
- El modo quiz de HanziWriter no se comprobó en este sitio.
- Los contrastes de las cajas `.box` y de las herramientas en modo oscuro no se midieron.
- La lista de ~28 conceptos usa posiciones de sección tomadas de conteos de caracteres. Hay que confirmarlas con los id de los h2.
- La cifra de 199 vs 202 vs 198 en HSK 2 no está conciliada.
- Los conteos de grep son brutos y pueden incluir usos no gramaticales (先生, 比赛, 把 clasificador).
- No se leyeron las 38 clases completas. Los hallazgos vienen de grep y lecturas dirigidas.

## 9. Decisiones que le tocan a Basti

1. **Audio de I1 (~2200 textos sin MP3, sin `ELEVENLABS_API_KEY`).**
   - Opciones: (a) conseguir la key y generar con Lily; (b) usar voz edge (`gen_simulacro_edge.py`) para las frases; (c) dejar el fallback del navegador.
   - Recomendación: (b) para las frases cortas de I1 C06-C09 y Lily para las palabras sueltas cuando haya key. Si te importa una sola voz, (a).
2. **Qué estructuras de HSK 2 se estudian y cómo.**
   - Opciones: (a) esperar a que la profe las dicte; (b) estudiarlas por tu cuenta con `ejemplos-hsk2.json`; (c) pedirle el temario a la profe.
   - Recomendación: (c) más (b) para 比/更, 或者 vs 还是 y 虽然…但是 mientras tanto.
3. **Alcance antes del examen.**
   - Opciones: (a) solo Fases 1-2; (b) Fases 1-3; (c) todo.
   - Recomendación: (a) y, si sobra tiempo, el SRS mínimo de la Fase 4. Lo visual queda para después.
4. **Corregir B1 y los textos de la profe.**
   - Opciones: (a) corregir pinyin y 二万 con una nota; (b) dejar B1 tal cual.
   - Recomendación: (a), son 6-7 celdas y evitan que veas dos pinyin distintos para lo mismo.
5. **Dónde guardar el progreso del repaso.**
   - Opciones: (a) `localStorage` con exportar/importar JSON; (b) un backend (hay API Docker en el VPS).
   - Recomendación: (a). Sin servidor basta con exportar el JSON al cambiar de dispositivo.