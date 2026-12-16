# Главный экран «Азбуки игр» по шаблону rassylka/2026-12-05/ekrany/sobrat.py (фото справа, расчёт слева).
# Запуск из корня репозитория: python3 azbuka-igr/sobrat.py && node _instrumenty/maket.js azbuka-igr
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "rassylka", "2026-12-05", "ekrany"))
from sobrat import page, maket

D = dict(
 title="Азбука игр · детские праздники и игровая комната, Симферополь", logo="img/logo.png", name="Азбука игр",
 sub="Детская игровая · Симферополь",
 nav=["Дни рождения", "Шоу-программы", "Новый год", "Игровая", "Отзывы"], cta="Позвонить",
 eb="Детские праздники в&nbsp;Симферополе",
 h1="От первого утренника<br><em>до&nbsp;бьюти-пати</em>",
 lead="Авторские дни рождения для детей от&nbsp;0 до&nbsp;10+ и&nbsp;шоу-программы. Выберите возраст, и&nbsp;пришлём программы с&nbsp;ценами.",
 form="Подобрать праздник по&nbsp;возрасту", formp="Возраст, дата и&nbsp;формат, дату подтвердим в&nbsp;переписке",
 seg=["0–3 года", "3–7 лет", "7–10+"], f1=("Дата", "27 декабря"), f2=("Что нужно", ["День рождения", "Новогодний утренник", "Игровая комната"]),
 btn="Показать программы", v2=True,
 nums=[("Дни рождения 0–10+", "авторские программы под&nbsp;возраст"), ("Няня входит в&nbsp;цену", "2&nbsp;часа в&nbsp;игровой за&nbsp;777&nbsp;₽"),
       ("Свои шоу", "бьюти-пати, кукольный театр, спектакли"), ("Набережная, 75С", "5-й этаж, с&nbsp;10:00 до&nbsp;21:00")],
 photo="img/feya.jpg", pos="50% 64%", mpos="50% 60%", mode="split",
 casecss=".case{display:flex;left:auto;right:88px;top:112px;bottom:auto;width:auto;max-width:330px;padding:14px 18px;background:rgb(23 13 26 / .58);backdrop-filter:blur(14px)}"
         ".go{background:linear-gradient(95deg,#FF6F98 0%,#E3245B 100%);color:#fff;box-shadow:0 16px 36px -14px #E3245B}"
         ".seg input:checked+span{color:#170D1A}"
         "@media (max-width:700px){.case{display:none}}",
 case=dict(img="", tag="22 и&nbsp;25 декабря", b="«Мой первый утренник»", s="Кукольный театр для&nbsp;1–3&nbsp;лет · 1&nbsp;700&nbsp;₽"),
 c=dict(bg="#170D1A", sand="#F6EEF2", stone="#DCCAD3", ink="#1E1320", muted="#6E5F69", a1="#E3245B", a2="#FF6F98", gold="#5FD4DE", gold2="#A6EEF3",
        em="linear-gradient(95deg,#FFD0DD 0%,#FF7FA3 50%,#F0386C 100%)"),
 maket=dict(eyebrow="Азбука игр · главный экран",
  title="Мама сразу видит <em>праздник под&nbsp;возраст ребёнка</em>",
  chips=["Программы по возрасту", "Новогодняя афиша", "Заявка на дату"], accent="#E3245B",
  glow="rgb(227 36 91 / .34)", glow2="rgb(95 212 222 / .16)"))

if __name__ == "__main__":
    open(os.path.join(HERE, "index.html"), "w").write(page("azbuka-igr", D))
    json.dump(maket(D), open(os.path.join(HERE, "maket.json"), "w"), ensure_ascii=False, indent=2)
    print("собрано: azbuka-igr")
