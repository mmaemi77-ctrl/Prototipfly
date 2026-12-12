# Первые экраны для пачки 5 декабря одним шаблоном: фото справа, расчёт слева.
# Запуск из корня репозитория: python3 rassylka/2026-12-05/ekrany/sobrat.py
# Пишет <папка>/index.html и <папка>/maket.json, потом: node _instrumenty/maket.js rassylka/2026-12-05/ekrany/<папка>
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = "https://fonts.googleapis.com/css2?family=Unbounded:wght@400;500;600&family=Inter+Tight:wght@400;500;600;700&display=swap"

K = {
 "soldatov": dict(
  title="Солдатов · кухни и шкафы на заказ, Муром", logo="img/logo.png", name="Солдатов", sub="Мебель на заказ · Муром",
  nav=["Работы", "Кухни", "Шкафы", "Отзывы", "Контакты"], cta="Позвать на замер",
  eb="Кухни и&nbsp;шкафы на&nbsp;заказ · Муром и&nbsp;Нижний Новгород",
  h1="Кухня, которую сдают<br><em>сами владельцы</em>",
  lead="Евгений и&nbsp;Игорь Солдатовы сами приезжают на&nbsp;замер и&nbsp;на&nbsp;сдачу. Своё производство, 3D&#8209;проект в&nbsp;подарок.",
  form="Узнать цену кухни", formp="Тип, длина и&nbsp;город, расчёт пришлём сразу",
  seg=["Кухня", "Шкаф", "Гардеробная"], f1=("Длина, м", "3,2"), f2=("Город", ["Муром", "Нижний Новгород"]),
  btn="Получить расчёт", v2=True,
  nums=[("Своё производство", "в&nbsp;Муроме, без посредников"), ("5,0", "по&nbsp;11 отзывам заказчиков"),
        ("Замер и&nbsp;3D-проект", "в&nbsp;подарок"), ("Гарантия", "по&nbsp;договору")],
  photo="img/sdacha.jpg", pos="50% 60%", mpos="50% 45%", mode="split",
  casecss=".case{display:flex;left:auto;right:88px;top:112px;bottom:auto;width:auto;padding:12px 16px;background:rgb(0 0 0 / .5);backdrop-filter:blur(14px)}@media (max-width:700px){.case{display:none}.pic{height:380px}}",
  case=dict(img="", tag="Сдали кухню", b="Кухня с&nbsp;барной стойкой", s="Фото со&nbsp;сдачи, а&nbsp;не&nbsp;из&nbsp;каталога"),
  c=dict(bg="#121416", sand="#F2EEE8", stone="#D5CCC0", ink="#1B1917", muted="#6B645B", a1="#8C6A43", a2="#C29A62", gold="#E4C79C", gold2="#F3E2C3",
         em="linear-gradient(95deg,#F6E3C4 0%,#E2B985 55%,#C2935E 100%)"),
  maket=dict(eyebrow="Солдатов · главный экран",
   title="Видно, что за&nbsp;кухню <em>отвечаете вы&nbsp;сами</em>",
   chips=["Фото со сдачи", "Расчёт кухни", "Муром и Н. Новгород"],
   glow="rgb(150 180 186 / .32)", glow2="rgb(228 199 156 / .18)")),
 "artmebel": dict(
  title="АРТМЕБЕЛЬ · мебельный цех, Питкяранта", logo="img/logo.png", name="АРТМЕБЕЛЬ", sub="Мебельный цех · Питкяранта",
  nav=["Кухни", "Шкафы", "Перетяжка", "Стекло и зеркала", "Как нас найти"], cta="Позвонить",
  eb="Мебель на&nbsp;заказ в&nbsp;Питкяранте",
  h1="Мебель под ваш&nbsp;размер<br><em>из&nbsp;своего цеха</em>",
  lead="Делаем кухни, шкафы и&nbsp;мебель для кабинетов, перетягиваем диваны, режем стекло и&nbsp;зеркала. Замер и&nbsp;проект по&nbsp;городу без доплат.",
  form="Рассчитать мебель", formp="Что нужно и&nbsp;какой размер, перезвоним с&nbsp;ценой",
  seg=["Кухня", "Шкаф", "Перетяжка"], f1=("Длина, м", "2,8"), f2=("Где", ["Питкяранта", "Сортавала", "Салми"]),
  btn="Узнать цену", v2=True,
  nums=[("Свой цех", "делаем сами, без заказа издалека"), ("Перетяжка", "и&nbsp;ремонт мягкой мебели"),
        ("Стекло и&nbsp;зеркала", "режем по&nbsp;вашему размеру"), ("Магазин открыт", "Привокзальная, 1, за&nbsp;«Пятёрочкой»")],
  photo="img/kuhnya.jpg", pos="50% 55%", mpos="50% 55%", mode="split",
  casecss=".case{display:flex;left:auto;right:88px;top:112px;bottom:auto;z-index:2;width:330px;background:rgb(0 0 0 / .5);backdrop-filter:blur(14px)}@media (max-width:700px){.case{display:none}}",
  case=dict(img="img/stomatologiya.jpg", ipos="45% 50%", tag="Не&nbsp;только дома", b="Мебель для стоматологии", s="Тумбы, шкафы и&nbsp;мойка по&nbsp;размеру кабинета"),
  c=dict(bg="#121513", sand="#EEF1EC", stone="#C9D1C8", ink="#151B18", muted="#5F6A63", a1="#B23A2E", a2="#D8634F", gold="#E2C9A0", gold2="#F2E4CB",
         em="linear-gradient(95deg,#F4E6CF 0%,#E2C9A0 55%,#C9A673 100%)"),
  maket=dict(eyebrow="АРТМЕБЕЛЬ · главный экран",
   title="Новый магазин находят <em>не&nbsp;только в&nbsp;ленте VK</em>",
   chips=["Свой цех", "Расчёт по размеру", "Как найти магазин"],
   glow="rgb(201 166 115 / .3)", glow2="rgb(216 99 79 / .16)")),
 "start": dict(
  title="Старт Мебель · мебель на заказ, Самара", logo="img/logo.png", name="Старт Мебель", sub="Мебель на заказ · Самара",
  nav=["Кухни", "Гардеробные", "Квартиры под ключ", "Цены", "Как найти"], cta="Позвонить",
  eb="Мебель на заказ в Самаре",
  h1="Вся мебель в&nbsp;квартиру<br><em>от&nbsp;одной команды</em>",
  lead="Кухня, гардеробная, спальня и&nbsp;прихожая в&nbsp;одном стиле, по&nbsp;размерам вашей квартиры.",
  form="Рассчитать кухню", formp="Тип, длина и&nbsp;район, ответим с&nbsp;ценой",
  seg=["Кухня", "Шкаф", "Вся квартира"], f1=("Длина, м", "3,6"), f2=("Где", ["Самара", "Новокуйбышевск", "Тольятти"]),
  btn="Получить расчёт", v2=True,
  nums=[("1 335 фото работ", "целые квартиры: кухни, спальни, прихожие"), ("Цены открыто", "кухня от&nbsp;150&nbsp;000&nbsp;₽, шкаф от&nbsp;100&nbsp;000&nbsp;₽"),
        ("Без доплат", "замер, проект и&nbsp;доставка"), ("Офис в&nbsp;«Кубатуре»", "Красноармейская, 1, офис 205")],
  photo="img/kuhnya.jpg", pos="60% 45%", mpos="62% 40%", cover=True,
  case=dict(img="img/spalnya.jpg", ipos="50% 40%", tag="Каталог", b="Спальня под ключ", s="Мебель на&nbsp;заказ от&nbsp;70&nbsp;000&nbsp;₽"),
  c=dict(bg="#121212", sand="#F1EFEA", stone="#D6D1C6", ink="#18181A", muted="#65625C", a1="#B5262A", a2="#D94A3E", gold="#E2C25A", gold2="#F1DC8E",
         em="linear-gradient(95deg,#F6E7A8 0%,#E2C25A 55%,#C99A2E 100%)"),
  maket=dict(eyebrow="Старт Мебель · главный экран",
   title="Сразу видно, что вы делаете <em>всю квартиру, а&nbsp;не&nbsp;одну кухню</em>",
   chips=["Квартира под ключ", "Цены открыто", "Как найти в «Кубатуре»"], accent="#A8841F",
   glow="rgb(201 154 46 / .38)", glow2="rgb(226 194 90 / .12)")),
 "zakonauto": dict(
  title="Закон Авто · автосалон, Набережные Челны", logo="img/logo.png", name="Закон Авто", sub="Автосалон · Набережные Челны",
  nav=["В наличии", "Под заказ", "Трейд-ин", "Кредит", "Выкуп"], cta="Позвонить",
  eb="Автосалон в&nbsp;Набережных Челнах",
  h1="Авто в&nbsp;кредит<br><em>без навязанных услуг</em>",
  lead="Машины в&nbsp;наличии и&nbsp;под заказ из&nbsp;Китая и&nbsp;Кореи. Кредит оформим быстро и&nbsp;без допуслуг, которые вы не&nbsp;просили.",
  form="Подобрать авто под&nbsp;бюджет", formp="Бюджет и&nbsp;кузов, покажем, что есть сейчас",
  seg=["В наличии", "Под заказ", "В кредит"], f1=("Бюджет до, ₽", "1 000 000"), f2=("Кузов", ["Седан", "Кроссовер", "Любой"]),
  btn="Показать машины", v2=True,
  nums=[("28 тыс.", "подписчиков следят за&nbsp;наличием"), ("Трейд-ин", "высокая оценка вашего авто"),
        ("Комиссия и&nbsp;выкуп", "продадим или купим вашу машину"), ("Приезжайте вживую", "Шамиля Усманова, 3Д")],
  photo="img/audi.jpg", pos="0% 62%", mpos="8% 64%", mode="split", casecss=".case{display:flex;left:auto;right:88px;top:112px;bottom:auto;width:auto;padding:12px 16px;background:rgb(20 12 13 / .55);backdrop-filter:blur(14px)}@media (max-width:700px){.case{display:none}}",
  case=dict(img="", tag="В наличии", b="Audi A4, 2010", s="930&nbsp;000&nbsp;₽ · 188&nbsp;000&nbsp;км · вариатор"),
  c=dict(bg="#140C0D", sand="#F3EEEA", stone="#D7CBC4", ink="#1D1416", muted="#6C5F5C", a1="#6E1F26", a2="#A33A3B", gold="#E0BE7A", gold2="#F2DDAE",
         em="linear-gradient(95deg,#F5E2B8 0%,#E0BE7A 55%,#C49A4F 100%)"),
  maket=dict(eyebrow="Закон Авто · главный экран",
   title="Ваш чистый кредит <em>виден с&nbsp;первого экрана</em>",
   chips=["Кредит без допуслуг", "Подбор по бюджету", "Китай и Корея"],
   glow="rgb(124 62 140 / .42)", glow2="rgb(224 190 122 / .18)")),
 "evadiya": dict(
  title="Евадия · кухни и шкафы на заказ, Великий Новгород", logo="img/logo.png", name="Евадия", sub="Мебель на заказ с 2007 года",
  nav=["Кухни", "Шкафы-купе", "Детские", "Цены", "Отзывы"], cta="Записаться",
  eb="Кухни и&nbsp;шкафы на&nbsp;заказ · Великий&nbsp;Новгород",
  h1="Смета на&nbsp;кухню,<br><em>которая не&nbsp;вырастет</em>",
  lead="Приедем с&nbsp;чемоданом образцов, поможем с&nbsp;планировкой и&nbsp;посчитаем до&nbsp;рубля. Без пунктов под&nbsp;звёздочкой.",
  form="Получить точную смету", formp="Что нужно, длина и&nbsp;город",
  seg=["Кухня", "Шкаф-купе", "Детская"], f1=("Длина, м", "3,0"), f2=("Город", ["Новгород", "Петербург", "Луга", "Тверь"]),
  btn="Получить смету", v2=True,
  nums=[("С&nbsp;2007 года", "делаем мебель на&nbsp;заказ"), ("Образцы у&nbsp;вас дома", "фасады и&nbsp;столешницы в&nbsp;чемодане"),
        ("Цены открыто", "кухни в&nbsp;каталоге от&nbsp;260&nbsp;000&nbsp;₽"), ("4 города", "Новгород, Петербург, Луга, Тверь")],
  photo="img/kuhnya-svetlaya.jpg", pos="50% 50%", mpos="50% 55%", mode="split",
  casecss=".case{display:flex;left:auto;right:88px;top:112px;bottom:auto;width:auto;padding:12px 16px;background:rgb(0 0 0 / .5);backdrop-filter:blur(14px)}@media (max-width:700px){.case{display:none}}",
  case=dict(img="", tag="Сейчас в&nbsp;каталоге", b="Шкаф-купе", s="150&nbsp;000&nbsp;₽ вместо 200&nbsp;000&nbsp;₽"),
  c=dict(bg="#101712", sand="#F3EFE6", stone="#D8D0C0", ink="#18201A", muted="#646A60", a1="#3F6B4A", a2="#5F8F67", gold="#E3CFA0", gold2="#F4E7C8",
         em="linear-gradient(95deg,#F4E9CC 0%,#E3CFA0 55%,#C9AE72 100%)"),
  maket=dict(eyebrow="Евадия · главный экран",
   title="Точная смета <em>на&nbsp;первом экране</em>",
   chips=["Смета до рубля", "Образцы на дом", "4 города"],
   glow="rgb(95 143 103 / .4)", glow2="rgb(227 207 160 / .2)")),
}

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
        "page": "index.html", "eyebrow": m["eyebrow"], "title": m["title"], "chips": m["chips"],
        "bg": c["bg"], "ink": "#F6F1EA", "label": c["gold"], "accent": m.get("accent", c["a1"]), "accentText": c["gold"],
        "emGradient": c["em"], "photo": "",
        "backdrop": f"radial-gradient(60% 40% at 82% 60%,{m['glow']},transparent 70%),radial-gradient(45% 32% at 10% 75%,{m['glow2']},transparent 70%),{c['bg']}",
        "logo": d["logo"], "fontsUrl": "https://fonts.googleapis.com/css2?family=Unbounded:wght@500;600&family=Inter+Tight:wght@600;700&display=swap",
        "titleFont": "Unbounded,sans-serif", "titleWeight": 500, "titleSize": 23, "titleTracking": "-.02em",
        "emStyle": "normal", "uiFont": "\"Inter Tight\",sans-serif",
    }


if __name__ == "__main__":
    for k, d in K.items():
        os.makedirs(os.path.join(HERE, k), exist_ok=True)
        open(os.path.join(HERE, k, "index.html"), "w").write(page(k, d))
        json.dump(maket(d), open(os.path.join(HERE, k, "maket.json"), "w"), ensure_ascii=False, indent=2)
        print("собрано:", k)
