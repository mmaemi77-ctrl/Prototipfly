// Сторис для актуальных рабочего профиля FOR.MI, 1080×1920.
// Запуск из корня репозитория: node _instrumenty/storis.js [id ...]
// Берёт profil-formi/storis.html, снимает каждый блок <section class="story" id="...">
// и кладёт в profil-formi/storis/<id>.png. Без аргументов снимает все.
const {chromium}=require('playwright');
const fs=require('fs'),path=require('path');

const root=path.resolve(__dirname,'..');
const page=path.join(root,'profil-formi','storis.html');
const out=path.join(root,'profil-formi','storis');
fs.mkdirSync(out,{recursive:true});
const only=process.argv.slice(2);

(async()=>{
  const b=await chromium.launch();
  const p=await b.newPage({viewport:{width:1200,height:2000},deviceScaleFactor:1});
  await p.goto('file://'+page);
  await p.waitForLoadState('networkidle').catch(()=>{});
  await p.evaluate(()=>document.fonts.ready);
  await p.waitForTimeout(500);
  const ids=await p.$$eval('section.story',s=>s.map(e=>e.id));
  for(const id of ids){
    if(only.length&&!only.includes(id))continue;
    const f=path.join(out,id+'.png');
    await (await p.$('#'+id)).screenshot({path:f});
    console.log(f);
  }
  await b.close();
})();
