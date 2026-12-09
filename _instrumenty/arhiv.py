#!/usr/bin/env python3
"""Архив сайта клиента для загрузки на хостинг.
Запуск из корня репозитория: python3 _instrumenty/arhiv.py <папка клиента> <куда положить zip>
Берёт index.html и politika.html, все файлы, на которые они ссылаются (картинки, шрифты, документы),
служебные файлы (send.php, tg-id.php, .htaccess, robots.txt, sitemap.xml, иконки, превью) и кладёт
config.php с пустыми полями: токен бота вписывается уже на хостинге, в репозиторий и переписку он не попадает.
Черновики (struktura, maket, etap2, _iskhodniki, index-v2) в архив не попадают."""
import os, re, sys, zipfile
src = os.path.abspath(sys.argv[1]); out = os.path.abspath(sys.argv[2])
pages = [p for p in ('index.html', 'politika.html', 'soglasie.html') if os.path.exists(os.path.join(src, p))]
extra = ['send.php', 'mailer.php', 'pochta-test.php', 'tg-id.php', 'max-id.php', '.htaccess', 'robots.txt', 'sitemap.xml', 'favicon.ico', 'favicon-48.png',
         'favicon-512.png', 'apple-touch-icon.png', 'og-glavnyi.jpg', 'data/.htaccess', 'fonts/fonts.css']
files = set(pages) | {f for f in extra if os.path.exists(os.path.join(src, f))}
import glob
files |= {os.path.basename(f) for f in glob.glob(os.path.join(src, 'yandex_*.html')) + glob.glob(os.path.join(src, 'google*.html'))}  # файлы подтверждения Вебмастера
ref = re.compile(r'''(?:src|href|data-img)=["']([^"'#?]+)|url\(["']?([^"')#?]+)|['"]((?:img|fonts)/[^'"]+?\.(?:jpe?g|png|webp|woff2))['"]''')
for p in list(files):
    if not p.endswith(('.html', '.css')): continue
    base = os.path.dirname(p)
    for m in ref.finditer(open(os.path.join(src, p), encoding='utf-8').read()):
        r = next(g for g in m.groups() if g)
        if r.startswith(('http', '//', 'mailto:', 'tel:', 'data:')) or r.endswith('.php') and not os.path.exists(os.path.join(src, base, r)): continue
        f = os.path.normpath(os.path.join(base, r))
        if os.path.isfile(os.path.join(src, f)): files.add(f)
for p in list(files):
    if p.endswith('.css'):
        for m in re.finditer(r'url\(([^)]+)\)', open(os.path.join(src, p)).read()):
            f = os.path.normpath(os.path.join(os.path.dirname(p), m.group(1).strip('\'"')))
            if os.path.isfile(os.path.join(src, f)): files.add(f)
missing = []
os.makedirs(os.path.dirname(out), exist_ok=True)
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for f in sorted(files): z.write(os.path.join(src, f), f)
    z.writestr('config.php', "<?php\n// Куда слать заявки: почта (можно несколько через запятую) и, если хостинг достаёт до Telegram, бот.\ndefine('MAIL_TO', 'ВСТАВИТЬ_ПОЧТУ');\ndefine('TG_TOKEN', 'ВСТАВИТЬ_ТОКЕН');\ndefine('TG_CHAT_ID', 'ВСТАВИТЬ_НОМЕР_ГРУППЫ');\n")
size = os.path.getsize(out) // 1024
print(f'{len(files) + 1} файлов, {size} КБ: {out}')
