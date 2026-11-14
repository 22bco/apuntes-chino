#!/usr/bin/env python3
"""Genera chino/practica-data.json: el corpus de la hoja de práctica de escritura (intermedio1/practica.html).

Junta, con pinyin y traducción:
  - todas las palabras y frases de las tablas y diálogos de basico2, basico3 e intermedio1
    (Básico 1 usa otro formato y queda cubierto por el vocabulario HSK 1);
  - las 150 palabras HSK 1 (hsk1/hsk1-data.json) y las 202 de HSK 2 (hsk2/hsk2-data.json),
    incluso las que todavía no se vieron en clase.

Cada ítem: {hz, py, es, s: «B3 Clase 02», c: «basico3/clase02», sec: sección de la clase,
            t: «w» palabra (≤4 caracteres) | «f» frase, h: 0 | 1 | 2 (nivel HSK), g: tema HSK}

    python3 scripts/gen_practica.py      # correr al cerrar cada clase (junto con gen_frases.py)
"""
import glob
import html
import json
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'chino')
OUT = os.path.join(ROOT, 'practica-data.json')
HAN = re.compile(r'[㐀-鿿]')
EMOJI = re.compile('[\U0001F000-\U0001FAFF⌀-⏿☀-➿️‍⬀-⯿]')
LEVELS = {'basico2': 'B2', 'basico3': 'B3', 'intermedio1': 'I1'}

HSK1_TEMAS = {
    '01': 'Pronombres y saludos', '02': 'Identidad: 是 y 叫', '03': 'Familia y personas', '04': 'Números y dinero',
    '05': 'Fechas y días', '06': 'La hora', '07': 'Clasificadores y demostrativos', '08': 'Partículas 的 / 了 / 吗 / 呢',
    '09': 'Adverbios y 和', '10': 'Interrogativos', '11': 'Existencia y ubicación', '12': 'Verbos modales y gustos',
    '13': 'Acciones y rutina', '14': 'Clima, comida y cosas',
}
HSK2_CATS = {
    'verbos': 'Verbos', 'objetos': 'Objetos', 'adjetivos': 'Adjetivos', 'particulas': 'Partículas y clasificadores',
    'lugares': 'Lugares', 'direcciones': 'Posición y dirección', 'adverbios': 'Adverbios', 'personas': 'Personas',
    'tiempo': 'Tiempo', 'conjunciones': 'Conjunciones', 'comida': 'Comida y bebida', 'deportes': 'Deportes y actividades',
    'pronombres': 'Pronombres', 'colores': 'Colores', 'cuerpo': 'Cuerpo', 'familia': 'Familia', 'expresiones': 'Expresiones',
    'transporte': 'Transporte', 'ropa': 'Ropa', 'numeros': 'Números',
}


def text(frag):
    frag = re.sub(r'<span class="(hsk\d|beyond)">.*?</span>', '', frag, flags=re.S)   # badges de nivel
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', frag))).strip()


def clean_es(es):
    es = EMOJI.sub('', es)
    es = re.sub(r'\s*\([^()]*\)', '', es)        # notas entre paréntesis: (Clase 07 §7), (con 了…)
    es = re.sub(r'\s+', ' ', es).strip(' .;—-')
    return es


def key(hz):
    return ''.join(HAN.findall(hz))


def class_items():
    paths = []
    for base in ('basico2', 'basico3', 'intermedio1'):
        paths += sorted(glob.glob(os.path.join(ROOT, base, 'clase*.html')))
    for path in paths:
        rel = os.path.relpath(path, ROOT)
        base, fname = rel.split(os.sep)[0], os.path.basename(rel)
        num = re.search(r'(\d+)', fname).group(1)
        label, slug = f'{LEVELS[base]} Clase {num}', f'{base}/{fname[:-5]}'
        page = open(path, encoding='utf-8').read()
        heads = [(m.start(), re.sub(r'\s+', ' ', EMOJI.sub('', text(m.group(1)))).strip())
                 for m in re.finditer(r'<h2[^>]*>(.*?)</h2>', page, re.S)]
        found = []   # (posición, hz, py, es)
        for m in re.finditer(r'<td class="hz"[^>]*>(.*?)</td>\s*<td class="pinyin-col"[^>]*>(.*?)</td>\s*<td[^>]*>(.*?)</td>', page, re.S):
            found.append((m.start(), text(m.group(1)), text(m.group(2)), text(m.group(3))))
        for m in re.finditer(r'<span class="hz">(.*?)</span>\s*<br>\s*<em>(.*?)</em>', page, re.S):
            em = text(m.group(2))
            if ' — ' in em:
                py, es = em.split(' — ', 1)
                found.append((m.start(), text(m.group(1)), py, es))
        found.sort()
        for pos, hz, py, es in found:
            sec = ''
            for hp, ht in heads:
                if hp <= pos:
                    sec = ht
            yield dict(hz=hz.replace(' ', ''), py=py, es=clean_es(es), s=label, c=slug, sec=sec)


def main():
    h1 = {w['hz']: w for w in json.load(open(os.path.join(ROOT, 'hsk1', 'hsk1-data.json'), encoding='utf-8'))}
    h2 = {w['hz']: w for w in json.load(open(os.path.join(ROOT, 'hsk2', 'hsk2-data.json'), encoding='utf-8'))}
    items, seen = [], {}
    for it in class_items():
        k = key(it['hz'])
        if not k or not it['es'] or '/' in it['hz'] or '…' in it['hz'] or '...' in it['hz'] or '=' in it['hz'] or len(k) > 26:
            continue
        # filas rotas (el patrón se comió varias filas seguidas): pinyin o español absurdamente largos
        if len(it['py']) > 110 or len(it['es']) > 140 or HAN.search(it['py']) or len(it['hz']) > 45:
            continue
        if k in seen:
            continue
        n = len(k)
        it.update(t='w' if n <= 4 else 'f', h=0, g='')
        seen[k] = it
        items.append(it)
    # HSK 1 / HSK 2: marcar las vistas en clase y agregar las que faltan (después de las de clase)
    for lvl, data in ((1, h1), (2, h2)):
        for hz, w in data.items():
            g = HSK1_TEMAS.get(w.get('tema', ''), '') if lvl == 1 else HSK2_CATS.get(w.get('cat', ''), '')
            if hz in seen:
                it = seen[hz]
                it['h'], it['g'] = lvl, g
                if it['t'] == 'w':
                    it['es'] = clean_es(w['es'])      # la glosa del dato maestro es más limpia para una palabra suelta
                continue
            it = dict(hz=hz, py=w['py'], es=clean_es(w['es']), s=f'HSK {lvl}', c='', sec=g, t='w', h=lvl, g=g)
            seen[hz] = it
            items.append(it)
    # HSK 1 (lista ampliada 3.0, 300 palabras): el HSK 2 del nuevo formato es acumulativo (500). Las 150 del núcleo
    # clásico ya están arriba; aquí se agregan las otras 150 aunque no se hayan visto en clase.
    cats1 = {'verbos': 'Verbos', 'pronombres': 'Pronombres', 'particulas': 'Partículas y clasificadores', 'tiempo': 'Tiempo',
             'objetos': 'Objetos', 'lugares': 'Lugares', 'adjetivos': 'Adjetivos', 'numeros': 'Números', 'personas': 'Personas',
             'comida': 'Comida y bebida', 'familia': 'Familia', 'expresiones': 'Expresiones'}
    for w in json.load(open(os.path.join(ROOT, 'vocab_hsk1.json'), encoding='utf-8')):
        k = key(w['hz'])
        if not k:
            continue
        g = 'Ampliación 3.0 · ' + cats1.get(w.get('cat'), 'Otras')
        if k in seen or w['hz'] in seen:
            it = seen.get(k) or seen.get(w['hz'])
            if not it['h'] and it['t'] == 'w':     # palabra de clase que también es HSK 1: marcarla
                it['h'], it['g'] = 1, g
                it['es'] = clean_es(w['es'])
            continue
        it = dict(hz=w['hz'], py=w['py'], es=clean_es(w['es']), s='HSK 1', c='', sec=g, t='w' if len(k) <= 4 else 'f', h=1, g=g)
        seen[w['hz']] = it
        items.append(it)
    # frases de ejemplo escritas a mano (chino/ejemplos-hsk2.json, ver scripts/gen_ejemplos_hsk2.py)
    h2g = {key(w['hz']): HSK2_CATS.get(w.get('cat'), '') for w in h2.values()}
    exp = os.path.join(ROOT, 'ejemplos-hsk2.json')
    if os.path.exists(exp):
        for e in json.load(open(exp, encoding='utf-8')):
            k = key(e['hz'])
            if k in seen:
                continue
            if e.get('text'):
                kw, kg, sec = 'texto', 'Lecturas', 'Textos cortos para leer y copiar'
            elif e.get('gram'):
                kw, kg, sec = e['k'], 'Gramática', 'Gramática HSK 2 · ' + e['k']
            else:
                kw, kg = e['k'], h2g.get(key(e['k']), '')
                sec = 'Frases con ' + e['k']
            it = dict(hz=e['hz'], py=e['py'], es=e['es'], s='Ejemplo', c='', sec=sec, t='f', h=0, g='', kw=kw, kg=kg, e=1)
            seen[e['hz']] = it
            items.append(it)
    with open(OUT, 'w', encoding='utf-8') as fh:
        json.dump(items, fh, ensure_ascii=False, separators=(',', ':'))
    w = sum(1 for i in items if i['t'] == 'w'); f = len(items) - w
    n1 = sum(1 for i in items if i['h'] == 1); n2 = sum(1 for i in items if i['h'] == 2)
    ne = sum(1 for i in items if i.get('e'))
    print(f'chino/practica-data.json: {len(items)} ítems ({w} palabras, {f} frases) · HSK 1: {n1} · HSK 2: {n2} · ejemplos: {ne} · {os.path.getsize(OUT) // 1024} KB')


if __name__ == '__main__':
    main()
