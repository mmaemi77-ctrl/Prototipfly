// Посты-карусели в ленту @for.mi_site: слайды 1080×1350 в PNG.
// node _instrumenty/lenta.js        все слайды
// node _instrumenty/lenta.js p1-01 только указанные слайды
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path');
const root = path.resolve(__dirname, '..');
const page = path.join(root, 'profil-formi', 'lenta.html');
const out = path.join(root, 'profil-formi', 'lenta');
fs.mkdirSync(out, {recursive: true});
const only = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 1200, height: 1500}, deviceScaleFactor: 1});
  await p.goto('file://' + page);
  await p.waitForLoadState('networkidle').catch(() => {});
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(500);
  const ids = await p.$$eval('section.slide', s => s.map(e => e.id));
  for (const id of ids) {
    if (only.length && !only.includes(id)) continue;
    const f = path.join(out, id + '.png');
    await (await p.$('#' + id)).screenshot({path: f});
    console.log(f);
  }
  await b.close();
})();
