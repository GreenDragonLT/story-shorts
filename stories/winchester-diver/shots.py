# ---------------------------------------------------------------- story: the diver who saved Winchester Cathedral (1906-1911)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    assert k >= 0, word
    return d["start"] + (d["end"]-d["start"])*k/len(txt)
def lt_of(i, word): return char_t(i, word) - (T[i] - 0.1)

FLASH_AT = [T[1] - 0.05]
STONE = '#e2d3ae'; STONE2 = '#cdbb92'; LEADR = '#8793a6'; GLASS = '#3b4a63'; DARK = '#2c2a2e'
WOOD = '#8a5a32'; WOOD2 = '#6d4527'; GRASS = '#7f9a4a'; TURF = '#6f8f42'; SOIL = '#8b6440'; PEAT = '#4d3826'; PEAT2 = '#3a2a1e'
GRAVEL = '#a08f74'; WATER = '#5f7f78'; WATER2 = '#2f4a48'; COPPER = '#c9803f'; CANVAS = '#c9b48a'; LEAD = '#6d727c'

def sky_day(ctx): sky(ctx, '#3e7fd2', '#b8d0ec', -900, 1500)
def sky_gold(ctx): sky(ctx, '#ffb86b', '#f6d9a8', -900, 1500)
def sky_grey(ctx): sky(ctx, '#7f93ad', '#d5dbe0', -900, 1400)
def sky_dusk(ctx): sky(ctx, '#23264f', '#a5748a', -600, 1500)

def ell(ctx, x, y, rx, ry):
    ctx.save(); ctx.translate(x, y); ctx.scale(rx, ry); ctx.new_sub_path(); ctx.arc(0, 0, 1, 0, 2*math.pi); ctx.restore()

# ---------------------------------------------------------------- hero 1: the cathedral
def lancet(ctx, x, y, w, h, col=GLASS, lw=3, mull=True):
    """pointed window, x = centre, y = sill"""
    ctx.move_to(x - w/2, y); ctx.line_to(x - w/2, y - h*0.62)
    ctx.curve_to(x - w/2, y - h*0.82, x - w*0.2, y - h*0.95, x, y - h)
    ctx.curve_to(x + w*0.2, y - h*0.95, x + w/2, y - h*0.82, x + w/2, y - h*0.62)
    ctx.line_to(x + w/2, y); ctx.close_path(); fill_ink(ctx, hexc(col), lw)
    if mull:
        ctx.set_source_rgb(*hexc(STONE)); ctx.set_line_width(max(2, w*0.07))
        ctx.move_to(x, y - 2); ctx.line_to(x, y - h*0.9); ctx.move_to(x - w/2 + 2, y - h*0.55); ctx.line_to(x + w/2 - 2, y - h*0.55); ctx.stroke()

def pinnacle(ctx, x, y, s=1.0):
    ctx.rectangle(x - 7*s, y - 22*s, 14*s, 22*s); fill_ink(ctx, hexc(STONE), 2.5)
    ctx.move_to(x - 10*s, y - 22*s); ctx.line_to(x, y - 56*s); ctx.line_to(x + 10*s, y - 22*s); ctx.close_path(); fill_ink(ctx, hexc(STONE2), 2.5)

def crack_line(ctx, pts, w=8, col='#241d1a'):
    n = len(pts)
    L, R = [], []
    for i, (x, y) in enumerate(pts):
        k = w*math.sin(math.pi*(i + 0.35)/(n - 0.3))*0.5
        L.append((x - k, y)); R.append((x + k, y))
    ctx.move_to(*L[0])
    for p in L[1:]: ctx.line_to(*p)
    for p in reversed(R): ctx.line_to(*p)
    ctx.close_path(); ctx.set_source_rgb(*hexc(col)); ctx.fill()

def cathedral(ctx, x, gy, s=1.0, crack=0.0, tilt=0.0):
    """Long side view, centre of the base at (x, gy), 920*s wide, about 400*s tall. tilt leans it (shear)."""
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    ctx.transform(cairo.Matrix(1, 0, -tilt, 1, 0, 0))
    def arm(x0, x1, hw, hr, step):
        # clerestory wall + roof
        ctx.move_to(x0 - 4, -hw); ctx.line_to(x0 + 10, -hr); ctx.line_to(x1 - 10, -hr); ctx.line_to(x1 + 4, -hw); ctx.close_path(); fill_ink(ctx, hexc(LEADR), 4)
        ctx.set_source_rgba(0, 0, 0, 0.14); ctx.set_line_width(2)
        for i in range(int(x0) + 22, int(x1) - 10, 24): ctx.move_to(i, -hw); ctx.line_to(i, -hr); ctx.stroke()
        ctx.rectangle(x0, -hw, x1 - x0, hw); fill_ink(ctx, hexc(STONE), 4)
        n = max(1, int((x1 - x0)//step)); d = (x1 - x0)/n
        for i in range(n): lancet(ctx, x0 + d*(i + 0.5), -hw*0.68, d*0.42, hw*0.24, lw=2.5)
        # aisle: lean-to roof and lower wall
        ctx.move_to(x0 - 6, -hw*0.56); ctx.line_to(x0 + 4, -hw*0.66); ctx.line_to(x1 - 4, -hw*0.66); ctx.line_to(x1 + 6, -hw*0.56); ctx.close_path(); fill_ink(ctx, hexc(LEADR), 3)
        ctx.rectangle(x0 - 2, -hw*0.56, x1 - x0 + 4, hw*0.56); fill_ink(ctx, hexc(STONE), 4)
        for i in range(n): lancet(ctx, x0 + d*(i + 0.5), -hw*0.1, d*0.46, hw*0.38, lw=2.5)
        for i in range(n + 1):
            bx = x0 + d*i
            ctx.rectangle(bx - 8, -hw*0.6, 16, hw*0.6); fill_ink(ctx, hexc(STONE2), 3)
            pinnacle(ctx, bx, -hw*0.6, 0.6)
            pinnacle(ctx, bx, -hw, 0.5)
    arm(-450, 40, 205, 268, 68)
    arm(160, 385, 195, 255, 72)
    # lady chapel
    ctx.move_to(380, -120); ctx.line_to(390, -160); ctx.line_to(452, -160); ctx.line_to(462, -120); ctx.close_path(); fill_ink(ctx, hexc(LEADR), 3.5)
    ctx.rectangle(385, -120, 75, 120); fill_ink(ctx, hexc(STONE), 4); lancet(ctx, 422, -18, 38, 82, lw=2.5)
    # tower, squat and square
    ctx.rectangle(45, -375, 112, 190); fill_ink(ctx, hexc(STONE), 4)
    for i in range(3): lancet(ctx, 68 + i*33, -290, 17, 56, lw=2.5, mull=False)
    ctx.rectangle(39, -388, 124, 15); fill_ink(ctx, hexc(STONE2), 3)
    for i in range(5): ctx.rectangle(41 + i*26, -402, 15, 15); fill_ink(ctx, hexc(STONE2), 2.5)
    # transept gable facing us
    ctx.rectangle(25, -205, 152, 205); fill_ink(ctx, hexc(STONE), 4)
    ctx.move_to(17, -205); ctx.line_to(101, -300); ctx.line_to(185, -205); ctx.close_path(); fill_ink(ctx, hexc(STONE), 4)
    ctx.arc(101, -236, 19, 0, 6.3); fill_ink(ctx, hexc(GLASS), 3)
    for i in range(3): lancet(ctx, 57 + i*44, -110, 26, 78, lw=2.5, mull=False)
    lancet(ctx, 101, -2, 44, 84, '#4a3226', 3, False)
    for bx in (25, 177): ctx.rectangle(bx - 9, -205, 18, 205); fill_ink(ctx, hexc(STONE2), 3)
    ctx.set_source_rgba(0.15, 0.12, 0.3, 0.14); ctx.rectangle(-452, -26, 912, 26); ctx.fill()
    if crack > 0:
        for pts, w in (([(-290, -200), (-276, -160), (-296, -130), (-272, -90), (-286, -50), (-276, -10)], 14),
                       ([(300, -192), (288, -150), (308, -120), (290, -80), (304, -40), (296, -5)], 15),
                       ([(140, -200), (128, -170), (146, -130), (134, -95), (144, -60)], 11)):
            crack_line(ctx, pts, w*crack)
    ctx.restore()

def tree(ctx, x, gy, s=1.0, col='#4f7a3a'):
    ctx.rectangle(x - 10*s, gy - 90*s, 20*s, 92*s); fill_ink(ctx, hexc('#5a3a26'), 3)
    for dx, dy, r in ((-40, -110, 55), (35, -120, 60), (0, -170, 62)):
        ctx.new_sub_path(); ctx.arc(x + dx*s, gy + dy*s, r*s, 0, 6.3); fill_ink(ctx, hexc(col), 3.5)

def hills(ctx, y, seed=2, col='#8fae6a'):
    ctx.move_to(-3000, y)
    for i in range(0, 8001, 60): ctx.line_to(-3000 + i, y - 50 - 40*math.sin(i*0.004 + seed))
    ctx.line_to(5000, 5000); ctx.line_to(-3000, 5000); ctx.close_path(); fill_ink(ctx, hexc(col), 4)
    rnd = random.Random(seed)
    for k in range(26):
        tx = -900 + k*115 + rnd.uniform(-20, 20)
        tree(ctx, tx, y - 20, rnd.uniform(0.55, 0.85), rnd.choice(('#4f7a3a', '#5f8a42', '#46703a')))

def lawn(ctx, gy, col=GRASS):
    ctx.rectangle(-3000, gy, 9000, 4000)
    g = cairo.LinearGradient(0, gy, 0, gy + 900); g.add_color_stop_rgb(0, *hexc(col)); g.add_color_stop_rgb(1, *mixc(hexc(col), (0.1, 0.15, 0.2), 0.35))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgba(0, 0.1, 0, 0.18); ctx.set_line_width(4); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    rnd = random.Random(4)
    for k in range(60):
        xx = rnd.uniform(-300, 1400); yy = gy + 40 + rnd.random()*850
        ctx.move_to(xx - 8, yy - 14); ctx.line_to(xx, yy); ctx.line_to(xx + 8, yy - 16); ctx.stroke()

def masonry(ctx, x0, y0, x1, y1, bw=110, bh=58, col=STONE, seed=1, lw=3):
    ctx.save(); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.clip()
    ctx.set_source_rgb(*hexc(col)); ctx.paint()
    rnd = random.Random(seed)
    r = 0; y = y1
    while y > y0:
        xx = x0 - (bw/2 if r % 2 else 0)
        while xx < x1:
            ctx.rectangle(xx, y - bh, bw, bh); ctx.set_source_rgba(*rnd.choice(((0, 0, 0), (1, 1, 1), (0.5, 0.3, 0.1))), rnd.uniform(0, 0.09)); ctx.fill_preserve()
            ctx.set_source_rgba(0.2, 0.14, 0.1, 0.55); ctx.set_line_width(lw); ctx.stroke()
            xx += bw
        y -= bh; r += 1
    ctx.restore()
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()

def logs(ctx, x0, x1, y, r=30):
    n = int((x1 - x0)/(2*r))
    for i in range(n):
        cx = x0 + r + i*2*r
        ctx.new_sub_path(); ctx.arc(cx, y + r, r - 1, 0, 6.3); fill_ink(ctx, hexc('#9a6b3e'), 4)
        for q in (0.62, 0.3): ctx.new_sub_path(); ctx.arc(cx, y + r, r*q, 0, 6.3); ctx.set_source_rgba(*hexc(WOOD2), 0.8); ctx.set_line_width(2.5); ctx.stroke()

# ---------------------------------------------------------------- people with features (walker = dark hair and moustache, fox = the engineer: top hat, glasses, white beard)
def features(ctx, who, look=0.0, ink=PLUM, hair=None):
    """drawn in head units (hh = 1) around the head centre"""
    lx = look*1.06*0.08
    if who == 'walker':
        c = hair or '#3a2a22'
        ctx.move_to(-0.55, -0.12); ctx.curve_to(-0.62, -0.66, 0.62, -0.66, 0.55, -0.12); ctx.curve_to(0.45, -0.34, 0.1, -0.36, -0.1, -0.32); ctx.curve_to(-0.3, -0.3, -0.48, -0.26, -0.55, -0.12); ctx.close_path()
        fill_ink(ctx, hexc(c), 0.045, ink)
        ctx.set_source_rgb(*hexc(c))
        for sd in (-1, 1):
            ctx.move_to(lx, 0.07); ctx.curve_to(lx + sd*0.1, 0.03, lx + sd*0.2, 0.07, lx + sd*0.24, 0.15); ctx.curve_to(lx + sd*0.15, 0.17, lx + sd*0.06, 0.15, lx, 0.13); ctx.close_path(); ctx.fill()
    elif who in ('fox', 'king'):
        c = hair or ('#f2f0ea' if who == 'fox' else '#7a4f30')
        ctx.move_to(-0.43, 0.1); ctx.curve_to(-0.3, 0.16, -0.16, 0.1, lx, 0.1); ctx.curve_to(0.16, 0.1, 0.3, 0.16, 0.43, 0.1)
        ctx.curve_to(0.42, 0.5, 0.2, 0.68, 0, 0.68); ctx.curve_to(-0.2, 0.68, -0.42, 0.5, -0.43, 0.1); ctx.close_path(); fill_ink(ctx, hexc(c), 0.045, ink)
        ctx.set_source_rgb(*ink); ctx.set_line_width(0.045); ctx.move_to(lx - 0.09, 0.27); ctx.line_to(lx + 0.09, 0.27); ctx.stroke()
        if who == 'fox':
            ctx.set_line_width(0.04)
            for sd in (-1, 1): ctx.new_sub_path(); ctx.arc(lx + sd*0.14, -0.02, 0.125, 0, 6.3); ctx.stroke()
        else:
            ctx.move_to(-0.42, -0.36); ctx.line_to(-0.48, -0.78)
            for k in range(1, 5): ctx.line_to(-0.48 + k*0.24 - 0.12, -0.58); ctx.line_to(-0.48 + k*0.24, -0.78 - (0.08 if k == 2 else 0))
            ctx.line_to(0.42, -0.36); ctx.close_path(); fill_ink(ctx, hexc('#e8b83a'), 0.045, ink)

def folk(ctx, x, gy, ht, who, coat, face='neutral', look=0.0, **kw):
    shadow(ctx, x, gy, ht*0.15)
    person(ctx, x, gy, ht, coat, 'top' if who == 'fox' else None, face, look=look, **kw)
    hh = ht/3.5
    ctx.save(); ctx.translate(x, gy); ctx.rotate(kw.get('lean', 0.0)); ctx.translate(0, -2.98*hh); ctx.scale(hh, hh)
    features(ctx, who, look); ctx.restore()

def fox(ctx, x, gy, ht, face='neutral', **kw): folk(ctx, x, gy, ht, 'fox', '#4b3f5a', face, **kw)
def labourer(ctx, x, gy, ht, face='neutral', coat='#7a5a44', **kw):
    shadow(ctx, x, gy, ht*0.15); person(ctx, x, gy, ht, coat, 'cap', face, **kw)

# ---------------------------------------------------------------- hero 2: the diver
PAL = dict(suit=CANVAS, copper=COPPER, skin='#f3e3cf', lead=LEAD, boot='#5a4a3e', ink=PLUM, hair=None, glass='#dfe9ea')
BRONZE = dict(suit='#6f7f5e', copper='#7d8d6a', skin='#8a9a76', lead='#55654a', boot='#4d5c43', ink=(0.12, 0.15, 0.11), hair='#41503a', glass='#4d5c43')

def bean(ctx, pal, face, look, who):
    """bare head, unit size, centred on the head centre"""
    ink = pal['ink']; hw = 1.06; lx = look*hw*0.08
    ctx.move_to(0, -0.52); ctx.curve_to(hw*0.62, -0.52, hw*0.55, 0.2, hw*0.32, 0.42); ctx.curve_to(hw*0.12, 0.52, -hw*0.12, 0.52, -hw*0.32, 0.42)
    ctx.curve_to(-hw*0.55, 0.2, -hw*0.62, -0.52, 0, -0.52); ctx.close_path(); fill_ink(ctx, hexc(pal['skin']), 0.06, ink)
    facebits(ctx, ink, face, lx)
    if who: features(ctx, who, look, ink, pal['hair'])

def facebits(ctx, ink, face, lx):
    ctx.set_source_rgb(*ink); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for sd in (-1, 1):
        if face == 'closed':
            ctx.set_line_width(0.05); ctx.new_sub_path(); ctx.arc(lx + sd*0.14, -0.05, 0.07, 0.3, math.pi - 0.3); ctx.stroke()
        else: ctx.new_sub_path(); ctx.arc(lx + sd*0.14, -0.02, 0.065, 0, 6.3); ctx.fill()
    ctx.set_line_width(0.045)
    if face in ('smile', 'closed'): ctx.new_sub_path(); ctx.arc(lx, 0.17, 0.12, 0.2, math.pi - 0.2); ctx.stroke()
    elif face == 'strain':
        ctx.move_to(lx - 0.1, 0.27); ctx.line_to(lx - 0.03, 0.23); ctx.line_to(lx + 0.03, 0.28); ctx.line_to(lx + 0.1, 0.24); ctx.stroke()
        for sd in (-1, 1): ctx.move_to(lx + sd*0.23, -0.2); ctx.line_to(lx + sd*0.08, -0.13); ctx.stroke()
    else: ctx.move_to(lx - 0.08, 0.26); ctx.line_to(lx + 0.08, 0.26); ctx.stroke()

def helmet(ctx, x, y, R, pal=PAL, face='neutral', look=0.0, empty=False, who='walker'):
    """copper diving helmet, centre (x, y), radius R"""
    ink = pal['ink']
    ctx.save(); ctx.translate(x, y); ctx.scale(R, R)
    rrect(ctx, -0.62, 0.72, 1.24, 0.3, 0.1); fill_ink(ctx, hexc(pal['copper']), 0.06, ink)
    ctx.rectangle(-0.13, -1.12, 0.26, 0.2); fill_ink(ctx, hexc(pal['copper']), 0.05, ink)
    ctx.new_sub_path(); ctx.arc(0, 0, 0.98, 0, 6.3)
    g = cairo.RadialGradient(-0.35, -0.4, 0.1, 0, 0, 1.05); c = hexc(pal['copper'])
    g.add_color_stop_rgb(0, *mixc(c, (1, 0.95, 0.8), 0.45)); g.add_color_stop_rgb(0.5, *c); g.add_color_stop_rgb(1, *mixc(c, (0.2, 0.1, 0.2), 0.4))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*ink); ctx.set_line_width(0.07); ctx.stroke()
    for sd in (-1, 1): ell(ctx, sd*0.86, -0.02, 0.13, 0.26); fill_ink(ctx, hexc(pal['glass']), 0.06, ink)
    ctx.new_sub_path(); ctx.arc(0, 0.02, 0.7, 0, 6.3); fill_ink(ctx, mixc(hexc(pal['copper']), (0.25, 0.12, 0.1), 0.3), 0.06, ink)
    ctx.set_source_rgb(*ink)
    for k in range(8): a = k*math.pi/4 + 0.39; ctx.new_sub_path(); ctx.arc(0.635*math.cos(a), 0.02 + 0.635*math.sin(a), 0.035, 0, 6.3); ctx.fill()
    ctx.save(); ctx.new_path(); ctx.arc(0, 0.02, 0.56, 0, 6.3); ctx.clip()
    ctx.set_source_rgb(*(hexc('#27343a') if empty else hexc(pal['skin']))); ctx.paint()
    if not empty:
        ctx.save(); ctx.translate(0, 0.04); ctx.scale(1.15, 1.15); facebits(ctx, ink, face, look*0.08)
        ctx.set_source_rgb(*hexc(pal['hair'] or '#3a2a22')); lx = look*0.08
        for sd in (-1, 1):
            ctx.move_to(lx, 0.07); ctx.curve_to(lx + sd*0.1, 0.03, lx + sd*0.2, 0.07, lx + sd*0.24, 0.15); ctx.curve_to(lx + sd*0.15, 0.17, lx + sd*0.06, 0.15, lx, 0.13); ctx.close_path(); ctx.fill()
        ctx.move_to(-0.6, -0.28); ctx.curve_to(-0.3, -0.4, 0.3, -0.4, 0.6, -0.28); ctx.line_to(0.6, -0.8); ctx.line_to(-0.6, -0.8); ctx.close_path(); ctx.fill()
        ctx.restore()
    ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(0.09); ctx.new_path(); ctx.arc(0, 0.02, 0.43, math.pi*1.05, math.pi*1.35); ctx.stroke()
    ctx.restore()
    ctx.new_sub_path(); ctx.arc(0, 0.02, 0.56, 0, 6.3); ctx.set_source_rgb(*ink); ctx.set_line_width(0.06); ctx.stroke()
    ctx.restore()

def ik(sx, sy, hx, hy, L, side):
    dx, dy = hx - sx, hy - sy; d = math.hypot(dx, dy)
    if d >= 2*L*0.999: return (sx + hx)/2, (sy + hy)/2
    h = math.sqrt(L*L - d*d/4); nx, ny = -dy/d, dx/d
    a = ((sx + hx)/2 + nx*h, (sy + hy)/2 + ny*h); b = ((sx + hx)/2 - nx*h, (sy + hy)/2 - ny*h)
    return a if (a[0] - b[0])*side > 0 else b

def diver(ctx, x, gy, ht, lh=(-1.0, -1.35), rh=(1.0, -1.35), face='neutral', look=0.0, helm=True, who='walker', pal=PAL,
          sit=False, hose=None, step=None, hat=None, carry=None, arm=0.64):
    """hands lh / rh in head units relative to the point between the boots (y up is negative). hose = (x, y) world point."""
    hh = ht/3.7; ink = pal['ink']
    ctx.save()
    if hose:
        x0, y0 = x + 0.45*hh, gy - 3.25*hh; x1, y1 = hose
        for lw, c in ((hh*0.15, ink), (hh*0.085, hexc('#a65b3c'))):
            ctx.move_to(x0, y0); ctx.curve_to(x0 + hh*0.7, y0 - hh*0.5, x1, lerp(y0, y1, 0.1), x1, lerp(y0, y1, 0.45)); ctx.line_to(x1, y1)
            ctx.set_source_rgb(*c); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_BUTT); ctx.stroke()
    ctx.translate(x, gy); ctx.scale(hh, hh); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    dy = 0.35 if sit else 0.0          # sitting lowers the body
    suit = hexc(pal['suit'])
    def tube(pts, w):
        for lw, c in ((w + 0.1, ink), (w, suit)):
            ctx.move_to(*pts[0])
            for p in pts[1:]: ctx.line_to(*p)
            ctx.set_source_rgb(*c); ctx.set_line_width(lw); ctx.stroke()
    for sd in (-1, 1):
        lift = 0.0
        if step is not None: lift = max(0, math.sin(step + (0 if sd > 0 else math.pi)))*0.16
        fx = sd*(0.5 if sit else 0.36)
        if sit: tube([(sd*0.28, -0.98), (sd*0.52, -0.86), (fx, -0.2)], 0.34)
        else: tube([(sd*0.26, -1.35), (sd*0.34, -0.75 - lift*0.5), (fx, -0.2 - lift)], 0.34)
        rrect(ctx, fx - 0.28, -0.24 - lift, 0.56, 0.24, 0.09); fill_ink(ctx, hexc(pal['boot']), 0.05, ink)
        rrect(ctx, fx - 0.2, -0.17 - lift, 0.4, 0.1, 0.04); ctx.set_source_rgb(*hexc(pal['lead'])); ctx.fill()
    # torso
    ctx.save(); ctx.translate(0, dy)
    ctx.move_to(-0.5, -2.5); ctx.curve_to(-0.72, -2.1, -0.7, -1.5, -0.56, -1.2); ctx.line_to(0.56, -1.2); ctx.curve_to(0.7, -1.5, 0.72, -2.1, 0.5, -2.5); ctx.close_path(); fill_ink(ctx, suit, 0.06, ink)
    ctx.set_source_rgba(*ink, 0.25); ctx.set_line_width(0.035)
    for k in (-0.35, 0.35): ctx.move_to(k, -1.75); ctx.curve_to(k*1.2, -1.65, k*1.2, -1.55, k*0.9, -1.45); ctx.stroke()
    ctx.rectangle(-0.62, -1.42, 1.24, 0.13); fill_ink(ctx, hexc(pal['boot']), 0.04, ink)
    rrect(ctx, -0.24, -2.12, 0.48, 0.48, 0.1); fill_ink(ctx, hexc(pal['lead']), 0.05, ink)
    ctx.restore()
    # arms, elbows always bend outwards
    for sd, (hx, hy) in ((-1, lh), (1, rh)):
        sx, sy = sd*0.55, -2.22 + dy
        d = math.hypot(hx - sx, hy - sy); m = 2*arm - 0.04
        if d > m: hx, hy = sx + (hx - sx)*m/d, sy + (hy - sy)*m/d
        ex, ey = ik(sx, sy, hx, hy, arm, sd)
        tube([(sx, sy), (ex, ey), (hx, hy)], 0.27)
        a = math.atan2(hy - ey, hx - ex); qx, qy = hx + 0.12*math.cos(a), hy + 0.12*math.sin(a)
        ctx.new_sub_path(); ctx.arc(qx, qy, 0.135, 0, 6.3); fill_ink(ctx, hexc(pal['skin']), 0.05, ink)
        if carry and sd == 1:
            ctx.save(); ctx.translate(qx, qy); carry(ctx); ctx.restore()
    # collar + head
    ell(ctx, 0, -2.42 + dy, 0.66, 0.24); fill_ink(ctx, hexc(pal['copper']), 0.06, ink)
    ctx.set_source_rgb(*ink)
    for k in range(5): ctx.new_sub_path(); ctx.arc(-0.44 + k*0.22, -2.32 + dy + (0.06 if 0 < k < 4 else 0), 0.03, 0, 6.3); ctx.fill()
    if helm: helmet(ctx, 0, -2.98 + dy, 0.68, pal, face, look)
    else:
        ctx.save(); ctx.translate(0, -2.9 + dy); bean(ctx, pal, face, look, who)
        if hat == 'top':
            hc = hexc('#1f1d22') if pal is PAL else hexc(pal['hair'])
            ctx.rectangle(-0.62, -0.48, 1.24, 0.1); fill_ink(ctx, hc, 0.06, ink); ctx.rectangle(-0.38, -1.1, 0.76, 0.64); fill_ink(ctx, hc, 0.06, ink)
        ctx.restore()
    ctx.restore()

def bubbles(ctx, x, y, t, n=10, spread=40, rise=400, seed=1, a=0.8):
    rnd = random.Random(seed)
    for k in range(n):
        ph = (t*0.7 + rnd.random()) % 1
        px = x + rnd.uniform(-spread, spread) + 12*math.sin(t*4 + k); py = y - ph*rise; f = a*min(1, (1 - ph)*3)*min(1, ph*6)
        ctx.new_path(); ctx.arc(px, py, 6 + rnd.random()*10, 0, 6.3); ctx.set_source_rgba(0.9, 0.97, 1, 0.55*f); ctx.fill_preserve()
        ctx.set_source_rgba(*INK, 0.6*f); ctx.set_line_width(2.5); ctx.stroke()

def bag(ctx, x, y, w=130, h=58, ang=0.0):
    """concrete bag, centre bottom at (x, y)"""
    ctx.save(); ctx.translate(x, y - h/2); ctx.rotate(ang)
    ctx.move_to(-w/2, -h*0.3); ctx.curve_to(-w*0.3, -h*0.62, w*0.3, -h*0.62, w/2, -h*0.3); ctx.curve_to(w*0.56, 0, w*0.56, h*0.2, w/2, h*0.4)
    ctx.curve_to(w*0.3, h*0.52, -w*0.3, h*0.52, -w/2, h*0.4); ctx.curve_to(-w*0.56, h*0.2, -w*0.56, 0, -w/2, -h*0.3); ctx.close_path(); fill_ink(ctx, hexc('#c4b495'), 4.5)
    ctx.set_source_rgba(0.2, 0.14, 0.1, 0.35); ctx.set_line_width(3); ctx.move_to(-w*0.3, -h*0.1); ctx.line_to(w*0.2, -h*0.06); ctx.move_to(-w*0.1, h*0.18); ctx.line_to(w*0.32, h*0.16); ctx.stroke()
    ctx.restore()

# ---------------------------------------------------------------- hero 3: the cut-away pit under the church wall
GY, FND, LOG, RAFT, BOT = 700, 850, 850, 914, 1560     # ground, foundation bottom, log raft top/bottom, gravel
PX0, PX1, PXU = 330, 640, 960                          # shaft left, shaft right, undercut right end
def pit_path(ctx):
    ctx.move_to(PX0, GY); ctx.line_to(PX1, GY); ctx.line_to(PX1, RAFT); ctx.line_to(PXU, RAFT); ctx.line_to(PXU, BOT); ctx.line_to(PX0, BOT); ctx.close_path()

def earth(ctx, gy=GY, bot=BOT, specks=True):
    ctx.rectangle(-3000, gy, 9000, 5000); fill_ink(ctx, hexc(SOIL), 5)
    g = cairo.LinearGradient(0, gy + 110, 0, bot); g.add_color_stop_rgb(0, *hexc('#5f4630')); g.add_color_stop_rgb(1, *hexc(PEAT2))
    ctx.rectangle(-3000, gy + 110, 9000, bot - gy - 110); ctx.set_source(g); ctx.fill()
    ctx.move_to(-3000, gy + 110)
    for i in range(0, 8001, 50): ctx.line_to(-3000 + i, gy + 110 + 10*math.sin(i*0.02))
    ctx.set_source_rgba(0, 0, 0, 0.35); ctx.set_line_width(4); ctx.stroke()
    rnd = random.Random(8)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(90):                                  # wet streaks and roots in the peat
        xx = rnd.uniform(-500, 1600); yy = rnd.uniform(gy + 150, bot - 30)
        ctx.set_source_rgba(*(hexc('#7fa3a0') if k % 3 == 0 else hexc('#241810')), 0.4); ctx.set_line_width(5); ctx.move_to(xx, yy); ctx.line_to(xx + rnd.uniform(20, 60), yy + rnd.uniform(-4, 4)); ctx.stroke()
    # gravel bed
    ctx.rectangle(-3000, bot, 9000, 4000); fill_ink(ctx, hexc(GRAVEL), 5)
    for k in range(260):
        xx = rnd.uniform(-500, 1600); yy = bot + 14 + rnd.random()*600
        ell(ctx, xx, yy, rnd.uniform(9, 22), rnd.uniform(7, 14)); ctx.set_source_rgb(*hexc(rnd.choice(('#c2b294', '#8a7a62', '#b5a68c', '#7c6f5c')))); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(2); ctx.stroke()
    # turf
    ctx.rectangle(-3000, gy - 10, 9000, 26); fill_ink(ctx, hexc(TURF), 4)

def wallside(ctx, tilt=0.0, crack=0.0):
    """the church wall above the pit, its foundation and the raft of logs"""
    ctx.save(); ctx.translate(PX1, LOG); ctx.rotate(tilt); ctx.translate(-PX1, -LOG)
    masonry(ctx, PX1 + 50, -900, 2600, GY, 120, 62, STONE, 3)
    for k in range(2):
        wx = 890 + k*420
        lancet(ctx, wx, 520, 190, 520, GLASS, 6, True)
    ctx.rectangle(PX1 + 10, -900, 70, 900 + GY); fill_ink(ctx, hexc(STONE2), 5)     # buttress
    ctx.rectangle(PX1 - 4, 560, 98, GY - 560); fill_ink(ctx, hexc(STONE2), 5)
    masonry(ctx, PX1, GY, 2600, FND, 100, 50, STONE2, 5)
    if crack > 0:
        crack_line(ctx, [(765, -80), (742, 60), (776, 170), (738, 300), (770, 420), (744, 560), (772, 690), (752, 845)], 34*crack)
    logs(ctx, PX1, 2600, LOG, 32)
    ctx.restore()

def pit_back(ctx):
    pit_path(ctx); g = cairo.LinearGradient(0, GY, 0, BOT); g.add_color_stop_rgb(0, *hexc('#a07c58')); g.add_color_stop_rgb(1, *hexc('#7a5c40'))
    ctx.set_source(g); ctx.fill()
    ctx.save(); pit_path(ctx); ctx.clip(); ctx.set_source_rgba(0, 0, 0, 0.22); ctx.set_line_width(5)
    for k in range(9): ctx.move_to(PX0, GY + 60 + k*100); ctx.line_to(PXU, GY + 60 + k*100); ctx.stroke()
    ctx.restore()

def pit_edge(ctx):
    pit_path(ctx); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    pit_boards(ctx)

def pit_boards(ctx):
    for px in (PX0 - 16, PX1 - 8):                      # shoring boards
        ctx.rectangle(px, GY - 34, 24, (RAFT if px > 400 else BOT) - GY + 34 - (70 if px > 400 else 4)); fill_ink(ctx, hexc(WOOD), 4)

def pit_water(ctx, level, t, a=0.62):
    if level >= BOT: return
    ctx.save(); pit_path(ctx); ctx.clip()
    ctx.move_to(PX0 - 20, level)
    for i in range(0, 700, 20): ctx.line_to(PX0 - 20 + i, level + 5*math.sin(i*0.03 + t*3))
    ctx.line_to(PXU + 40, BOT + 20); ctx.line_to(PX0 - 20, BOT + 20); ctx.close_path()
    g = cairo.LinearGradient(0, GY, 0, BOT); g.add_color_stop_rgba(0, *hexc('#6f9c96'), a); g.add_color_stop_rgba(1, *hexc('#2f4f4d'), a)
    ctx.set_source(g); ctx.fill()
    ctx.move_to(PX0 - 20, level)
    for i in range(0, 700, 20): ctx.line_to(PX0 - 20 + i, level + 5*math.sin(i*0.03 + t*3))
    ctx.set_source_rgba(0.85, 0.97, 0.95, 0.85); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()

def steam_pump(ctx, x, gy, t, on=1.0, s=1.0):
    """little vertical-boiler steam pump"""
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    for k in range(6):
        ph = (t*0.8 + k/6) % 1; rr = 18 + ph*62
        g = cairo.RadialGradient(-45 - ph*60, -370 - ph*260, 0, -45 - ph*60, -370 - ph*260, rr); c = (0.93, 0.93, 0.95)
        g.add_color_stop_rgba(0, *c, 0.85*on*(1 - ph)); g.add_color_stop_rgba(0.6, *c, 0.6*on*(1 - ph)); g.add_color_stop_rgba(1, *c, 0)
        ctx.set_source(g); ctx.arc(-45 - ph*60, -370 - ph*260, rr, 0, 6.3); ctx.fill()
    ctx.rectangle(-58, -360, 26, 110); fill_ink(ctx, hexc(DARK), 4)
    ctx.rectangle(-66, -370, 42, 16); fill_ink(ctx, hexc(DARK), 4)
    rrect(ctx, -105, -270, 120, 240, 26); fill_ink(ctx, hexc('#3d6b52'), 5)
    for yy in (-215, -90): ctx.rectangle(-107, yy, 124, 14); fill_ink(ctx, hexc('#c9a24a'), 3)
    rrect(ctx, -75, -185, 60, 60, 8); fill_ink(ctx, hexc('#ff9a3c'), 4)
    a = t*9*on; wx, wy = 70, -110
    ctx.new_sub_path(); ctx.arc(wx, wy, 72, 0, 6.3); ctx.set_source_rgb(*INK); ctx.set_line_width(20); ctx.stroke_preserve(); ctx.set_source_rgb(*hexc('#a8473a')); ctx.set_line_width(11); ctx.stroke()
    ctx.set_source_rgb(*INK); ctx.set_line_width(7)
    for k in range(5): ctx.move_to(wx, wy); ctx.line_to(wx + 66*math.cos(a + k*1.2566), wy + 66*math.sin(a + k*1.2566)); ctx.stroke()
    ctx.move_to(-20, -60); ctx.line_to(wx + 34*math.cos(a), wy + 34*math.sin(a)); ctx.set_line_width(12); ctx.stroke()
    ctx.new_sub_path(); ctx.arc(wx, wy, 13, 0, 6.3); fill_ink(ctx, hexc('#c9a24a'), 3)
    ctx.rectangle(-125, -34, 240, 22); fill_ink(ctx, hexc(WOOD2), 4)
    for xx in (-85, 75): ctx.new_sub_path(); ctx.arc(xx, -10, 20, 0, 6.3); fill_ink(ctx, hexc(DARK), 4)
    ctx.restore()

def pipe(ctx, pts, w=26, col='#5c6068'):
    ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.set_line_cap(cairo.LINE_CAP_BUTT)
    for lw, c in ((w + 9, INK), (w, hexc(col))):
        ctx.move_to(*pts[0])
        for p in pts[1:]: ctx.line_to(*p)
        ctx.set_source_rgb(*c); ctx.set_line_width(lw); ctx.stroke()

def owl(ctx, x, y, s=1.0, look=0.0, blink=False, hop=0.0):
    ctx.save(); ctx.translate(x, y - hop); ctx.scale(s, s)
    ell(ctx, 0, -46, 36, 48); fill_ink(ctx, hexc('#9a6f44'), 4.5)
    ell(ctx, 0, -32, 22, 30); ctx.set_source_rgb(*hexc('#e2c79a')); ctx.fill()
    ctx.set_source_rgb(*hexc('#9a6f44'))
    for sd in (-1, 1): ctx.move_to(sd*30, -84); ctx.line_to(sd*34, -110); ctx.line_to(sd*10, -94); ctx.close_path(); fill_ink(ctx, hexc('#9a6f44'), 4)
    for sd in (-1, 1):
        ctx.new_sub_path(); ctx.arc(sd*15, -68, 15, 0, 6.3); fill_ink(ctx, hexc('#fff3d0') if not blink else hexc('#b98a5c'), 3.5)
        if not blink: ctx.new_sub_path(); ctx.arc(sd*15 + look*5, -68, 7, 0, 6.3); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(-6, -58); ctx.line_to(6, -58); ctx.line_to(0, -46); ctx.close_path(); fill_ink(ctx, hexc('#e8a33a'), 2.5)
    ctx.restore()

# ================================================================ shots
# 0: one man holding the cathedral up, underwater
def s_hook(ctx, t, lt):
    cam = (1.0 + lt*0.018, 0, 120); gy = 800
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 90, 230, 1.1), cloud(ctx, 740, 330, 0.9)))
    layer(ctx, cam, 0.45, lambda: hills(ctx, 780))
    def mid():
        jig = 3*math.sin(t*13)
        earth(ctx, gy, 1560)
        # flooded chamber
        rrect(ctx, 170, 880, 740, 690, 30); g = cairo.LinearGradient(0, 880, 0, 1560); g.add_color_stop_rgb(0, *hexc('#6f9c96')); g.add_color_stop_rgb(1, *hexc('#274341'))
        ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
        ctx.save(); rrect(ctx, 170, 880, 740, 690, 30); ctx.clip()
        for k in range(4):                            # soft light shafts
            xx = 250 + k*180 + 20*math.sin(t + k); ctx.move_to(xx, 860); ctx.line_to(xx + 70, 860); ctx.line_to(xx - 10, 1580); ctx.line_to(xx - 130, 1580); ctx.close_path(); ctx.set_source_rgba(0.9, 1, 0.95, 0.08); ctx.fill()
        rnd = random.Random(6)
        for k in range(40):
            ctx.new_path(); ctx.arc(170 + (rnd.random()*740 + t*12) % 740, 890 + rnd.random()*660, 2 + rnd.random()*4, 0, 6.3); ctx.set_source_rgba(0.2, 0.15, 0.08, 0.35); ctx.fill()
        ctx.rectangle(100, 1530, 900, 100); ctx.set_source_rgb(*hexc('#7d705b')); ctx.fill()
        ctx.restore()
        ctx.save(); ctx.translate(0, jig)
        masonry(ctx, 70, gy, 1010, 880, 94, 40, STONE2, 5)
        cathedral(ctx, 538, gy, 1.0)
        ctx.restore()
        shadow(ctx, 540, 1540, 170)
        diver(ctx, 540, 1540, 625, (-0.92, (916 + jig - 1540)/169), (0.92, (916 + jig - 1540)/169), 'strain', hose=(845, 890), arm=0.8)
        bubbles(ctx, 420, 1080, t, 7, 24, 180, 3)
    layer(ctx, cam, 1.0, mid)

# 1: the cathedral in its glory
def s_setting(ctx, t, lt):
    cam = (1.0 + lt*0.016, 0, 60); gy = 1180
    layer(ctx, cam, 0.2, lambda: (sky_gold(ctx), cloud(ctx, 120 + t*6, 300, 1.3, (1, 0.95, 0.85)), cloud(ctx, 700 + t*5, 480, 1.0, (1, 0.95, 0.85))))
    layer(ctx, cam, 0.45, lambda: hills(ctx, 1150))
    def mid():
        lawn(ctx, gy)
        cathedral(ctx, 538, gy + 6, 0.99)
        # path to the door
        ctx.move_to(615, gy + 8); ctx.line_to(675, gy + 8); ctx.line_to(820, 2400); ctx.line_to(420, 2400); ctx.close_path(); fill_ink(ctx, hexc('#d6c6a0'), 4)
        shadow(ctx, 220, 1660, 60); person(ctx, 220, 1660, 360, '#5c7fa3', 'bonnet', 'smile', arms=(-0.2, 0.3), look=1)
        fox(ctx, 620, 1740, 400, 'smile', arms=(-0.2, 2.1 + 0.08*math.sin(t*3)), look=0)
        shadow(ctx, 890, 1650, 60); person(ctx, 890, 1650, 340, '#a65b3c', 'cap', 'smile', look=-1)
        for k in range(3):
            bx = 260 + k*120 + t*22; by = 560 + 40*math.sin(t*1.4 + k*2) + k*25
            f = 12*math.sin(t*9 + k); ctx.move_to(bx - 24, by - f); ctx.curve_to(bx - 10, by - 10, bx - 4, by - 4, bx, by); ctx.curve_to(bx + 4, by - 4, bx + 10, by - 10, bx + 24, by - f)
            ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

# 2: ...on a swamp
def reed(ctx, x, y, h, sw):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for lw, c in ((12, INK), (6, hexc('#5f7a35'))):
        ctx.move_to(x, y); ctx.curve_to(x, y - h*0.5, x + sw*0.5, y - h*0.8, x + sw, y - h); ctx.set_source_rgb(*c); ctx.set_line_width(lw); ctx.stroke()
    ctx.save(); ctx.translate(x + sw, y - h); ctx.rotate(0.1); rrect(ctx, -10, -56, 20, 62, 10); fill_ink(ctx, hexc('#7a4a2c'), 3.5); ctx.restore()

def frog(ctx, x, y, s=1.0, puff=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for sd in (-1, 1): ell(ctx, sd*52, -16, 34, 18); fill_ink(ctx, hexc('#5f8a3a'), 4)
    ell(ctx, 0, -38, 62, 42); fill_ink(ctx, hexc('#79a84a'), 4.5)
    ell(ctx, 0, -24, 34 + 10*puff, 20 + 10*puff); ctx.set_source_rgb(*hexc('#d8e6a0')); ctx.fill()
    for sd in (-1, 1):
        ctx.new_sub_path(); ctx.arc(sd*30, -78, 19, 0, 6.3); fill_ink(ctx, hexc('#79a84a'), 4); ctx.new_sub_path(); ctx.arc(sd*30, -80, 8, 0, 6.3); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(-32, -48); ctx.curve_to(-12, -36, 12, -36, 32, -48); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

_t_swamp = char_t(2, "swamp") + 0.1
def s_swamp(ctx, t, lt):
    cam = (1.02 + lt*0.03, 0, 60); gy = 1120
    u = sstep((t - _t_swamp)/0.25)
    layer(ctx, cam, 0.2, lambda: (sky_grey(ctx), cloud(ctx, 120, 330, 1.3, (0.9, 0.92, 0.95)), cloud(ctx, 680, 480, 1.1, (0.9, 0.92, 0.95))))
    layer(ctx, cam, 0.45, lambda: hills(ctx, 1080, 3, '#84996a'))
    def mid():
        lawn(ctx, gy, '#76884a')
        cathedral(ctx, 538, gy + 46 + 34*u, 1.0, tilt=0.02*u)
        # marsh water in front, hiding the bottom of the walls
        ctx.move_to(-3000, gy + 34)
        for i in range(0, 7001, 40): ctx.line_to(-3000 + i, gy + 34 + 7*math.sin(i*0.02 + t*2))
        ctx.line_to(4000, 4000); ctx.line_to(-3000, 4000); ctx.close_path()
        g = cairo.LinearGradient(0, gy, 0, gy + 800); g.add_color_stop_rgb(0, *hexc('#6f8f7c')); g.add_color_stop_rgb(1, *hexc('#34504a')); ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ctx.set_source_rgba(0.85, 0.95, 0.9, 0.4); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(14): xx = (k*173 + t*14) % 1300 - 100; yy = gy + 90 + (k*97 % 640); ctx.move_to(xx, yy); ctx.line_to(xx + 80, yy); ctx.stroke()
        for xx, yy, r in ((250, 1400, 100), (800, 1330, 80), (815, 1640, 130), (330, 1700, 90)):
            ell(ctx, xx, yy, r*1.2, r*0.36); fill_ink(ctx, hexc('#5f8a3a'), 4)
        for k, (xx, yy, h) in enumerate(((60, 1500, 330), (120, 1560, 390), (170, 1520, 300), (960, 1470, 330), (1015, 1530, 400))): reed(ctx, xx, yy, h, 14*math.sin(t*1.5 + k))
        frog(ctx, 815, 1640 - 40*abs(math.sin(clamp((lt - 0.9)/0.5)*math.pi)), 1.5, 0.5 + 0.5*math.sin(t*8))
        bubbles(ctx, 560, 1400, t, 6, 120, 120, 5)
    layer(ctx, cam, 1.0, mid)

# 3: raft of logs, then a cathedral on top
_t_land = char_t(3, "cathedral on top") + 0.1
def s_raft(ctx, t, lt):
    cam = (1.0 + lt*0.016, 0, 100); gy = 1120
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 90, 330, 1.2), cloud(ctx, 760, 220, 1.0)))
    layer(ctx, cam, 0.45, lambda: hills(ctx, 1060, 5))
    def mid():
        earth(ctx, gy, 1560)
        ctx.rectangle(100, gy - 14, 880, 92); ctx.set_source_rgb(*hexc('#5f4630')); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ctx.rectangle(95, gy - 22, 890, 16); ctx.set_source_rgb(*hexc('#8fb0a4')); ctx.fill()
        n = 13; r = 33
        sag = 10*sstep((t - _t_land)/0.2)
        for i in range(n):
            ti = 0.35 + i*0.15; u = clamp((lt - ti)/0.28)
            if u <= 0: continue
            cx = 111 + r + i*2*r; cy = lerp(300, gy + 42 + sag, u*u)
            ctx.new_sub_path(); ctx.arc(cx, cy, r - 1, 0, 6.3); fill_ink(ctx, hexc('#9a6b3e'), 4)
            for q in (0.62, 0.3): ctx.new_sub_path(); ctx.arc(cx, cy, r*q, 0, 6.3); ctx.set_source_rgba(*hexc(WOOD2), 0.8); ctx.set_line_width(2.5); ctx.stroke()
        v = clamp((t - _t_land + 0.4)/0.4)
        if v > 0: cathedral(ctx, 538, lerp(-60, gy + 8 + sag, v*v), 0.9)
        # splash
        w = t - _t_land
        if 0 < w < 0.7:
            for k in range(14):
                sd = -1 if k % 2 else 1; vx = sd*(120 + 37*(k % 5)); vy = -(380 + 60*(k % 4))
                px = 540 + sd*440 + vx*w; py = gy + vy*w + 900*w*w
                ctx.new_path(); ctx.arc(px, py, 9 + k % 4*3, 0, 6.3); ctx.set_source_rgba(*hexc('#8fb0a4'), 1 - w/0.7); ctx.fill()
    layer(ctx, cam, 1.0, mid)

# 4: leaning walls, owls in the cracks
def s_owls(ctx, t, lt):
    cam = (1.0 + lt*0.025, 0, -40)
    layer(ctx, cam, 0.2, lambda: (sky_grey(ctx), cloud(ctx, 60, 300, 1.2, (0.9, 0.92, 0.95))))
    layer(ctx, cam, 0.45, lambda: hills(ctx, 1500, 4, '#84996a'))
    def mid():
        lawn(ctx, 1560, '#7a8f4a')
        ctx.save(); ctx.translate(300, 1570); ctx.rotate(0.035 + 0.02*sstep(lt/3.5))
        ctx.translate(-300, -1570)
        masonry(ctx, 300, -900, 2400, 1580, 120, 64, STONE, 7)
        ctx.rectangle(270, -900, 95, 2480); fill_ink(ctx, hexc(STONE2), 5)
        lancet(ctx, 900, 1120, 230, 700, GLASS, 6)
        pts = [(560, -120), (520, 100), (590, 260), (510, 430), (600, 620), (520, 800), (590, 980), (530, 1180), (570, 1400), (545, 1560)]
        crack_line(ctx, pts, 150*(0.85 + 0.15*sstep(lt/3)))
        for k, (ox, oy, sc) in enumerate(((568, 330, 1.0), (552, 640, 1.25), (553, 945, 1.1), )):
            show = sstep((lt - (lt_of(4, "owls") - 0.5 + k*0.2))/0.25)
            if show > 0:
                ctx.save(); ctx.translate(ox, oy); ctx.scale(1, show); ctx.translate(-ox, -oy)
                owl(ctx, ox, oy, sc, math.sin(t*1.5 + k*2), (int(t*6) + k*5) % 13 == 0); ctx.restore()
        ctx.restore()
        fox(ctx, 165, 1760, 500, 'shock', arms=(0.1, 0.2), look=1)
    layer(ctx, cam, 1.0, mid)

# pit scenes share this frame
def pit_sky(ctx, cam, grey=True):
    layer(ctx, cam, 0.2, lambda: ((sky_grey if grey else sky_day)(ctx), cloud(ctx, 40, 180, 1.0, (0.93, 0.95, 0.97))))
    layer(ctx, cam, 0.45, lambda: hills(ctx, 690, 6, '#84996a' if grey else '#8fae6a'))

def shovel(ctx, ex, ey, hh):
    ctx.move_to(ex - hh*0.1, ey - hh*0.7); ctx.line_to(ex + hh*0.12, ey + hh*0.75); ctx.set_source_rgb(*INK); ctx.set_line_width(hh*0.13); ctx.stroke_preserve(); ctx.set_source_rgb(*hexc(WOOD)); ctx.set_line_width(hh*0.07); ctx.stroke()
    ctx.save(); ctx.translate(ex + hh*0.14, ey + hh*0.85); ctx.rotate(-0.15); rrect(ctx, -hh*0.16, -hh*0.1, hh*0.32, hh*0.36, hh*0.08); fill_ink(ctx, hexc('#8c9098'), 3); ctx.restore()

# 5: digging, and the hole fills
_t_fill = char_t(5, "Every hole")
def s_dig(ctx, t, lt):
    cam = (1.0 + lt*0.016, 20, 60)
    pit_sky(ctx, cam)
    def mid():
        u = sstep((t - _t_fill)/1.5); level = lerp(BOT, 1290, u)
        earth(ctx); pit_back(ctx); wallside(ctx)
        wet = u > 0.25
        w = sstep((u - 0.2)/0.3)
        labourer(ctx, 620, BOT - 4, 420, 'shock' if wet else 'strain', arms=(lerp(-0.2, -1.9, w), lerp(0.75 + 0.35*math.sin(t*7), 0.5, w)), prop=shovel)
        if not wet:
            for k in range(5):
                ph = (lt*1.2 + k*0.2) % 1; ctx.new_path(); ctx.arc(800 + ph*110, 1430 - 330*ph + 420*ph*ph, 12, 0, 6.3); fill_ink(ctx, hexc(PEAT), 3)
        pit_water(ctx, level, t, 0.6)
        # water jets bursting from the pit walls
        if 0 < u < 1:
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            for k, (jy, sd) in enumerate(((1010, 1), (1130, 1), (1070, -1))):
                x0 = PX0 + 8 if sd > 0 else PXU - 16
                ctx.move_to(x0, jy); ctx.curve_to(x0 + sd*70, jy, x0 + sd*100, jy + 60, x0 + sd*115, max(jy + 80, level)); ctx.set_source_rgba(*hexc('#a9d0c9'), 0.9); ctx.set_line_width(16 + 3*math.sin(t*20 + k)); ctx.stroke()
        pit_edge(ctx)
        fox(ctx, 160, GY + 6, 360, 'shock' if wet else 'neutral', arms=(0.12, 0.12), look=1)
    layer(ctx, cam, 1.0, mid)

PUMPX = 190
def pump_rig(ctx, t, level, on=1.0):
    pipe(ctx, [(PUMPX + 60, GY - 60), (PX0 + 70, GY - 60), (PX0 + 70, min(BOT - 20, level + 150))])
    steam_pump(ctx, PUMPX - 40, GY - 4, t, on, 0.95)

def spout(ctx, t, on=1.0):
    # discharge water to the left
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    pipe(ctx, [(PUMPX - 130, GY - 90), (PUMPX - 190, GY - 90)], 24)
    for k, c in enumerate((INK, hexc('#8fc0b8'))):
        ctx.move_to(0, GY - 90); ctx.curve_to(-40, GY - 92, -70, GY - 50, -80, GY); ctx.set_source_rgb(*c); ctx.set_line_width(26 - k*9 + 2*math.sin(t*25)); ctx.stroke()

# 6: the steam pump
def s_pump(ctx, t, lt):
    cam = (1.16 + lt*0.03, -160, -180)
    pit_sky(ctx, cam)
    def mid():
        level = 1290 + 60*lt
        earth(ctx); pit_back(ctx); wallside(ctx); pit_water(ctx, level, t, 0.7)
        pit_edge(ctx); pump_rig(ctx, t, level, 1.0)
    layer(ctx, cam, 1.0, mid)

# 7: but pumping drags the ground along
_t_give = char_t(7, "out from under")
def s_danger(ctx, t, lt):
    cam = (1.0 + lt*0.014, -14, 60)
    pit_sky(ctx, cam)
    def mid():
        g = sstep((t - _t_give)/1.3)
        level = lerp(1300, BOT - 30, sstep(lt/2.6))
        earth(ctx); pit_back(ctx)
        # silt streaming into the pit and up the pipe
        rnd = random.Random(9)
        for k in range(46):
            ph = (lt*0.55 + rnd.random()) % 1; y0 = rnd.uniform(980, 1480)
            xx = lerp(PXU + 10, PX0 + 72, ph); yy = lerp(y0, BOT - 45, ph**1.6)
            ctx.new_path(); ctx.arc(xx, yy, 7 + rnd.random()*9, 0, 6.3); fill_ink(ctx, hexc(rnd.choice(('#6b4e34', '#8b6440', '#5a4028'))), 2.5)
        pit_water(ctx, level, t, 0.6)
        pit_path(ctx); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
        if g > 0:                                      # the peat slumps away from under the raft
            ctx.move_to(PXU - 8, RAFT - 10); ctx.line_to(1700, RAFT - 10); ctx.line_to(1700, RAFT + 90*g); ctx.curve_to(1150, RAFT + 100*g, 1080, RAFT + 150*g, 1030, RAFT + 260*g)
            ctx.curve_to(1000, RAFT + 330*g, 975, RAFT + 400*g, PXU - 8, RAFT + 470*g); ctx.close_path(); ctx.set_source_rgb(*hexc('#7d5f43')); ctx.fill()
            ctx.move_to(1700, RAFT + 90*g); ctx.curve_to(1150, RAFT + 100*g, 1080, RAFT + 150*g, 1030, RAFT + 260*g); ctx.curve_to(1000, RAFT + 330*g, 975, RAFT + 400*g, PXU, RAFT + 470*g)
            ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
            for k in range(8):
                ph = (t*1.3 + k/8) % 1; ctx.new_path(); ctx.arc(970 + (k*41 % 95), RAFT + 20 + ph*210*g, 8 + k % 3*4, 0, 6.3); fill_ink(ctx, hexc('#6b4e34'), 2.5)
        wallside(ctx, 0.045*g, 0.15 + 0.85*g); pit_boards(ctx)
        pump_rig(ctx, t, min(level, BOT - 170), 1.0)
        if g > 0.3:
            for k in range(7):
                ph = (t*1.1 + k/7) % 1; ctx.save(); ctx.translate(700 + (k*67 % 330), 200 + ph*480); ctx.rotate(ph*4 + k); ctx.rectangle(-12, -9, 24, 18); fill_ink(ctx, hexc(STONE2), 3); ctx.restore()
    layer(ctx, cam, 1.0, mid)

# 8: enter the diver
def s_enter(ctx, t, lt):
    cam = (1.05 + lt*0.07, 0, -40); gy = 1600
    layer(ctx, cam, 0.2, lambda: (sky_gold(ctx), cloud(ctx, 100, 300, 1.2, (1, 0.95, 0.85))))
    layer(ctx, cam, 0.45, lambda: hills(ctx, 1290, 2, '#a3a85a'))
    def mid():
        lawn(ctx, gy - 250, '#8a9a4a')
        cathedral(ctx, 538, gy - 240, 1.02, crack=0.8)
        shadow(ctx, 540, gy + 60, 230)
        diver(ctx, 540, gy + 60, 1020, (-1.05, -1.3), (1.05, -1.3), 'smile', step=None)
    layer(ctx, cam, 1.0, mid)

# 9: down into the dark, working by touch
def s_descend(ctx, t, lt):
    td = lt_of(9, "into water") - 0.2; tm = lt_of(9, "so muddy")
    u = sstep(lt/td); dk = sstep((lt - td)/1.0)
    cam = (1.0 + lt*0.012 + 0.2*dk, 130*dk, 60 + 230*dk)
    pit_sky(ctx, cam)
    def mid():
        earth(ctx); pit_back(ctx); wallside(ctx, 0, 0.4)
        # ladder
        for xx in (430, 540): ctx.rectangle(xx - 8, GY - 130, 16, BOT - GY + 120); fill_ink(ctx, hexc(WOOD), 4)
        for k in range(13): ctx.rectangle(430, GY - 100 + k*74, 110, 11); fill_ink(ctx, hexc(WOOD), 3)
        fy = lerp(GY + 250, BOT - 4, u)
        x = lerp(490, 694, sstep((lt - td + 0.3)/0.8))
        feel = sstep((lt - tm + 0.5)/0.6)
        a = 0.16*math.sin(t*3.2); b = 0.16*math.sin(t*2.6 + 1)
        lh = (lerp(-0.85, -1.5, feel), lerp(-2.6 + 0.25*math.sin(t*6), -2.0 + a, feel)); rh = (lerp(0.85, 1.78, feel), lerp(-2.6 - 0.25*math.sin(t*6), -2.2 + 1.6*b, feel))
        diver(ctx, x, fy, 480, lh, rh, 'neutral', look=0.8*math.sin(t*1.6)*feel, hose=(600, GY - 60), step=t*6 if u < 1 else None)
        pit_water(ctx, GY + 60, t, 0.6)
        bubbles(ctx, x - 110, fy - 400, t, 8, 24, 260, 3, 0.9)
        # silt cloud and darkness
        if dk > 0:
            ctx.save(); pit_path(ctx); ctx.clip()
            rnd = random.Random(12)
            for k in range(60):
                xx = PX0 + (rnd.random()*640 + t*(14 + k % 5*6)) % 640; yy = GY + 100 + rnd.random()*860 + 14*math.sin(t + k)
                ctx.new_path(); ctx.arc(xx, yy, 4 + rnd.random()*8, 0, 6.3); ctx.set_source_rgba(0.45, 0.36, 0.22, 0.5*dk); ctx.fill()
            g = cairo.RadialGradient(x, fy - 300, 120, x, fy - 300, 430)
            g.add_color_stop_rgba(0, 0.06, 0.07, 0.05, 0.25*dk); g.add_color_stop_rgba(1, 0.04, 0.05, 0.04, 0.93*dk); ctx.set_source(g); ctx.paint()
            ctx.restore()
        pit_edge(ctx)
        fox(ctx, 136, GY + 6, 360, 'neutral', arms=(0.12, 0.12), look=1)
    layer(ctx, cam, 1.0, mid)

# 10: lunch with only the helmet off
def s_lunch(ctx, t, lt):
    cam = (1.0 + lt*0.018, 0, 80); gy = 1640
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 120 + t*5, 260, 1.3), cloud(ctx, 720 + t*5, 420, 1.0)))
    layer(ctx, cam, 0.45, lambda: hills(ctx, 1230, 2))
    def mid():
        lawn(ctx, gy - 380)
        cathedral(ctx, 538, gy - 370, 1.0, crack=0.8)
        # planks + crate seat
        for k in range(3): ctx.rectangle(-400, gy - 40 + k*52, 2000, 48); fill_ink(ctx, hexc('#b08a5a' if k % 2 else '#a37d4e'), 4)
        s = 730/3.7
        ctx.rectangle(450 - 190, gy - 0.98*s, 380, 0.98*s); fill_ink(ctx, hexc(WOOD), 5)
        ctx.set_source_rgba(0, 0, 0, 0.22); ctx.set_line_width(5); ctx.move_to(262, gy - 0.5*s); ctx.line_to(638, gy - 0.5*s); ctx.stroke()
        tp = lt_of(10, "lunch"); pf = 0.5 + 0.5*math.sin((lt - tp)*2.2)
        def tobacco(c):
            c.move_to(-0.36, -0.16); c.line_to(0.02, -0.02); c.set_source_rgb(*INK); c.set_line_width(0.08); c.stroke()
            rrect(c, 0.0, -0.2, 0.2, 0.24, 0.06); fill_ink(c, hexc('#6d3c2f'), 0.045)
        # right hand holds the pipe beside his mouth, left a sandwich on his knee side
        diver(ctx, 450, gy, 730, (-1.12, -1.3), (0.78, -2.42), 'closed' if math.sin(lt*1.7) > 0.2 else 'smile', look=0.4, helm=False, sit=True, carry=tobacco)
        hx, hy = 450 - 1.12*s, gy - 1.22*s
        ctx.save(); ctx.translate(hx - 34, hy - 30); ctx.rotate(-0.15)
        for yy, hgt, c in ((-40, 24, '#e8c88a'), (-18, 12, '#79a84a'), (-8, 12, '#f2d36b'), (2, 24, '#e8c88a')): rrect(ctx, -66, yy, 132, hgt, 9); fill_ink(ctx, hexc(c), 4)
        ctx.restore()
        ctx.new_path(); ctx.arc(hx, hy, 0.135*s, 0, 6.3); fill_ink(ctx, hexc('#f3e3cf'), 9, PLUM)
        # pipe smoke
        for k in range(6):
            ph = (t*0.4 + k/6) % 1; px = 450 + 0.98*s + 14 + 22*math.sin(ph*6 + k) + ph*50; py = gy - 2.66*s - ph*300; rr = 12 + ph*38
            g = cairo.RadialGradient(px, py, 0, px, py, rr); g.add_color_stop_rgba(0, 1, 1, 1, 0.75*(1 - ph)); g.add_color_stop_rgba(1, 1, 1, 1, 0); ctx.set_source(g); ctx.new_path(); ctx.arc(px, py, rr, 0, 6.3); ctx.fill()
        # helmet resting beside him
        ctx.rectangle(740, gy - 150, 240, 150); fill_ink(ctx, hexc('#9a7246'), 5); ctx.set_source_rgba(0, 0, 0, 0.22); ctx.set_line_width(5); ctx.move_to(742, gy - 75); ctx.line_to(978, gy - 75); ctx.stroke()
        helmet(ctx, 860, gy - 150 - 1.02*112, 112, empty=True)
        owl(ctx, 860, gy - 150 - 2.12*112 - 4, 0.95, -1, int(t*5) % 11 == 0)
    layer(ctx, cam, 1.0, mid)

# 11: 235 pits, seen from above
def s_pits(ctx, t, lt):
    cam = (1.0 + lt*0.025, 0, 0)
    P = []
    def edge(x0, y0, x1, y1, n):
        for i in range(n): P.append((lerp(x0, x1, (i + 0.5)/n), lerp(y0, y1, (i + 0.5)/n)))
    # footprint (top-down, west end at the bottom)
    OUT = [(400, 1640), (400, 980), (190, 980), (190, 780), (400, 780), (400, 400), (470, 300), (610, 300), (680, 400), (680, 780), (890, 780), (890, 980), (680, 980), (680, 1640)]
    def mid():
        ctx.rectangle(-3000, -3000, 9000, 9000); ctx.set_source_rgb(*hexc(GRASS)); ctx.fill()
        rnd = random.Random(3)
        for k in range(26): ctx.rectangle(-3000, -600 + k*130, 9000, 65); ctx.set_source_rgba(1, 1, 0.8, 0.07); ctx.fill()
        for (tx, ty, r) in ((90, 330, 80), (960, 420, 90), (100, 1290, 85), (985, 1330, 80), (150, 1700, 75), (930, 1730, 85), (200, 120, 70), (830, 130, 75)):
            ctx.new_path(); ctx.arc(tx + 10, ty + 14, r, 0, 6.3); ctx.set_source_rgba(0, 0, 0, 0.18); ctx.fill()
            for d in range(6): ctx.new_path(); ctx.arc(tx + r*0.45*math.cos(d*1.05), ty + r*0.45*math.sin(d*1.05), r*0.55, 0, 6.3); fill_ink(ctx, hexc('#4f7a3a'), 3)
            ctx.new_path(); ctx.arc(tx, ty, r*0.6, 0, 6.3); ctx.set_source_rgb(*hexc('#5f8a42')); ctx.fill()
        ctx.move_to(*OUT[0])
        for p in OUT[1:]: ctx.line_to(*p)
        ctx.close_path(); fill_ink(ctx, hexc(LEADR), 7)
        ctx.set_source_rgba(1, 1, 1, 0.2); ctx.move_to(400, 1640); ctx.line_to(400, 400); ctx.line_to(470, 300); ctx.line_to(540, 300); ctx.line_to(540, 1640); ctx.close_path(); ctx.fill()
        ctx.rectangle(190, 780, 700, 100); ctx.set_source_rgba(1, 1, 1, 0.14); ctx.fill()
        ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.move_to(540, 300); ctx.line_to(540, 1640); ctx.move_to(190, 880); ctx.line_to(890, 880); ctx.stroke()
        ctx.set_source_rgba(0, 0, 0, 0.14); ctx.set_line_width(3)
        for k in range(32): ctx.move_to(400, 420 + k*38); ctx.line_to(680, 420 + k*38); ctx.stroke()
        ctx.rectangle(455, 795, 170, 170); fill_ink(ctx, hexc(STONE), 6); ctx.rectangle(478, 818, 124, 124); fill_ink(ctx, hexc('#a3adbd'), 4)
        # pits all the way round: two rings = 235
        pts = OUT + [OUT[0]]; ring = []
        for off, cnt in ((30, 122), (62, 113)):
            segs = []
            cx0 = 540
            Q = []
            for (px, py) in OUT:
                ox = -off if px < 540 else off
                if py >= 1640: oy = off
                elif py <= 300: oy = -off
                elif py == 980: oy = off
                elif py == 780: oy = -off
                else: oy = -off*0.5
                Q.append((px + ox, py + oy))
            Q.append(Q[0]); L = [math.dist(Q[i], Q[i + 1]) for i in range(len(Q) - 1)]; tot = sum(L)
            for k in range(cnt):
                d = tot*k/cnt; i = 0
                while d > L[i]: d -= L[i]; i += 1
                ring.append((lerp(Q[i][0], Q[i + 1][0], d/L[i]), lerp(Q[i][1], Q[i + 1][1], d/L[i])))
        n = int(len(ring)*clamp((lt - 0.45)/1.7))
        for k in range(n):
            px, py = ring[k]; age = clamp((lt - 0.45 - k/len(ring)*1.7)/0.12); r = 10.5*(1 + 0.6*math.sin(math.pi*age)) if age < 1 else 10.5
            ctx.rectangle(px - r, py - r, 2*r, 2*r); fill_ink(ctx, hexc('#4a3524'), 3); ctx.rectangle(px - r*0.6, py - r*0.6, r*1.2, r*1.2); ctx.set_source_rgb(*hexc('#8fc0d8')); ctx.fill()
    layer(ctx, cam, 1.0, mid)

# 12: the sponge
_t_sq = char_t(12, "Squeeze")
def s_sponge(ctx, t, lt):
    cam = (1.0 + lt*0.02, 40, 40)
    def mid():
        ctx.rectangle(-3000, -3000, 9000, 9000); ctx.set_source_rgb(*hexc('#e9dcc0')); ctx.fill()
        for k in range(-20, 40): ctx.rectangle(k*110, -3000, 55, 9000); ctx.set_source_rgba(0.35, 0.5, 0.45, 0.16); ctx.fill()
        ctx.rectangle(120, 320, 300, 330); fill_ink(ctx, hexc(WOOD), 6); ctx.rectangle(145, 345, 250, 280); fill_ink(ctx, hexc('#b8d0ec'), 4)
        ctx.save(); ctx.rectangle(145, 345, 250, 280); ctx.clip(); ctx.rectangle(100, 560, 400, 100); ctx.set_source_rgb(*hexc(GRASS)); ctx.fill(); cathedral(ctx, 270, 575, 0.25); ctx.restore()
        u = sstep((t - _t_sq)/1.3)
        top0 = 1130; h = lerp(270, 120, u); w = lerp(470, 500, u); TY = 1450; cx = 690
        by = TY - h                      # brick bottom
        # he stands behind the table; his right hand presses on the brick
        hh = 820/3.5; px, pgy = 315, 1780
        sx, sy = px + hh*0.82*0.42, pgy + (-2.5 + 0.18)*hh; handy = by - 140 - 20
        ang = math.asin(clamp((sy - handy)/(hh*1.15), -0.95, 0.95)) + math.pi/2
        person(ctx, px, pgy, 820, '#5c7fa3', 'glasses', 'strain' if 0.02 < u < 0.98 else ('shock' if u >= 0.98 else 'neutral'), arms=(-0.1, ang - 0.35), look=1)
        # table
        ctx.rectangle(-3000, TY, 9000, 46); fill_ink(ctx, hexc('#a8713f'), 6); ctx.rectangle(-3000, TY + 46, 9000, 3000); fill_ink(ctx, hexc(WOOD), 6)
        ctx.set_source_rgba(0, 0, 0, 0.15); ctx.set_line_width(4)
        for k in range(4): ctx.move_to(-3000, TY + 120 + k*100); ctx.line_to(6000, TY + 120 + k*100); ctx.stroke()
        # puddle
        if u > 0:
            ell(ctx, cx, TY + 16, 250 + 70*u, 10 + 18*u); ctx.set_source_rgba(*hexc('#8fc0d8'), 0.9); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        rrect(ctx, cx - w/2, TY - h, w, h, 34); fill_ink(ctx, hexc('#f0c94a'), 6)
        rnd = random.Random(5)
        for k in range(26):
            xx = cx - w/2 + 34 + rnd.random()*(w - 68); yy = TY - h + (0.12 + 0.76*rnd.random())*h
            ell(ctx, xx, yy, 8 + rnd.random()*13, (8 + rnd.random()*10)*lerp(1, 0.45, u)); ctx.set_source_rgb(*hexc('#c99a2c')); ctx.fill()
        if 0.02 < u < 0.99:
            for sd in (-1, 1):
                for k in range(4):
                    ph = (t*1.8 + k/4 + sd*0.1) % 1; xx = cx + sd*(w/2 + ph*70); yy = TY - h*0.5 - 60*ph + (h*0.5 + 60)*ph*ph
                    ell(ctx, xx, yy, 10, 13); fill_ink(ctx, hexc('#8fc0d8'), 3)
        masonry(ctx, cx - 165, by - 140, cx + 165, by + 4, 400, 144, '#b5533c', 2)
        ctx.set_source_rgba(1, 1, 1, 0.2); ctx.rectangle(cx - 155, by - 130, 310, 18); ctx.fill()
        # hand on top of the brick
        ctx.move_to(sx, sy); ex = sx + math.sin(ang)*hh*1.15; ey = sy + math.cos(ang)*hh*1.15
        ctx.line_to(ex, ey); ctx.set_source_rgb(*PLUM); ctx.set_line_width(hh*0.1); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke(); ctx.new_path(); ctx.arc(ex, ey, hh*0.1, 0, 6.3); ctx.fill()
    layer(ctx, cam, 1.0, mid)

# 13: water stays in, bags go down
BAGS = [(PX0 + 74 + i*120, 0) for i in range(5)] + [(PX0 + 134 + i*120, 1) for i in range(4)]
def s_bags(ctx, t, lt):
    cam = (1.0 + lt*0.012, 0, 90)
    pit_sky(ctx, cam)
    t0 = 1.0; dt = 0.52
    def mid():
        earth(ctx); pit_back(ctx); wallside(ctx, 0, 0.4)
        order = [4, 3, 2, 1, 0, 8, 7, 6, 5]           # right to left
        cur = (lt - t0)/dt; k0 = int(clamp(math.floor(cur), -1, len(order)))
        # base course already standing in the undercut
        fl = BOT - 2
        hand = None
        for j, b in enumerate(order):
            bx, row = BAGS[b]; by = fl - row*50
            if j < k0 or k0 >= len(order): bag(ctx, bx, by)
        lift = 100 if k0 >= 5 else 50 if k0 >= 0 else 0
        # diver stays at the left of the shaft on the finished bags' level
        x = 470; gy = fl - 4
        # bags come down on a rope beside him and slide to their place
        if 0 <= k0 < len(order):
            f = cur - k0; bx, row = BAGS[order[k0]]; by = fl - row*50
            sx_, sy_ = 450, 1180
            p = sstep(f/0.85); cx = lerp(sx_, bx, p); cy = lerp(sy_, by, p*p)
        # drawn behind the bags' front row: the diver
        hh = 470/3.7
        wob = math.sin(lt*2*math.pi/dt)
        diver(ctx, 700, gy, 470, (-1.25, -1.35 + 0.22*wob), (1.25, -1.35 - 0.22*wob), 'neutral', look=0.6*wob, hose=(600, GY - 60))
        for j, b in enumerate(order):                  # front bags in front of his boots
            bx, row = BAGS[b]
            if (j < k0 or k0 >= len(order)): bag(ctx, bx, fl - row*50)
        if 0 <= k0 < len(order): bag(ctx, cx, cy, ang=0.25*math.sin(math.pi*clamp(cur - k0)))
        # hoist over the shaft, lowering the next bag
        for px in (PX0 - 10, PX1 - 14): ctx.rectangle(px, GY - 230, 18, 226); fill_ink(ctx, hexc(WOOD2), 4)
        ctx.rectangle(PX0 - 34, GY - 250, PX1 - PX0 + 66, 24); fill_ink(ctx, hexc(WOOD), 4)
        left = cur < len(order) - 1
        q = clamp(lt/t0) if cur < 0 else cur - math.floor(cur)
        ny = lerp(GY - 110, 1180, q) if left else 1180
        ctx.move_to(450, GY - 238); ctx.line_to(450, ny - 50); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke_preserve(); ctx.set_source_rgb(*hexc('#d8c08a')); ctx.set_line_width(4); ctx.stroke()
        ctx.new_path(); ctx.arc(450, GY - 226, 20, 0, 6.3); fill_ink(ctx, hexc('#8c9098'), 4)
        if left: bag(ctx, 450, ny, 120, 54)
        pit_water(ctx, GY + 60, t, 0.5); bubbles(ctx, 590, gy - 410, t, 7, 22, 260, 3, 0.9)
        pit_edge(ctx)
        fox(ctx, 160, GY + 6, 360, 'smile', arms=(0.12, 0.12), look=1)
    layer(ctx, cam, 1.0, mid)

# 14: pump it dry, build new walls
def trowel(ctx, ex, ey, hh):
    ctx.save(); ctx.translate(ex, ey); ctx.rotate(0.3); ctx.rectangle(-hh*0.05, -hh*0.28, hh*0.1, hh*0.28); fill_ink(ctx, hexc(WOOD), 2.5)
    ctx.move_to(-hh*0.16, -hh*0.28); ctx.line_to(hh*0.16, -hh*0.28); ctx.line_to(0, -hh*0.72); ctx.close_path(); fill_ink(ctx, hexc('#a9aeb6'), 3); ctx.restore()

def s_build(ctx, t, lt):
    cam = (1.0 + lt*0.014, -8, 90)
    tb = lt_of(14, "build") - 0.3
    pit_sky(ctx, cam, False)
    def mid():
        level = lerp(GY + 60, BOT - 60, sstep(lt/(tb + 0.1)))
        earth(ctx); pit_back(ctx); wallside(ctx, 0, 0.4)
        fl = BOT - 2
        for bx, row in BAGS: bag(ctx, bx, fl - row*50)
        u = clamp((lt - tb)/1.9); base = BOT - 100; H = base - RAFT; bh = H/10; rows = u*10
        for r in range(10):
            if rows <= r: break
            f = clamp(rows - r); y = base - r*bh
            for c in range(5):
                if f*5 < c + 1 and rows < 10: continue
                off = 0 if r % 2 else -22
                x0 = max(720, 720 + c*48 + off); x1 = min(PXU - 2, 720 + (c + 1)*48 + off + (40 if c == 4 else 0))
                ctx.rectangle(x0, y - bh, x1 - x0, bh); fill_ink(ctx, hexc('#b5533c' if (r*3 + c) % 4 else '#a3472f'), 3)
        # ladder, and the mason climbing down as the water drops
        for xx in (478, 572): ctx.rectangle(xx - 8, GY - 120, 16, base - GY + 116); fill_ink(ctx, hexc(WOOD), 4)
        for k in range(12): ctx.rectangle(478, GY - 90 + k*74, 94, 11); fill_ink(ctx, hexc(WOOD), 3)
        w = sstep((lt - 0.15)/(tb - 0.05)); go = sstep((lt - tb)/0.3)
        person(ctx, 525, lerp(GY + 40, base - 2, w), 430, '#5c7fa3', 'cap', 'smile', arms=(lerp(0.1*math.sin(t*9), -0.2, go), lerp(0.1, 1.35 + 0.35*math.sin(t*9), go)), prop=trowel, look=1)
        pipe(ctx, [(PUMPX + 60, GY - 60), (PX0 + 50, GY - 60), (PX0 + 50, BOT - 130)])
        pit_water(ctx, level if level < BOT - 64 else BOT, t, 0.6)
        pit_edge(ctx); steam_pump(ctx, PUMPX - 40, GY - 4, t, 1.0, 0.95)
    layer(ctx, cam, 1.0, mid)

# 15a: the King says thank you
def s_king(ctx, t, lt):
    cam = (1.0 + lt*0.02, 0, 60); gy = 1640
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 140, 260, 1.2), cloud(ctx, 740, 380, 1.0)))
    layer(ctx, cam, 0.45, lambda: hills(ctx, 1180, 2))
    def mid():
        lawn(ctx, gy - 420); cathedral(ctx, 538, gy - 410, 1.0)
        # red carpet
        ctx.move_to(600, gy - 408); ctx.line_to(690, gy - 408); ctx.line_to(1180, 2500); ctx.line_to(-100, 2500); ctx.close_path(); fill_ink(ctx, hexc('#a8473a'), 5)
        # bunting
        ctx.move_to(-200, 420); ctx.curve_to(200, 560, 850, 560, 1300, 420); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        for k in range(14):
            u = (k + 0.5)/14; bx = (1-u)**3*-200 + 3*(1-u)**2*u*200 + 3*(1-u)*u*u*850 + u**3*1300; by = (1-u)**3*420 + 3*(1-u)**2*u*560 + 3*(1-u)*u*u*560 + u**3*420
            ctx.move_to(bx - 28, by); ctx.line_to(bx + 28, by); ctx.line_to(bx + 5*math.sin(t*4 + k), by + 62); ctx.close_path(); fill_ink(ctx, hexc(('#c94f5f', '#f4f1ea', '#3d6bb0')[k % 3]), 3.5)
        ht = 640; hh = ht/3.5; shake = 0.07*math.sin(t*14)*clamp(1.8 - lt)
        a = 1.12 + shake; reach = hh*(0.82*0.42 + 1.15*math.sin(a + 0.35)); X0 = 540 - reach; X1 = 540 + reach
        folk(ctx, X0, gy, ht, 'king', '#1f2f4f', 'neutral', 1, arms=(-0.2, a))
        # sash
        ctx.save(); ctx.translate(X0, gy); ctx.move_to(-hh*0.34, -2.3*hh); ctx.line_to(-hh*0.2, -2.42*hh); ctx.line_to(hh*0.44, -1.45*hh); ctx.line_to(hh*0.28, -1.36*hh); ctx.close_path(); fill_ink(ctx, hexc('#c94f5f'), 3, PLUM); ctx.restore()
        folk(ctx, X1, gy, ht, 'walker', '#5b4a3c', 'smile', -1, arms=(-a, 0.2))
    layer(ctx, cam, 1.0, mid)

# 15b: quiet. The empty helmet.
_t_flu = char_t(15, "Six years") - 0.1
def s_quiet(ctx, t, lt):
    cam = (1.04 + lt*0.025, 0, 40)
    def mid():
        ctx.rectangle(-3000, -3000, 9000, 9000)
        g = cairo.LinearGradient(0, 0, 0, 1400); g.add_color_stop_rgb(0, *hexc('#3d3a56')); g.add_color_stop_rgb(1, *hexc('#6a5a6e')); ctx.set_source(g); ctx.fill()
        ctx.set_source_rgba(0, 0, 0, 0.14); ctx.set_line_width(4)
        for r in range(22):
            ctx.move_to(-400, r*90); ctx.line_to(1500, r*90); ctx.stroke()
            for c in range(12): xx = -300 + c*170 + (85 if r % 2 else 0); ctx.move_to(xx, r*90); ctx.line_to(xx, r*90 + 90); ctx.stroke()
        lancet(ctx, 540, 820, 330, 640, '#8fa3cf', 9)
        g = cairo.LinearGradient(540, 300, 540, 1500); g.add_color_stop_rgba(0, 0.8, 0.85, 1, 0.22); g.add_color_stop_rgba(1, 0.8, 0.85, 1, 0.02)
        ctx.move_to(390, 800); ctx.line_to(690, 800); ctx.line_to(900, 1420); ctx.line_to(180, 1420); ctx.close_path(); ctx.set_source(g); ctx.fill()
        ctx.rectangle(-3000, 1420, 9000, 60); fill_ink(ctx, hexc('#7a5230'), 6); ctx.rectangle(-3000, 1480, 9000, 3000); fill_ink(ctx, hexc('#4f3522'), 6)
        ctx.save(); ctx.translate(540, 1428); ell(ctx, 0, 0, 230, 20); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.fill(); ctx.restore()
        helmet(ctx, 540, 1420 - 1.02*215, 215, empty=True)
        for cx in (200, 880):
            ctx.rectangle(cx - 26, 1230, 52, 190); fill_ink(ctx, hexc('#efe6cf'), 5)
            fl = 1 + 0.08*math.sin(t*9 + cx)
            g = cairo.RadialGradient(cx, 1170, 10, cx, 1170, 190); g.add_color_stop_rgba(0, 1, 0.8, 0.4, 0.5); g.add_color_stop_rgba(1, 1, 0.8, 0.4, 0); ctx.set_source(g); ctx.new_path(); ctx.arc(cx, 1170, 190, 0, 6.3); ctx.fill()
            ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.move_to(cx, 1232); ctx.line_to(cx, 1212); ctx.stroke()
            ctx.move_to(cx, 1135 - 14*(fl - 1)*5); ctx.curve_to(cx + 30, 1180, cx + 20, 1218, cx, 1218); ctx.curve_to(cx - 20, 1218, cx - 30, 1180, cx, 1135 - 14*(fl - 1)*5); ctx.close_path(); fill_ink(ctx, hexc('#ffc24a'), 4)
    layer(ctx, cam, 1.0, mid)

# 16/17: the statue
def plinth(ctx, x, gy, w=340, h=260):
    ctx.rectangle(x - w/2 - 24, gy - 40, w + 48, 40); fill_ink(ctx, hexc('#b3a88f'), 5)
    ctx.rectangle(x - w/2, gy - h + 34, w, h - 74); fill_ink(ctx, hexc('#cdc2a8'), 5)
    ctx.rectangle(x - w/2 - 18, gy - h, w + 36, 36); fill_ink(ctx, hexc('#b3a88f'), 5)

def statue(ctx, x, gy, ht, who):
    s = ht/3.7
    diver(ctx, x, gy, ht, (-1.0, -1.35), (1.0, -1.45), 'neutral', helm=False, who=who, pal=BRONZE, hat='top' if who == 'fox' else None)
    helmet(ctx, x + 1.08*s, gy - 0.98*s, 0.44*s, BRONZE, empty=True)

def nave(ctx, t, modern=False):
    ctx.rectangle(-3000, -3000, 9000, 9000); g = cairo.LinearGradient(0, 0, 0, 1500); g.add_color_stop_rgb(0, *hexc('#cdb98e')); g.add_color_stop_rgb(1, *hexc('#ead9b2')); ctx.set_source(g); ctx.fill()
    for k in range(3): lancet(ctx, 160 + k*380, 1150, 220, 760, '#7fa8d8' if not modern else '#8fc0e8', 7)
    for k in range(4):
        px = -30 + k*380
        ctx.rectangle(px - 42, -900, 84, 2450); fill_ink(ctx, hexc(STONE), 5); ctx.rectangle(px - 12, -900, 24, 2450); ctx.set_source_rgba(0.3, 0.2, 0.1, 0.12); ctx.fill()
        ctx.rectangle(px - 58, 1400, 116, 60); fill_ink(ctx, hexc(STONE2), 5)
    ctx.rectangle(-3000, 1450, 9000, 3000); fill_ink(ctx, hexc('#a89878'), 6)
    ctx.set_source_rgba(0, 0, 0, 0.12); ctx.set_line_width(4)
    for k in range(6): ctx.move_to(-3000, 1490 + k*k*16 + k*30); ctx.line_to(6000, 1490 + k*k*16 + k*30); ctx.stroke()
    for k in range(-8, 18): ctx.move_to(540 + (k - 5)*130, 1450); ctx.line_to(540 + (k - 5)*260, 2200); ctx.stroke()

_t_unveil = char_t(16, "of its hero") - 0.1
_t_wrong = char_t(16, "wrong man")
SX, SGY = 540, 1500
def s_statue(ctx, t, lt):
    cam = (1.0 + lt*0.022, 0, 30)
    def mid():
        nave(ctx, t); plinth(ctx, SX, SGY)
        statue(ctx, SX, SGY - 258, 760, 'fox')
        u = clamp((t - _t_unveil)/0.45)
        if u < 1:                                      # the sheet slides off to the right and down
            ctx.save(); ctx.translate(0, u*u*1500)
            ctx.move_to(SX - 315, SGY - 250); ctx.curve_to(SX - 345, SGY - 640, SX - 330, SGY - 1150, SX, SGY - 1150); ctx.curve_to(SX + 330, SGY - 1150, SX + 380, SGY - 700, SX + 369, SGY - 250)
            for k in range(6): ctx.curve_to(SX + 369 - k*114 - 36, SGY - 215, SX + 369 - k*114 - 78, SGY - 285, SX + 369 - (k + 1)*114, SGY - 250)
            ctx.close_path(); fill_ink(ctx, hexc('#f4f1ea'), 6)
            ctx.set_source_rgba(0.2, 0.2, 0.35, 0.22); ctx.set_line_width(9)
            for k in (-140, -40, 70, 180): ctx.move_to(SX + k*0.5, SGY - 1040); ctx.curve_to(SX + k*0.8, SGY - 800, SX + k, SGY - 500, SX + k*1.1, SGY - 290); ctx.stroke()
            ctx.restore()
        wrong = t > _t_wrong - 0.2
        def photo(c, ex, ey, hh):                      # the visitor's photo of the real Walker
            c.save(); c.translate(ex, ey - hh*0.62); rrect(c, -hh*0.55, -hh*0.66, hh*1.1, hh*1.32, 6); fill_ink(c, hexc('#f7f3e6'), 5); c.rectangle(-hh*0.45, -hh*0.56, hh*0.9, hh*1.0); fill_ink(c, hexc('#cbb894'), 3)
            c.translate(0, -hh*0.02); c.scale(hh*0.68, hh*0.68); bean(c, dict(PAL, skin='#ecdcc0'), 'neutral', 0, 'walker'); c.restore()
        shadow(ctx, 195, 1770, 80); person(ctx, 195, 1770, 540, '#7a4a6b', 'bonnet', 'shock' if wrong else 'smile', look=1, arms=(0, 0))
        up = sstep((t - _t_wrong + 0.5)/0.35)
        shadow(ctx, 885, 1790, 80); person(ctx, 885, 1790, 540, '#41506b', 'glasses', 'shock' if wrong else 'smile', look=-1, arms=(-lerp(0.0, 1.1, up), 0))
        if up > 0.02:
            hh = 540/3.5; a = -0.35 - lerp(0.0, 1.1, up); ex = 885 - 0.344*hh + math.sin(a)*hh*1.15; ey = 1790 - 2.32*hh + math.cos(a)*hh*1.15
            photo(ctx, ex, ey, hh*up)
            ctx.new_path(); ctx.arc(ex, ey, hh*0.1, 0, 6.3); ctx.set_source_rgb(*PLUM); ctx.fill()
    layer(ctx, cam, 1.0, mid)

_t_swap = char_t(17, "took until")
_t_new = _t_swap + 0.75
def s_end(ctx, t, lt):
    cam = (1.0 + lt*0.018, 0, 30)
    def mid():
        modern = t > _t_swap + 0.3
        nave(ctx, t, modern); plinth(ctx, SX, SGY)
        u = clamp((t - _t_swap)/0.5)
        if u < 1: statue(ctx, SX + 1300*u*u, SGY - 258, 760, 'fox')
        v = clamp((t - _t_new + 0.4)/0.4)
        if v > 0: statue(ctx, SX, SGY - 258 - 1500*(1 - v*v), 760, 'walker')
        if t > _t_new + 0.1:
            o = sstep((t - _t_new - 0.1)/0.45); owl(ctx, SX + 1.08*205, lerp(200, SGY - 258 - 0.98*205 - 0.5*205 - 2, o), 0.9, -1, int(t*5) % 9 == 0)
        # modern visitors, one filming with a phone
        def phone(c, ex, ey, hh): rrect(c, ex - hh*0.14, ey - hh*0.5, hh*0.28, hh*0.5, hh*0.05); fill_ink(c, hexc('#2c2a2e'), 3); rrect(c, ex - hh*0.1, ey - hh*0.45, hh*0.2, hh*0.4, 3); c.set_source_rgb(*hexc('#8fc0e8')); c.fill()
        shadow(ctx, 190, 1790, 80); person(ctx, 190, 1790, 530, '#3d8a7a', 'glasses', 'smile', look=1, arms=(0, 1.5), prop=phone)
        shadow(ctx, 890, 1790, 80); person(ctx, 890, 1790, 530, '#c98a3a', None, 'smile', look=-1, arms=(-1.8 - 0.2*math.sin(t*10) if t > _t_new else 0, 0))
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_setting), (T[2]-0.1, s_swamp), (T[3]-0.1, s_raft), (T[4]-0.1, s_owls), (T[5]-0.1, s_dig),
         (T[6]-0.1, s_pump), (T[7]-0.1, s_danger), (T[8]-0.1, s_enter), (T[9]-0.1, s_descend), (T[10]-0.1, s_lunch), (T[11]-0.1, s_pits),
         (T[12]-0.1, s_sponge), (T[13]-0.1, s_bags), (T[14]-0.1, s_build), (T[15]-0.1, s_king), (_t_flu, s_quiet), (T[16]-0.1, s_statue),
         (T[17]-0.1, s_end), (END, None)]

KICKS = [(_t_swamp, 12), (_t_land, 24), (_t_fill, 12), (_t_give, 16), (_t_give + 0.6, 12), (T[8], 10), (_t_wrong, 12), (_t_new, 18)]
RUMBLE = [(0.15, T[1] - 0.2, 0.8), (T[6], T[7] - 0.1, 1.5), (_t_give, T[8] - 0.1, 3.0)]
