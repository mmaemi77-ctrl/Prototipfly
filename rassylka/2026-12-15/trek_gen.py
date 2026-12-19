# Готовит файлы для трекера «Мои клиенты» из пачки 15.12 (папка trek/, в git не идёт)
# python3 rassylka/2026-12-15/trek_gen.py <trek.json> <status.json>
# trek.json: {id: {version, data}} из выгрузки трекера, status.json: {id: {sent, t, ...}} из рассылки
import json, os, sys, datetime
sys.path.insert(0, os.path.dirname(__file__))
from zapisi import Z
D = os.path.join(os.path.dirname(__file__), 'trek'); os.makedirs(D, exist_ok=True)
T = json.load(open(sys.argv[1]))
ST = json.load(open(sys.argv[2]))
URL = "https://claude.ai/artifact/Pmkp4Anf3rZrEPbegvKnAq"
DNI = {15: ("чт", "17.12", "2026-12-17"), 16: ("пт", "18.12", "2026-12-18"), 17: ("сб", "19.12", "2026-12-19"),
       18: ("вс", "20.12", "2026-12-20"), 19: ("пн", "21.12", "2026-12-21")}
CH = {"Instagram": "ig", "WhatsApp": "wa", "Телеграм": "tg"}
SLED = "Ответит → своя сессия «Клиент: <название>», цифру сразу не называть."


def chans(links):
    out = []
    for l in links:
        c = CH.get(l['t'], 'vk' if l['t'].startswith('ВКонтакте') else None)
        if c and c not in out: out.append(c)
    return out


files = []
order = max((o['data'] or {}).get('order', 0) for o in T.values()) + 1


def add(op, tid, d, ver=None):
    fp = os.path.join(D, tid + '.json'); json.dump(d, open(fp, 'w'), ensure_ascii=False)
    f = {"op": op, "path": "clients/" + tid, "file_path": os.path.abspath(fp)}
    if ver: f["ifVersion"] = ver
    files.append(f)


# 1. Новые из пачки и повторные заходы
for r in Z:
    tid = r['id'].replace('_', '-')
    wd, dt, iso = DNI[r['day']]
    scr = r.get('screen')
    msg = f"Тексты{' и экран' if scr else ''} в рассылке: {URL}, вкладка «{wd} {dt}»"
    nxt = ((f"Нужно фото для экрана (в рассылке под карточкой), потом собрать экран. " if scr else "")
           + f"Отправить {dt} и отметить в рассылке. Молчит 3 дня → один пинг с новым поводом. {SLED}")
    if tid in T:  # повторный заход: старую запись не затираем
        old = T[tid]['data']
        m = {"nextTouch": iso, "message": msg,
             "nextStep": f"Повторный заход {dt} в другом канале ({r['where']}). Это последнее сообщение: молчат → больше не пишем. {SLED}",
             "notes": (old.get('notes', '') + f" Пачка 15.12: повторный заход {dt}, тексты в рассылке.").strip()}
        add("merge", tid, m, T[tid]['version'])
        continue
    d = {"name": r['name'], "niche": r.get('niche', ''), "nicheGroup": r['_ng'], "address": r.get('city', ''),
         "channel": r['_ch'], "channels": chans(r['links']) or [r['_ch']], "contact": r.get('where', ''),
         "links": [{"label": l['t'], "url": l['u']} for l in r['links']],
         "message": msg,
         "summary": (r.get('why', '') + (f" Экран: «{r['_head']}»." if r.get('_head') else '')).strip(),
         "notes": ("Пачка 15.12. " + r.get('note', '')).strip(),
         "status": "draft", "order": order, "nextTouch": iso, "nextStep": nxt}
    if r.get('who'): d['notes'] += f" Пишем: {r['who']}."
    order += 1
    add("set", tid, d)

# 2. Перенос неотправленного с 15–16.12
PEREENOS = {15: ["tenery-altai", "natura-katun", "suvorova7-simf", "familia-simf", "elzara-bereket",
                 "mcduck-belogorsk", "hanifa-bakhch", "beadbags-krym"],
            16: ["evem-posuda", "ismigul-dzhankoy", "lilya-arts", "stroymarket-belogorsk", "device-oktyabrskoe"],
            17: ["crimeansoul", "adalet-yurist", "marys-coffee", "bessonnitsa-simf"]}
for day, ids in PEREENOS.items():
    wd, dt, iso = DNI[day]
    for tid in ids:
        old = T[tid]['data']
        m = {"nextTouch": iso, "message": f"Тексты в рассылке: {URL}, вкладка «{wd} {dt}» (перенесено, не успели отправить)"}
        m["nextStep"] = old.get('nextStep', '').replace("Отправить 15.12", f"Отправить {dt}").replace("Отправить 16.12", f"Отправить {dt}")
        add("merge", tid, m, T[tid]['version'])

# 3. Отправленные по рассылке, а в трекере ещё черновик
for sid, s in ST.items():
    if sid.endswith('-ping') or not s.get('sent'): continue
    tid = sid.replace('_', '-')
    if tid not in T or T[tid]['data'].get('status') != 'draft': continue
    dt = datetime.datetime.fromtimestamp(s['t'] / 1000, datetime.timezone(datetime.timedelta(hours=3)))
    ping = dt + datetime.timedelta(days=3)
    m = {"status": "sent", "lastTouch": dt.strftime('%Y-%m-%d'), "nextTouch": ping.strftime('%Y-%m-%d'),
         "nextStep": f"Первое касание ушло {dt.strftime('%d.%m')} (отметка в рассылке). Молчат → один пинг с новым поводом {ping.strftime('%d.%m')}, первое сообщение не повторяем. {SLED}"}
    if s.get('replied'):
        m["status"] = "replied"
        m["nextStep"] = f"Первое касание ушло {dt.strftime('%d.%m')}, в рассылке отмечено «ответили». Переписку вести в своей сессии «Клиент: {T[tid]['data'].get('name', '')}» и записать туда ответ дословно."
    add("merge", tid, m, T[tid]['version'])

for n in range(0, len(files), 50):
    json.dump(files[n:n + 50], open(os.path.join(D, f'_part{n // 50 + 1}.json'), 'w'), ensure_ascii=False)
print(len(files), 'файлов, частей', (len(files) + 49) // 50, 'последний order', order - 1)
