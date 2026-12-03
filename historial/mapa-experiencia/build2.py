"""build2.py: compact, flow-first redraw of the final map -> board2/ops-N.json (db_write ops)"""
import json, math, os, shutil
S = r"C:/Users/frguz/AppData/Local/Temp/claude/93029f1db686949e/19cdac32-7a6d-4579-90b4-c42272fd21d9/scratchpad"
m = json.load(open(S + '/mapa-final.json', encoding='utf-8'))
OUT = S + '/board2'; shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT)

W, GX, GY, PAD, PERROW = 320, 64, 56, 24, 9
CPL, LH = 38, 21
NL = chr(10)
def h_of(t, cpl=CPL):
    n = sum(max(1, math.ceil(len(l.replace('**', '').replace('*', '')) / cpl)) for l in t.split('\n'))
    return n * LH + 36

els, order = {}, []
def add(el, back=False):
    i = f'e{len(els) + 1}'; els[i] = el
    order.insert(0, i) if back else order.append(i); return i

allp = {p['id']: p for d in m['areas'].values() for p in d['pantallas']}
OTRAS = {'lector-espejo', 'destinatario'}
LANES = [('global', 'Portada y navegación'), ('instalacion', 'Primera vez y permisos'), ('inbox', 'Inbox y aprobación'),
         ('mocs', 'Proyectos y áreas (MoCs)'), ('delegar-loop', 'Delegar, cola de salida y loop'),
         ('ajustes', 'Ajustes, aprendizaje y ciclo de vida'), ('otras', 'Otras personas: lector de espejo y destinatario')]
lane_of = {}
lanes = {k: [] for k, _ in LANES}
for a, d in m['areas'].items():
    for p in d['pantallas']:
        k = 'otras' if p['quien'] in OTRAS else a
        lanes[k].append(p); lane_of[p['id']] = k
gaps = {}; low = {}
for a, d in m['areas'].items():
    for h in d['huecos']:
        (low.setdefault(lane_of.get(h['pantalla'], a), []) if h['prioridad'] == 'baja' else gaps.setdefault(h['pantalla'], [])).append(h)
flows_all = [f['pasos'] for d in m['areas'].values() for f in d.get('flujos', [])]

def rtag(x): return f"R{x}" if x else 'R0'

# ---------- header
add({'type': 'text', 'x': 0, 'y': -440, 'text': 'Ai-One · Mapa de experiencia', 'size': 'title'})
add({'type': 'text', 'x': 0, 'y': -370, 'text': 'Cada pantalla, sus opciones y dónde tropieza', 'size': 'large'})
lx = 0
for color, label, extra in [('blue', 'Pantalla del dueño', {}), ('purple', 'Pantalla de otra persona o no técnico', {}),
                            ('pink', 'Nota: hueco alto o medio y su solución', {}), ('white', 'Borde terracota: lo cambió el advisor', {'stroke': 'terracotta'})]:
    add({'type': 'shape', 'kind': 'rounded', 'x': lx, 'y': -300, 'w': 300, 'h': 48, 'color': color, 'size': 'small', 'text': label, **extra})
    lx += 324
add({'type': 'text', 'x': 0, 'y': -232, 'wrap': 1250, 'size': 'small', 'text': 'Se lee como recorrido: el número es el orden dentro de cada área y las flechas siguen el flujo principal. R0 = mapeo inicial; R1 a R4 = ronda del advisor en que apareció o se corrigió. Los huecos de prioridad baja están al final.'})
rs = m['rondas']
rtxt = '**Rondas del advisor (Fable)**\n' + '\n'.join(
    f"- R{x['ronda']}: {'completo' if x['completo'] else 'faltan cosas'} · {x['conteos'].get('nuevas_pantallas', 0)} pantallas y {x['conteos'].get('nuevos_huecos', 0)} huecos nuevos, {x['conteos'].get('correcciones', 0)} propuestas corregidas" for x in rs) + \
    '\n**Resultado:** 69 pantallas, 13 recorridos de punta a punta, 78 huecos altos o medios, todos con solución.'
add({'type': 'shape', 'kind': 'rounded', 'x': 1340, 'y': -440, 'w': 1000, 'h': h_of(rtxt, 110) + 10, 'color': 'white', 'size': 'small', 'textAlign': 'left', 'text': rtxt})

y = -120
# ---------- journeys
gfl = m['areas']['global'].get('flujos', [])
cont = {'type': 'container', 'x': 0, 'y': y, 'w': 2*1180 + 48 + 40, 'h': 0, 'text': 'Recorridos de punta a punta'}
add(cont, back=True)
rowh = 0; yy = y + PAD
for i, f in enumerate(gfl):
    txt = f"**{f['nombre']}**\n" + ' → '.join(allp[s]['nombre'] if s in allp else s for s in f['pasos'])
    c = i % 2
    hh = h_of(txt, 150) - 10
    add({'type': 'text', 'x': 24 + c * 1200, 'y': yy, 'wrap': 1160, 'size': 'small', 'text': txt})
    rowh = max(rowh, hh)
    if c == 1 or i == len(gfl) - 1:
        yy += rowh + 12; rowh = 0
cont['h'] = yy - y + 12
y += cont['h'] + 110

# ---------- lanes
for k, title in LANES:
    ps = lanes[k]
    if not ps: continue
    # order: walk flows of this lane, longest first, then remaining
    seq = []
    for steps in sorted([s for s in flows_all if any(x in {p['id'] for p in ps} for x in s)], key=len, reverse=True):
        for s in steps:
            if s in {p['id'] for p in ps} and s not in seq: seq.append(s)
    for p in ps:
        if p['id'] not in seq: seq.append(p['id'])
    cont = {'type': 'container', 'x': 0, 'y': y, 'w': 0, 'h': 0, 'text': title}
    add(cont, back=True)
    ids = {}; pos = {}
    rows = [seq[i:i + PERROW] for i in range(0, len(seq), PERROW)]
    yy = y + PAD; maxw = 0
    n = 0
    for r, row in enumerate(rows):
        colb = []; rowgaps = []
        for c, sid in enumerate(row):
            n += 1; p = allp[sid]; x = PAD + c * (W + GX)
            ops = NL.join(f"→ {o['accion']}" + ('' if o['lleva_a'] == sid else f" · *{allp[o['lleva_a']]['nombre'] if o['lleva_a'] in allp else o['lleva_a']}*") for o in p['opciones'])
            touched = p.get('nuevo') or any(o.get('corregido') for o in p['opciones'])
            ent = p.get('entorno') or 'todos'
            head = f"**{n}. {p['nombre']}** · {rtag(p.get('nuevo'))}" + ('' if ent == 'todos' else f" · {ent}")
            txt = head + NL + p['que_ve'] + NL + ops
            h = h_of(txt)
            ids[sid] = add({'type': 'shape', 'kind': 'rounded', 'x': x, 'y': yy, 'w': W, 'h': h, 'size': 'small', 'textAlign': 'left',
                            'color': 'purple' if (p['quien'] in OTRAS or p['quien'] == 'no-tecnico') else 'blue', 'text': txt,
                            **({'stroke': 'terracotta'} if touched else {})})
            pos[sid] = (r, c); colb.append(yy + h + 16); maxw = max(maxw, x + W)
            for g in sorted(gaps.get(sid, []), key=lambda g: (g['prioridad'] != 'alta', g['id'])):
                rowgaps.append((c, n, p['nombre'], g))
        for c, num, nom, g in rowgaps:
            lo = min(range(len(colb)), key=lambda i: colb[i])
            cc = c if colb[c] <= colb[lo] + 260 else lo
            hist = g.get('historial', [])
            tag = rtag(g.get('nuevo')) + ''.join(f" · corregida R{x_['ronda']}" for x_ in hist)
            ref = '' if cc == c else f"Pantalla {num}. {nom} · "
            tt = f"**{ref}{g['prioridad'].upper()} · {tag}**" + NL + g['problema'] + NL + f"**Solución:** {g['propuesta']}"
            gh = h_of(tt)
            add({'type': 'shape', 'kind': 'rounded', 'x': PAD + cc * (W + GX), 'y': colb[cc], 'w': W, 'h': gh, 'color': 'pink', 'size': 'small', 'textAlign': 'left', 'text': tt,
                 **({'stroke': 'terracotta'} if (g.get('nuevo') or hist) else {})})
            colb[cc] += gh + 12
        yy = max(colb) + GY
    cont['w'] = maxw + PAD; cont['h'] = yy - y - GY + PAD
    # arrows: consecutive flow steps that sit side by side in the same row
    seen = set()
    for steps in flows_all:
        for a_, b_ in zip(steps, steps[1:]):
            if a_ in pos and b_ in pos and pos[a_][0] == pos[b_][0] and pos[b_][1] == pos[a_][1] + 1 and (a_, b_) not in seen:
                seen.add((a_, b_))
                add({'type': 'arrow', 'from': ids[a_], 'to': ids[b_], 'fromSide': 'right', 'toSide': 'left', 'color': 'blue'})
    y += cont['h'] + 110

# ---------- low-priority details
cont = {'type': 'container', 'x': 0, 'y': y, 'w': 0, 'h': 0, 'text': 'Detalles de prioridad baja'}
add(cont, back=True)
x = PAD; mh = 0
names = dict(LANES)
for k, _ in LANES:
    L = low.get(k, [])
    if not L: continue
    t = f"**{names[k]}**\n" + '\n'.join(f"- *{allp[h['pantalla']]['nombre'] if h['pantalla'] in allp else h['pantalla']}:* {h['problema']} **→** {h['propuesta']}" for h in L)
    hh = h_of(t, 60)
    add({'type': 'text', 'x': x, 'y': y + PAD, 'wrap': 520, 'size': 'small', 'text': t})
    x += 560; mh = max(mh, hh)
cont['w'] = x; cont['h'] = mh + 2 * PAD
y += cont['h'] + 110

# ---------- evolution
gone = m.get('eliminadas', []) + [{'nombre': 'Hueco ' + d['id'], 'ronda': d['ronda'], 'motivo': d['por_que']} for d in m.get('descartados', [])]
cont = {'type': 'container', 'x': 0, 'y': y, 'w': 0, 'h': 0, 'text': 'Evolución: lo que el advisor quitó o fusionó'}
add(cont, back=True)
x = PAD; mh = 0
for g in gone:
    t = f"**{g['nombre']}** · quitado en R{g['ronda']}\n{g.get('motivo', '')}"
    hh = h_of(t)
    add({'type': 'shape', 'kind': 'rounded', 'x': x, 'y': y + PAD, 'w': W, 'h': hh, 'color': 'white', 'stroke': 'terracotta', 'size': 'small', 'textAlign': 'left', 'text': t})
    x += W + 24; mh = max(mh, hh)
cont['w'] = x; cont['h'] = mh + 2 * PAD
y += cont['h']

# ---------- ops
OLD = 309
ops = []
for i in order:
    n_ = int(i[1:])
    op = {'op': 'set', 'path': f'elements/{i}', 'data': els[i]}
    if n_ <= OLD: op['ifVersion'] = 1
    ops.append(op)
for n_ in range(len(els) + 1, OLD + 1):
    ops.append({'op': 'delete', 'path': f'elements/e{n_}', 'ifVersion': 1})
ops.append({'op': 'update', 'path': 'board/meta', 'ifVersion': 1, 'data': {'order': order}})
ops.append({'op': 'set', 'path': 'board/claim-c63r0u93', 'ifVersion': 1, 'data': {}})
batches = [ops[i:i + 50] for i in range(0, len(ops), 50)]
for k_, b in enumerate(batches):
    json.dump(b, open(f'{OUT}/ops-{k_}.json', 'w', encoding='utf-8'), ensure_ascii=False)
print(len(els), 'elements;', len(ops), 'ops;', len(batches), 'batches; height', y, 'width', max(e.get('x', 0) + e.get('w', 0) for e in els.values() if 'x' in e))
print([os.path.getsize(f'{OUT}/ops-{k_}.json') for k_ in range(len(batches))])
