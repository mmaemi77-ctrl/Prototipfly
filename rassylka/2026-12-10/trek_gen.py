# Готовит файлы для трекера «Мои клиенты» из пачки 10.12 (папка trek/, в git не идёт)
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from zapisi import Z
D = os.path.join(os.path.dirname(__file__), 'trek'); os.makedirs(D, exist_ok=True)
URL = "https://claude.ai/artifact/Pmkp4Anf3rZrEPbegvKnAq"
DNI = {9: ("пт", "11.12", "2026-12-11"), 10: ("сб", "12.12", "2026-12-12"), 11: ("вс", "13.12", "2026-12-13"),
       12: ("пн", "14.12", "2026-12-14"), 13: ("вт", "15.12", "2026-12-15"), 14: ("ср", "16.12", "2026-12-16")}
CH = {"Instagram": "ig", "WhatsApp": "wa", "Телеграм": "tg"}
def chans(links):
    out = []
    for l in links:
        c = CH.get(l['t'], 'vk' if l['t'].startswith('ВКонтакте') else None)
        if c and c not in out: out.append(c)
    return out
kl = json.load(open(os.path.join(os.path.dirname(__file__), '..', '2026-11-22', 'klienty.json')))
byid = {c['id']: c for c in kl['clients']}
files = []
order = 454
def doc(r, status, ch, ng, day, extra_next=None, last=None):
    global order
    wd, dt, iso = DNI[day]
    scr = r.get('screen')
    d = {"name": r['name'], "niche": r.get('niche', ''), "nicheGroup": ng, "address": r.get('city', ''),
         "channel": ch, "channels": chans(r['links']) or [ch], "contact": r.get('where', ''),
         "links": [{"label": l['t'], "url": l['u']} for l in r['links']],
         "message": f"Тексты{' и экран' if scr else ''} в рассылке: {URL}, вкладка «{wd} {dt}»",
         "summary": (r.get('why', '') + (f" Экран: «{r['_head']}»." if r.get('_head') else '')).strip(),
         "notes": ("Пачка 10.12. " + r.get('note', '')).strip(),
         "status": status, "order": order, "nextTouch": iso,
         "nextStep": extra_next or ((f"Нужно фото для экрана (в рассылке под карточкой), потом собрать экран. " if scr else "")
                     + f"Отправить {dt} и отметить в рассылке. Молчит 3 дня → один пинг с новым поводом. Ответит → своя сессия «Клиент: <название>», цифру сразу не называть.")}
    if r.get('who'): d['notes'] += f" Пишем: {r['who']}."
    if last: d['lastTouch'] = last
    order += 1
    return d
for r in Z:
    tid = r['id'].replace('_', '-')
    d = doc(r, "draft", r['_ch'], r['_ng'], r['day'])
    fp = os.path.join(D, tid + '.json'); json.dump(d, open(fp, 'w'), ensure_ascii=False)
    files.append({"op": "set", "path": "clients/" + tid, "file_path": os.path.abspath(fp)})
# из дня 8, которых не было в трекере
EXTRA = {"dikiy_ssam": ("draft", "tg", "beauty", 9, None, None),
         "tourist_dagestan": ("draft", "tg", "services", 9, None, None),
         "moveon_simf": ("draft", "wa", "beauty", 9, None, None)}
for i in ["arii_tour", "ramazan_travel_05", "aditour_kz", "aru_tour", "car_pictrr", "hattori_store"]:
    EXTRA[i] = ("sent", None, "services", 11,
                "Первое касание ушло 10.12. Молчит до 13.12 → один пинг с новым поводом, первое сообщение не повторяем. Ответит → своя сессия «Клиент: <название>».",
                "2026-12-10")
for i, (st, ch, ng, day, nx, last) in EXTRA.items():
    r = dict(byid[i]); r['_head'] = None
    if ch is None:
        ch = 'wa' if any(l['t'] == 'WhatsApp' for l in r['links']) else ('tg' if any(l['t'] == 'Телеграм' for l in r['links']) else 'ig')
    d = doc(r, st, ch, ng, day, nx, last)
    if st == 'sent': d['message'] = f"Тексты в рассылке: {URL}, вкладка «чт 10.12»"
    d['notes'] = "Рассылка 10.12 (туры и разное). " + r.get('note', '')
    tid = i.replace('_', '-')
    fp = os.path.join(D, tid + '.json'); json.dump(d, open(fp, 'w'), ensure_ascii=False)
    files.append({"op": "set", "path": "clients/" + tid, "file_path": os.path.abspath(fp)})
# перенос остатков дня 8 на 11.12
for tid in ["didi-sterlitamak", "kuhnichlb", "bionika-ufa"]:
    m = {"nextTouch": "2026-12-11", "message": f"Тексты в рассылке: {URL}, вкладка «пт 11.12» (перенесено с 10.12)"}
    fp = os.path.join(D, tid + '.json'); json.dump(m, open(fp, 'w'), ensure_ascii=False)
    files.append({"op": "merge", "path": "clients/" + tid, "file_path": os.path.abspath(fp), "ifVersion": 1})
json.dump(files[:50], open(os.path.join(D, '_part1.json'), 'w'), ensure_ascii=False)
json.dump(files[50:], open(os.path.join(D, '_part2.json'), 'w'), ensure_ascii=False)
print(len(files), 'last order', order - 1)
