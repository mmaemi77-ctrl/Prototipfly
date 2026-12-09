#!/usr/bin/env python3
"""Вставить скриншот сайта в пустой экран на фото (телефон, ноутбук, планшет).

  python3 _instrumenty/ekran.py <фото> <скриншот> <выход.png> <x,y точка на экране> [--scale 2] [--debug]

Экран ищется как светлая область вокруг точки. Края экрана подгоняются прямыми,
скриншот ложится по четырём углам с перспективой, скругления и вырез камеры
остаются от фото. --scale 2 сначала увеличивает фото, чтобы текст на экране
был чётче. Нужны pillow, numpy, scipy.
"""
import sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage


def region(a, seed, tol=26):
    x, y = seed
    ref = a[y, x].astype(int)
    diff = np.abs(a.astype(int) - ref).max(axis=2)
    m = diff < tol
    m = ndimage.binary_opening(m, iterations=1)
    lab, _ = ndimage.label(m)
    r = lab == lab[y, x]
    # мелкие дырки (шум) закрываем, крупные (вырез камеры) оставляем
    holes = ndimage.binary_fill_holes(r) & ~r
    hl, hn = ndimage.label(holes)
    for i in range(1, hn + 1):
        if (hl == i).sum() < 200:
            r |= hl == i
    return r


def line_fit(pts, vertical):
    pts = np.asarray(pts, float)
    if vertical:  # x = k*y + b
        k, b = np.polyfit(pts[:, 1], pts[:, 0], 1)
        return ('v', k, b)
    k, b = np.polyfit(pts[:, 0], pts[:, 1], 1)  # y = k*x + b
    return ('h', k, b)


def cross(l1, l2):
    # одна линия 'h' (y=k1 x+b1), другая 'v' (x=k2 y+b2)
    if l1[0] == 'v':
        l1, l2 = l2, l1
    _, k1, b1 = l1
    _, k2, b2 = l2
    y = (k1 * b2 + b1) / (1 - k1 * k2)
    x = k2 * y + b2
    return x, y


def quad(r):
    """Четыре угла экрана: по внешнему контуру каждой стороны подгоняем прямую."""
    ys, xs = np.nonzero(r)
    s, d = xs + ys, xs - ys
    tl = np.array([xs[s.argmin()], ys[s.argmin()]], float)
    br = np.array([xs[s.argmax()], ys[s.argmax()]], float)
    tr = np.array([xs[d.argmax()], ys[d.argmax()]], float)
    bl = np.array([xs[d.argmin()], ys[d.argmin()]], float)

    def outer(p, q, vertical, first):
        # точки внешнего края между углами (без 20% у каждого угла)
        pts = []
        if vertical:
            for y in range(int(min(p[1], q[1])), int(max(p[1], q[1])) + 1):
                t = (y - p[1]) / (q[1] - p[1])
                if 0.2 < t < 0.8:
                    row = np.nonzero(r[y])[0]
                    if len(row):
                        pts.append((row.min() if first else row.max(), y))
        else:
            for x in range(int(min(p[0], q[0])), int(max(p[0], q[0])) + 1):
                t = (x - p[0]) / (q[0] - p[0])
                if 0.2 < t < 0.8:
                    col = np.nonzero(r[:, x])[0]
                    if len(col):
                        pts.append((x, col.min() if first else col.max()))
        P = np.array(pts, float)
        # RANSAC: прямая, на которой лежит больше всего точек края
        # (вырез камеры и блики не сбивают наклон)
        rng = np.random.default_rng(1)
        best = None
        for _ in range(300):
            i, j = rng.choice(len(P), 2, replace=False)
            if abs(P[i] - P[j]).max() < 5:
                continue
            l = line_fit(P[[i, j]], vertical)
            res = P[:, 0] - (l[1] * P[:, 1] + l[2]) if vertical else P[:, 1] - (l[1] * P[:, 0] + l[2])
            n = (np.abs(res) < 2).sum()
            if best is None or n > best[0]:
                best = (n, np.abs(res) < 2)
        return line_fit(P[best[1]], vertical)

    top = outer(tl, tr, False, True)
    bot = outer(bl, br, False, False)
    lef = outer(tl, bl, True, True)
    rig = outer(tr, br, True, False)
    return np.array([cross(top, lef), cross(top, rig), cross(bot, rig), cross(bot, lef)])


def coeffs(dst, src):
    # коэффициенты для Image.transform(PERSPECTIVE): точка выхода -> точка источника
    A, B = [], []
    for (x, y), (u, v) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -v * x, -v * y]]
        B += [u, v]
    return np.linalg.solve(np.array(A, float), np.array(B, float))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    scale = 1.0
    if '--scale' in sys.argv:
        scale = float(sys.argv[sys.argv.index('--scale') + 1])
        args = [a for a in args if a != sys.argv[sys.argv.index('--scale') + 1]]
    foto, shot, out, seed = args[:4]
    im = Image.open(foto).convert('RGB')
    if scale != 1:
        im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    sx, sy = (round(int(v) * scale) for v in seed.split(','))
    a = np.asarray(im)
    r = region(a, (sx, sy))
    q = quad(r)
    c = q.mean(0)
    q = c + (q - c) * 1.01  # чуть шире, чтобы не осталось светлой каймы
    sc = Image.open(shot).convert('RGB')
    W, H = sc.size
    k = coeffs(q, [(0, 0), (W, 0), (W, H), (0, H)])
    warped = sc.transform(im.size, Image.PERSPECTIVE, tuple(k), Image.BICUBIC)
    mask = ndimage.binary_dilation(r, iterations=max(1, round(1.5 * scale)))
    alpha = Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.8 * scale))
    res = im.copy()
    res.paste(warped, (0, 0), alpha)
    res.save(out)
    print(out, 'углы', np.round(q / scale).astype(int).tolist())
    if '--debug' in sys.argv:
        dbg = Image.fromarray((r * 255).astype(np.uint8))
        dbg.save(out.replace('.png', '-mask.png'))


if __name__ == '__main__':
    main()
