#!/usr/bin/env python3
"""Genera el audio ElevenLabs (voz Lily) de todas las líneas del simulacro HSK 2 (chino/hsk2/simulacro-data.json).

Escribe los MP3 en chino/audio/ y actualiza chino/audio/mapping.json; el simulacro usa ese audio
cuando existe y, si no, la voz del navegador. Reutiliza las funciones de gen_audio.py.

    export ELEVENLABS_API_KEY="sk_..."          # nunca hardcodear la key en el repo
    python3 scripts/gen_simulacro_audio.py          # genera lo que falte
    python3 scripts/gen_simulacro_audio.py --dry    # solo lista las líneas que faltan
"""
import argparse
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_audio as g  # noqa: E402

BANK = os.path.join("chino", "hsk2", "simulacro-data.json")


def lines(bank):
    """Textos que el simulacro pronuncia: oraciones, líneas de diálogo y la pregunta (con «问：»)."""
    out = []
    for q in bank["l1"]:
        out.append(q["say"])
    for q in bank["l2"]:
        out += [t for _, t in q["say"]]
    for q in bank["l3"]:
        out += [t for _, t in q["say"]] + ["问：" + q["q"]]
    return list(dict.fromkeys(out))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dry", action="store_true", help="solo listar lo que falta")
    args = ap.parse_args()
    bank = json.load(open(BANK, encoding="utf-8"))
    mapping = g.load_mapping()
    todo = [t for t in lines(bank) if t not in mapping]
    print(f"Líneas del simulacro: {len(lines(bank))} · ya con audio: {len(lines(bank)) - len(todo)} · por generar: {len(todo)}")
    if args.dry or not todo:
        for t in todo:
            print("  ·", t)
        return
    key = os.environ.get("ELEVENLABS_API_KEY")
    if not key:
        sys.exit('ERROR: falta ELEVENLABS_API_KEY en el entorno.\n  export ELEVENLABS_API_KEY="sk_..."')
    ok = bad = 0
    for t in todo:
        fname = g.filename_for(t)
        print("  →", t)
        if g.synth(key, t, os.path.join(g.OUTPUT_DIR, fname)):
            mapping[t] = fname
            ok += 1
        else:
            bad += 1
        time.sleep(0.25)
    g.save_mapping(mapping)
    print(f"\nResumen: {ok} generados, {bad} fallos.")
    sys.exit(2 if bad else 0)


if __name__ == "__main__":
    main()
