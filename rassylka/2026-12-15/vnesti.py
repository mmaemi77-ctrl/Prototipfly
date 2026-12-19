# Вносит пачку 15.12 в rassylka/2026-11-22/klienty.json.
# Запуск: python3 rassylka/2026-12-15/vnesti.py (повторный запуск ничего не дублирует)
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from zapisi import Z

ROOT = os.path.join(os.path.dirname(__file__), '..', '..')
KJ = os.path.join(ROOT, 'rassylka/2026-11-22/klienty.json')
d = json.load(open(KJ))

# 1. Неотправленное из вкладок 15.12 и 16.12 (на 16.12 22:20) переезжает на 17–19.12
PEREENOS = {
    15: ["tenery_altai", "natura_katun", "suvorova7_simf", "familia_simf", "elzara_bereket",
         "mcduck_belogorsk", "hanifa_bakhch", "beadbags_krym"],
    16: ["evem_posuda", "ismigul_dzhankoy", "lilya_arts", "stroymarket_belogorsk", "device_oktyabrskoe"],
    17: ["crimeansoul", "adalet_yurist", "marys_coffee", "bessonnitsa_simf"],
}
byid = {c['id']: c for c in d['clients']}
for day, ids in PEREENOS.items():
    for i in ids:
        assert i in byid, i
        byid[i]['day'] = day

# 2. Дни
novye_dni = [
    {"n": 15, "date": "17.12", "wd": "чт", "label": "День 15", "iso": "2026-12-17"},
    {"n": 16, "date": "18.12", "wd": "пт", "label": "День 16", "iso": "2026-12-18"},
    {"n": 17, "date": "19.12", "wd": "сб", "label": "День 17", "iso": "2026-12-19"},
    {"n": 18, "date": "20.12", "wd": "вс", "label": "День 18", "iso": "2026-12-20"},
    {"n": 19, "date": "21.12", "wd": "пн", "label": "День 19", "iso": "2026-12-21"},
]
d['days'] = [x for x in d['days'] if x['n'] < 15] + novye_dni

# 3. Новые из пачки 15.12: экраны первыми в своём дне
new = []
for r in Z:
    rec = {k: v for k, v in r.items() if not k.startswith('_')}
    if rec['id'] in byid:
        if r.get('_bez_ekrana'):
            for k in ('screen', 'photos', 'img'):
                byid[rec['id']].pop(k, None)
        byid[rec['id']].update(rec)
    else:
        new.append(rec)
d['clients'] += new

json.dump(d, open(KJ, 'w'), ensure_ascii=False, indent=1)

from collections import Counter
print('дни:', sorted(Counter(c['day'] for c in d['clients'] if c['day'] >= 13).items()))
print('экраны:', sorted(Counter(c['day'] for c in d['clients'] if c.get('screen') and c['day'] >= 15).items()))
print('всего:', len(d['clients']))
