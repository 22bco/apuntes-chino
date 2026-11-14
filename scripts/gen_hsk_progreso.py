#!/usr/bin/env python3
"""Calcula el progreso del HSK con UN solo criterio y lo escribe donde corresponde.

Criterio de «visto en una clase» (decidido tras la auditoría del 14 nov 2026):
  - palabra de 2+ caracteres: aparece como subcadena dentro de algún texto chino (.hz) de la clase;
  - palabra de 1 carácter: solo si es un .hz exacto (sin puntuación) o una entrada propia de vocab.json de esa clase
    (evita falsos positivos: 了 o 的 dentro de cualquier frase no cuentan como «vistos»).
Escribe:
  - chino/hsk1/hsk1-data.json y chino/hsk2/hsk2-data.json → campo «clases» (todos los niveles; B1 incluido)
  - chino/hsk-progreso.json → progreso contra las listas del examen 3.0: vocab_hsk1 (300) y vocab_hsk2 (199),
    con las palabras que faltan. Lo lee scripts/gen_stats.py (dashboard).

    python3 scripts/gen_hsk_progreso.py            # escribe
    python3 scripts/gen_hsk_progreso.py --dry      # solo muestra el resumen
"""
import glob
import html
import json
import os
import re
import sys

CHINO = "chino"
HAN = re.compile(r"[㐀-鿿]")


def text(frag):
    return re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]+>", "", frag)))


def class_files():
    out = []
    for pat in ("basico1/cap*.html", "basico2/clase*.html", "basico3/clase*.html", "intermedio1/clase*.html"):
        out += sorted(glob.glob(os.path.join(CHINO, pat)))
    return out


def slug(path):
    return os.path.relpath(path, CHINO)[:-5].replace(os.sep, "/")


def vocab_slug(src):
    """'Clase 03' → basico2/clase03 · 'B3 Clase 03' → basico3/clase03 · 'I1 Clase 04' → intermedio1/clase04"""
    m = re.match(r"^(?:(B3|I1)\s+)?Clase\s+(\d+)$", src or "")
    if not m:
        return None
    base = {"B3": "basico3", "I1": "intermedio1", None: "basico2"}[m.group(1)]
    return f"{base}/clase{int(m.group(2)):02d}"


def collect():
    texts, singles = {}, {}
    for p in class_files():
        page = open(p, encoding="utf-8").read()
        hz = [text(m) for m in re.findall(r'<(?:td|span) class="hz"[^>]*>(.*?)</(?:td|span)>', page, re.S)]
        hz = [t for t in hz if HAN.search(t)]
        texts[slug(p)] = hz
        singles[slug(p)] = {re.sub(r"[，。？！、；：…,.?!;:“”\"'（）()—-]", "", t) for t in hz}
    for e in json.load(open(os.path.join(CHINO, "vocab.json"), encoding="utf-8")):
        s = vocab_slug(e.get("src"))
        if s in singles:
            singles[s].add(re.sub(r"\s+", "", e["hz"]))
    return texts, singles


def seen_in(word, texts, singles):
    w = re.sub(r"[，。？！、；：…,.?!;:]", "", word)
    out = []
    for c in texts:
        if len(w) > 1:
            ok = any(w in t for t in texts[c])
        else:
            ok = w in singles[c]
        if ok:
            out.append(c)
    return out


def main():
    dry = "--dry" in sys.argv
    texts, singles = collect()
    order = list(texts)
    res = {}
    for rel, key in (("hsk1/hsk1-data.json", "legacy1"), ("hsk2/hsk2-data.json", "legacy2")):
        path = os.path.join(CHINO, rel)
        data = json.load(open(path, encoding="utf-8"))
        for w in data:
            w["clases"] = seen_in(w["hz"], texts, singles)
        res[key] = (sum(1 for w in data if w["clases"]), len(data))
        if not dry:
            json.dump(data, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            open(path, "a").write("\n")
    prog = {}
    for rel, key in (("vocab_hsk1.json", "hsk1"), ("vocab_hsk2.json", "hsk2")):
        words = json.load(open(os.path.join(CHINO, rel), encoding="utf-8"))
        vistas, faltan = [], []
        for w in words:
            (vistas if seen_in(w["hz"], texts, singles) else faltan).append(w["hz"])
        prog[key] = {"vistas": len(vistas), "total": len(words), "pct": round(len(vistas) / len(words) * 100), "faltan": faltan}
    if not dry:
        json.dump(prog, open(os.path.join(CHINO, "hsk-progreso.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("lista del examen 3.0 → HSK 1: {vistas}/{total} ({pct} %) · HSK 2: ".format(**prog["hsk1"]) + "{vistas}/{total} ({pct} %)".format(**prog["hsk2"]))
    print("datos heredados (clases) → hsk1-data: %d/%d · hsk2-data: %d/%d" % (*res["legacy1"], *res["legacy2"]))
    print("faltan HSK 2 (%d): %s" % (len(prog["hsk2"]["faltan"]), " ".join(prog["hsk2"]["faltan"][:40])))


if __name__ == "__main__":
    main()
