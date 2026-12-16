# Первые экраны пачки 9 декабря тем же шаблоном, что и пачка 5 декабря (rassylka/2026-12-05/ekrany/sobrat.py).
# Запуск из корня репозитория: python3 rassylka/2026-12-09/ekrany/sobrat.py
# Потом: node _instrumenty/maket.js rassylka/2026-12-09/ekrany/<папка>
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "2026-12-05", "ekrany"))
import sobrat as base  # noqa: E402

K = {
 "didi": dict(
  title="Ди-Ди · кухни на заказ, Стерлитамак", logo="img/logo.png", name="Ди-Ди", sub="Кухни на заказ · Стерлитамак",
  nav=["Кухни", "Примеры", "Отзывы", "Гарантия", "Контакты"], cta="Позвонить",
  eb="Кухни на&nbsp;заказ · Стерлитамак, Ишимбай, Салават",
  h1="Кухня под ключ<br><em>с&nbsp;гарантией 10&nbsp;лет</em>",
  lead="Соберём кухню, врежем мойку и&nbsp;подключим технику. Уходим, когда на&nbsp;ней уже можно готовить.",
  form="Рассчитать кухню", formp="Форма, длина и&nbsp;город, пришлём цену",
  seg=["Прямая", "Угловая", "П&#8209;образная"], f1=("Длина, м", "3,4"), f2=("Город", ["Стерлитамак", "Ишимбай", "Салават"]),
  btn="Узнать цену", v2=True,
  nums=[("4,8 по&nbsp;58 отзывам", "оценки заказчиков ВКонтакте"), ("Техника под ключ", "сборка, врезка и&nbsp;подключение"),
        ("Замер и&nbsp;3D&#8209;проект", "дизайнер приедет к&nbsp;вам"), ("3 города", "Стерлитамак, Ишимбай, Салават")],
  photo="img/kuhnya-bezhevaya.jpg", pos="50% 55%", mpos="30% 62%", mode="split",
  casecss=".pic>img{filter:brightness(1.12) saturate(1.05)}.case{display:flex;left:auto;right:88px;top:112px;bottom:auto;width:auto;padding:12px 16px;background:rgb(0 0 0 / .5);backdrop-filter:blur(14px)}@media (max-width:700px){.case{display:none}.pic{height:340px}}",
  case=dict(img="", tag="Недавняя работа", b="Бежевая кухня без ручек", s="Матовые фасады, чёрная техника"),
  c=dict(bg="#16120F", sand="#F4EFE8", stone="#DACFC2", ink="#1E1814", muted="#6E6358", a1="#6B4A36", a2="#9A6B4C", gold="#E8D2B6", gold2="#F6E9D8",
         em="linear-gradient(95deg,#F7EBDC 0%,#E8D2B6 55%,#CBA983 100%)"),
  maket=dict(eyebrow="Ди-Ди · главный экран",
   title="Видно, что вы отдаёте <em>кухню под&nbsp;ключ</em>",
   chips=["Гарантия 10 лет", "Техника под ключ", "Расчёт кухни"],
   glow="rgb(176 140 110 / .36)", glow2="rgb(232 210 182 / .18)")),
}

if __name__ == "__main__":
    for k, d in K.items():
        os.makedirs(os.path.join(HERE, k), exist_ok=True)
        open(os.path.join(HERE, k, "index.html"), "w").write(base.page(k, d))
        json.dump(base.maket(d), open(os.path.join(HERE, k, "maket.json"), "w"), ensure_ascii=False, indent=2)
        print("собрано:", k)
