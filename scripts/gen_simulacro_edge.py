#!/usr/bin/env python3
"""Genera el audio del simulacro HSK 2 con voces neuronales de mandarín (edge-tts, gratis, sin API key).

Una voz por hablante, para que se distingan en los diálogos:
  女 → zh-CN-XiaoxiaoNeural · 男 → zh-CN-YunxiNeural · oración suelta y «问：» → Xiaoxiao / Yunyang (locutor)
Escribe los MP3 en chino/audio/hsk2/ y el índice chino/hsk2/simulacro-audio.json
({"女|texto": "hsk2/sim_xxxx.mp3"}). El simulacro usa estos MP3 y, si falta alguno, la voz del navegador.

    pip install edge-tts          # servicio no oficial: necesita internet y el texto viaja a Microsoft
    python3 scripts/gen_simulacro_edge.py            # genera lo que falte
    python3 scripts/gen_simulacro_edge.py --force    # regenera todo
    python3 scripts/gen_simulacro_edge.py --rate=-20%  # más lento
"""
import argparse
import asyncio
import hashlib
import json
import os
import sys

import edge_tts

NIVEL = "hsk1" if "--nivel=1" in sys.argv else "hsk2"   # --nivel=1 → simulacro HSK 1
sys.argv = [a for a in sys.argv if a != "--nivel=1"]
BANK = os.path.join("chino", NIVEL, "simulacro-data.json")
INDEX = os.path.join("chino", NIVEL, "simulacro-audio.json")
OUT = os.path.join("chino", "audio", NIVEL)
VOICES = {"女": "zh-CN-XiaoxiaoNeural", "男": "zh-CN-YunxiNeural", "": "zh-CN-XiaoxiaoNeural", "问": "zh-CN-YunyangNeural"}


def lines(bank):
    """(hablante, texto) de todo lo que el simulacro pronuncia. 问 = la pregunta del listening 3."""
    out = [("", q["say"]) for q in bank["l1"]]
    for q in bank["l2"]:
        out += [(w, t) for w, t in q["say"]]
    for q in bank["l3"]:
        out += [(w, t) for w, t in q["say"]] + [("问", "问：" + q["q"])]
    return list(dict.fromkeys(out))


def fname(who, text):
    return NIVEL + "/sim_" + hashlib.md5(f"{who}|{text}".encode()).hexdigest()[:10] + ".mp3"


async def synth(text, voice, dest, rate, tries=4):
    for i in range(tries):
        try:
            await edge_tts.Communicate(text, voice=voice, rate=rate).save(dest)
            if os.path.getsize(dest) > 500:
                return True
        except Exception as e:  # 403 / red: reintentar
            print(f"    reintento {i + 1}: {type(e).__name__}", file=sys.stderr)
        await asyncio.sleep(1.5 * (i + 1))
    return False


async def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--rate", default="-15%")
    a = ap.parse_args()
    bank = json.load(open(BANK, encoding="utf-8"))
    os.makedirs(OUT, exist_ok=True)
    index = {} if a.force or not os.path.exists(INDEX) else json.load(open(INDEX, encoding="utf-8"))
    ok = bad = skip = 0
    for who, text in lines(bank):
        key = f"{who}|{text}"
        f = fname(who, text)
        dest = os.path.join("chino", "audio", f)
        if key in index and os.path.exists(dest) and not a.force:
            skip += 1
            continue
        print(f"  → [{who or '·'}] {text}")
        if await synth(text, VOICES[who], dest, a.rate):
            index[key] = f
            ok += 1
        else:
            bad += 1
    json.dump(index, open(INDEX, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"\n{ok} generados, {skip} ya existían, {bad} fallos · {len(index)} entradas en {INDEX}")
    sys.exit(2 if bad else 0)


if __name__ == "__main__":
    asyncio.run(main())
