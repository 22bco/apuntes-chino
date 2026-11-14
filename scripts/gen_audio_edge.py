#!/usr/bin/env python3
"""Genera audio de las FRASES de una o más clases con voces neuronales de mandarín (edge-tts, gratis, sin API key).

Alternativa a scripts/gen_audio.py (ElevenLabs/Lily) cuando no hay ELEVENLABS_API_KEY. Mismo flujo: extrae los textos
.hz de las clases, filtra los que ya están en chino/audio/mapping.json, genera zh_{md5[:10]}.mp3 y actualiza mapping.json.
Solo frases (por defecto ≥ 3 caracteres chinos): las palabras sueltas se dejan para Lily cuando haya key.

    pip install edge-tts          # servicio no oficial: necesita internet; el texto viaja a Microsoft
    python3 scripts/gen_audio_edge.py chino/intermedio1/clase08.html [más.html …]
    python3 scripts/gen_audio_edge.py --dry chino/intermedio1/clase0{6,7,8,9}.html     # solo cuenta
    opciones: --min-chars 3 · --voice zh-CN-XiaoxiaoNeural · --rate=-10% · --concurrency 6
"""
import argparse
import asyncio
import os
import re
import sys
import html as htmllib

import edge_tts

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_audio as g  # noqa: E402

HAN = re.compile(r"[㐀-鿿]")


def texts_of(path, min_chars):
    page = open(path, encoding="utf-8").read()
    out = set()
    for raw in g.HZ_RE.findall(page):
        t = htmllib.unescape(g.TAG_RE.sub("", raw)).strip()
        if t and len(t) <= g.MAX_LEN and len(HAN.findall(t)) >= min_chars:
            out.add(t)
    return out


async def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("html", nargs="+")
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--min-chars", type=int, default=3)
    ap.add_argument("--voice", default="zh-CN-XiaoxiaoNeural")
    ap.add_argument("--rate", default="-10%")
    ap.add_argument("--concurrency", type=int, default=6)
    a = ap.parse_args()
    mapping = g.load_mapping()
    todo = sorted(set().union(*[texts_of(p, a.min_chars) for p in a.html]) - set(mapping))
    print(f"Frases sin audio: {len(todo)}")
    if a.dry or not todo:
        return
    sem = asyncio.Semaphore(a.concurrency)
    done = bad = 0

    async def one(t):
        nonlocal done, bad
        fname = g.filename_for(t)
        dest = os.path.join(g.OUTPUT_DIR, fname)
        async with sem:
            for i in range(4):
                try:
                    await edge_tts.Communicate(t, voice=a.voice, rate=a.rate).save(dest)
                    if os.path.getsize(dest) > 500:
                        mapping[t] = fname
                        done += 1
                        break
                except Exception:
                    pass
                await asyncio.sleep(1.5 * (i + 1))
            else:
                bad += 1
                print("  ✗", t, file=sys.stderr)
        if (done + bad) % 100 == 0:
            g.save_mapping(mapping)
            print(f"  … {done + bad}/{len(todo)}", flush=True)

    await asyncio.gather(*[one(t) for t in todo])
    g.save_mapping(mapping)
    print(f"\n{done} generados, {bad} fallos · {len(mapping)} entradas en mapping.json")
    sys.exit(2 if bad else 0)


if __name__ == "__main__":
    asyncio.run(main())
