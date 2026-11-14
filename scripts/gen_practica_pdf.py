#!/usr/bin/env python3
"""Genera PDFs imprimibles de la hoja de práctica de escritura (chino/practica-data.json), dibujados directamente
con reportlab. Es mucho más rápido y fiable que imprimir intermedio1/practica.html desde el navegador (esa página
tiene ~19 000 elementos y Chrome no logra repartirla en ~50 páginas: la vista previa se queda cargando).

Cada ítem lleva el chino, el pinyin y la traducción, y una fila de casillas 田字格 para copiarlo (con copias que llenan la fila);
con --trace la primera copia sale en gris para calcarla.

    python3 scripts/gen_practica_pdf.py                      # genera los PDFs estándar en ~/Desktop/Practica HSK2/
    python3 scripts/gen_practica_pdf.py --que clase --clase intermedio1/clase09 -o clase09.pdf
    opciones: --que hsk12f|hsk12|hsk2f|gram|hsk2|hsk1|clase|todo · --tipo todo|w|f · --clase <slug> · --orden tema|clase|azar
              --dens d1|d2|d3 · --rows 1..3 · --trace · --no-fill · --no-py · --no-es · -o archivo.pdf

Tipografías: las del sistema (macOS): Kaiti (caligrafía) para el chino y Arial Unicode para pinyin y español. Los PDFs
incrustan una parte de esas fuentes: son para uso personal; no se versionan ni se publican en el sitio.
"""
import argparse
import glob
import json
import os
import random
import re
import sys

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib.utils import simpleSplit
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

DATA = os.path.join("chino", "practica-data.json")
HAN = re.compile(r"[㐀-鿿]")
TEMA1 = ['Pronombres y saludos', 'Identidad: 是 y 叫', 'Familia y personas', 'Números y dinero', 'Fechas y días', 'La hora', 'Clasificadores y demostrativos', 'Partículas 的 / 了 / 吗 / 呢', 'Adverbios y 和', 'Interrogativos', 'Existencia y ubicación', 'Verbos modales y gustos', 'Acciones y rutina', 'Clima, comida y cosas']
TEMA2 = ['Verbos', 'Adjetivos', 'Objetos', 'Lugares', 'Posición y dirección', 'Comida y bebida', 'Deportes y actividades', 'Colores', 'Cuerpo', 'Personas', 'Familia', 'Tiempo', 'Transporte', 'Ropa', 'Números', 'Pronombres', 'Adverbios', 'Conjunciones', 'Partículas y clasificadores', 'Expresiones']
RED, GRID, GUIDE, GRAY, TRACE = HexColor("#c0392b"), HexColor("#9a9a9a"), HexColor("#d4d4d4"), HexColor("#666666"), HexColor("#c0c0c0")
# densidad → (columnas de palabras, casilla cm, hanzi pt, pinyin pt, es pt, una sola línea de encabezado)
DENS = {"d1": (2, 1.05, 16, 9, 8.5, False), "d2": (3, 0.9, 12, 7.5, 7, True), "d3": (4, 0.8, 11, 7, 6.5, True)}
PAGE_W, PAGE_H = A4
MARGIN_X, MARGIN_TOP, MARGIN_BOT = 1.0 * cm, 1.0 * cm, 1.2 * cm
W = PAGE_W - 2 * MARGIN_X

PRESETS = [  # (archivo, --que, extra)
    ("1-HSK2-completo (vocabulario + frases + gramatica).pdf", "hsk12f", {}),
    ("2-HSK2-solo vocabulario (500 palabras).pdf", "hsk12", {}),
    ("3-HSK2-gramatica y textos para leer.pdf", "gram", {}),
    ("4-HSK2-solo frases.pdf", "hsk2f", {}),
]


def fonts():
    ks = glob.glob("/System/Library/AssetsV2/**/Kaiti.ttc", recursive=True)
    cjk = [(ks[0], 0)] if ks else []
    cjk += [("/System/Library/Fonts/Supplemental/Songti.ttc", 0), ("/System/Library/Fonts/STHeiti Medium.ttc", 0)]
    for path, idx in cjk:
        if os.path.exists(path):
            pdfmetrics.registerFont(TTFont("CJK", path, subfontIndex=idx))
            break
    else:
        sys.exit("No encontré una tipografía china en el sistema.")
    lat = "/System/Library/Fonts/Supplemental/Arial Unicode.ttf"
    if not os.path.exists(lat):
        sys.exit("Falta Arial Unicode (pinyin con tonos).")
    pdfmetrics.registerFont(TTFont("LAT", lat))


def n_chars(hz):
    return len(HAN.findall(hz))


def filtrar(d, a):
    que, tipo = a.que, a.tipo
    out = []
    for it in d:
        if que == "hsk12" and not it["h"]:
            continue
        if que == "hsk12f" and not (it["h"] or (it["t"] == "f" and it.get("kw"))):
            continue
        if que == "hsk2f" and not (it["t"] == "f" and it.get("kw")):
            continue
        if que == "gram" and it.get("kg") not in ("Gramática", "Lecturas"):
            continue
        if que == "hsk2" and it["h"] != 2:
            continue
        if que == "hsk1" and it["h"] != 1:
            continue
        if que == "clase" and not it["c"]:
            continue
        if a.clase and it["c"] != a.clase:
            continue
        if tipo != "todo" and it["t"] != tipo:
            continue
        out.append(it)
    if a.orden == "tema":
        def idx(arr, g):
            return arr.index(g) if g in arr else 40
        def rank(it):
            if it["h"] == 1:
                return 100 + idx(TEMA1, it["g"])
            if it["h"] == 2:
                return 200 + idx(TEMA2, it["g"])
            if it.get("kg") == "Gramática":
                return 380
            if it.get("kg") == "Lecturas":
                return 390
            return 300 + idx(TEMA2, it.get("kg")) if it.get("kw") else 400
        def kwkey(it):
            return "" if it.get("kg") in ("Gramática", "Lecturas") else (it.get("kw") or "")
        out = [t[4] for t in sorted(((rank(it), it.get("g") or "", kwkey(it), i, it) for i, it in enumerate(out)), key=lambda t: t[:4])]
    elif a.orden == "azar":
        random.Random(7).shuffle(out)
    return out


def encabezado(it, a):
    if a.orden == "azar":
        return "Práctica mezclada"
    if a.orden == "tema":
        if it["h"]:
            return f"HSK {it['h']} · {it['g']}"
        if it.get("kg") == "Gramática":
            return f"Gramática HSK 2 · {it['kw']}"
        if it.get("kg") == "Lecturas":
            return "Textos cortos para leer y copiar"
        return f"Frases con palabras de HSK 2 · {it['kg']}" if it.get("kw") else "Frases y palabras de clase"
    if a.que.startswith("hsk"):
        return it["s"] if it["c"] else "Todavía no vistas en clase"
    return f"{it['s']} · {it['sec']}" if it["c"] else "Todavía no vistas en clase"


class Doc:
    def __init__(self, path, a):
        self.c = canvas.Canvas(path, pagesize=A4)
        self.c.setTitle("Práctica de escritura HSK 2")
        self.a = a
        self.cols, self.cell, self.sz_hz, self.sz_py, self.sz_es, self.one_line = DENS[a.dens]
        self.page = 0
        self.y = 0
        self.nueva_pagina()

    def nueva_pagina(self):
        if self.page:
            self.pie()
            self.c.showPage()
        self.page += 1
        self.y = PAGE_H - MARGIN_TOP

    def pie(self):
        self.c.setFont("LAT", 7)
        self.c.setFillColor(GRAY)
        self.c.drawCentredString(PAGE_W / 2, 0.6 * cm, f"chino.basti.cl · Práctica de escritura · página {self.page}")

    def espacio(self, h):
        if self.y - h < MARGIN_BOT:
            self.nueva_pagina()

    def titulo(self, texto, reservar):
        self.espacio(0.9 * cm + reservar)
        self.y -= 0.45 * cm
        self.c.setFont("CJK", 10.5)
        self.c.setFillColor(RED)
        for ln in simpleSplit(texto, "CJK", 10.5, W):
            self.c.drawString(MARGIN_X, self.y - 0.25 * cm, ln)
            self.y -= 0.42 * cm
        self.c.setStrokeColor(HexColor("#e6e6e6"))
        self.c.setLineWidth(0.5)
        self.c.line(MARGIN_X, self.y, MARGIN_X + W, self.y)
        self.y -= 0.22 * cm

    def filas_casillas(self, x, y_top, chars, n_per_row, copias, filas_extra):
        """Dibuja las casillas de un ítem. Devuelve el alto usado. Primera fila: copias del ítem (la 1.ª, calcable)."""
        c, cell = self.c, self.cell * cm
        n = len(chars)
        filas = []                           # cada fila: lista de caracteres (o None para casilla en blanco)
        primera = (chars * copias) if n <= n_per_row else chars
        primera = list(primera)
        for i in range(0, len(primera), n_per_row):
            filas.append(primera[i:i + n_per_row])
        for _ in range(filas_extra):
            filas.append([None] * max(len(filas[0]), min(n_per_row, n * copias)))
        y = y_top
        for r, fila in enumerate(filas):
            y -= cell
            m = len(fila)
            xs = [x + k * cell for k in range(m + 1)]
            c.setStrokeColor(GUIDE)
            c.setLineWidth(0.35)
            segs = []
            for k in range(m):
                segs.append((xs[k] + cell / 2, y, xs[k] + cell / 2, y + cell))
                segs.append((xs[k], y + cell / 2, xs[k + 1], y + cell / 2))
            c.lines(segs)
            c.setStrokeColor(GRID)
            c.setLineWidth(0.6)
            c.grid(xs, [y, y + cell])
            if self.a.trace and r == 0:       # calcar: solo la primera copia, en gris
                c.setFillColor(TRACE)
                c.setFont("CJK", self.cell * cm * 0.74)
                for k in range(min(n, m)):
                    if fila[k]:
                        c.drawCentredString(xs[k] + cell / 2, y + cell * 0.2, fila[k])
        return len(filas) * cell

    def marcas(self, it):
        t = []
        if it["h"] and self.a.orden != "tema":
            t.append(f"HSK {it['h']}")
        if not it["c"] and it["s"].startswith("HSK"):
            t.append("nueva")
        if it.get("e"):
            t.append("ejemplo")
        return "  ·  ".join(t)

    def item(self, it, x, w, y_top, dibujar=True):
        """Dibuja un ítem y devuelve su alto. Si dibujar=False solo mide."""
        a, c = self.a, self.c
        chars = [ch for ch in it["hz"] if HAN.match(ch)]
        n = len(chars)
        cell = self.cell * cm
        n_per_row = max(1, int(w // cell))
        copias = max(1, n_per_row // n) if (not a.no_fill and n <= n_per_row) else 1
        y = y_top
        lineas = []   # (texto, fuente, tamaño, color)
        py = it["py"] if not a.no_py else ""
        es = it["es"] if not a.no_es else ""
        marca = self.marcas(it)
        es_gris = (es + (f"   [{marca}]" if marca else "")).strip()
        if it["t"] == "w":
            # una línea: hanzi + pinyin + traducción (se recorta para que todos los ítems midan lo mismo)
            hz_w = pdfmetrics.stringWidth(it["hz"], "CJK", self.sz_hz)
            if self.one_line:
                resto = w - hz_w - 5
                texto = (py + ("   " if py and es else "") + es).strip()
                while texto and pdfmetrics.stringWidth(texto, "LAT", self.sz_py) > resto and len(texto) > 4:
                    texto = texto[:-2].rstrip() + "…" if not texto.endswith("…") else texto[:-2] + "…"
                alto_head = self.sz_hz * 1.25
                if dibujar:
                    c.setFillColor(HexColor("#1a1a2e"))
                    c.setFont("CJK", self.sz_hz)
                    c.drawString(x, y - self.sz_hz, it["hz"])
                    c.setFillColor(GRAY)
                    c.setFont("LAT", self.sz_py)
                    c.drawString(x + hz_w + 5, y - self.sz_hz * 0.95, texto)
            else:
                alto_head = self.sz_hz * 1.2 + self.sz_py * 1.4 * 2
                if dibujar:
                    c.setFillColor(HexColor("#1a1a2e")); c.setFont("CJK", self.sz_hz)
                    c.drawString(x, y - self.sz_hz, it["hz"])
                    c.setFillColor(GRAY); c.setFont("LAT", self.sz_py)
                    c.drawString(x + hz_w + 6, y - self.sz_hz * 0.95, py)
                    c.setFont("LAT", self.sz_es)
                    es_t = es_gris
                    while es_t and pdfmetrics.stringWidth(es_t, "LAT", self.sz_es) > w and len(es_t) > 4:
                        es_t = es_t[:-2].rstrip() + "…"
                    c.drawString(x, y - self.sz_hz * 1.2 - self.sz_py * 1.3, es_t)
            h = alto_head + 2
            h += self.filas_casillas(x, y_top - h, chars, n_per_row, copias, a.rows - 1) if dibujar else \
                 self._alto_casillas(n, n_per_row, copias, a.rows - 1)
            return h + 3
        # frases y textos: hanzi (con salto de línea), pinyin y traducción
        h = 0
        bloques = [(it["hz"], "CJK", self.sz_hz + 0.5, HexColor("#1a1a2e"))]
        sub = "  ·  ".join(t for t in (py, es_gris) if t)    # pinyin y traducción juntos (se parten solos si no caben)
        if sub:
            bloques.append((sub, "LAT", self.sz_py, GRAY))
        for texto, fuente, tam, color in bloques:
            for ln in simpleSplit(texto, fuente, tam, w):
                h += tam * 1.28
                if dibujar:
                    c.setFillColor(color); c.setFont(fuente, tam)
                    c.drawString(x, y_top - h + tam * 0.28, ln)
        h += 2
        h += self.filas_casillas(x, y_top - h, chars, n_per_row, copias, a.rows - 1) if dibujar else \
             self._alto_casillas(n, n_per_row, copias, a.rows - 1)
        return h + 5

    def _alto_casillas(self, n, n_per_row, copias, extra):
        total = n * copias if n <= n_per_row else n
        filas = -(-total // n_per_row) + extra
        return filas * self.cell * cm


def generar(items, path, a):
    fonts()
    d = Doc(path, a)
    gap = 0.3 * cm
    ncol = d.cols
    colw = (W - (ncol - 1) * gap) / ncol
    cabecera, fila = None, []

    def volcar():
        nonlocal fila
        if not fila:
            return
        alto = max(d.item(it, 0, colw, 0, dibujar=False) for it in fila)
        d.espacio(alto)
        for k, it in enumerate(fila):
            d.item(it, MARGIN_X + k * (colw + gap), colw, d.y)
        d.y -= alto
        fila = []

    for it in items:
        h = encabezado(it, a)
        palabra = it["t"] == "w"
        if h != cabecera:
            volcar()
            cabecera = h
            d.titulo(h, reservar=(2.2 * cm))
        if palabra:
            fila.append(it)
            if len(fila) == ncol:
                volcar()
        else:
            volcar()
            alto = d.item(it, 0, W, 0, dibujar=False)
            d.espacio(alto)
            d.item(it, MARGIN_X, W, d.y)
            d.y -= alto
    volcar()
    d.pie()
    d.c.save()
    return d.page


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--que", default=None)
    ap.add_argument("--tipo", default="todo")
    ap.add_argument("--clase", default="")
    ap.add_argument("--orden", default=None)
    ap.add_argument("--dens", default="d2", choices=["d1", "d2", "d3"])
    ap.add_argument("--rows", type=int, default=1)
    ap.add_argument("--trace", action="store_true")
    ap.add_argument("--no-fill", action="store_true")
    ap.add_argument("--no-py", action="store_true")
    ap.add_argument("--no-es", action="store_true")
    ap.add_argument("-o", "--out", default=None)
    ap.add_argument("--dir", default=os.path.expanduser("~/Desktop/Practica HSK2"))
    a = ap.parse_args()
    d = json.load(open(DATA, encoding="utf-8"))
    # frases de clase que usan una palabra de HSK 2 de 2+ caracteres (igual que practica.html al cargar)
    h2 = sorted((i for i in d if i["h"] == 2 and n_chars(i["hz"]) > 1), key=lambda i: -len(i["hz"]))
    for i in d:
        if i["t"] == "f" and not i["h"] and not i.get("kw"):
            w = next((w for w in h2 if w["hz"] in i["hz"]), None)
            if w:
                i["kw"], i["kg"] = w["hz"], w["g"]
    trabajos = []
    if a.que:
        a.orden = a.orden or ("tema" if a.que.startswith("hsk") or a.que == "gram" else "clase")
        trabajos.append((a.out or "practica.pdf", a))
        out_dir = os.path.dirname(os.path.abspath(a.out)) if a.out and os.path.dirname(a.out) else "."
    else:
        os.makedirs(a.dir, exist_ok=True)
        out_dir = a.dir
        for nombre, que, extra in PRESETS:
            b = argparse.Namespace(**vars(a))
            b.que, b.orden = que, "tema"
            trabajos.append((os.path.join(a.dir, nombre), b))
    for path, b in trabajos:
        items = filtrar(d, b)
        paginas = generar(items, path, b)
        print(f"{path}: {len(items)} ítems · {paginas} páginas · {os.path.getsize(path) // 1024} KB")


if __name__ == "__main__":
    main()
