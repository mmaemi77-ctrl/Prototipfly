// Разбор «3 утечки заявок»: три картинки 1080×1350 на скриншотах человека.
// node _instrumenty/utechki.js utechki/<папка>
// Настройки в <папка>/utechki.json, результат <папка>/utechka-1.png … utechka-3.png.
// Координаты рамок и отметок в пикселях исходного скриншота.
const {chromium} = require('playwright');
const fs = require('fs'), path = require('path');
const root = path.resolve(__dirname, '..');
const dir = path.resolve(process.argv[2] || '');
const cfgPath = path.join(dir, 'utechki.json');
if (!fs.existsSync(cfgPath)) { console.error('Нет файла ' + cfgPath); process.exit(1); }
const cfg = JSON.parse(fs.readFileSync(cfgPath, 'utf8'));
// Полоса на третьей картинке. Без поля cta: текст для первого касания в рассылке.
// Разбор по ЩУКА задаёт cta с кодовым словом, "cta": "" убирает полосу.
if (cfg.cta === undefined) cfg.cta = 'Если некогда возиться, напишите,\nпоправлю всё сама';
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const nb = s => esc(s)
  .replace(/(^|[\s(«])([а-яёА-ЯЁ]{1,2}|[0-9]+) /g, '$1$2 ')
  .replace(/ (—|–|₽|м²|м|шт\.|мин|дня|дней)(?=[\s.,!?»]|$)/g, ' $1');
const img = f => 'data:image/' + (f.endsWith('.png') ? 'png' : 'jpeg') + ';base64,' + fs.readFileSync(path.join(dir, f)).toString('base64');
const asset = f => 'file://' + path.join(root, f);

// Неровный овал, будто обвели маркером: петля с нахлёстом.
function oval([x1, y1, x2, y2], seed = 1) {
  const cx = (x1 + x2) / 2, cy = (y1 + y2) / 2, rx = (x2 - x1) / 2, ry = (y2 - y1) / 2;
  const pts = [], a0 = -2.4 + seed * 0.3, turn = Math.PI * 2 + 0.55;
  for (let i = 0; i <= 60; i++) {
    const t = a0 + turn * i / 60, k = 1 + 0.03 * Math.sin(3 * t + seed) + 0.035 * i / 60;
    pts.push([cx + rx * k * Math.cos(t), cy + ry * k * Math.sin(t) - ry * 0.06 * i / 60]);
  }
  return 'M' + pts.map(p => p.map(v => v.toFixed(1)).join(' ')).join('L');
}

function crop(c, w, ci, si) {
  const [x1, y1, x2, y2] = c.box, cw = x2 - x1, ch = y2 - y1, h = w * ch / cw, s = cw / w;
  const src = img(c.src);
  const marks = (c.marks || []).map((m, i) => {
    if (m.type === 'line') {
      const [a, b, e, y] = [m.box[0], m.box[1], m.box[2], m.box[3]];
      return `<path d="M${a} ${y}Q${(a + e) / 2} ${y + 6 * s} ${e} ${y - 4 * s}" class="mk" style="stroke-width:${10 * s}"/>`;
    }
    if (m.type === 'empty') {
      const [cx, cy, r] = m.at;
      return `<circle cx="${cx}" cy="${cy}" r="${r}" class="mk" style="stroke-width:${7 * s};stroke-dasharray:${16 * s} ${12 * s}"/>`
        + (m.label ? `<text x="${cx + r + 18 * s}" y="${cy + 11 * s}" class="lb" style="font-size:${30 * s}px">${esc(m.label)}</text>` : '');
    }
    return `<path d="${oval(m.box, i + si + ci)}" class="mk" style="stroke-width:${10 * s}"/>`;
  }).join('');
  const id = `c${si}${ci}`;
  return `<svg class="shot" width="${w}" height="${h.toFixed(0)}" viewBox="${x1} ${y1} ${cw} ${ch}">
   <defs><clipPath id="${id}"><rect x="${x1}" y="${y1}" width="${cw}" height="${ch}" rx="${26 * s}"/></clipPath></defs>
   <rect x="${x1}" y="${y1}" width="${cw}" height="${ch}" rx="${26 * s}" fill="#fff"/>
   <image href="${src}" x="0" y="0" width="${c.w}" height="${c.h}" clip-path="url(#${id})" preserveAspectRatio="none"/>
   ${marks}</svg>`;
}

function slide(sl, i, n) {
  const gap = 22, maxH = sl.maxH || 600, maxW = 940;
  const sumR = sl.crops.reduce((a, c) => a + (c.box[3] - c.box[1]) / (c.box[2] - c.box[0]), 0);
  const w = Math.min(maxW, (maxH - gap * (sl.crops.length - 1)) / sumR);
  const last = i === n - 1;
  return `<section class="slide" id="u${i + 1}">
  <div class="ryab"></div>
  <p class="no">Утечка ${i + 1} из ${n}</p>
  <h1>${nb(sl.title)}</h1>
  <div class="shots">${sl.crops.map((c, ci) => crop(c, w, ci, i)).join('')}</div>
  <div class="txt">
   <p><b>Что теряете</b>${nb(sl.loss)}</p>
   <p><b>Как исправить</b>${nb(sl.fix)}</p>
  </div>
  ${last && cfg.cta ? `<div class="cta"><img src="${asset('_instrumenty/utechki-img/korgi-golova.jpg')}" alt=""><span>${nb(cfg.cta).replace(/\n/g, '<br>')}</span></div>`
    : `<div class="ft"><img src="${asset('_instrumenty/utechki-img/korgi-golova.jpg')}" alt=""><span>FOR.MI · @for.mi_site</span><span class="pg">${i + 1}/${n}</span></div>`}
 </section>`;
}

// Размер исходных скриншотов для <image>.
const sizeOf = f => { const b = fs.readFileSync(path.join(dir, f)); if (b.toString('ascii', 1, 4) === 'PNG') return [b.readUInt32BE(16), b.readUInt32BE(20)];
  let o = 2; while (o < b.length) { const m = b[o + 1], l = b.readUInt16BE(o + 2); if (m >= 0xc0 && m <= 0xc3) return [b.readUInt16BE(o + 7), b.readUInt16BE(o + 5)]; o += 2 + l; } };
cfg.slides.forEach(s => s.crops.forEach(c => { [c.w, c.h] = sizeOf(c.src); }));

const html = `<!DOCTYPE html><html lang="ru"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Ruslan+Display&family=Jost:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box}body{margin:0;background:#ddd}
.slide{position:relative;width:1080px;height:1350px;overflow:hidden;background:#f3e7dc;color:#3a2420;font:400 33px/1.38 Jost,sans-serif;display:flex;flex-direction:column;align-items:center;padding:0 70px 0;margin-bottom:20px}
.ryab{position:absolute;left:0;right:0;top:0;height:62px;background:url("${asset('_instrumenty/utechki-img/ryabina.webp')}") repeat-x center/auto 62px}
.no{margin:96px 0 0;color:#a8142a;font:600 28px/1 Jost,sans-serif;letter-spacing:.06em;text-transform:uppercase}
h1{font:400 56px/1.1 "Ruslan Display",Georgia,serif;color:#6e1020;text-align:center;margin:18px 0 0;text-wrap:balance}
.shots{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:22px;width:100%;margin:26px 0}
.shot{display:block;overflow:visible;filter:drop-shadow(0 14px 26px #6e102026)}
.lb{fill:#e0182d;font-family:Jost,sans-serif;font-weight:600}
.mk{fill:none;stroke:#e0182d;stroke-linecap:round;stroke-linejoin:round;opacity:.92}
.txt{width:100%;display:grid;gap:16px}
.txt p{margin:0}.txt b{display:block;font:700 24px/1.2 Jost,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#a8142a;margin-bottom:4px}
.ft{width:100%;display:flex;align-items:center;gap:16px;margin:26px 0 40px;font:500 26px/1 Jost,sans-serif;color:#7a5f57}
.ft img,.cta img{width:58px;height:58px;border-radius:50%;object-fit:cover;flex:none}
.ft .pg{margin-left:auto;color:#a8142a;font-weight:600}
.cta{width:calc(100% + 140px);display:flex;align-items:center;gap:20px;background:#6e1020;color:#fbf1e7;font:600 31px/1.3 Jost,sans-serif;padding:30px 70px 40px;margin-top:26px}
.cta img{width:74px;height:74px;border:3px solid #fbf1e7}
</style></head><body>${cfg.slides.map((s, i) => slide(s, i, cfg.slides.length)).join('')}</body></html>`;

(async () => {
  const tmp = path.join(dir, '.utechki.html');
  fs.writeFileSync(tmp, html);
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 1080, height: 1350}});
  await p.goto('file://' + tmp);
  await p.waitForLoadState('networkidle').catch(() => {});
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(400);
  const over = await p.$$eval('section.slide', ss => ss.map(s => s.scrollHeight > s.clientHeight + 1 ? s.id : null).filter(Boolean));
  if (over.length) console.warn('Не влезает по высоте: ' + over.join(', '));
  for (let i = 0; i < cfg.slides.length; i++) {
    const f = path.join(dir, `utechka-${i + 1}.png`);
    await (await p.$('#u' + (i + 1))).screenshot({path: f});
    console.log(f);
  }
  await b.close();
  fs.unlinkSync(tmp);
})();
