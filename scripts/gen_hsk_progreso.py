#!/usr/bin/env python3
"""Calcula el progreso del HSK con UN solo criterio y lo escribe donde corresponde.

Criterio de «visto en una clase» (decidido tras la auditoría del 14 nov 2026):
  - palabra de 2+ caracteres: aparece como subcadena dentro de algún texto chino (.hz) de la clase;
  - palabra de 1 carácter: solo si es un .hz exacto (sin puntuación) o una entrada propia de vocab.json de esa clase
    (evita falsos positivos: 了 o 的 dentro de cualquier frase no cuentan como «vistos»).
El «Complemento HSK 2» (chino/intermedio1/complemento-hsk2.html, generado por scripts/gen_complemento.py) cubre lo que
las clases no han visto. Se cuenta APARTE: «en clase» ≠ «cubierto» (clase + complemento), y el dashboard muestra ambos.
Escribe:
  - chino/hsk1/hsk1-data.json y chino/hsk2/hsk2-data.json → campo «clases» (clases + el complemento si cubre la palabra)
  - chino/hsk-progreso.json → progreso contra las listas del examen 3.0: vocab_hsk1 (300) y vocab_hsk2 (199):
    vistas (en clase), en_complemento, cubiertas, pct, pct_clase, sin_clase (lista para el complemento) y pendientes.
    Lo lee scripts/gen_stats.py (dashboard).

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
COMPL = "intermedio1/complemento-hsk2"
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


def collect_complemento():
    path = os.path.join(CHINO, COMPL + ".html")
    if not os.path.exists(path):
        return [], set()
    page = open(path, encoding="utf-8").read()
    hz = [text(m) for m in re.findall(r'<(?:td|span) class="hz"[^>]*>(.*?)</(?:td|span)>', page, re.S)]
    hz = [t for t in hz if HAN.search(t)]
    return hz, {re.sub(r"[，。？！、；：…,.?!;:“”\"'（）()—-]", "", t) for t in hz}


def in_complemento(word, comp):
    texts, singles = comp
    w = re.sub(r"[，。？！、；：…,.?!;:]", "", word)
    return any(w in t for t in texts) if len(w) > 1 else w in singles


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
    comp = collect_complemento()
    res = {}
    for rel, key in (("hsk1/hsk1-data.json", "legacy1"), ("hsk2/hsk2-data.json", "legacy2")):
        path = os.path.join(CHINO, rel)
        data = json.load(open(path, encoding="utf-8"))
        for w in data:
            w["clases"] = seen_in(w["hz"], texts, singles) + ([COMPL] if in_complemento(w["hz"], comp) else [])
        res[key] = (sum(1 for w in data if w["clases"]), len(data))
        if not dry:
            json.dump(data, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            open(path, "a").write("\n")
    prog = {}
    for rel, key in (("vocab_hsk1.json", "hsk1"), ("vocab_hsk2.json", "hsk2")):
        words = json.load(open(os.path.join(CHINO, rel), encoding="utf-8"))
        en_clase, solo_comp, pend = [], [], []
        for w in words:
            if seen_in(w["hz"], texts, singles):
                en_clase.append(w["hz"])
            elif in_complemento(w["hz"], comp):
                solo_comp.append(w["hz"])
            else:
                pend.append(w["hz"])
        total = len(words)
        cub = len(en_clase) + len(solo_comp)
        prog[key] = {"vistas": len(en_clase), "en_complemento": len(solo_comp), "cubiertas": cub, "total": total,
                     "pct": round(cub / total * 100), "pct_clase": round(len(en_clase) / total * 100),
                     "sin_clase": solo_comp + pend, "pendientes": pend}
    if not dry:
        json.dump(prog, open(os.path.join(CHINO, "hsk-progreso.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for k, n in (("hsk1", "HSK 1"), ("hsk2", "HSK 2")):
        g = prog[k]
        print(f"{n}: en clase {g['vistas']}/{g['total']} ({g['pct_clase']} %) · en el complemento +{g['en_complemento']} · cubierto {g['cubiertas']}/{g['total']} ({g['pct']} %) · pendientes {len(g['pendientes'])}")
    print("datos heredados (clases) → hsk1-data: %d/%d · hsk2-data: %d/%d" % (*res["legacy1"], *res["legacy2"]))


if __name__ == "__main__":
    main()
