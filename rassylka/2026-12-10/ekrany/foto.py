# Вырезает фото для экранов из скриншотов Анастасии (11.12) и аватарки из скриншотов профилей.
from PIL import Image, ImageDraw, ImageFont
import os
U = "/root/.claude/uploads/24a6ccf3-0cec-5bb0-8cb8-39a683924e3c/"
H = os.path.dirname(os.path.abspath(__file__))
S = os.path.join(H, "..", "skriny")
CROPS = {
 "xloya": [("barn.jpg", "48d923b4", (0, 640, 1179, 1650)), ("shale.jpg", "aa6b2300", (280, 690, 1179, 1560))],
 "tochka": [("zima.jpg", "308aff52", (0, 817, 1179, 2025))],
 "sheker": [("kyunefe.jpg", "0d4297d2", (0, 460, 1179, 2120))],
 "sulda": [("dom.jpg", "7437f8c3", (0, 885, 1179, 1568)), ("kupel.jpg", "26c7c6fd", (0, 766, 970, 1916))],
 "duet": [("zal.jpg", "c2aaecd1", (0, 802, 1179, 1588)), ("besedki.jpg", "1be2e161", (0, 751, 1179, 1638))],
 "xayati": [("dekor.jpg", "70207473", (0, 782, 1179, 1667))],
 "servirovka": [("stol.jpg", "c68bce9b", (0, 640, 1179, 2060))],
}
LOGO = {"xloya": "xloya-sheregesh-1", "tochka": "tochka-altai-1", "sheker": "sheker-simf-1", "sulda": "sulda-altai-1",
        "xayati": "xayati-grozny-1", "servirovka": "servirovka-uk-1"}
for k, items in CROPS.items():
    os.makedirs(os.path.join(H, k, "img"), exist_ok=True)
    for name, src, box in items:
        Image.open(U + src + "-image.png").convert("RGB").crop(box).save(os.path.join(H, k, "img", name), quality=92)
    if k in LOGO:
        im = Image.open(os.path.join(S, LOGO[k] + ".png")).convert("RGB").crop((70, 358, 284, 572))
        im.save(os.path.join(H, k, "img", "logo.png"))
    else:  # у Дуэта нет Instagram: монограмма
        im = Image.new("RGB", (260, 260), "#6B3E7A"); dr = ImageDraw.Draw(im)
        f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", 150)
        dr.text((130, 138), "Д", font=f, fill="#F3E3BF", anchor="mm"); im.save(os.path.join(H, k, "img", "logo.png"))
    print("готово:", k)
