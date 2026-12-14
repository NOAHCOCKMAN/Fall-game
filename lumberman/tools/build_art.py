# Run from a folder holding art.png: the mockup screenshot resampled to 1 px per art pixel (2.25 screenshot px each).
"""Rebuild every game sprite pixel-for-pixel from the user's mockup (art.png, 1 px = 1 art pixel)
and write lumberman_art.js: a JS object of PNG data URIs + cloud placements."""
from PIL import Image
import base64, io, json, random
random.seed(4)
A = Image.open('art.png').convert('RGBA'); px = A.load()
OUT = {}

def uri(im):
    b = io.BytesIO(); im.save(b, 'PNG', optimize=True)
    return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()

def is_grass(p):
    r, g, b = p[:3]
    return (g > 160 and r < 80 and b < 65) or (r, g, b) in {(20, 118, 29), (43, 167, 30), (133, 206, 123)}
def is_sky(p):
    r, g, b = p[:3]
    return 55 <= r <= 75 and 180 <= g <= 200 and 205 <= b <= 220
def cloudish(p):
    r, g, b = p[:3]
    return b > 200 and g > 190 and r > 90 and not is_sky(p)

def cut(box, keep):
    im = A.crop(box).copy(); q = im.load()
    for y in range(im.size[1]):
        for x in range(im.size[0]):
            if not keep(q[x, y]): q[x, y] = (0, 0, 0, 0)
    return im

# ======================= lumberjack =======================
man = cut((20, 183, 77, 250), lambda p: not is_grass(p) and p[:3] not in {(101, 65, 58), (93, 61, 55)})
q = man.load()
for y in range(55, man.size[1]):               # stray bit of the tree base
    for x in range(48, man.size[0]): q[x, y] = (0, 0, 0, 0)
for y in range(man.size[1]): q[56, y] = (0, 0, 0, 255) if y < 13 else (0, 0, 0, 0)   # col 56 was the trunk's outline; keep it only as the axe head's edge
MW, MH = 70, man.size[1]
stand = Image.new('RGBA', (MW, MH)); stand.paste(man, (0, 0))
OUT['player'] = uri(stand)

# chop pose: same man, upper hand gone, axe swung flat into the tree from the lower hand
chop = Image.new('RGBA', (MW, MH)); chop.paste(man, (0, 0)); c = chop.load()
head = man.crop((41, 0, 57, 13))
def clear(x0, y0, x1, y1):
    for y in range(y0, y1):
        for x in range(x0, x1): c[x, y] = (0, 0, 0, 0)
clear(41, 0, 57, 13)          # axe head
clear(44, 13, 48, 18)         # handle above the upper hand
clear(42, 18, 50, 28)         # upper hand
for y in range(19, 22): c[41, y] = (0, 0, 0, 0)
c[42, 27] = c[43, 27] = (0, 0, 0, 255)
for y in range(28, 37):       # handle between the hands: keep col 44 as the body's outline
    for x in range(45, 48): c[x, y] = (0, 0, 0, 0)
for y in range(47, 50):
    for x in range(45, 48):
        if c[x, y][:3] != (0, 0, 0) or y == 47: c[x, y] = (0, 0, 0, 0)
c[45, 48] = c[46, 48] = (0, 0, 0, 255)
wood, woodD = (139, 87, 58, 255), (112, 69, 46, 255)
for x in range(51, 56):       # handle sticking out of the fist
    c[x, 40] = (0, 0, 0, 255); c[x, 41] = wood; c[x, 42] = woodD; c[x, 43] = (0, 0, 0, 255)
rh = head.rotate(-90, expand=True)          # 13 wide x 16 tall, blade at the bottom
chop.alpha_composite(rh, (55, 42 - rh.size[1] // 2))
OUT['playerChop'] = uri(chop)
chop.resize((MW * 6, MH * 6), Image.NEAREST).save('chop_preview.png')

# ======================= tree =======================
OUT['trunk'] = [uri(A.crop((76, y0, 108, y0 + 45))) for y0 in (75, 120)]
def brown(p):
    r, g, b = p[:3]
    return r > g and r > b and r < 200 and not (r > 150 and g > 150)
br = cut((108, 58, 158, 70), brown); OUT['branchR'] = uri(br); OUT['branchL'] = uri(br.transpose(Image.FLIP_LEFT_RIGHT))
st = cut((72, 236, 112, 249), lambda p: not is_grass(p)); OUT['stump'] = uri(st)

# ======================= timer frame =======================
fr = A.crop((33, 23, 151, 48)).copy(); f = fr.load()
for x in range(42, 76):        # the part in front of the trunk: copy plain frame from further right
    for y in range(fr.size[1]): f[x, y] = f[x + 30, y]
OUT['frame'] = uri(fr)
mid = fr.size[1] // 2
orange = [x for x in range(fr.size[0]) if f[x, mid][0] > 200 and f[x, mid][1] < 140]
BAR = dict(x=orange[0], w=orange[-1] - orange[0] + 1, y=6, h=13)
print('bar', BAR, 'frame', fr.size)

# ======================= hint text and arrows =======================
OUT['tapText'] = uri(cut((6, 257, 176, 266), lambda p: p[0] > 230 and p[1] > 230 and p[2] > 230))
def tan(p):
    r, g, b = p[:3]
    return not is_grass(p) and r > 100 and r > g > b
OUT['arrowL'] = uri(cut((17, 269, 36, 288), tan))
OUT['arrowR'] = uri(cut((146, 269, 165, 288), tan))

# ======================= background (180 x 320) with the clouds lifted off =======================
bg = A.crop((2, 0, 182, 315)).copy(); b = bg.load(); BW = 180
occl = [(74 - 2, 0, 110 - 2, 170), (31 - 2, 21, 153 - 2, 50), (106 - 2, 56, 160 - 2, 73)]
def in_occl(x, y): return any(x0 <= x < x1 and y0 <= y < y1 for x0, y0, x1, y1 in occl)
# find clouds (connected white-ish blobs) in the untouched sky
seen = set(); clouds = []
for y in range(0, 168):
    for x in range(BW):
        if (x, y) in seen or not cloudish(b[x, y]): continue
        stack = [(x, y)]; comp = []; seen.add((x, y))
        while stack:
            u, v = stack.pop(); comp.append((u, v))
            for du, dv in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)):
                w2, h2 = u + du, v + dv
                if 0 <= w2 < BW and 0 <= h2 < 168 and (w2, h2) not in seen and cloudish(b[w2, h2]):
                    seen.add((w2, h2)); stack.append((w2, h2))
        xs = [p[0] for p in comp]; ys = [p[1] for p in comp]
        x0, x1, y0, y1 = min(xs), max(xs) + 1, min(ys), max(ys) + 1
        whole = x0 > 0 and x1 < BW and y0 > 0 and not any(in_occl(u, v) or in_occl(u + 1, v) or in_occl(u - 1, v) or in_occl(u, v + 1) or in_occl(u, v - 1) for u, v in comp)
        clouds.append(dict(box=(x0, y0, x1, y1), whole=whole, n=len(comp), comp=comp))
spr = []
for cl in clouds:
    if cl['n'] < 20: continue
    if cl['whole']:
        x0, y0, x1, y1 = cl['box']; im = Image.new('RGBA', (x1 - x0, y1 - y0)); qq = im.load()
        for u, v in cl['comp']: qq[u - x0, v - y0] = b[u, v]
        spr.append(im)
print('clouds found', [(c['box'], c['whole'], c['n']) for c in clouds if c['n'] >= 20])
# wipe sky rows clean, keeping the dither: fill with real sky pixels from the same row
for y in range(0, 170):
    pool = [b[x, y] for x in range(BW) if is_sky(b[x, y])]
    for x in range(BW):
        p = b[x, y]
        green_blade = is_grass(p) and not in_occl(x, y)
        if not is_sky(p) and not green_blade: b[x, y] = random.choice(pool)
src = A.crop((2, 0, 182, 315)).copy(); s = src.load()
def copy_from(x0, y0, x1, y1, dx, dy):
    for y in range(y0, y1):
        for x in range(x0, x1): b[x, y] = s[x + dx, y + dy]
copy_from(72, 160, 110, 250, 50, 0)       # tree (blades at the horizon + grass)
copy_from(18, 176, 76, 250, 100, 0)       # lumberjack
copy_from(2, 254, 178, 268, 0, 38)        # hint text
copy_from(12, 266, 38, 291, 48, 0)        # left arrow
copy_from(142, 266, 166, 291, -40, 0)     # right arrow
full = Image.new('RGBA', (180, 320)); full.paste(bg, (0, 0)); full.paste(bg.crop((0, 295, 180, 300)), (0, 315))
OUT['background'] = uri(full)
full.resize((360, 640), Image.NEAREST).save('bg_preview.png')

# cloud layout: the mockup's cloud positions, each filled by one of the whole clouds
SKY_SH = (65, 169, 190, 255); WHITE = (255, 255, 255, 255); FLECK = (230, 230, 230, 255)
def make_cloud(w, h, seed):
    """Puffy cloud in the original's style: overlapping rounded puffs on a flat bottom, a tall puff
    near the left tapering to a low tail, grey streaks where a puff sits in front of another,
    a grey bottom row and a teal shadow above the bumps, along the right and in a band underneath."""
    R = random.Random(seed)
    base = h - 3                      # bottom row of white (2 rows left for the shadow band)
    puffs = []; x = 1
    while x < w - 4:
        rel = x / w
        top_h = int((base - 1) * (1.0 if rel < 0.45 else 0.75 - (rel - 0.45))) + R.randint(-1, 1)
        pw = R.randint(5, 9)
        puffs.append((x, min(w - 3, x + pw), max(1, base - max(3, top_h))))
        x += pw - R.randint(2, 4)
    m = [[0] * w for _ in range(h)]; col = [[None] * w for _ in range(h)]
    streaks = set(R.sample(range(1, len(puffs)), min(2, len(puffs) - 1))) if len(puffs) > 1 else set()
    for k, (x0, x1, top) in enumerate(puffs):
        for y in range(top, base + 1):
            for xx in range(x0, x1):
                wpf = x1 - x0
                corner = (y == top and (xx < x0 + (2 if wpf > 6 else 1) or xx >= x1 - (2 if wpf > 6 else 1))) or \
                         (y == top + 1 and (xx == x0 or xx == x1 - 1))
                if corner: continue
                streak = k in streaks and xx == x0 and m[y][xx - 1] and top + 1 < y < top + 5
                m[y][xx] = 1
                if col[y][xx] is None or xx >= x0: col[y][xx] = FLECK if streak else WHITE
    im = Image.new('RGBA', (w, h)); q = im.load()
    for y in range(h):
        for x in range(w):
            if m[y][x]:
                q[x, y] = FLECK if y == base else col[y][x]
    for y in range(h):
        for x in range(w):
            if m[y][x]: continue
            above_top = y + 1 < h and m[y + 1][x] and R.random() < 0.6
            right = x > 0 and m[y][x - 1]
            under = (y > 0 and m[y - 1][x - 1 if x > 0 else x]) or (y > 1 and m[y - 2][x - 2 if x > 1 else x])
            if above_top or right or (y > base and under):
                q[x, y] = SKY_SH
    return im
spr = []; places = []
for i, cl in enumerate([c for c in clouds if c['n'] >= 20 and not (86 <= c['box'][0] <= 94)]):
    x0, y0, x1, y1 = cl['box']
    w = max(x1 - x0, 18) + 4; h = max(y1 - y0, 8) + 2
    if x0 == 0: x0 -= 6
    spr.append(make_cloud(w, h, 100 + i)); places.append([x0, y0, i])
OUT['clouds'] = [uri(im) for im in spr]
OUT['cloudPlaces'] = places
OUT['bar'] = BAR
print('cloud sprites', [im.size for im in spr], 'places', places)
open('lumberman_art.js', 'w').write('const PIX = ' + json.dumps(OUT) + ';\n')
print('js bytes', len(open('lumberman_art.js').read()))
