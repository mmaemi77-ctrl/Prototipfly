// Гайд «Скатерть-самобранка»: слайды 1080×1350 в PNG и одним PDF.
// node _instrumenty/gayd.js        все слайды и PDF
// node _instrumenty/gayd.js s02    только указанные слайды (без PDF)
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path');
const root = path.resolve(__dirname, '..');
const page = path.join(root, 'profil-formi', 'gayd.html');
const out = path.join(root, 'profil-formi', 'gayd');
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
    const f = path.join(out, id.replace('s', '') + '.png');
    await (await p.$('#' + id)).screenshot({path: f});
    console.log(f);
  }
  if (!only.length) {
    const pdf = path.join(out, 'skatert-samobranka.pdf');
    await p.pdf({path: pdf, width: '1080px', height: '1350px', printBackground: true, margin: {top: 0, right: 0, bottom: 0, left: 0}});
    console.log(pdf);
  }
  await b.close();
})();
