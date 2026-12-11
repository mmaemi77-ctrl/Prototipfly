# Первые экраны пачки 10 декабря тем же шаблоном, что и пачка 5 декабря (rassylka/2026-12-05/ekrany/sobrat.py).
# Фото: python3 rassylka/2026-12-10/ekrany/foto.py (вырезает из скриншотов Анастасии 11.12)
# Запуск из корня репозитория: python3 rassylka/2026-12-10/ekrany/sobrat.py
# Потом: node _instrumenty/maket.js rassylka/2026-12-10/ekrany/<папка>
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "2026-12-05", "ekrany"))
import sobrat as base  # noqa: E402

CASE_IMG = ".case{display:flex;left:auto;right:88px;top:112px;bottom:auto;z-index:2;width:330px;background:rgb(0 0 0 / .5);backdrop-filter:blur(14px)}@media (max-width:700px){.case{display:none}}"
CASE_TXT = ".case{display:flex;left:auto;right:88px;top:112px;bottom:auto;width:auto;padding:12px 16px;background:rgb(0 0 0 / .5);backdrop-filter:blur(14px)}@media (max-width:700px){.case{display:none}}"

K = {
 "xloya": dict(
  title="XLOЯ · шале и барн в Шерегеше", logo="img/logo.png", name="XLOЯ", sub="Дома в аренду · Шерегеш",
  nav=["Барн", "Шале", "Цены", "Гости", "Как добраться"], cta="Забронировать",
  eb="Шале и&nbsp;барн в&nbsp;Шерегеше, ул.&nbsp;Шахтёров",
  h1="Дома у&nbsp;горы<br><em>с&nbsp;панорамными окнами</em>",
  lead="Окна с&nbsp;двух сторон, горы как на&nbsp;ладони. Сушильный шкаф к&nbsp;утру справится с&nbsp;любой экипировкой.",
  form="Проверить свободные даты", formp="Дом, заезд и&nbsp;сколько вас, ответим с&nbsp;ценой",
  seg=["Барн", "Шале"], f1=("Заезд", "19.12"), f2=("Гостей", ["4", "5", "6"]),
  btn="Узнать цену и&nbsp;даты", v2=True,
  nums=[("от&nbsp;8&nbsp;000&nbsp;₽ в&nbsp;сутки", "барн, с&nbsp;воскресенья по&nbsp;четверг"), ("До&nbsp;6 гостей", "две отдельные спальни"),
        ("Сушильный шкаф", "экипировка сухая к&nbsp;утру"), ("Можно с&nbsp;питомцем", "клетка и&nbsp;миски на&nbsp;месте")],
  photo="img/barn.jpg", pos="35% 50%", mpos="40% 50%", mode="split", casecss=CASE_IMG,
  case=dict(img="img/shale.jpg", ipos="50% 40%", tag="Второй дом", b="Шале на&nbsp;6&nbsp;гостей", s="Окна во&nbsp;всю стену"),
  c=dict(bg="#0E1419", sand="#EEF3F6", stone="#CBD7DF", ink="#131B21", muted="#5E6B74", a1="#2F5D7C", a2="#4A86AB", gold="#D3E6F1", gold2="#EEF6FB",
         em="linear-gradient(95deg,#F4FAFD 0%,#D3E6F1 50%,#9EC3DA 100%)"),
  maket=dict(eyebrow="XLOЯ · главный экран",
   title="Свободные даты на&nbsp;сезон <em>видны без переписки</em>",
   chips=["Цены на сезон 2026/27", "Выбор дат", "Барн и шале"],
   glow="rgb(120 170 210 / .36)", glow2="rgb(211 230 241 / .16)")),
 "tochka": dict(
  title="Точка в горах Алтая · глэмпинг-парк, Чемал", logo="img/logo.png", name="Точка в&nbsp;горах", sub="Глэмпинг-парк · Чемал",
  nav=["Дома", "Новый год", "Акции", "Баня и чаны", "Цены 2027"], cta="Забронировать",
  eb="Глэмпинг-парк в&nbsp;Чемале, Горный Алтай",
  h1="Глэмпинг на&nbsp;горе<br><em>с&nbsp;банными чанами</em>",
  lead="Дома с&nbsp;панорамой гор, бассейн, баня и&nbsp;чаны. Можно приехать с&nbsp;собакой.",
  form="Выбрать даты", formp="Когда и&nbsp;на&nbsp;сколько ночей, ответим с&nbsp;ценой",
  seg=["Новый год", "Зима", "Лето 2027"], f1=("Ночей", "6"), f2=("Гостей", ["2", "3", "4"]),
  btn="Проверить даты", v2=True,
  nums=[("Шестая ночь в&nbsp;подарок", "при 5&nbsp;ночах по&nbsp;8&nbsp;000&nbsp;₽"), ("Новый год 2027", "с&nbsp;30.12 по&nbsp;10.01 в&nbsp;горах"),
        ("Бассейн и&nbsp;чаны", "и&nbsp;русская баня"), ("Dog friendly", "можно с&nbsp;собакой")],
  photo="img/zima.jpg", pos="62% 60%", mpos="70% 60%", mode="split", casecss=CASE_TXT,
  case=dict(img="", tag="Зимняя акция", b="Шестая ночь в&nbsp;подарок", s="Или восьмая при 7&nbsp;ночах"),
  c=dict(bg="#0F1517", sand="#EEF4F3", stone="#C8D8D6", ink="#132020", muted="#5C6E6C", a1="#2D6B66", a2="#3E918A", gold="#CBEAE4", gold2="#EAF7F4",
         em="linear-gradient(95deg,#F1FBF8 0%,#CBEAE4 50%,#8FCFC4 100%)"),
  maket=dict(eyebrow="Точка в горах Алтая · главный экран",
   title="Акция и&nbsp;свободные даты <em>в&nbsp;одном месте</em>",
   chips=["Шестая ночь в подарок", "Выбор дат", "Новый год 2027"],
   glow="rgb(80 160 150 / .34)", glow2="rgb(203 234 228 / .16)")),
 "sheker": dict(
  title="SHEKER · восточная кухня и десерты, Симферополь", logo="img/logo.png", name="SHEKER", sub="Light cafe · Симферополь",
  nav=["Меню", "Десерт-кафе", "Бронь", "Акции", "Как найти"], cta="Забронировать",
  eb="Восточная кухня и&nbsp;десерты · Симферополь",
  h1="За&nbsp;тем самым кюнефе<br><em>бронируют стол</em>",
  lead="Восточная и&nbsp;fusion-кухня, халяль. Вечером мест нет, поэтому стол лучше занять заранее.",
  form="Забронировать стол", formp="Кафе, время и&nbsp;сколько вас, подтвердим бронь",
  seg=["Light cafe", "Десерт-кафе"], f1=("Гостей", "4"), f2=("Время", ["19:00", "20:00", "21:00"]),
  btn="Забронировать", v2=True,
  nums=[("31,9&nbsp;тыс.", "гостей следят за&nbsp;новым меню"), ("Два кафе", "light cafe и&nbsp;десерт-кафе"),
        ("Халяль", "восточная и&nbsp;fusion-кухня"), ("Бронь на&nbsp;вечер", "стол ждёт вас без звонка")],
  photo="img/kyunefe.jpg", pos="50% 30%", mpos="50% 30%", mode="split", casecss=CASE_TXT,
  case=dict(img="", tag="Десерт-кафе", b="Кюнефе с&nbsp;мороженым", s="Открыто с&nbsp;8:00 до&nbsp;23:00"),
  c=dict(bg="#121514", sand="#F5F0E4", stone="#DCD2BC", ink="#1C1A14", muted="#6B6553", a1="#9A6A1F", a2="#C69338", gold="#EBCB8B", gold2="#F7E6BE",
         em="linear-gradient(95deg,#F8E9C2 0%,#EBCB8B 50%,#C99A45 100%)"),
  maket=dict(eyebrow="SHEKER · главный экран",
   title="Стол на&nbsp;вечер <em>бронируют прямо с&nbsp;сайта</em>",
   chips=["Бронь стола", "Меню двух кафе", "Тот самый кюнефе"],
   glow="rgb(110 160 175 / .3)", glow2="rgb(235 203 139 / .2)")),
 "sulda": dict(
  title="Сулда · глэмпинг у реки в горах Алтая", logo="img/logo.png", name="Сулда", sub="Глэмпинг · Элекмонар, Алтай",
  nav=["Дома", "Купели", "Баня", "Новый год", "Меню"], cta="Забронировать",
  eb="Глэмпинг у&nbsp;реки в&nbsp;горах Алтая",
  h1="Горячая купель<br><em>у&nbsp;каждого дома</em>",
  lead="Отдельные дома в&nbsp;Элекмонаре, у&nbsp;каждого на&nbsp;террасе купель или чан. Рядом бассейн, баня и&nbsp;кинотеатр.",
  form="Выбрать даты", formp="Заезд и&nbsp;сколько вас, пришлём свободные дома",
  seg=["Новый год", "Выходные", "Неделя"], f1=("Заезд", "30.12"), f2=("Гостей", ["2", "3", "4"]),
  btn="Проверить даты", v2=True,
  nums=[("Купель у&nbsp;дома", "горячая, на&nbsp;вашей террасе"), ("Баня и&nbsp;бассейн", "и&nbsp;свой кинотеатр"),
        ("Новый год в&nbsp;Сулде", "программа на&nbsp;каникулы"), ("11,2&nbsp;тыс.", "подписчиков в&nbsp;Instagram")],
  photo="img/dom.jpg", pos="64% 50%", mpos="66% 50%", mode="split", casecss=CASE_IMG,
  case=dict(img="img/kupel.jpg", ipos="50% 60%", tag="На&nbsp;террасе", b="Купель с&nbsp;видом на&nbsp;горы", s="Своя у&nbsp;каждого дома"),
  c=dict(bg="#111410", sand="#F1F0E8", stone="#D2D2C2", ink="#181A14", muted="#64675A", a1="#8A5A2E", a2="#B57B45", gold="#E6CFA5", gold2="#F5E8CF",
         em="linear-gradient(95deg,#F7EBD3 0%,#E6CFA5 50%,#C9A06A 100%)"),
  maket=dict(eyebrow="Сулда · главный экран",
   title="Купель у&nbsp;дома и&nbsp;свободные даты <em>видны сразу</em>",
   chips=["Купель у каждого дома", "Выбор дат", "Новый год"],
   glow="rgb(150 170 120 / .3)", glow2="rgb(230 207 165 / .18)")),
 "duet": dict(
  title="Дуэт · ресторан и караоке-холл, Краснодар", logo="img/logo.png", name="Дуэт", sub="Ресторан и караоке · Краснодар",
  nav=["Банкеты", "Караоке", "Беседки", "Меню", "Как найти"], cta="Позвонить",
  eb="Ресторан и&nbsp;караоке-холл · Краснодар, Юбилейный",
  h1="Банкетный зал,<br><em>где поёт весь стол</em>",
  lead="Свадьба, выпускной или корпоратив, а&nbsp;после ужина караоке для всех гостей. Летом беседки в&nbsp;саду.",
  form="Рассчитать банкет", formp="Повод, число гостей и&nbsp;дата, пришлём меню и&nbsp;цену",
  seg=["Свадьба", "Выпускной", "Корпоратив"], f1=("Гостей", "40"), f2=("Когда", ["Декабрь", "Весна 2027", "Лето 2027"]),
  btn="Узнать стоимость", v2=True,
  nums=[("4,5 по&nbsp;1&nbsp;679 отзывам", "оценки гостей на&nbsp;картах"), ("Караоке-холл", "поют после ужина"),
        ("Летние беседки", "в&nbsp;саду у&nbsp;ресторана"), ("Своя парковка", "пр-т Чекистов, 35/1")],
  photo="img/zal.jpg", pos="50% 50%", mpos="50% 50%", mode="split", casecss=CASE_IMG,
  case=dict(img="img/besedki.jpg", ipos="50% 50%", tag="Летом", b="Беседки в&nbsp;саду", s="Для компаний до&nbsp;поздней ночи"),
  c=dict(bg="#141019", sand="#F4F0F3", stone="#D8CFD8", ink="#1C1620", muted="#6A6070", a1="#6B3E7A", a2="#93599F", gold="#E6C98F", gold2="#F5E6C6",
         em="linear-gradient(95deg,#F7EACB 0%,#E6C98F 50%,#C9A45E 100%)"),
  maket=dict(eyebrow="Дуэт · главный экран",
   title="Банкет можно рассчитать <em>без звонка</em>",
   chips=["Расчёт банкета", "1 679 отзывов", "Караоке после ужина"],
   glow="rgb(147 89 159 / .36)", glow2="rgb(230 201 143 / .18)")),
 "xayati": dict(
  title="Хаяти · оформление свадеб, Грозный", logo="img/logo.png", name="Хаяти", sub="Оформление праздников · Грозный",
  nav=["Свадьбы", "Выписка", "Проводы", "Прокат", "Наши работы"], cta="Написать",
  eb="Оформление свадеб и&nbsp;праздников · Грозный",
  h1="Свадьба без перегруза,<br><em>10 столов за&nbsp;50&nbsp;000&nbsp;₽</em>",
  lead="Достойно и&nbsp;не&nbsp;как у&nbsp;всех. Под любой бюджет: от&nbsp;банкетного меню до&nbsp;оформления под ключ.",
  form="Рассчитать оформление", formp="Что за&nbsp;праздник и&nbsp;сколько столов",
  seg=["Свадьба", "Выписка", "Проводы"], f1=("Столов", "20"), f2=("Что нужно", ["Декор", "Под ключ"]),
  btn="Рассчитать", v2=True,
  nums=[("10 столов", "оформление за&nbsp;50&nbsp;000&nbsp;₽"), ("Под любой бюджет", "от&nbsp;меню до&nbsp;декора под ключ"),
        ("Декор на&nbsp;прокат", "можно взять в&nbsp;аренду"), ("Любой сложности", "свадьбы, выписки, проводы")],
  photo="img/dekor.jpg", pos="50% 55%", mpos="50% 55%", mode="split",
  casecss=CASE_TXT + "h1{font-size:40px}@media (max-width:700px){h1{font-size:24px}}",
  case=dict(img="", tag="Наши работы", b="Терраса в&nbsp;цветах", s="Декор любой сложности"),
  c=dict(bg="#141211", sand="#F6F0EC", stone="#DDD0C8", ink="#1E1715", muted="#6E625C", a1="#8E3B2E", a2="#B5573F", gold="#EBCDB9", gold2="#F7E7DC",
         em="linear-gradient(95deg,#F9EBE1 0%,#EBCDB9 50%,#D29F86 100%)"),
  maket=dict(eyebrow="Хаяти · главный экран",
   title="Цену свадьбы видно <em>до&nbsp;переписки</em>",
   chips=["Расчёт по столам", "10 столов за 50 000 ₽", "Без перегруза"],
   glow="rgb(181 87 63 / .3)", glow2="rgb(235 205 185 / .18)")),
 "servirovka": dict(
  title="Servirovka PRO · аренда посуды и декора, Усть-Каменогорск", logo="img/logo.png", name="Servirovka PRO", sub="Аренда посуды · Усть-Каменогорск",
  nav=["Посуда", "Текстиль", "Декор", "Чайный стол", "Условия"], cta="Написать",
  eb="Аренда посуды, декора и&nbsp;текстиля · Усть-Каменогорск",
  h1="Самый большой выбор<br><em>посуды в&nbsp;аренду</em>",
  lead="Чайный стол под ключ: посуда, бокалы, текстиль, свечи и&nbsp;декор. Берёте на&nbsp;сутки, привозим до&nbsp;подъезда.",
  form="Собрать стол", formp="Повод, гости и&nbsp;дата, пришлём подборку с&nbsp;ценой",
  seg=["Чайный стол", "Ужин", "Той"], f1=("Гостей", "20"), f2=("Когда", ["Эта неделя", "Следующая", "Позже"]),
  btn="Узнать цену", v2=True,
  nums=[("Чайный стол под ключ", "соберём и&nbsp;привезём"), ("Аренда на&nbsp;сутки", "доставка до&nbsp;подъезда"),
        ("Посуда и&nbsp;текстиль", "свечи, вазы, салфетки"), ("Условия заранее", "без сюрпризов при возврате")],
  photo="img/stol.jpg", pos="50% 55%", mpos="50% 55%", mode="split", casecss=CASE_TXT,
  case=dict(img="", tag="Аренда", b="Сервировка ужина", s="Тарелки, бокалы, текстиль и&nbsp;свечи"),
  c=dict(bg="#13140F", sand="#F3F1E8", stone="#D6D3C0", ink="#1B1B14", muted="#67665A", a1="#5E6B3A", a2="#7E8C4E", gold="#E3C98E", gold2="#F3E5C3",
         em="linear-gradient(95deg,#F6EAC9 0%,#E3C98E 50%,#C4A15A 100%)"),
  maket=dict(eyebrow="Servirovka PRO · главный экран",
   title="Стол собирается <em>прямо на&nbsp;сайте</em>",
   chips=["Каталог посуды", "Цена за сутки", "Чайный стол под ключ"],
   glow="rgb(126 140 78 / .32)", glow2="rgb(227 201 142 / .18)")),
}

if __name__ == "__main__":
    only = sys.argv[1:]
    for k, d in K.items():
        if only and k not in only:
            continue
        os.makedirs(os.path.join(HERE, k), exist_ok=True)
        open(os.path.join(HERE, k, "index.html"), "w").write(base.page(k, d))
        json.dump(base.maket(d), open(os.path.join(HERE, k, "maket.json"), "w"), ensure_ascii=False, indent=2)
        print("собрано:", k)
