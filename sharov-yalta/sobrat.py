# Главный экран S.SHAROV (кухни на заказ, Ялта) по шаблону rassylka/2026-12-05/ekrany/sobrat.py (ветка claude/bold-allen-5xt2mu).
# Запуск из корня репозитория: python3 sharov-yalta/sobrat.py
# Пишет sharov-yalta/index.html и maket.json, потом: node _instrumenty/maket.js sharov-yalta
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = "https://fonts.googleapis.com/css2?family=Unbounded:wght@400;500;600&family=Inter+Tight:wght@400;500;600;700&display=swap"

K = {
 "sharov-yalta": dict(
  title="S.SHAROV · кухни и мебель на заказ, Ялта", logo="img/logo.png", name="S.SHAROV", sub="Мебель на заказ · Ялта",
  nav=["Работы", "Кухни", "Гардеробные и двери", "Цены", "Контакты"], cta="Позвонить",
  eb="Кухни и&nbsp;мебель на&nbsp;заказ в&nbsp;Ялте",
  h1="Кухни, которые в&nbsp;Ялте<br><em>советуют друзьям</em>",
  lead="Большинство заказчиков приходят к&nbsp;нам по&nbsp;рекомендации тех, кому мы уже сделали кухню. От&nbsp;классики с&nbsp;патиной до&nbsp;современных фасадов.",
  form="Рассчитать кухню", formp="Форма и&nbsp;длина, ответим с&nbsp;ориентиром цены",
  seg=["Прямая", "Угловая", "С&nbsp;островом"], f1=("Длина, м", "3,5"), f2=("Стиль", ["Современная", "Классика"]),
  btn="Получить расчёт", v2=True,
  nums=[("188 фото работ", "кухни, которые уже стоят у&nbsp;заказчиков"), ("Цены открыто", "кухня от&nbsp;60&nbsp;000&nbsp;₽ за&nbsp;метр"),
        ("Egger и&nbsp;Blum", "австрийские плиты и&nbsp;фурнитура"), ("Салон в&nbsp;Ялте", "Южнобережное шоссе, 43И")],
  photo="img/kuhnya-stol.jpg", pos="62% 55%", mpos="55% 50%", mode="split",
  casecss=".case{display:none}.pic>img{filter:brightness(1.12) saturate(1.05)}",
  case=dict(img="", tag="", b="", s=""),
  c=dict(bg="#121314", sand="#F3EFE8", stone="#D7CFC3", ink="#1A1918", muted="#67625B", a1="#8C6A43", a2="#C29A62", gold="#E2C29A", gold2="#F3E3C8",
         em="linear-gradient(95deg,#F6E6CC 0%,#E2C29A 55%,#C4996A 100%)"),
  maket=dict(eyebrow="S.SHAROV · главный экран",
   title="По ссылке из канала сразу видно <em>ваши кухни и&nbsp;цену</em>",
   chips=["Ваши настоящие кухни", "Расчёт кухни", "mebel-yalta.ru снова работает"],
   glow="rgb(226 194 154 / .26)", glow2="rgb(140 106 67 / .2)")),
}

# светлый вариант после созвона 17.12: Сергей попросил светлее; факты из звонка (32 года, своё производство, замер бесплатно, гарантия 2 года)
K["svetlyi"] = dict(K["sharov-yalta"],
  file="svetlyi.html", maketfile="maket-svetlyi.json", out="svetlyi-maket.png", light=True,
  nav=["Работы", "Кухни", "Санузлы", "Гардеробные", "Контакты"],
  eb="Мебель на&nbsp;заказ в&nbsp;Ялте",
  h1="32 года обставляем<br><em>квартиры в&nbsp;Ялте</em>",
  lead="Кухни, санузлы, гардеробные и&nbsp;двери под ваши размеры. Плиты Egger, фурнитура Blum, всё делаем на&nbsp;своём производстве.",
  formp="Форма и&nbsp;длина, перезвоним с&nbsp;ценой",
  nums=[("Замер бесплатно", "приедем, обмерим, сделаем проект"), ("Гарантия 2&nbsp;года", "и&nbsp;обслуживание после установки"),
        ("Кухня от&nbsp;60&nbsp;000&nbsp;₽", "за&nbsp;погонный метр, цена открыто"), ("Салон в&nbsp;Ялте", "Южнобережное шоссе, 43И")],
  photo="img/kuhnya-belaya.jpg", pos="58% 60%", mpos="62% 60%",
  casecss=".case{display:none}",
  c=dict(K["sharov-yalta"]["c"], bg="#F4EFE8", em="linear-gradient(95deg,#B98C5C 0%,#8C6A43 60%,#6E5232 100%)"),
  maket=dict(K["sharov-yalta"]["maket"],
   title="Светлый вариант: сразу видно <em>32&nbsp;года и&nbsp;своё производство</em>",
   chips=["Светлый, как вы просили", "Факты из нашего звонка", "Заявки в Max"],
   bg="#121314", glow="rgb(194 154 98 / .2)", glow2="rgb(140 106 67 / .14)"))

PHONE = '<svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2Z"/></svg>'
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

CSS = """
:root{--bg:%(bg)s;--sand:%(sand)s;--stone:%(stone)s;--ink:%(ink)s;--muted:%(muted)s;--a1:%(a1)s;--a2:%(a2)s;--gold:%(gold)s;
 --h:"Unbounded",sans-serif;--t:"Inter Tight",system-ui,sans-serif}
*{box-sizing:border-box}html,body{margin:0}
body{font-family:var(--t);color:#fff;background:var(--bg);-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
header{position:absolute;inset:0 0 auto;z-index:5;display:flex;align-items:center;justify-content:space-between;padding:22px 56px}
.who{display:flex;align-items:center;gap:12px}
.who img{width:44px;height:44px;border-radius:50%%;object-fit:cover;background:#fff;border:1.5px solid rgb(255 255 255 / .5)}
.who b{display:block;font-family:var(--h);font-weight:500;font-size:16px}
.who span{font-size:12px;opacity:.72;letter-spacing:.06em;text-transform:uppercase}
nav{display:flex;gap:28px;font-size:14.5px;font-weight:500}nav a{opacity:.85}
.tg{display:inline-flex;align-items:center;gap:8px;font-weight:600;font-size:14px;padding:11px 18px;border-radius:999px;background:rgb(255 255 255 / .1);border:1px solid rgb(255 255 255 / .3)}
.hero{position:relative;height:100vh;min-height:760px;overflow:hidden;isolation:isolate;display:grid;grid-template-columns:1fr 560px;gap:48px;padding:108px 56px 44px}
.hero::before{content:"";position:absolute;inset:0;z-index:-1;background:radial-gradient(50%% 60%% at 78%% 55%%,%(glow)s,transparent 70%%),radial-gradient(40%% 40%% at 5%% 100%%,%(glow2)s,transparent 70%%)}
.in{align-self:center}
.eb{font-size:12.5px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--gold)}
h1{font-family:var(--h);font-weight:500;font-size:44px;line-height:1.1;letter-spacing:-.025em;margin:14px 0 16px}
h1 em{font-style:normal;background:%(em)s;-webkit-background-clip:text;background-clip:text;color:transparent}
.lead{font-size:17px;line-height:1.5;color:rgb(255 255 255 / .8);max-width:560px;margin:0 0 24px}
.calc{max-width:560px;background:var(--sand);color:var(--ink);border-radius:20px;padding:20px 22px 22px;box-shadow:0 30px 60px -24px rgb(0 0 0 / .6)}
.calc h2{margin:0 0 4px;font-family:var(--h);font-weight:500;font-size:17px;letter-spacing:-.01em}
.calc p{margin:0 0 14px;font-size:13.5px;color:var(--muted)}
.seg{display:flex;gap:6px;margin-bottom:12px}.seg label{flex:1;position:relative}
.seg input{position:absolute;opacity:0;pointer-events:none}
.seg span{display:block;text-align:center;font-size:14px;font-weight:600;padding:10px 6px;border-radius:12px;border:1px solid var(--stone);background:#fff;cursor:pointer;white-space:nowrap}
.seg input:checked+span{background:var(--ink);border-color:var(--ink);color:var(--sand)}
.row{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:12px}
.f{display:grid;gap:4px;background:#fff;border:1px solid var(--stone);border-radius:12px;padding:8px 12px}
.f small{font-size:11.5px;color:var(--muted);font-weight:600}
.f input,.f select{font:inherit;font-size:16px;font-weight:600;border:0;padding:0;background:none;color:var(--ink);outline:none;width:100%%;appearance:none}
.go{display:flex;width:100%%;justify-content:center;align-items:center;gap:10px;font:inherit;font-size:15.5px;font-weight:700;color:#fff;background:linear-gradient(95deg,var(--a1) 0%%,var(--a2) 100%%);border:0;border-radius:14px;padding:15px;cursor:pointer}
.go svg{width:18px;height:18px}
.nums{display:flex;gap:32px;margin-top:24px}.nums div{display:grid;gap:2px}
.nums b{font-family:var(--h);font-weight:500;font-size:24px;letter-spacing:-.02em}
.nums span{font-size:13px;color:rgb(255 255 255 / .7)}
.pic{position:relative;border-radius:28px;overflow:visible}
.pic>img{display:block;width:100%%;height:100%%;object-fit:cover;object-position:%(pos)s;border-radius:28px;box-shadow:0 40px 80px -30px rgb(0 0 0 / .8)}
.case{position:absolute;left:-44px;bottom:28px;width:300px;background:rgb(0 0 0 / .62);backdrop-filter:blur(12px);border:1px solid rgb(255 255 255 / .18);border-radius:20px;padding:10px;display:flex;gap:12px;align-items:center}
.case img{width:96px;height:96px;flex:none;object-fit:cover;object-position:%(ipos)s;border-radius:13px}
.case .ct{padding:4px 4px 4px 2px}
.case .tag{display:inline-block;margin:0 0 7px;font-size:10.5px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--bg);background:var(--gold);border-radius:999px;padding:4px 9px}
.case b{display:block;font-family:var(--h);font-weight:500;font-size:15px;line-height:1.25}
.case span{display:block;margin-top:4px;font-size:12.5px;color:rgb(255 255 255 / .75)}
.case.noimg{padding:14px 16px}
@media (max-width:700px){
 header{padding:14px 16px;background:linear-gradient(180deg,rgb(0 0 0 / .55),transparent)}
 nav,.tg span{display:none}.tg{padding:10px 12px}
 .who img{width:38px;height:38px}.who b{font-size:14.5px}.who span{font-size:10.5px}
 .hero{display:flex;flex-direction:column;height:auto;min-height:0;padding:0 16px 22px;gap:0}
 .hero::before{background:radial-gradient(80%% 30%% at 70%% 30%%,%(glow)s,transparent 70%%)}
 .pic{order:-1;margin:0 -16px;height:330px;border-radius:0}
 .pic>img{border-radius:0;object-position:%(mpos)s;box-shadow:none}
 .pic::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgb(0 0 0 / .35) 0%%,transparent 30%%,transparent 62%%,var(--bg) 100%%)}
 .case{left:16px;right:16px;bottom:-6px;width:auto;z-index:2;padding:8px}
 .case img{width:64px;height:64px}
 .case .tag{font-size:9.5px;margin-bottom:5px}.case b{font-size:13.5px}.case span{font-size:11.5px}
 .in{margin-top:22px}
 .eb{font-size:10.5px;letter-spacing:.12em}
 h1{font-size:27px;margin:10px 0 10px}
 .lead{font-size:14.5px;margin-bottom:16px}
 .calc{padding:16px 14px 16px}.calc h2{font-size:15.5px}
 .seg span{font-size:13px;padding:9px 4px}
 .nums{gap:16px;margin-top:18px}.nums b{font-size:16px;white-space:nowrap}
}
"""

COVER = """
.hero{display:flex;align-items:center;padding:112px 56px 56px;gap:0}
.hero::before{display:none}
.in{width:600px;align-self:center}
h1{font-size:60px;line-height:1.04;margin:16px 0 18px}
.lead{font-size:18px;max-width:500px}
.pic{position:absolute;inset:0;z-index:-1;border-radius:0}
.pic>img{border-radius:0;box-shadow:none;filter:brightness(1.15) saturate(1.08)}
.pic::after{content:"";position:absolute;inset:0;background:
  linear-gradient(90deg,rgb(14 13 12 / .94) 0%,rgb(14 13 12 / .8) 30%,rgb(14 13 12 / .25) 58%,rgb(14 13 12 / .05) 100%),
  linear-gradient(0deg,rgb(14 13 12 / .6) 0%,transparent 32%),linear-gradient(180deg,rgb(14 13 12 / .55) 0%,transparent 20%)}
.case{display:none}
.calc{max-width:540px;background:rgb(18 17 16 / .5);backdrop-filter:blur(16px);border:1px solid rgb(255 255 255 / .16);color:#fff}
.calc p{color:rgb(255 255 255 / .66)}
.seg span{background:rgb(255 255 255 / .07);border-color:rgb(255 255 255 / .18);color:#fff}
.seg input:checked+span{background:var(--gold);border-color:var(--gold);color:#17150F}
.f{background:rgb(255 255 255 / .07);border-color:rgb(255 255 255 / .18)}
.f small{color:rgb(255 255 255 / .6)}
.f input,.f select{color:#fff}
.go{background:linear-gradient(95deg,var(--gold2) 0%,var(--gold) 100%);color:#17150F}
@media (max-width:700px){
 .hero{display:block;padding:0 16px 22px}
 .pic{position:absolute;inset:0 0 auto 0;height:540px;margin:0}
 .pic::after{background:linear-gradient(180deg,rgb(14 13 12 / .5) 0%,transparent 22%,rgb(14 13 12 / .55) 55%,var(--bg) 96%)}
 .case{display:none}
 .in{width:auto;padding-top:262px;margin-top:0}
 h1{font-size:36px;margin:10px 0 10px}
 .lead{font-size:15px}
}
"""

# фото справа до края экрана, слева растворяется в фоне (вертикальные фото: люди, ёлка)
HALF = """
.pic{left:auto;width:62%}
.pic::after{background:linear-gradient(90deg,rgb(14 13 12) 0%,rgb(14 13 12 / .7) 14%,rgb(14 13 12 / .15) 40%,transparent 60%),
  linear-gradient(0deg,rgb(14 13 12 / .85) 0%,transparent 26%),linear-gradient(180deg,rgb(14 13 12 / .6) 0%,transparent 22%)}
@media (max-width:700px){.pic{left:0;width:auto}
 .pic::after{background:linear-gradient(180deg,rgb(14 13 12 / .5) 0%,transparent 22%,rgb(14 13 12 / .55) 55%,rgb(14 13 12) 96%)}}
"""

# вырезанный товар крупно справа, за ним свечение (машина)
PRODUCT = """
.hero::before{display:block;background:radial-gradient(42% 50% at 70% 58%,GLOW,transparent 70%),radial-gradient(34% 14% at 68% 86%,GLOW2,transparent 70%)}
.pic{inset:auto -30px 84px auto;width:860px;height:auto;z-index:0}
.pic>img{height:auto;object-fit:contain;filter:drop-shadow(0 30px 30px rgb(0 0 0 / .55))}
.pic::after{inset:auto 6% -22px 4%;height:64px;background:radial-gradient(50% 50% at 50% 50%,rgb(0 0 0 / .75),transparent 72%);z-index:-1}
.in{position:relative;z-index:1;width:560px}
h1{font-size:54px}
@media (max-width:700px){
 .hero::before{background:radial-gradient(80% 22% at 55% 24%,GLOW,transparent 72%)}
 .hero{display:flex;flex-direction:column}
 .pic{position:relative;inset:auto;width:auto;height:auto;margin:92px -34px 0 -12px;order:-1}
 .pic::after{inset:auto 8% -10px 6%;height:34px}
 .in{padding-top:14px;width:auto}
 h1{font-size:34px}
}
"""

# фото справа до края экрана, целиком без вырезания: машина передом к тексту (решение 08.12 после разбора)
SPLIT = """
.pic{left:auto;width:64%}
.pic>img{filter:none}
.pic::after{background:linear-gradient(90deg,rgb(14 13 12) 0%,rgb(14 13 12 / .75) 12%,rgb(14 13 12 / .3) 28%,transparent 44%),
  linear-gradient(180deg,rgb(14 13 12 / .55) 0%,transparent 18%),linear-gradient(0deg,rgb(14 13 12 / .35) 0%,transparent 20%)}
.in{position:relative;z-index:1;width:560px}
@media (max-width:700px){
 .hero{display:flex;flex-direction:column;align-items:stretch;padding:0 16px 22px}
 .pic{position:relative;inset:auto;width:auto;height:300px;margin:0 -16px;order:-1;align-self:stretch}
 .pic::after{background:linear-gradient(180deg,rgb(14 13 12 / .6) 0%,transparent 28%,transparent 70%,rgb(14 13 12) 100%)}
 .in{padding-top:6px;width:auto}
}
"""

# ритм по разбору куратора 08.12: заголовок легче, подзаголовок крупнее, кнопка заметнее,
# отступ от края больше, низ экрана занят аргументами доверия
V2 = """
header{padding:24px 88px}
.hero{padding:112px 88px 156px}
.in{position:static;width:680px}
.eb{font-size:13px}
h1{font-size:44px;line-height:1.16;letter-spacing:-.02em;margin:18px 0 20px}
.lead{font-size:20px;line-height:1.5;max-width:560px;color:rgb(255 255 255 / .9);margin:0 0 32px}
.calc{max-width:560px;padding:22px 24px 24px}
.calc h2{font-size:18px}.calc p{font-size:14.5px}
.go{font-size:17.5px;padding:19px;border-radius:16px;box-shadow:0 16px 36px -14px var(--gold)}
.nums{position:absolute;z-index:1;left:88px;right:88px;bottom:36px;margin:0;display:grid;grid-template-columns:repeat(4,1fr);gap:0;
 border-top:1px solid rgb(255 255 255 / .18);padding-top:20px}
.nums::before{content:"";position:absolute;left:-88px;right:-88px;top:-70px;bottom:-36px;z-index:-1;background:linear-gradient(0deg,rgb(14 13 12 / .94) 40%,transparent)}
.nums div{padding-right:24px;align-content:start}
.nums div+div{padding-left:24px;border-left:1px solid rgb(255 255 255 / .14)}
.nums b{font-size:19px;line-height:1.25}
.nums span{font-size:14px;line-height:1.4;color:rgb(255 255 255 / .72)}
@media (max-width:700px){
 header{padding:14px 16px}
 .hero{padding:0 16px 26px}
 .in{width:auto}
 h1{font-size:26px;line-height:1.18;margin:12px 0 12px}
 .lead{font-size:16px;margin-bottom:20px}
 .go{font-size:16.5px;padding:17px}
 .nums{position:static;grid-template-columns:1fr 1fr;row-gap:16px;margin-top:22px;padding-top:18px}
 .nums::before{display:none}
 .nums div,.nums div+div{padding:0 12px 0 0;border:0}
 .nums b{font-size:15px;white-space:normal}
 .nums span{font-size:12.5px}
}
"""


# светлая тема поверх split + v2: фон крем, текст графит, форма белой карточкой
LIGHT = """
body{color:var(--ink)}
header .who img{border-color:rgb(26 25 24 / .12)}
.who span{opacity:.6}
.tg{background:#fff;border-color:rgb(26 25 24 / .14);color:var(--ink)}
.eb{color:var(--a1)}
.lead{color:rgb(26 25 24 / .76)}
.calc{background:#fff;backdrop-filter:none;border:1px solid #E6DED2;color:var(--ink);box-shadow:0 30px 60px -32px rgb(70 50 30 / .4)}
.calc p{color:var(--muted)}
.seg span{background:#F7F3ED;border-color:#E6DED2;color:var(--ink)}
.seg input:checked+span{background:var(--ink);border-color:var(--ink);color:#F4EFE8}
.f{background:#F7F3ED;border-color:#E6DED2}
.f small{color:var(--muted)}
.f input,.f select{color:var(--ink)}
.go{background:linear-gradient(95deg,var(--a1) 0%,var(--a2) 100%);color:#fff;box-shadow:0 16px 36px -14px rgb(140 106 67 / .7)}
.nums{border-top-color:rgb(26 25 24 / .14)}
.nums div+div{border-left-color:rgb(26 25 24 / .12)}
.nums b{color:var(--ink)}
.nums span{color:var(--muted)}
@media (max-width:700px){
 header{background:linear-gradient(180deg,rgb(244 239 232 / .9),transparent)}
}
"""


def page(k, d):
    c = dict(d["c"]); c.update(glow=d["maket"]["glow"], glow2=d["maket"]["glow2"], pos=d["pos"], mpos=d["mpos"], ipos=d["case"].get("ipos", "50% 50%"))
    css = CSS % c
    mode = d.get("mode") or ("cover" if d.get("cover") else "")
    if mode:
        # фото без рамки: на весь экран, справа до края или вырезанный товар (решение Анастасии 08.12)
        bg = d["c"]["bg"].lstrip("#"); rgb = " ".join(str(int(bg[i:i + 2], 16)) for i in (0, 2, 4))
        css += COVER.replace("var(--gold2)", d["c"].get("gold2", "var(--gold)")).replace("14 13 12", rgb)
        if mode == "half":
            css += HALF.replace("14 13 12", rgb)
        if mode == "split":
            css += SPLIT.replace("14 13 12", rgb)
        if mode == "product":
            css += PRODUCT.replace("GLOW2", d["maket"]["glow2"]).replace("GLOW", d["maket"]["glow"])
        if d.get("v2"):
            css += V2.replace("14 13 12", rgb)
        if d.get("light"):
            css += LIGHT
        if d.get("casecss"):
            css += d["casecss"]
    if d.get("wide"):
        # горизонтальное фото целиком (машина, кухня с ёлкой): широкая рамка по центру высоты
        css += ".hero{grid-template-columns:1fr 640px}.pic{align-self:center;height:auto}.pic>img{height:400px}" \
               ".case{position:static;margin-top:14px;width:380px}" \
               "@media (max-width:700px){.hero{padding-top:70px}.pic{height:auto;margin:0}.pic>img{height:262px;border-radius:20px}" \
               ".pic::after{display:none}.case{position:static;width:auto;margin-top:10px}.in{margin-top:18px}}"
    nav = "".join(f'<a href="#">{n}</a>' for n in d["nav"])
    seg = "".join(f'<label><input type="radio" name="t"{" checked" if i == 0 else ""}><span>{s}</span></label>' for i, s in enumerate(d["seg"]))
    opts = "".join(f"<option>{o}</option>" for o in d["f2"][1])
    nums = "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in d["nums"])
    cs = d["case"]
    cimg = f'<img src="{cs["img"]}" alt="">' if cs.get("img") else ""
    return f"""<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{d["title"]}</title>
<link rel="stylesheet" href="{FONTS}">
<style>{css}</style>
</head>
<body>
<header>
  <div class="who"><img src="{d["logo"]}" alt=""><div><b>{d["name"]}</b><span>{d["sub"]}</span></div></div>
  <nav>{nav}</nav>
  <a class="tg" href="#">{PHONE}<span>{d["cta"]}</span></a>
</header>
<section class="hero">
  <div class="in">
    <div class="eb">{d["eb"]}</div>
    <h1>{d["h1"]}</h1>
    <p class="lead">{d["lead"]}</p>
    <form class="calc" onsubmit="return false">
      <h2>{d["form"]}</h2>
      <p>{d["formp"]}</p>
      <div class="seg">{seg}</div>
      <div class="row">
        <label class="f"><small>{d["f1"][0]}</small><input value="{d["f1"][1]}" inputmode="numeric"></label>
        <label class="f"><small>{d["f2"][0]}</small><select>{opts}</select></label>
      </div>
      <button class="go">{d["btn"]} {ARROW}</button>
    </form>
    <div class="nums">{nums}</div>
  </div>
  <div class="pic">
    <img src="{d["photo"]}" alt="">
    <a class="case{"" if cimg else " noimg"}" href="#">{cimg}<div class="ct"><span class="tag">{cs["tag"]}</span><b>{cs["b"]}</b><span>{cs["s"]}</span></div></a>
  </div>
</section>
</body>
</html>
"""


def maket(d):
    m = d["maket"]; c = d["c"]
    return {
        "page": d.get("file", "index.html"), "out": d.get("out", "glavnyi-maket.png"), "eyebrow": m["eyebrow"], "title": m["title"], "chips": m["chips"],
        "bg": m.get("bg", c["bg"]), "ink": "#F6F1EA", "label": c["gold"], "accent": m.get("accent", c["a1"]), "accentText": c["gold"],
        "emGradient": c["em"], "photo": "",
        "backdrop": f"radial-gradient(60% 40% at 82% 60%,{m['glow']},transparent 70%),radial-gradient(45% 32% at 10% 75%,{m['glow2']},transparent 70%),{m.get('bg', c['bg'])}",
        "logo": d["logo"], "fontsUrl": "https://fonts.googleapis.com/css2?family=Unbounded:wght@500;600&family=Inter+Tight:wght@600;700&display=swap",
        "titleFont": "Unbounded,sans-serif", "titleWeight": 500, "titleSize": 23, "titleTracking": "-.02em",
        "emStyle": "normal", "uiFont": "\"Inter Tight\",sans-serif",
    }


if __name__ == "__main__":
    for k, d in K.items():
        open(os.path.join(HERE, d.get("file", "index.html")), "w").write(page(k, d))
        json.dump(maket(d), open(os.path.join(HERE, d.get("maketfile", "maket.json")), "w"), ensure_ascii=False, indent=2)
        print("собрано:", k)
