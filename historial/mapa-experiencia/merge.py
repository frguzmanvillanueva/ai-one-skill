"""merge.py <in.json|areas> <advisor.json> <out.json> <out.md>
Applies an advisor review to the consolidated map."""
import json, sys
S = r"C:/Users/frguz/AppData/Local/Temp/claude/93029f1db686949e/19cdac32-7a6d-4579-90b4-c42272fd21d9/scratchpad"
AREAS = ['instalacion', 'inbox', 'mocs', 'delegar-loop', 'ajustes']

def load_base(src):
    if src == 'areas':
        m = {'areas': {}, 'rondas': []}
        for a in AREAS:
            d = json.load(open(f'{S}/areas/{a}.json', encoding='utf-8'))
            m['areas'][a] = d
        m['areas']['global'] = {'area': 'Global: portada, navegación y avisos', 'pantallas': [], 'flujos': [], 'huecos': []}
        return m
    return json.load(open(src, encoding='utf-8'))

def apply(m, adv, ronda):
    allp = {p['id']: (a, p) for a, d in m['areas'].items() for p in d['pantallas']}
    for p in adv.get('nuevas_pantallas', []):
        a = p.pop('area', 'global')
        a = a if a in m['areas'] else 'global'
        p['nuevo'] = ronda
        if p['id'] in allp:
            continue
        m['areas'][a]['pantallas'].append(p)
        allp[p['id']] = (a, p)
    for h in adv.get('nuevos_huecos', []):
        pa = allp.get(h.get('pantalla'))
        a = pa[0] if pa else 'global'
        h['nuevo'] = ronda
        m['areas'][a]['huecos'].append(h)
    hmap = {h['id']: h for d in m['areas'].values() for h in d['huecos']}
    for c in adv.get('correcciones', []):
        if c['hueco_id'] in hmap:
            h0 = hmap[c['hueco_id']]
            h0.setdefault('historial', []).append({'ronda': ronda, 'antes': h0['propuesta']})
            h0['propuesta'] = c['nueva_propuesta']
            h0['corregido'] = ronda
    for e in adv.get('enlaces_rotos', []):
        pa = allp.get(e['pantalla'])
        if not pa:
            continue
        for o in pa[1]['opciones']:
            if o['lleva_a'] == e.get('lleva_a_actual') and (not e.get('accion') or o['accion'] == e.get('accion')):
                o['lleva_a'] = e['lleva_a_correcto']
                o['corregido'] = ronda
    drop = {d['hueco_id'] for d in adv.get('descartar', [])}
    for d in m['areas'].values():
        d['huecos'] = [h for h in d['huecos'] if h['id'] not in drop]
    m['rondas'].append({'ronda': ronda, 'completo': adv.get('completo'), 'veredicto': adv.get('veredicto'),
                        'conteos': {k: len(adv.get(k, [])) for k in ['nuevas_pantallas', 'nuevos_huecos', 'correcciones', 'enlaces_rotos', 'descartar']}})
    return m

def to_md(m):
    out = []
    for a, d in m['areas'].items():
        out.append(f"\n# ÁREA {a}: {d['area']}\n## Pantallas")
        for p in d['pantallas']:
            ops = '; '.join(f"{o['accion']}→{o['lleva_a']}" for o in p['opciones'])
            out.append(f"- [{p['id']}] {p['nombre']} ({p['quien']}, {p.get('entorno','')}): {p['que_ve']} | Opciones: {ops} | Estados: {', '.join(p.get('estados', []))}")
        out.append('## Flujos')
        for f in d.get('flujos', []):
            out.append(f"- {f['nombre']}: {' → '.join(f['pasos'])}")
        out.append('## Huecos')
        for h in d['huecos']:
            out.append(f"- [{h['id']}|{h['prioridad']}] ({h['pantalla']}) {h['problema']} ⇒ {h['propuesta']}")
    out.append('\n# Rondas del advisor')
    for r in m['rondas']:
        out.append(f"- Ronda {r['ronda']}: completo={r['completo']} — {r['veredicto']}")
    return '\n'.join(out)

if __name__ == '__main__':
    src, advf, outj, outmd = sys.argv[1:5]
    m = load_base(src)
    adv = json.load(open(advf, encoding='utf-8'))
    ronda = len(m['rondas']) + 1
    m = apply(m, adv, ronda)
    json.dump(m, open(outj, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    open(outmd, 'w', encoding='utf-8').write(to_md(m))
    n = sum(len(d['pantallas']) for d in m['areas'].values()); h = sum(len(d['huecos']) for d in m['areas'].values())
    print(f'ronda {ronda}: {n} pantallas, {h} huecos, completo={adv.get("completo")}')
