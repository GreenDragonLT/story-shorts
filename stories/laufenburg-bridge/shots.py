# ---------------------------------------------------------------- story: The Laufenburg bridge (Germany/Switzerland, 2003)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)

FLASH_AT = [T[1] - 0.05]
KICKS = []
RUMBLE = []
GY = 1000          # deck / bank top on the main layer
WATER = 1180       # river surface
STEP = 60          # the 54 cm step, drawn big enough to read

def day(ctx): sky(ctx, '#3e7fd2', '#b8d0ec', -600, 1400)

def flag(ctx, x, y, kind, s=1.0, t=0.0):
    """flag on a pole, pole foot at (x, y). kind 'de' or 'ch'"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-6, -330, 12, 330); fill_ink(ctx, hexc('#d9d4cc'), 3)
    w, h = 150, 96
    wav = lambda u: 8*math.sin(u*5 + t*5)*u
    def cloth(y0, y1):
        ctx.move_to(6, -320 + y0)
        for k in range(11): u = k/10; ctx.line_to(6 + u*w, -320 + y0 + wav(u))
        for k in range(10, -1, -1): u = k/10; ctx.line_to(6 + u*w, -320 + y1 + wav(u))
        ctx.close_path()
    if kind == 'de':
        for i, c in enumerate(('#1c1c1c', '#d0322c', '#f2c230')):
            cloth(i*h/3, (i+1)*h/3); ctx.set_source_rgb(*hexc(c)); ctx.fill()
    else:
        cloth(0, h); ctx.set_source_rgb(*hexc('#d52b1e')); ctx.fill()
        cx, cy = 6 + w*0.5, -320 + h*0.5 + wav(0.5)
        ctx.set_source_rgb(1, 1, 1)
        ctx.rectangle(cx - 11, cy - 34, 22, 68); ctx.fill(); ctx.rectangle(cx - 34, cy - 11, 68, 22); ctx.fill()
    cloth(0, h); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

def far_town(ctx, gy=GY):
    # far bank hillside covering everything below the skyline
    ctx.move_to(-2500, gy - 260)
    for i in range(0, 61): ctx.line_to(-2500 + i*100, gy - 330 - 90*math.sin(i*0.37)**2)
    ctx.line_to(3500, 3500); ctx.line_to(-2500, 3500); ctx.close_path(); fill_ink(ctx, hexc('#6f9a5c'), 4)
    cols = ['#c98a5a', '#e0c9a0', '#b85c4a', '#d8b26a', '#9c6b4f', '#e6d6b8']
    for i in range(12):
        x = -900 + i*260
        house(ctx, x, gy - 140, 200, 260 + (i*53 % 120), cols[i % 6], seed=i)
    # far river strip so nothing shows between the hill and the water
    ctx.rectangle(-2500, gy - 150, 6000, 3500); ctx.set_source_rgb(*hexc('#5b8fae')); ctx.fill()

def river(ctx, t, y=WATER):
    ctx.rectangle(-3000, y, 9000, 3000)
    g = cairo.LinearGradient(0, y, 0, y + 700); g.add_color_stop_rgb(0, *hexc('#4f86a8')); g.add_color_stop_rgb(1, *hexc('#2f5e7e'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.45); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(16):
        xx = ((k*197 + t*60) % 1800) - 400; yy = y + 40 + (k*61 % 420)
        ctx.move_to(xx, yy); ctx.line_to(xx + 70, yy); ctx.stroke()

def banks(ctx, gy=GY, x0=200, x1=880):
    for xa, xb, xe in ((-3000, x0, x0 + 40), (x1, 4000, x1 - 40)):
        ctx.move_to(xa, gy); ctx.line_to(xb, gy); ctx.line_to(xe if xa < 0 else xb, 3000)
        ctx.line_to(xa if xa < 0 else xe, 3000); ctx.close_path()
        ctx.new_path()
        if xa < 0:
            ctx.move_to(xa, gy); ctx.line_to(xb, gy); ctx.line_to(xe, 3000); ctx.line_to(xa, 3000)
        else:
            ctx.move_to(xe, 3000); ctx.line_to(xa, gy); ctx.line_to(xb, gy); ctx.line_to(xb, 3000)
        ctx.close_path(); fill_ink(ctx, hexc('#b3a48c'), 5)
        # stone courses
        ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(3)
        for k in range(1, 14):
            yy = gy + k*45
            ctx.move_to(max(xa, -3000), yy); ctx.line_to(min(xb, 4000) + (40*k*45/2000 if xa < 0 else 0), yy); ctx.stroke()
    # grass strip on top
    for xa, xb in ((-3000, x0), (x1, 4000)):
        ctx.rectangle(xa, gy - 12, xb - xa, 16); fill_ink(ctx, hexc('#7fae55'), 3)

def half(ctx, xa, xb, y, side):
    """one bridge half: deck top at y, from xa to xb"""
    xl, xr = min(xa, xb), max(xa, xb)
    ctx.rectangle(xl, y, xr - xl, 46); fill_ink(ctx, hexc('#cfcac0'), 5)
    ctx.rectangle(xl, y + 46, xr - xl, 18); fill_ink(ctx, hexc('#9d968a'), 4)
    # railing
    ctx.set_source_rgb(*INK); ctx.set_line_width(5)
    ctx.move_to(xl, y - 46); ctx.line_to(xr, y - 46); ctx.stroke()
    ctx.set_line_width(4)
    k = xl + 12
    while k < xr - 4:
        ctx.move_to(k, y); ctx.line_to(k, y - 46); ctx.stroke(); k += 34

def bridge(ctx, ext=1.0, off=0.0, gy=GY, x0=200, x1=880):
    mid = (x0 + x1)/2
    ge = x0 + (mid - x0)*ext; se = x1 - (x1 - mid)*ext
    # piers (under each half, one per half)
    for px, top in ((x0 + (mid - x0)*0.5, gy - off), (x1 - (x1 - mid)*0.5, gy)):
        if (px < mid and ge > px + 20) or (px > mid and se < px - 20):
            ctx.move_to(px - 40, top + 60); ctx.line_to(px + 40, top + 60); ctx.line_to(px + 55, 2600); ctx.line_to(px - 55, 2600); ctx.close_path()
            fill_ink(ctx, hexc('#a89a86'), 5)
    half(ctx, x0 - 20, ge, gy - off, 'de')
    half(ctx, se, x1 + 20, gy, 'ch')

def worker(ctx, x, gy, ht, face='neutral', helmet='#f2c230', coat='#e07a2e', **kw):
    person(ctx, x, gy, ht, coat, None, face, **kw)
    hh = ht/3.5
    hy = gy - 1.45*hh - 1.05*hh - 0.48*hh
    ctx.save(); ctx.translate(x, gy); ctx.rotate(kw.get('lean', 0.0)); ctx.translate(-x, -gy)
    ctx.arc(x, hy - hh*0.18, hh*0.56, math.pi, 2*math.pi); ctx.close_path(); fill_ink(ctx, hexc(helmet), max(3, hh*0.07), PLUM)
    ctx.rectangle(x - hh*0.7, hy - hh*0.2, hh*1.4, hh*0.1); fill_ink(ctx, hexc(helmet), max(3, hh*0.05), PLUM)
    ctx.restore()

def car(ctx, x, gy, s=1.0, col='#3f8f8a', flip=False):
    ctx.save(); ctx.translate(x, gy); ctx.scale(-s if flip else s, s)
    c = hexc(col)
    rrect(ctx, -300, -150, 600, 110, 30); fill_ink(ctx, c, 6)
    ctx.move_to(-170, -150); ctx.line_to(-110, -260); ctx.line_to(130, -260); ctx.line_to(190, -150); ctx.close_path(); fill_ink(ctx, c, 6)
    ctx.move_to(-140, -150); ctx.line_to(-95, -242); ctx.line_to(0, -242); ctx.line_to(0, -150); ctx.close_path(); fill_ink(ctx, hexc('#bcd8ea'), 4)
    ctx.move_to(20, -150); ctx.line_to(20, -242); ctx.line_to(115, -242); ctx.line_to(160, -150); ctx.close_path(); fill_ink(ctx, hexc('#bcd8ea'), 4)
    ctx.rectangle(-300, -95, 600, 14); fill_ink(ctx, hexc('#d9d9d9'), 3)
    for wx in (-180, 180):
        ctx.arc(wx, -40, 60, 0, 6.3); fill_ink(ctx, hexc('#2a2a33'), 6)
        ctx.arc(wx, -40, 26, 0, 6.3); fill_ink(ctx, hexc('#c8ccd2'), 4)
    ctx.restore()

def gull(ctx, x, y, s, flap):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    f = 30*math.sin(flap)
    ctx.move_to(-60, -f); ctx.curve_to(-35, -20 - f*0.3, -12, -10, 0, 6); ctx.curve_to(12, -10, 35, -20 - f*0.3, 60, -f)
    ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke_preserve()
    ctx.set_source_rgb(0.97, 0.97, 0.97); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()

def arrow(ctx, x, y0, y1, col, w=26):
    """vertical arrow from y0 to y1 (head at y1)"""
    d = 1 if y1 > y0 else -1
    ctx.move_to(x - w/2, y0); ctx.line_to(x + w/2, y0); ctx.line_to(x + w/2, y1 - d*w*1.6)
    ctx.line_to(x + w*1.4, y1 - d*w*1.6); ctx.line_to(x, y1); ctx.line_to(x - w*1.4, y1 - d*w*1.6)
    ctx.line_to(x - w/2, y1 - d*w*1.6); ctx.close_path(); fill_ink(ctx, hexc(col), 5)

def dbl_arrow(ctx, x, y0, y1, col='#f2c230'):
    if y1 - y0 < 30:
        ctx.set_source_rgb(*hexc(col)); ctx.set_line_width(8); ctx.move_to(x - 30, y0); ctx.line_to(x + 30, y0); ctx.stroke(); return
    m = (y0 + y1)/2
    arrow(ctx, x, m, y0, col, 18); arrow(ctx, x, m, y1, col, 18)

def dashed(ctx, x0, x1, y, col, lw=8):
    ctx.set_source_rgb(*hexc(col)); ctx.set_line_width(lw); ctx.set_dash([28, 18]); ctx.move_to(x0, y); ctx.line_to(x1, y); ctx.stroke(); ctx.set_dash([])

def bridge_scene(ctx, t, cam, ext, off, extra=None):
    layer(ctx, cam, 0.2, lambda: (day(ctx), cloud(ctx, 120, 240, 1.1), cloud(ctx, 760, 140, 0.9)))
    layer(ctx, cam, 0.5, lambda: far_town(ctx))
    def mid():
        river(ctx, t); banks(ctx)
        bridge(ctx, ext, off)
        if extra: extra()
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- shots
def s_hook(ctx, t, lt):
    cam = (1.1 + lt*0.025, 0, 40)
    def extra():
        worker(ctx, 470, GY - STEP, 190, 'shock', arms=(-0.3, 0.3), look=1)
        worker(ctx, 620, GY, 190, 'shock', helmet='#e8e8e8', coat='#c9362c', arms=(-0.3, 0.3), look=-1)
        flag(ctx, 140, GY, 'de', 0.55, t); flag(ctx, 870, GY, 'ch', 0.55, t)
    bridge_scene(ctx, t, cam, 1.0, STEP, extra)

def s_town(ctx, t, lt):
    k = sstep(lt/4.5)
    cam = (lerp(1.0, 1.12, k), lerp(-60, 60, k), 60)
    def extra():
        flag(ctx, 150, GY, 'de', 0.8, t); flag(ctx, 880, GY, 'ch', 0.8, t)
        gull(ctx, 420 + 60*math.sin(t*0.9), 620, 0.8, t*9); gull(ctx, 640, 560 + 20*math.sin(t*1.2), 0.7, t*9 + 1)
        # a little boat on the Rhine
        bx = 300 + lt*40
        ctx.move_to(bx - 90, WATER + 120); ctx.line_to(bx + 90, WATER + 120); ctx.line_to(bx + 60, WATER + 170); ctx.line_to(bx - 60, WATER + 170); ctx.close_path(); fill_ink(ctx, hexc('#a0703e'), 4)
    layer(ctx, cam, 0.2, lambda: (day(ctx), cloud(ctx, 120, 260, 1.1), cloud(ctx, 760, 160, 0.9)))
    layer(ctx, cam, 0.5, lambda: far_town(ctx))
    def mid():
        river(ctx, t); banks(ctx); extra()
    layer(ctx, cam, 1.0, mid)

def s_plan(ctx, t, lt):
    cam = (1.12 + lt*0.03, 0, 40)
    ext = lerp(0.15, 0.6, sstep(lt/3.5))
    mid_x = 540
    def extra():
        ge = 200 + 340*ext; se = 880 - 340*ext
        worker(ctx, ge - 50, GY, 200, 'smile', arms=(-0.2, 2.4), look=1)
        worker(ctx, se + 50, GY, 200, 'smile', helmet='#e8e8e8', coat='#c9362c', arms=(-2.4, 0.2), look=-1)
        # dashed "meet here" mark in the middle, above the gap
        a = clamp((lt - 1.2)*2)
        ctx.set_source_rgba(1, 1, 1, a); ctx.set_line_width(8); ctx.set_dash([20, 16])
        ctx.move_to(mid_x, GY - 260); ctx.line_to(mid_x, GY + 120); ctx.stroke(); ctx.set_dash([])
    bridge_scene(ctx, t, cam, ext, 0, extra)

def s_heights(ctx, t, lt):
    cam = (0.82 + lt*0.015, 0, 250)
    layer(ctx, cam, 0.2, lambda: sky(ctx, '#3e7fd2', '#b8d0ec', -900, 2400))
    def mid():
        # sea at the bottom
        river(ctx, t, 1950)
        # hill from top-left falling to the sea
        ctx.move_to(-3000, 700); ctx.line_to(520, 700); ctx.curve_to(545, 705, 555, 720, 560, 760); ctx.line_to(590, 1960); ctx.line_to(-3000, 1960); ctx.close_path()
        fill_ink(ctx, hexc('#7fae55'), 5)
        ctx.rectangle(-3000, 1960, 9000, 2000); ctx.set_source_rgb(*hexc('#2f5e7e')); ctx.fill()
        river(ctx, t, 1950)
        # surveyor and staff on the hilltop
        x0 = 300
        for d in (-60, 0, 60): ctx.move_to(x0, 560); ctx.line_to(x0 + d, 700); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
        rrect(ctx, x0 - 40, 530, 90, 40, 8); fill_ink(ctx, hexc('#f2c230'), 4)
        worker(ctx, 180, 700, 260, 'neutral', arms=(-0.2, 1.4), look=1)
        ctx.rectangle(500, 690, 170, 20); fill_ink(ctx, hexc('#7a4a2c'), 4)   # little plank the tape hangs from
        # measuring tape from the hilltop edge straight down to the sea
        tx = 640
        L = lerp(0, 1950 - 700, sstep((lt - 0.4)/2.6))
        ctx.rectangle(tx - 14, 700, 28, L); fill_ink(ctx, hexc('#f2c230'), 4)
        ctx.set_source_rgb(*INK); ctx.set_line_width(4)
        y = 720
        while y < 700 + L: ctx.move_to(tx - 14, y); ctx.line_to(tx + 2, y); ctx.stroke(); y += 40
        rrect(ctx, tx - 34, 660, 68, 50, 10); fill_ink(ctx, hexc('#c9362c'), 4)
    layer(ctx, cam, 1.0, mid)

def two_seas(ctx, t, lt, lev_l, lev_r, cam):
    # left: grey North Sea, right: blue Mediterranean, split down the middle
    def left():
        sky(ctx, '#6f8399', '#c9d2da', -400, 1200)
        cloud(ctx, 60, 400, 1.2, (0.85, 0.87, 0.9)); cloud(ctx, 250, 650, 0.8, (0.85, 0.87, 0.9))
        ctx.rectangle(-2000, lev_l, 2540, 3000)
        g = cairo.LinearGradient(0, lev_l, 0, lev_l + 900); g.add_color_stop_rgb(0, *hexc('#5d7d84')); g.add_color_stop_rgb(1, *hexc('#33494f'))
        ctx.set_source(g); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(6)
        for k in range(8):
            xx = ((k*131 + t*40) % 700) - 100; yy = lev_l + 50 + (k*71 % 400)
            ctx.move_to(xx, yy); ctx.line_to(xx + 60, yy); ctx.stroke()
        gull(ctx, 160 + 30*math.sin(t), 820, 0.7, t*9)
    def right():
        sky(ctx, '#2f86d6', '#a9d8f0', -400, 1200)
        ctx.arc(700, 300, 80, 0, 6.3); fill_ink(ctx, hexc('#ffd34d'), 5)
        ctx.rectangle(540, lev_r, 2540, 3000)
        g = cairo.LinearGradient(0, lev_r, 0, lev_r + 900); g.add_color_stop_rgb(0, *hexc('#1fa3c4')); g.add_color_stop_rgb(1, *hexc('#11668a'))
        ctx.set_source(g); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.55); ctx.set_line_width(6)
        for k in range(8):
            xx = 560 + ((k*131 + t*40) % 600); yy = lev_r + 50 + (k*71 % 400)
            ctx.move_to(xx, yy); ctx.line_to(xx + 60, yy); ctx.stroke()
    def mid():
        ctx.save(); ctx.rectangle(-2000, -2000, 2540, 6000); ctx.clip(); left(); ctx.restore()
        ctx.save(); ctx.rectangle(540, -2000, 3000, 6000); ctx.clip(); right(); ctx.restore()
        ctx.set_source_rgb(*INK); ctx.rectangle(534, -2000, 12, 6000); ctx.fill()
        for x, lev, kind in ((260, lev_l, 'de'), (800, lev_r, 'ch')):
            # tide gauge staff standing in the water
            ctx.rectangle(x - 22, lev - 520, 44, 760); fill_ink(ctx, (1, 1, 1), 4)
            for k in range(9):
                ctx.rectangle(x - 22, lev - 520 + k*84, 44, 42); ctx.set_source_rgb(*hexc('#c9362c')); ctx.fill()
            ctx.rectangle(x - 22, lev - 520, 44, 760); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
            flag(ctx, x, lev - 520, kind, 0.55, t)
    layer(ctx, cam, 1.0, mid)

def s_seas(ctx, t, lt):
    two_seas(ctx, t, lt, 1150, 1150, (1.05 + lt*0.03, 0, 0))

def s_gap(ctx, t, lt):
    g = 110*sstep((lt - 0.4)/1.2)
    cam = (1.05 + lt*0.03, 0, 0)
    two_seas(ctx, t, lt, 1150 - g/2, 1150 + g/2, cam)
    def over():
        if g > 2:
            dashed(ctx, 40, 1040, 1150 - g/2, '#ffffff', 6); dashed(ctx, 40, 1040, 1150 + g/2, '#ffffff', 6)
            dbl_arrow(ctx, 540, 1150 - g/2, 1150 + g/2)
    layer(ctx, cam, 1.0, over)

def s_sign(ctx, t, lt):
    tw = char_t(6, "With") - T[6]
    cam = (1.1 + lt*0.03, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#d8c8a8')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        ctx.set_source_rgba(*hexc('#c4b08a'), 0.6)
        for i in range(-10, 30): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()
        # engineer behind the table
        def pencil(c2, ex, ey, hh):
            c2.move_to(ex, ey); c2.line_to(ex + 20, ey - 70); c2.set_source_rgb(*hexc('#f2c230')); c2.set_line_width(14); c2.stroke()
        person(ctx, 640, 1460, 680, '#41506b', 'glasses', 'smile' if lt < tw + 0.4 else 'shock', arms=(-0.2, 1.7), prop=pencil, look=-1)
        # table and blueprint
        ctx.rectangle(-1000, 1180, 3000, 1500); fill_ink(ctx, hexc('#8a5a36'))
        rrect(ctx, 90, 1230, 900, 560, 14); fill_ink(ctx, hexc('#2f63a8'), 6)
        ctx.set_source_rgba(1, 1, 1, 0.25); ctx.set_line_width(2)
        for i in range(0, 900, 45): ctx.move_to(90 + i, 1230); ctx.line_to(90 + i, 1790); ctx.stroke()
        for j in range(0, 560, 45): ctx.move_to(90, 1230 + j); ctx.line_to(990, 1230 + j); ctx.stroke()
        # bridge drawing in white lines
        ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(6)
        ctx.rectangle(150, 1520, 380, 30); ctx.stroke(); ctx.rectangle(550, 1520, 380, 30); ctx.stroke()
        for px in (340, 740): ctx.move_to(px, 1550); ctx.line_to(px, 1720); ctx.stroke()
        ctx.move_to(130, 1720); ctx.line_to(950, 1720); ctx.stroke()
        # the correction arrow over the German half: should point down, flips to up
        flipped = lt > tw
        a = clamp((lt - 0.6)*3)
        if a > 0:
            ctx.save(); ctx.translate(340, 1400)
            s = 1.0 if not flipped else min(1.0, 0.6 + (lt - tw)*3)
            ctx.scale(s, s)
            if flipped: arrow(ctx, 0, 90, -110, '#d0322c', 34)
            else: arrow(ctx, 0, -110, 90, '#3f9e4f', 34)
            ctx.restore()
    layer(ctx, cam, 1.0, mid)

def s_double(ctx, t, lt):
    tl = 1.0
    cam = (1.08 + lt*0.03, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#d8c8a8')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        ctx.set_source_rgba(*hexc('#c4b08a'), 0.6)
        for i in range(-10, 30): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()
        ctx.rectangle(-1000, 1400, 3000, 1500); fill_ink(ctx, hexc('#8a5a36'))
        # big ruler
        ctx.rectangle(300, 500, 90, 900); fill_ink(ctx, hexc('#f2e2b0'), 5)
        ctx.set_source_rgb(*INK); ctx.set_line_width(4)
        for k in range(0, 900, 45): ctx.move_to(300, 500 + k); ctx.line_to(300 + (40 if k % 90 == 0 else 22), 500 + k); ctx.stroke()
        # block 1 sits on the table, block 2 drops on top
        bw, bh = 360, 230
        rrect(ctx, 440, 1400 - bh, bw, bh, 16); fill_ink(ctx, hexc('#e07a2e'), 6)
        y2 = lerp(-400, 1400 - 2*bh, clamp((lt - 0.2)/tl)**2)
        rrect(ctx, 440, y2, bw, bh, 16); fill_ink(ctx, hexc('#e07a2e'), 6)
        if lt > 0.2 + tl:
            dbl_arrow(ctx, 880, 1400 - 2*bh, 1400, '#d0322c')
    layer(ctx, cam, 1.0, mid)

def s_meet(ctx, t, lt):
    tm = char_t(8, "one sat") - T[8] - 0.3
    ext = lerp(0.6, 1.0, sstep(lt/tm)) if lt < tm else 1.0
    cam = (lerp(1.05, 1.35, sstep(lt/tm)) + max(0, lt - tm)*0.03, 0, 40)
    def extra():
        ge = 200 + 340*ext; se = 880 - 340*ext
        shocked = lt > tm + 0.3
        worker(ctx, ge - 70, GY - STEP, 190, 'shock' if shocked else 'smile', arms=(-0.3, 0.3), look=1)
        worker(ctx, se + 70, GY, 190, 'shock' if shocked else 'smile', helmet='#e8e8e8', coat='#c9362c', arms=(-0.3, 0.3), look=-1)
    bridge_scene(ctx, t, cam, ext, STEP, extra)

def s_step(ctx, t, lt):
    cam = (2.1 + lt*0.04, 0, 60)
    def extra():
        worker(ctx, 610, GY, 180, 'scared', helmet='#e8e8e8', coat='#c9362c', arms=(-2.4, 0.3), look=-1)
        worker(ctx, 470, GY - STEP, 180, 'shock', arms=(-0.3, 0.3), look=1, lean=0.15)
    bridge_scene(ctx, t, cam, 1.0, STEP, extra)

def s_lucky(ctx, t, lt):
    tu = T[11] - T[10]
    if lt < tu:
        cam = (1.05 + lt*0.03, 0, 0)
        gy = 1450
        layer(ctx, cam, 0.2, lambda: (day(ctx), cloud(ctx, 200, 300, 1.0)))
        layer(ctx, cam, 0.5, lambda: far_town(ctx, gy - 300))
        def mid():
            street(ctx, gy)
            # barrier gate
            ctx.rectangle(150, gy - 200, 50, 200); fill_ink(ctx, hexc('#7c7468'), 4)
            ctx.rectangle(170, gy - 180, 700, 34); fill_ink(ctx, (1, 1, 1), 4)
            for k in range(5): ctx.rectangle(190 + k*140, gy - 180, 70, 34); ctx.set_source_rgb(*hexc('#d0322c')); ctx.fill()
            ctx.rectangle(170, gy - 180, 700, 34); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
            cx = lerp(1300, 720, sstep(lt/1.4))
            car(ctx, cx, gy + 330, 0.75, flip=True)
            def paddle(c2, ex, ey, hh):
                c2.move_to(ex, ey); c2.line_to(ex, ey - 120); c2.set_source_rgb(*INK); c2.set_line_width(10); c2.stroke()
                c2.arc(ex, ey - 170, 60, 0, 6.3); fill_ink(c2, hexc('#d0322c'), 5)
                c2.rectangle(ex - 38, ey - 182, 76, 24); c2.set_source_rgb(1, 1, 1); c2.fill()
            worker(ctx, 330, gy + 330, 420, 'smile', arms=(-0.2, 1.9), prop=paddle, look=1)
        layer(ctx, cam, 1.0, mid)
    else:
        u = lt - tu
        cam = (1.15 + u*0.03, 0, 60)
        def extra():
            cols = ['#41506b', '#7a4a6b', '#3d6b52']; hats = ['cap', 'bonnet', 'bowler']
            for i, x in enumerate((650, 780, 910)):
                person(ctx, x, GY + 2, 200, cols[i], hats[i], 'smile', arms=(-2.25 - 0.12*math.sin(t*6 + i), 0.2), look=-1)
            # camera flash from the left bank
            def camprop(c2, ex, ey, hh):
                rrect(c2, ex - 4, ey - 22, 40, 28, 5); fill_ink(c2, hexc('#2c2a2e'), 2.5)
                c2.arc(ex + 16, ey - 8, 7, 0, 6.3); fill_ink(c2, hexc('#9fc0d8'), 2)
                if int(u*3) % 2 == 0 and u > 0.3:
                    c2.arc(ex + 30, ey - 26, 12, 0, 6.3); c2.set_source_rgba(1, 1, 0.8, 0.95); c2.fill()
            person(ctx, 170, GY + 2, 200, '#a65b3c', 'cap', 'smile', arms=(-0.2, 1.9), prop=camprop, look=1)
        bridge_scene(ctx, t, cam, 1.0, STEP, extra)

def house_cut(ctx, x, w, floor_y, base_y, top_y):
    # cutaway house: basement (base_y..floor_y) and ground floor (floor_y..top_y)
    ctx.rectangle(x, top_y, w, base_y - top_y); fill_ink(ctx, hexc('#efe2c4'), 6)
    ctx.rectangle(x, floor_y, w, base_y - floor_y); fill_ink(ctx, hexc('#b8aa90'), 6)
    ctx.rectangle(x - 20, floor_y - 6, w + 40, 26); fill_ink(ctx, hexc('#8a5a36'), 5)
    ctx.move_to(x - 40, top_y + 4); ctx.line_to(x + w/2, top_y - 260); ctx.line_to(x + w + 40, top_y + 4); ctx.close_path(); fill_ink(ctx, hexc('#b85c4a'), 6)

def s_door(ctx, t, lt):
    cam = (1.05 + lt*0.025, 0, 0)
    floor_y, base_y, top_y = 1250, 1700, 560
    dtop = 760
    def mid():
        sky(ctx, '#3e7fd2', '#b8d0ec', -600, 1400)
        ctx.rectangle(-3000, floor_y + 10, 9000, 3000); fill_ink(ctx, hexc('#8d7b62'), 5)   # earth
        ctx.rectangle(-3000, floor_y, 9000, 30); fill_ink(ctx, hexc('#7fae55'), 4)
        house_cut(ctx, 60, 960, floor_y, base_y, top_y)
        # the door
        rrect(ctx, 430, dtop, 220, floor_y - dtop, 10); fill_ink(ctx, hexc('#7a4a2c'), 6)
        ctx.arc(615, (dtop + floor_y)/2, 10, 0, 6.3); ctx.set_source_rgb(*hexc('#f2c230')); ctx.fill()
        # friend 1 in the basement, tape from basement floor up to the door top
        u1 = sstep((lt - 0.6)/1.4)
        L1 = (base_y - dtop)*u1
        ctx.rectangle(380, base_y - L1, 26, L1); fill_ink(ctx, hexc('#f2c230'), 3)
        person(ctx, 260, base_y, 330, '#5c7fa3', 'cap', 'strain' if u1 < 1 else 'smile', arms=(-0.2, 1.3), look=1)
        # friend 2 on the street floor, tape from floor up to the door top
        u2 = sstep((lt - 2.2)/1.2)
        L2 = (floor_y - dtop)*u2
        ctx.rectangle(690, floor_y - L2, 26, L2); fill_ink(ctx, hexc('#e07a2e'), 3)
        person(ctx, 850, floor_y, 330, '#c9665a', 'bonnet', 'smile', arms=(-1.3, 0.2), look=-1)
        ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.move_to(370, dtop); ctx.line_to(730, dtop); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_floors(ctx, t, lt):
    cam = (1.15 + lt*0.03, 0, 140)
    a = clamp((lt - 0.4)*2)
    def extra():
        if a <= 0: return
        ctx.save(); ctx.push_group()
        yl, yr = GY + 330, GY + 230
        dashed(ctx, -200, 540, yl, '#cfd6dc', 10); dashed(ctx, 540, 1300, yr, '#3fd0f0', 10)
        dbl_arrow(ctx, 340, GY - STEP + 60, yl, '#f2c230')
        dbl_arrow(ctx, 740, GY + 60, yr, '#f2c230')
        ctx.pop_group_to_source(); ctx.paint_with_alpha(a); ctx.restore()
    bridge_scene(ctx, t, cam, 1.0, STEP, extra)

def s_fix(ctx, t, lt):
    u = sstep((lt - 0.4)/1.6)
    off = STEP*(1 - u)
    cam = (1.2 + lt*0.025, 0, 60)
    def extra():
        done = u >= 1
        worker(ctx, 300, GY - off, 200, 'smile' if done else 'strain', arms=(-2.5, 2.5) if done else (-0.3, 0.3), look=1)
        worker(ctx, 790, GY, 200, 'smile' if done else 'neutral', helmet='#e8e8e8', coat='#c9362c', arms=(-2.5, 2.5) if done else (-0.3, 0.3), look=-1)
    bridge_scene(ctx, t, cam, 1.0, off, extra)

def s_shared(ctx, t, lt):
    cam = (1.08 + lt*0.03, 0, 0)
    gy = 1450
    layer(ctx, cam, 0.2, lambda: (day(ctx), cloud(ctx, 160, 300, 1.0), cloud(ctx, 780, 220, 0.8)))
    def far():
        ctx.move_to(-2500, gy - 300)
        for i in range(0, 61): ctx.line_to(-2500 + i*100, gy - 380 - 120*math.sin(i*0.31)**2)
        ctx.line_to(3500, 3500); ctx.line_to(-2500, 3500); ctx.close_path(); fill_ink(ctx, hexc('#8fb46a'), 4)
    layer(ctx, cam, 0.5, far)
    def mid():
        ctx.rectangle(-3000, gy, 9000, 3000); fill_ink(ctx, hexc('#7fae55'), 5)
        dashed(ctx, -400, 1500, gy + 40, '#ffffff', 10)
        flag(ctx, 130, gy, 'de', 0.6, t); flag(ctx, 890, gy, 'ch', 0.6, t)
        shake = 0.18*math.sin(t*10) if lt > 0.8 else 0
        person(ctx, 335, gy + 20, 480, '#41506b', 'cap', 'smile', arms=(-0.2, 1.25 + shake), look=1)
        person(ctx, 745, gy + 20, 480, '#c9362c', 'bowler', 'smile', arms=(-1.25 - shake, 0.2), look=-1)
    layer(ctx, cam, 1.0, mid)

def s_end(ctx, t, lt):
    cam = (1.08 + lt*0.025, 0, 40)
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#ffb86b', '#f6d9a8', -600, 1400), cloud(ctx, 160, 260, 1.0, (1, 0.93, 0.85))))
    layer(ctx, cam, 0.5, lambda: far_town(ctx))
    def mid():
        river(ctx, t); banks(ctx); bridge(ctx, 1.0, 0)
        for k, (sp, col, fl) in enumerate(((260, '#3f8f8a', False), (-220, '#c9362c', True), (300, '#f2c230', False))):
            x = ((lt*sp + k*500) % 1700) - 300
            car(ctx, x, GY, 0.3, col, flip=fl)
        flag(ctx, 120, GY, 'de', 0.6, t); flag(ctx, 870, GY, 'ch', 0.6, t)
        gull(ctx, 420 + 50*math.sin(t*0.8), 640, 0.8, t*9)
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_town), (T[2]-0.1, s_plan), (T[3]-0.1, s_heights), (T[4]-0.1, s_seas),
         (T[5]-0.1, s_gap), (T[6]-0.1, s_sign), (T[7]-0.1, s_double), (T[8]-0.1, s_meet), (T[9]-0.1, s_step),
         (T[10]-0.1, s_lucky), (T[12]-0.1, s_door), (T[13]-0.1, s_floors), (T[14]-0.1, s_fix),
         (T[15]-0.1, s_shared), (T[16]-0.1, s_end), (END, None)]

_tm = T[8] - 0.1 + (char_t(8, "one sat") - T[8] - 0.3)
_tw = T[6] - 0.1 + (char_t(6, "With") - T[6])
_td = T[7] - 0.1 + 0.2 + 1.0
_tf = T[14] - 0.1 + 2.0
KICKS += [(_tm, 24), (_tm + 0.15, 12), (_tw, 10), (_td, 16), (_tf, 10)]
RUMBLE = [(T[8] - 0.1, _tm, 3)]
