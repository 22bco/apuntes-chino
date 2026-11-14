# Plan definitivo: simulacro HSK 2 de Basti

> **Decisiones de Basti (14 nov 2026):** rinde en **3 a 6 semanas** → fases 1 a 4 (la 5 si sobra tiempo) · el examen es **en papel** (Writing: teclear en el simulacro + trazos con `practica.html`) · palabras de clase **etiquetadas con interruptor** «Solo HSK 2 oficial» · el chino nuevo lo revisan **agentes + la profe** (Lote 1).
>
> **Avance:** ✅ Fase 1 hecha (14 nov): puntaje honesto, IME en Writing 2 + «Omitir», cola de audio, autosave y reanudar. Pendiente de Fase 1: el commit de línea base (requiere que Basti lo pida). ⏭️ Siguiente: Fase 2.


Base: Plan 3 (por incrementos), con injertos de los Planes 1 y 2. Los dos jueces lo eligieron (8,5 y 8,0). Nada se ejecutó en navegador, así que los números de línea y los bugs de IME, autoplay y emojis vienen de lectura estática de los diagnósticos.

## 1. Decisiones tomadas

| Decisión | Opción elegida | Razón | Origen |
|---|---|---|---|
| Plan base | Por incrementos: cada sesión se despliega sola | Menor riesgo de regresión y más realista para quien rinde pronto (~30 h frente a 38-46 h) | Plan 3; ambos jueces |
| Orden contenido vs modos | Contenido (validador + Lote 1) antes de mini-simulacro y punto débil | El juez de impacto lo pide explícitamente. Un modo adaptativo sobre 92 preguntas con ~41% de cobertura entrena el banco, no el HSK 2. El juez de viabilidad no lo contradice, así que no hay desacuerdo real | Juez impacto + Plan 1 |
| Metadatos del banco | Una sola migración: `id` inmutable, `tags`, `ok:true` en la opción correcta, `ans` derivado, `src`, `verified.by`. `why` solo en R2, R3, W1 y el Lote 1 | Sin id no hay Leitner. Sin tags el punto débil solo distingue 9 partes. Una sola pasada evita migrar dos veces. Los tags automáticos son ruidosos (no verificados), así que solo se confía en los revisados a mano | Plan 1 + Plan 3 |
| Lógica testeable | Extraer solo `sim-core.js` (Leitner, selección ponderada, puntaje) con test en node. Sin ES modules ni partir el resto del HTML | Cierra la debilidad de Plan 3 señalada por el juez de viabilidad, con ~2 h. Se rechaza el refactor completo de Plan 1 | Juez viabilidad + Plan 1 |
| Modos | Un botón «Hoy» como entrada principal, más pocos modos. Se rechazan los 7 modos de Plan 1 | Con poco tiempo, un solo botón es mejor. Ambos jueces criticaron la superficie de UI | Plan 1 recortado |
| Fidelidad del examen | Modo «Estricto» al final, con deadline absoluto por fase, pausas declaradas como aproximadas y `?debug=speed` | Entrena ritmo, no conocimiento. Las pausas oficiales no están verificadas (el sample no trae audio) | Plan 3 + Plan 2 |
| Exámenes fijos | Uno solo (Examen 1, 60 ids deduplicados), más el libre con semilla visible. El Examen 2 solo si sobra tiempo | Cada examen nuevo cuesta ~60 preguntas y ~50 MP3 con revisión sin hablante nativo. Un examen reproducible ya da comparabilidad | Plan 2 recortado |
| Formato A-F compartido | Fuera. Opcional al final solo `r2set` | Cuesta UI y datos, y entrena descarte, no conocimiento | Los 3 planes coinciden |
| Writing 2 | Teclear con el bug de IME corregido y permitir omitir. Práctica a mano con `practica.html` | No existe reconocedor libre gratuito fiable. HanziWriter quiz exige conocer la respuesta | Plan 3; ambos jueces |
| Progreso | localStorage versionado (`hsk2-sim@2`, `hsk2-srs`, `hsk2-sim-run@1`) con try/catch, migración sin borrar la clave vieja y exportar/importar JSON | Sitio estático sin backend. El export cubre el cambio móvil-laptop | Plan 1 + Plan 3 |
| Puntaje | Quitar «APROBADO» y `pct*2`. Mostrar L/R/W con la leyenda «estimación no oficial; umbral 3.0 no confirmado (referencia 2.0: 120/200)» | No hay base verificada para 3.0 | Los 4 diagnósticos; Plan 3 |
| Palabras fuera de lista | Etiqueta `clase` o `fuera` e interruptor «Solo HSK 2 oficial» (aplica en Estricto y libre). No reescribir de inmediato | Evita forzar una decisión pedagógica. Corresponde a Basti (ver sección 7) | Plan 1 |
| Audio | Clave por `id+línea` y `gen_simulacro_edge.py` incremental. El validador falla si falta un MP3 | Hoy la clave es el texto exacto: editar una frase deja el audio en silencio. Es requisito antes del Lote 1 | Plan 2 |
| Verificación del chino | Validador duro + segunda lectura de un agente independiente con rúbrica. Etiqueta `verified.by='claude'` hasta que revise Basti o su profe | Todo el banco es de Claude, sin hablante nativo | Plan 2 + Plan 3 |
| Bugs por inferencia | Reproducirlos en Chrome y en iPhone antes de corregir | Se detectaron solo por lectura de código | Plan 2 + juez viabilidad |

## 2. Modos finales

| Modo | Qué hace | Cuándo usarlo |
|---|---|---|
| **Hoy** (principal) | 12-15 preguntas: errores vencidos del Leitner + partes y tags débiles + no vistas. Corrección inmediata, sin reloj. Suavizado (ok+1)/(seen+2), celdas con n<3 como «sin datos», 15% de ítems dominados. Sin historial usa muestreo estratificado | Todos los días, ~10 min |
| **Repasar errores** | Solo las vencidas del Leitner (cajas 1/3/7/21 días, igual que `hsk1/repaso.html`) | Con pocos minutos, y los últimos 2 días antes del examen |
| **Practicar una parte** | Modo actual, más filtro por tag y «solo no vistas» | Atacar una debilidad concreta |
| **Mini-simulacro (20)** | 8 L + 8 R + 4 W, 20 min, sin corrección hasta el final | Días sin 60 min. Sirve también como diagnóstico inicial |
| **Examen completo: Libre o Estricto** | 60 preguntas con autosave. Libre = reloj de 60 min como hoy, con semilla y no vistas primero. Estricto = Examen 1 fijo con relojes por fase | Libre: 1 por semana. Estricto: 1-2 en las últimas 2 semanas |

El «Punto débil» no es un modo aparte: queda integrado en «Hoy» y en un mapa de precisión por parte y tag en la pantalla inicial.

## 3. Plan por fases

Total aproximado: ~30 h. Las estimaciones de Plan 3 se corrigen al alza, porque el juez de viabilidad las considera subestimadas.

### Fase 1 · Línea base y arreglos (1 sesión, ~5 h)
**Objetivo:** que el simulacro no pierda sesiones, no dé falsa confianza y no ensucie los datos.

| Tarea | Archivos | Criterio de aceptación |
|---|---|---|
| 0. Commit de línea base de simulacro, data, audio y MP3 (hoy sin commitear) | git | Existe un commit al que volver |
| 1. Puntaje honesto: quitar «APROBADO» / «通过了» y `pct*2`, y mostrar L/R/W con la leyenda (también en modo parte) | `simulacro.html` | `grep` no encuentra «APROBADO» ni «通过了». Hay 3 puntajes y la leyenda |
| 2. IME en W2: ignorar Enter si `e.isComposing` o keyCode 229, quitar `maxlength=2`, validar con `/\p{Script=Han}/u`, botón «Omitir». Reproducir primero en Chrome | `simulacro.html` | Con IME pinyin, `hen` + Enter elige 很 y el segundo Enter envía 很. El campo vacío ya no bloquea |
| 3. Cola de audio: guardar y cancelar el timeout, contar la reproducción solo si `play()` resuelve, botón «Toca para escuchar» si hay bloqueo, proteger `audioLines` null, `aria-label` en 🔊 | `simulacro.html` | Responder rápido no da TypeError. Un autoplay rechazado no consume reproducciones (probar en iPhone) |
| 4. Autosave y reanudar con `hsk2-sim-run@1` y deadline absoluto | `simulacro.html` | F5 a mitad restaura pregunta, respuestas y tiempo correcto. Con localStorage bloqueado funciona igual |

### Fase 2 · Datos: ids, tags, historial y Leitner (~7 h)
**Objetivo:** que cada error genere repaso futuro.

| Tarea | Archivos | Criterio de aceptación |
|---|---|---|
| Migración: `id`, `tags`, `ok:true`, `ans` derivado, `src`, `verified.by`, y posición de la correcta aleatorizada | `scripts/migrar_simulacro.py`, `simulacro-data.json` | 92 ids únicos. La correcta no supera 40% en una misma posición por parte. El simulacro funciona igual |
| Historial v2 `hsk2-sim@2` (`runs`, `wrong`, `secs`; 50 intentos), con migración de `hsk2-sim` sin borrar la clave vieja | `simulacro.html` | Los intentos antiguos se ven. Un JSON corrupto no rompe la página |
| `sim-core.js` con Leitner, selección ponderada y suavizado, más `scripts/test_sim_core.js` (node) | `chino/hsk2/sim-core.js`, `scripts/test_sim_core.js` | El test cubre fallar, acertar y avanzar fechas. Con historial vacío devuelve preguntas válidas |
| Modos «Hoy» y «Repasar errores», muestreo no vistas > falladas > acertadas, exportar/importar JSON | `simulacro.html` | Fallar 3 preguntas y ver exactamente esas 3 como vencidas. Dos libres consecutivos solapan menos que el ~66% esperado al azar (cálculo teórico, no medido) |

### Fase 3 · Contenido: validador, limpieza y Lote 1 (~9 h)
**Objetivo:** cubrir la gramática y el vocabulario que hoy no se evalúan.

| Tarea | Archivos | Criterio de aceptación |
|---|---|---|
| `check_simulacro.py` enganchado a `check_site.py`. Duro: esquema, una correcta, ids únicos, sin duplicados, W2 con un hueco y pinyin de pypinyin, MP3 existentes, `es` no truncado. Blando: palabras fuera de lista, respuesta más larga, literal en audio, informe de cobertura | `scripts/check_simulacro.py`, `scripts/check_site.py` | Código 0 en el banco corregido y ≠0 si se duplica un id o se borra un MP3 |
| Audio por `id+línea` e incremental | `scripts/gen_simulacro_edge.py`, `simulacro-audio.json` | Correrlo dos veces seguidas no regenera nada la segunda vez |
| Limpiar duplicados (你想喝什么, 你每天几点起床, pelo largo, té o café), r4[3] y r4[0], y etiquetar `clase`/`fuera` con el interruptor «Solo HSK 2 oficial» | `simulacro-data.json`, `simulacro.html` | Sin textos chinos duplicados. El interruptor excluye los ítems `clase` |
| Ambigüedades de emoji: relojes en dígitos, viento 🌬️ unificado, 🏛️ para biblioteca, 竹 en lugar de ⺮ | `simulacro-data.json`, `simulacro.html` | Ningún reloj depende de las manecillas. Sin caracteres U+2Exx |
| **Lote 1, ~40 preguntas** escritas a mano en tandas de 20, cada una con `id`, `tags` y `why`. Contenido: 比, 虽然…但是, 着, 得 como correcta, 快要, 让/往/次/位, verbos de dirección, 能/可以, 正在, 都, 跟, 以后/以前/的时候, 经常, familia, posiciones, comida. Rúbrica: respuesta única defendible, nivel HSK 2, distractores del mismo tipo, trampa auditiva en L3 | `simulacro-data.json`, `simulacro-audio.json`, `chino/audio/hsk2/` | Banco ≥130. Cobertura de ~41% hacia ~65% medida con el mismo script antes y después. Cada gramática listada tiene ≥2 preguntas como correcta |

### Fase 4 · Mini-simulacro y mapa de debilidades (~3 h)
**Objetivo:** cubrir los días sin 60 minutos y dirigir el estudio.

| Tarea | Archivos | Criterio de aceptación |
|---|---|---|
| Mini de 20 (8L/8R/4W, 20:00) reutilizando `build()` y `finish()`. Mapa de precisión por parte y tag. Cuenta regresiva opcional si Basti da la fecha | `simulacro.html` | El mini tiene 8/8/4. Con r3 de menor precisión, «Hoy» contiene mayoría de r3 |

### Fase 5 · Examen Estricto (~6 h)
**Objetivo:** ensayar el ritmo real, sin contaminar el resto.

| Tarea | Archivos | Criterio de aceptación |
|---|---|---|
| `examenes.json` con Examen 1 de 60 ids (5/10/10/5/5/10/5/5/5) | `chino/hsk2/examenes.json` | Cero duplicados dentro del examen |
| Fases: L, traspaso de 3 min, R 25:00, W 10:00. Deadline absoluto por fase, bloqueo al cerrar cada una, aviso a 5 min, `?debug=speed` | `simulacro.html` | Con velocidad acelerada la secuencia corre sin saltos. No se puede volver a Listening. F5 restaura fase y tiempo |
| Listening dirigido: 2 reproducciones con pausas configurables (~4 s iniciales, marcadas como aproximadas), avance automático, precarga del siguiente MP3. En Reading y Writing se puede cambiar la respuesta dentro de la sección | `simulacro.html` | L completo entre 15 y 19 min medidos con el audio real. Se puede cambiar una respuesta de R antes de pasar a W |
| Accesibilidad mínima: `aria-live`, foco, atajos 1-4/A-D/R, contraste AA en `--muted` y footer, `prefers-reduced-motion`, objetivos ≥44 px | `simulacro.html` | Una pregunta completa solo con teclado. Contraste ≥4,5:1 |
| Prueba en Chrome escritorio, Safari iOS y Android. Actualizar `CONTEXT.md` y `gen_stats.py`; push con verificación | varios | `check_site.py` y `check_simulacro.py` en verde |

Congelar cambios 3-4 días antes del examen real.

## 4. Errores y bugs ya detectados

Todos son inferidos de lectura estática; hay que reproducirlos antes de corregir. Los números de línea son aproximados y se confirman al editar.

1. **Puntaje inventado:** `simulacro.html:385` (`Math.round(pct*2)`) y el texto de la línea ~122 («aprobado con 60% ≈ 120/200»). Es el único hallazgo confirmado por varios diagnósticos.
2. **Enter durante la composición IME en W2** (~línea 252): sin `isComposing`, envía el pinyin crudo. `maxlength=2` en ~línea 309. Un campo vacío no deja avanzar.
3. **Autoplay:** `plays++` antes de saber si sonó (~línea 267-334). `setTimeout` de 350 ms sin cancelar (~línea 236-290). `audioLines` puede ser null y `speakLines(null)` lanza TypeError.
4. **Estado solo en memoria** (~línea 163): F5 pierde hasta 60 min. No se escribe nada hasta `finish()` (~línea 376).
5. **Respuesta irreversible al primer toque** (`answer()` llama a `next()` de inmediato).
6. **Datos del banco:**
   - Duplicados exactos: `l2[0]` y `r3[7]`; `l2[12]` y `r3[5]`.
   - `r4[3]` es una pregunta en lugar de una afirmación ★; `r4[0]` está truncado con «…».
   - Emojis ambiguos: relojes, viento (🌬️ y 🍃), 📚.
   - ⺮ puede mostrarse como tofu (no verificado).
   - `ans` vale 0 en l2, r1, r2, r3 y w1. El runtime baraja, así que no se ve en pantalla.
7. **Clave de audio = texto exacto:** editar una frase deja el MP3 sin usar y cae a la voz del navegador sin aviso.
8. **Menores:** `fetch` sin `.catch`; `@import` de Google Fonts y unpkg sin SRI; contraste de `--muted` (~3,4:1) y del footer (~2,1:1), calculados y no medidos en pantalla.

## 5. Qué se descarta y por qué

- **Panel A-F compartido** (L2, R1, R2, R3, W1): alto coste de UI y datos, y entrena descarte más que conocimiento. Queda `r2set` como opcional si sobra tiempo.
- **Exámenes 2..N completos:** el coste de contenido y revisión es el más alto. Solo el Examen 1 más el libre con semilla.
- **Writing 2 a mano (HanziWriter/canvas):** no hay reconocimiento libre fiable y `practica.html` ya cubre trazos.
- **PWA y service worker:** riesgo de caché obsoleta con un banco que cambia, valor bajo.
- **SVG propios, refactor completo a módulos, autoalojar fuentes:** no suben la nota. Solo se extrae `sim-core.js`.
- **Los 7 modos de Plan 1** (Diagnóstico aparte, Escucha libre, plan diario generado): duplican funciones y fragmentan la interfaz.
- **Hoja de respuestas 1-60 y ejemplos 例如:** poco valor para quien ya conoce el formato.
- **Banco de 300+ por plantillas y sincronización entre dispositivos:** el esfuerzo de revisión es desproporcionado, y la sincronización exige backend.
- **Copiar preguntas del modelo oficial:** prohibido por derechos de autor.

## 6. Riesgos y mitigaciones

| Riesgo | Mitigación |
|---|---|
| **Chino incorrecto en preguntas nuevas.** Todo lo escribe y revisa Claude, sin hablante nativo. La revisión manual de las 92 no encontró errores, pero fue de un solo revisor | Validador duro, segunda lectura independiente con rúbrica, `verified.by='claude'`, y revisión de Basti o su profe del Lote 1 |
| **Umbral y escala de aprobación del HSK 3.0 no confirmados.** `pct*2` es referencia 2.0 | Mostrar porcentajes por sección con leyenda. No usar «aprobado». Confirmar en la fuente oficial antes de afirmar otra cifra |
| **Pausas del Listening oficial no verificadas** | Constantes configurables, rotuladas como aproximadas |
| **Bugs de IME, autoplay y emojis solo inferidos** | Reproducirlos en Chrome e iPhone antes de corregir. Checkpoint de dispositivos |
| **Etiquetas automáticas ruidosas** (segmentación contra 500 palabras, sin nombres propios) | Solo se confía en las del Lote 1 revisado. Las 92 antiguas se usan con cautela |
| **Pocos datos al inicio:** el mapa por tag mostrará «sin datos» | Mínimo n=3 por celda, suavizado, mezcla del 15% |
| **localStorage:** se pierde al limpiar y no pasa entre dispositivos | Exportar/importar JSON. Migración sin borrar la clave vieja |
| **Cobertura de ~41% y solape de ~66%** vienen de cálculos de analistas, no de mediciones | Medir con el script de la Fase 3 antes y después |
| **Un solo archivo con muchas ediciones y git sin commitear** | Línea base de la Fase 1, un deploy por fase, sin ediciones paralelas |
| **Cambiar el modo examen cerca de la fecha desorienta** | Congelar 3-4 días antes |

## 7. Decisiones que le tocan a Basti

1. **¿Cuándo rinde el examen?** Define cuántas fases valen la pena.
   - Opciones: menos de 3 semanas, de 3 a 6 semanas, o más.
   - Recomendación: si son menos de 3 semanas, hacer solo las Fases 1-3 (Fase 1 + Leitner + Lote 1) y dejar el Estricto para el final. Si son más de 6, ejecutar todo.
2. **¿Papel o computador?** Cambia Writing y el valor del modo Estricto.
   - Opciones: papel, computador.
   - Recomendación: si es papel, mantener teclear para el simulacro y practicar trazos con `practica.html`. Si es computador, quedarse con teclear.
3. **¿Estrictamente HSK 2 oficial o se aceptan palabras de las clases** (头发, 剪, 碗, 厕所…)?
   - Opciones: (a) etiquetar `clase` con interruptor, (b) reemplazar todo, (c) dejarlo.
   - Recomendación: (a). No cuesta reescritura y la decisión queda reversible.
4. **¿Quién revisa el chino nuevo?**
   - Opciones: Basti o su profe, solo agentes, o ambos.
   - Recomendación: agentes en cada lote, más una revisión rápida de la profe del Lote 1 (~40 preguntas). Sin esa revisión, el banco sigue marcado como «original de Claude».

## 8. Cómo sabremos que mejoró

- **Cobertura de palabras HSK 2 evaluadas:** de ~41% (83/202, dato del analista) a ≥65% con el mismo script.
- **Gramática nuclear:** cada estructura de la lista (比, 着, 虽然, 快要, 让, 往, 次, 位…) con ≥2 preguntas como correcta.
- **Tamaño del banco:** de 92 a ≥130 preguntas, con cero textos chinos duplicados.
- **Solape entre exámenes libres consecutivos:** medido, por debajo del ~66% calculado hoy.
- **Datos que sobreviven:** F5 a mitad de examen restaura pregunta, respuestas y tiempo. Los errores quedan en `hsk2-srs`.
- **Hábito de repaso:** contador de vencidas y de sesiones «Hoy» completadas por semana. Se mide en localStorage, no hay servidor.
- **Calidad de preguntas:** el validador pasa y los avisos blandos bajan (r3 con la correcta más larga, de 9/14; l3 con respuesta literal en el audio, de 10/14).
- **Honestidad del resultado:** ninguna pantalla muestra «aprobado» ni una cifra /200 sin la leyenda de estimación no oficial.
- **Fidelidad del Estricto:** Listening dirigido de 15 a 19 min medidos con el audio real; relojes por fase sin saltos con `?debug=speed`.
- **Progreso real de Basti:** tendencia L/R/W en el historial v2, con ≥3 intentos del mismo tipo. Es un indicador interno, no una predicción del puntaje oficial.

Sin verificar por ningún agente: comportamiento en navegador real (iOS, Android, IME), calidad lingüística según un hablante nativo, escala de puntaje del 3.0 y pausas del audio oficial.