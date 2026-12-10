#!/usr/bin/env python3
"""Цифры за день для отчёта в чат курса.

Читает выгрузки хранилищ (ArtifactData / db_list с as_file) и git всех веток,
печатает сводку за день: касания рассылки, ответы клиентов, работа сессий.

    python3 _instrumenty/otchet.py --tracker <файл трекера> --status <файл отметок> [--status <ещё страница>] [--date 2026-12-09]

Трекер «Мои клиенты»: артефакт CzgWNWUNhT8ciAFcdFMztu, коллекция clients.
Отметки рассылки: артефакт Pmkp4Anf3rZrEPbegvKnAq, коллекция status; у каждой новой
страницы рассылки (ссылки в rassylka/PEREDACHA.md) своя коллекция status, --status можно повторять.
Дата по Крыму (UTC+3), без неё сегодняшняя.
"""
import argparse
import glob
import json
import subprocess
from datetime import datetime, timedelta, timezone

MSK = timezone(timedelta(hours=3))
MESYACY = ['января', 'февраля', 'марта', 'апреля', 'мая', 'июня', 'июля',
           'августа', 'сентября', 'октября', 'ноября', 'декабря']


def read_dump(path):
    docs = []
    with open(path, encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line.startswith('{'):
                continue
            try:
                d = json.loads(line)
            except json.JSONDecodeError:
                continue
            if 'id' in d:
                docs.append(d)
    return docs


def ts(s):
    return datetime.fromisoformat(s.replace('Z', '+00:00'))


def short(text, n=160):
    text = ' '.join(str(text).split())
    return text if len(text) <= n else text[:n - 1] + '…'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--tracker', required=True)
    ap.add_argument('--status', required=True, action='append')
    ap.add_argument('--date')
    a = ap.parse_args()

    day = (datetime.strptime(a.date, '%Y-%m-%d').date() if a.date
           else datetime.now(MSK).date())
    start = datetime(day.year, day.month, day.day, tzinfo=MSK)
    end = start + timedelta(days=1)
    in_day = lambda t: start <= t < end  # noqa: E731
    day_ru = f'{day.day} {MESYACY[day.month - 1]}'

    tracker = read_dump(a.tracker)
    names = {d['id']: d['data'].get('name', d['id']) for d in tracker}
    for path in glob.glob('rassylka/*/klienty.json'):
        try:
            for c in json.load(open(path, encoding='utf-8')).get('clients', []):
                if c.get('id') and c.get('name'):
                    names.setdefault(c['id'], c['name'])
        except (OSError, ValueError, AttributeError):
            pass
    name_of = lambda i: names.get(i.replace('_', '-'), names.get(i, i))  # noqa: E731

    # --- Отметки на странице рассылки ---
    status = [s for path in a.status for s in read_dump(path)]
    first, pings, read_today, replied_today, paid_today = [], [], [], [], []
    tot = dict(first=0, ping=0, read=0, replied=0, paid=0)
    for s in status:
        d = s['data']
        base = s['id'][:-5] if s['id'].endswith('-ping') else s['id']
        is_ping = s['id'].endswith('-ping')
        upd = ts(s['updatedAt'])
        sent_at = (datetime.fromtimestamp(d['t'] / 1000, timezone.utc)
                   if d.get('t') else upd)
        if d.get('sent'):
            tot['ping' if is_ping else 'first'] += 1
            if in_day(sent_at):
                (pings if is_ping else first).append(name_of(base))
        for flag, lst in (('read', read_today), ('replied', replied_today),
                          ('paid', paid_today)):
            if d.get(flag):
                tot[flag] += 1
                if in_day(upd):
                    lst.append(name_of(base))

    print(f'# Цифры за {day.strftime("%d.%m.%Y")} ({day_ru})\n')
    print('## Рассылка (отметки на странице)')
    print(f'- Первые сообщения сегодня: {len(first)}' + (f' ({", ".join(first)})' if first else ''))
    print(f'- Пинги сегодня: {len(pings)}' + (f' ({", ".join(pings)})' if pings else ''))
    print(f'- Отметка «прочитали» сегодня: {len(read_today)}' + (f' ({", ".join(read_today)})' if read_today else ''))
    print(f'- Отметка «ответили» сегодня: {len(replied_today)}' + (f' ({", ".join(replied_today)})' if replied_today else ''))
    print(f'- Отметка «оплатили» сегодня: {len(paid_today)}' + (f' ({", ".join(paid_today)})' if paid_today else ''))
    print(f'- Всего за всё время: первых {tot["first"]}, пингов {tot["ping"]}, '
          f'прочитали {tot["read"]}, ответили {tot["replied"]}, оплатили {tot["paid"]}')

    # --- Трекер: переписка за день ---
    print('\n## Трекер: реплики за день')
    client_lines, me_lines = [], []
    for c in tracker:
        d = c['data']
        reps = [r for r in (d.get('replies') or [])
                if isinstance(r, dict) and str(r.get('date', '')).strip().startswith(day_ru)]
        if not reps:
            continue
        nm = d.get('name', c['id'])
        for r in reps:
            line = f'- {nm} [{d.get("status")}]: {short(r.get("text", ""))}'
            (client_lines if r.get('from') == 'client' else me_lines).append(line)
    print('### Клиенты написали')
    print('\n'.join(client_lines) or '- никто')
    print('### Мы написали (в диалогах)')
    print('\n'.join(me_lines) or '- ничего')

    print('\n## Трекер: следующий шаг назначен на завтра')
    tomorrow = (day + timedelta(days=1)).isoformat()
    nxt = [f'- {c["data"].get("name", c["id"])} [{c["data"].get("status")}]: '
           f'{short(c["data"].get("nextStep", ""), 200)}'
           for c in tracker
           if c['data'].get('nextTouch') == tomorrow
           and c['data'].get('status') not in ('lost', 'draft')]
    print('\n'.join(nxt) or '- нет')

    print('\n## Трекер: в работе и оплате')
    for c in tracker:
        d = c['data']
        if d.get('status') in ('оплата', 'deal'):
            print(f'- {d.get("name")}: {short(d.get("price", ""), 300)}')

    # --- Git: что сделали сессии ---
    print('\n## Коммиты всех веток за день')
    try:
        out = subprocess.run(
            ['git', 'log', '--all', '--no-merges',
             f'--since={start.isoformat()}', f'--until={end.isoformat()}',
             '--format=%cd|%s', '--date=format-local:%H:%M'],
            capture_output=True, text=True, check=True,
            env={'TZ': 'Europe/Simferopol', 'PATH': '/usr/bin:/bin'}).stdout
        seen, lines = set(), []
        for row in out.splitlines():
            t, _, subj = row.partition('|')
            if subj in seen:
                continue
            seen.add(subj)
            lines.append(f'- {t} {subj}')
        print('\n'.join(reversed(lines)) or '- коммитов нет')
    except Exception as e:  # git может быть недоступен
        print(f'- git не прочитан: {e}')


if __name__ == '__main__':
    main()
