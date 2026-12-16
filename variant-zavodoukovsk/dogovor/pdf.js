// PDF договора: node pdf.js данные.json выход.pdf (запуск из этой папки)
// В dogovor.html подставляются {{FIO}}, {{FIO_SHORT}}, {{INN}}, {{GOROD}}, {{BANK}}, {{TEL}} из json.
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const d=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
let h=fs.readFileSync(path.join(__dirname,'dogovor.html'),'utf8');
for(const k of Object.keys(d))h=h.split('{{'+k+'}}').join(d[k]);
const left=h.match(/\{\{\w+\}\}/g);if(left){console.error('не заполнено: '+[...new Set(left)].join(', '));process.exit(1)}
const tmp=path.join(__dirname,'.filled.html');fs.writeFileSync(tmp,h);
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+tmp);await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:path.resolve(process.argv[3]),format:'A4',printBackground:true,preferCSSPageSize:true});
await b.close();fs.unlinkSync(tmp);console.log('готово: '+process.argv[3])})();
