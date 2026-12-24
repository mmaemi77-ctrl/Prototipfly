# Вырезки из скриншотов Анастасии 24.12.2026: python3 foto.py <папка скриншотов>
import sys,glob,os
from PIL import Image
u=sys.argv[1]; g=lambda n:Image.open(glob.glob(f'{u}/{n}*')[0]).convert('RGB')
o=os.path.join(os.path.dirname(os.path.abspath(__file__)),'img')
g('209a0691').crop((0,668,1179,1940)).save(o+'/manzhet.jpg',quality=93)
g('351f1d9f').crop((40,400,1179,1920)).resize((570,760)).save(o+'/longsliv.jpg',quality=92)
g('bc730b69').crop((40,400,1179,1920)).resize((570,760)).save(o+'/sviter.jpg',quality=92)
g('3af3370b').crop((110,433,243,566)).save(o+'/logo.png')
