# ---------------------------------------------------------------- story: The Day the Army Turned Off Niagara Falls (1969)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)

FLASH_AT = [T[1] - 0.05]
KICKS = []
RUMBLE = []

YTOP, YBOT = 760, 1320          # falls lip and base in the standard front view
WX0, WX1 = 60, 1020             # water curtain span

def sky_day(ctx, y0=-700, y1=1100): sky(ctx, '#3e7fd2', '#b8d0ec', y0, y1)
def sky_gold(ctx, y0=-700, y1=1100): sky(ctx, '#ffb86b', '#f6d9a8', y0, y1)

def chunk(ctx, x, y, r, rot=0.0, col='#7d766f'):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.move_to(r, 0)
    for k in range(1, 8):
        a = k*2*math.pi/7; rr = r*(0.75 + 0.25*math.sin(k*2.3))
        ctx.line_to(rr*math.cos(a), rr*math.sin(a))
    ctx.close_path(); fill_ink(ctx, hexc(col), max(3, r*0.1))
    ctx.set_source_rgba(1, 1, 1, 0.18); ctx.arc(-r*0.2, -r*0.25, r*0.3, 0, 6.3); ctx.fill()
    ctx.restore()

def treeline(ctx, y, x0=-1500, x1=2600, seed=1, col='#3f6b4a'):
    ctx.move_to(x0, y + 40)
    rnd = random.Random(seed)
    x = x0
    while x < x1:
        r = rnd.uniform(40, 75)
        ctx.arc(x + r, y - rnd.uniform(0, 30), r, math.pi, 2*math.pi); x += r*1.6
    ctx.line_to(x1, y + 40); ctx.close_path(); fill_ink(ctx, hexc(col), 4)

def rock_face(ctx, y0, y1, x0=-1500, x1=2600, wet=0.0):
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0)
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgb(0, *mixc(hexc('#8a7a6a'), hexc('#4a4038'), wet*0.5))
    g.add_color_stop_rgb(1, *mixc(hexc('#5f544b'), hexc('#3a322c'), wet*0.5))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgba(0, 0, 0, 0.22); ctx.set_line_width(4)
    for k in range(1, 7):
        yy = y0 + (y1 - y0)*k/7
        ctx.move_to(x0, yy)
        for xx in range(int(x0), int(x1), 80): ctx.line_to(xx, yy + 8*math.sin(xx*0.013 + k))
        ctx.stroke()
    ctx.set_source_rgba(0, 0, 0, 0.3); ctx.set_line_width(3)
    rnd = random.Random(5)
    for k in range(14):
        xx = rnd.uniform(-200, 1300); yy = rnd.uniform(y0 + 30, y1 - 120)
        ctx.move_to(xx, yy); ctx.line_to(xx + 12, yy + 50); ctx.line_to(xx - 6, yy + 95); ctx.stroke()

def river_strip(ctx, y0, y1, t, dry=0.0, x0=-1500, x1=2600):
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0)
    ctx.set_source_rgb(*mixc(hexc('#3f7fa8'), hexc('#7a6a58'), dry)); ctx.fill()
    if dry < 1:
        ctx.set_source_rgba(1, 1, 1, 0.6*(1 - dry)); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(14):
            yy = y0 + 20 + (k*37 % int(y1 - y0 - 30))
            xx = ((k*233 + t*260) % 1800) - 400
            ctx.move_to(xx, yy); ctx.line_to(xx + 90, yy); ctx.stroke()
    if dry > 0:
        rnd = random.Random(8)
        for k in range(22):
            chunk(ctx, rnd.uniform(-300, 1400), rnd.uniform(y0 + 15, y1 - 10), rnd.uniform(14, 26)*dry, k, '#6d6458')
        for k in range(5):
            ctx.save(); ctx.translate(rnd.uniform(0, 1100), rnd.uniform(y0 + 30, y1 - 20)); ctx.scale(1, 0.3)
            ctx.arc(0, 0, 60*dry, 0, 6.3); ctx.restore(); ctx.set_source_rgba(*hexc('#4f86a8'), 0.8); ctx.fill()

def curtain(ctx, x0, x1, y0, y1, t, a=1.0, ys=None, ye=None, foam=True):
    ys = y0 if ys is None else max(y0, ys); ye = y1 if ye is None else min(y1, ye)
    if ye <= ys + 2 or a <= 0: return
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgba(0, *hexc('#d6eef8'), 0.95*a); g.add_color_stop_rgba(1, *hexc('#8fc3dc'), 0.95*a)
    ctx.rectangle(x0, ys, x1 - x0, ye - ys); ctx.set_source(g); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    n = int((x1 - x0)/34); span = y1 - y0
    for c in range(n):
        x = x0 + (c + 0.5)*(x1 - x0)/n + 6*math.sin(c*3.1)
        for k in range(5):
            yy = y0 + ((t*1150 + k*span/5 + c*67) % span)
            if ys <= yy <= ye:
                ctx.move_to(x, yy); ctx.line_to(x, min(yy + 80, ye))
                ctx.set_source_rgba(1, 1, 1, 0.85*a) if (c + k) % 2 else ctx.set_source_rgba(*hexc('#5f9fc4'), 0.7*a)
                ctx.set_line_width(7 if (c + k) % 2 else 5); ctx.stroke()
    if ys <= y0 + 1:   # white lip at the edge
        ctx.set_source_rgba(1, 1, 1, 0.9*a); rrect(ctx, x0 - 6, y0 - 12, x1 - x0 + 12, 30, 14); ctx.fill()
    if foam and ye >= y1 - 4:
        for i in range(int((x1 - x0)/55) + 1):
            x = x0 + i*55; r = 42 + 14*math.sin(i*1.7 + t*5)
            ctx.arc(x, y1 + 8*math.sin(t*6 + i), r, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.92*a); ctx.fill()
        for i in range(8):   # mist
            ph = (t*0.35 + i/8) % 1
            ctx.arc(x0 + (i + 0.5)*(x1 - x0)/8, y1 - 40 - ph*260, 90 + 60*ph, 0, 6.3)
            ctx.set_source_rgba(1, 1, 1, 0.32*a*(1 - ph)); ctx.fill()

def talus(ctx, x0, x1, ybot, th, glow=0.0, seed=3):
    if th <= 2: return
    def m(x): return th*(0.8 + 0.2*math.sin(x*0.011 + 1.3))*clamp((x - x0 + 140)/260)*clamp((x1 + 140 - x)/260)
    ctx.move_to(x0 - 160, ybot + 10)
    for xx in range(int(x0 - 160), int(x1 + 170), 20): ctx.line_to(xx, ybot - m(xx))
    ctx.line_to(x1 + 160, ybot + 10); ctx.close_path()
    if glow > 0:
        ctx.save(); ctx.set_source_rgba(1, 0.85, 0.2, 0.7*glow); ctx.set_line_width(34); ctx.stroke_preserve(); ctx.restore()
    fill_ink(ctx, hexc('#6d665f'), 5)
    rnd = random.Random(seed); pts = []
    for k in range(int((x1 - x0)/14)):
        x = rnd.uniform(x0 - 80, x1 + 80); u = rnd.random()
        r = rnd.uniform(22, 48)*clamp(th/120 + 0.3, 0, 1)
        pts.append((ybot - u*m(x)*0.92 + r*0.3, x, r, rnd.random()*6))
    for y, x, r, rot in sorted(pts):
        if y - r*0.3 < ybot - m(x) + r*0.5: y = ybot - m(x) + r*0.6
        chunk(ctx, x, y, r, rot, ['#8a837b', '#77706a', '#9a938a'][int(rot*10) % 3])

def pool(ctx, y, t, x0=-1500, x1=2600):
    ctx.rectangle(x0, y, x1 - x0, 3000)
    g = cairo.LinearGradient(0, y, 0, y + 700); g.add_color_stop_rgb(0, *hexc('#4f9a9a')); g.add_color_stop_rgb(1, *hexc('#2e6a7a'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.45); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(16):
        xx = ((k*197 + t*60) % 1700) - 300; yy = y + 70 + (k*53 % 600)
        ctx.move_to(xx, yy); ctx.line_to(xx + 70, yy); ctx.stroke()

def falls_scene(ctx, cam, t, flow=1.0, th=280, dry=0.0, ys=None, ye=None, sky_fn=None, glow=0.0, sensors=0.0, bolts=0.0, wet=0.0):
    layer(ctx, cam, 0.2, lambda: ((sky_fn or sky_day)(ctx), cloud(ctx, 120, 200, 1.1), cloud(ctx, 720, 120, 0.9)))
    def mid():
        treeline(ctx, YTOP - 230, seed=2, col='#557a52')
        river_strip(ctx, YTOP - 200, YTOP, t, dry)
        rock_face(ctx, YTOP, YBOT + 20, wet=wet)
        # trees on the banks either side of the water
        for x in (-160, 1240):
            for dx, r in ((-70, 70), (0, 95), (70, 70)):
                ctx.arc(x + dx, YTOP - 60 - r*0.6, r, 0, 6.3); fill_ink(ctx, hexc('#3f6b4a'), 4)
        if bolts > 0:
            rnd = random.Random(12)
            for k in range(int(26*bolts)):
                bx = rnd.uniform(WX0 + 40, WX1 - 40); by = rnd.uniform(YTOP + 60, YBOT - th - 20)
                ctx.arc(bx, by, 12, 0, 6.3); fill_ink(ctx, hexc('#c9ccd2'), 3)
        curtain(ctx, WX0, WX1, YTOP, YBOT, t, flow, ys, ye)
        if sensors > 0:
            for k, (sx, sy) in enumerate(((-60, YTOP + 160), (1140, YTOP + 230), (-40, YTOP + 380))):
                rrect(ctx, sx - 34, sy - 26, 68, 52, 8); fill_ink(ctx, hexc('#d8d2c4'), 4)
                on = (int(t*2 + k) % 2 == 0)
                ctx.arc(sx, sy, 10, 0, 6.3); ctx.set_source_rgb(*((0.2, 0.9, 0.3) if on else (0.1, 0.4, 0.15))); ctx.fill()
        talus(ctx, WX0, WX1, YBOT + 20, th, glow)
        pool(ctx, YBOT + 20, t)
        if flow > 0 and (ye is None or ye >= YBOT - 4):
            for i in range(12):
                x = WX0 + i*(WX1 - WX0)/11
                ctx.arc(x, YBOT + 10 + 6*math.sin(t*5 + i), 46, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.85*flow); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def hardhat(ctx, x, gy, ht, face='neutral', coat='#e07a2e', helmet='#f2c230', **kw):
    person(ctx, x, gy, ht, coat, None, face, **kw)
    hh = ht/3.5
    hy = gy - 1.45*hh - 1.05*hh - 0.48*hh
    ctx.save(); ctx.translate(x, gy); ctx.rotate(kw.get('lean', 0.0)); ctx.translate(-x, -gy)
    ctx.arc(x, hy - hh*0.18, hh*0.56, math.pi, 2*math.pi); ctx.close_path(); fill_ink(ctx, hexc(helmet), max(3, hh*0.07), PLUM)
    ctx.rectangle(x - hh*0.7, hy - hh*0.2, hh*1.4, hh*0.1); fill_ink(ctx, hexc(helmet), max(3, hh*0.05), PLUM)
    ctx.restore()

def clipboard(ctx, ex, ey, hh):
    rrect(ctx, ex - 10, ey - 70, 80, 105, 6); fill_ink(ctx, hexc('#a0703e'), 3)
    ctx.rectangle(ex, ey - 58, 60, 80); fill_ink(ctx, (0.97, 0.96, 0.92), 2.5)
    ctx.set_source_rgba(0, 0, 0, 0.4); ctx.set_line_width(3)
    for k in range(4): ctx.move_to(ex + 8, ey - 45 + k*16); ctx.line_to(ex + 52, ey - 45 + k*16); ctx.stroke()

def railing(ctx, y, x0=-1500, x1=2600):
    ctx.rectangle(x0, y, x1 - x0, 3000); fill_ink(ctx, hexc('#9a9488'), 5)
    ctx.set_source_rgba(0, 0, 0, 0.1)
    for i in range(int(x0), int(x1), 120): ctx.rectangle(i, y + 60, 60, 8); ctx.fill()
    for x in range(int(x0), int(x1), 150):
        ctx.rectangle(x - 7, y - 130, 14, 130); fill_ink(ctx, hexc('#3a3d44'), 3)
    ctx.rectangle(x0, y - 140, x1 - x0, 16); fill_ink(ctx, hexc('#3a3d44'), 3)
    ctx.rectangle(x0, y - 75, x1 - x0, 10); fill_ink(ctx, hexc('#3a3d44'), 3)

def flag_us(ctx, x, y, s=1.0, t=0.0):
    ctx.rectangle(x - 4, y, 8, 220*s); fill_ink(ctx, hexc('#d9d9d9'), 3)
    w, h = 120*s, 72*s
    for k in range(7):
        ctx.rectangle(x + 4, y + k*h/7, w, h/7); ctx.set_source_rgb(*((0.75, 0.15, 0.2) if k % 2 == 0 else (1, 1, 1))); ctx.fill()
    ctx.rectangle(x + 4, y, w*0.42, h*0.55); ctx.set_source_rgb(0.18, 0.22, 0.5); ctx.fill()
    ctx.rectangle(x + 4, y, w, h); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()

def flag_ca(ctx, x, y, s=1.0):
    ctx.rectangle(x - 4, y, 8, 220*s); fill_ink(ctx, hexc('#d9d9d9'), 3)
    w, h = 120*s, 64*s
    ctx.rectangle(x + 4, y, w, h); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    ctx.set_source_rgb(0.85, 0.12, 0.15)
    ctx.rectangle(x + 4, y, w*0.25, h); ctx.fill(); ctx.rectangle(x + 4 + w*0.75, y, w*0.25, h); ctx.fill()
    cx, cy = x + 4 + w/2, y + h/2
    ctx.move_to(cx, cy - h*0.32); ctx.line_to(cx + w*0.14, cy + h*0.05); ctx.line_to(cx, cy + h*0.3); ctx.line_to(cx - w*0.14, cy + h*0.05); ctx.close_path(); ctx.fill()
    ctx.rectangle(x + 4, y, w, h); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()

def truck(ctx, x, gy, tip=0.0, s=1.0, load=1.0):
    """dump truck facing left (dumps to the left), x = rear of the bed"""
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    rrect(ctx, 0, -120, 420, 50, 8); fill_ink(ctx, hexc('#3a3a42'), 5)                  # chassis
    rrect(ctx, 300, -270, 130, 160, 16); fill_ink(ctx, hexc('#d9a22e'), 5)              # cab (right)
    ctx.rectangle(325, -245, 80, 60); fill_ink(ctx, hexc('#bcd8ea'), 4)
    ctx.save(); ctx.translate(0, -120); ctx.rotate(-tip)                                # bed hinges at rear
    ctx.move_to(0, 0); ctx.line_to(290, 0); ctx.line_to(290, -130); ctx.line_to(-20, -130); ctx.close_path(); fill_ink(ctx, hexc('#c8701e'), 5)
    if load > 0.5:
        for k in range(6): chunk(ctx, 40 + k*42, -140 - 10*(k % 2), 26, k, '#8a837b')
    ctx.restore()
    for wx in (70, 360):
        ctx.arc(wx, -50, 50, 0, 6.3); fill_ink(ctx, hexc('#2a2a33'), 5)
        ctx.arc(wx, -50, 20, 0, 6.3); fill_ink(ctx, hexc('#c8ccd2'), 3)
    ctx.restore()

def coin(ctx, x, y, r, t, k=0, silver=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.55)
    ctx.arc(0, 0, r, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#c9ccd2' if silver else '#e8b83a'), 3)
    tw = (math.sin(t*4 + k*1.7) + 1)/2
    if tw > 0.85:
        a = (tw - 0.85)/0.15; ctx.set_source_rgba(1, 1, 1, a); ctx.set_line_width(4)
        ctx.move_to(x - r*1.2, y - r*0.6); ctx.line_to(x + r*1.2, y - r*0.6); ctx.move_to(x, y - r*1.8); ctx.line_to(x, y + r*0.6); ctx.stroke()

# ---------------------------------------------------------------- shots
def s_hook(ctx, t, lt):
    toff = char_t(0, "turned off") - T[0] + 0.2
    flow = 1 - sstep((lt - toff)/1.2)
    cam = (1.0 + lt*0.03, 0, -60)
    falls_scene(ctx, cam, t, flow=1.0, dry=sstep((lt - toff)/1.0), ys=YTOP + max(0, 0.5*2200*(lt - toff)**2) if lt > toff else None)
    def fg():
        railing(ctx, 1530)
        ang = -2.4*sstep((lt - toff + 0.8)/1.4)
        # valve on a post
        ctx.rectangle(548, 1410, 24, 140); fill_ink(ctx, hexc('#5a5a66'), 4)
        ctx.save(); ctx.translate(560, 1390); ctx.rotate(ang)
        ctx.arc(0, 0, 90, 0, 6.3); ctx.set_source_rgb(*INK); ctx.set_line_width(24); ctx.stroke()
        ctx.arc(0, 0, 90, 0, 6.3); ctx.set_source_rgb(*hexc('#c9362c')); ctx.set_line_width(14); ctx.stroke()
        for k in range(4):
            a = k*math.pi/2; ctx.move_to(0, 0); ctx.line_to(90*math.cos(a), 90*math.sin(a))
        ctx.set_source_rgb(*hexc('#c9362c')); ctx.set_line_width(12); ctx.stroke()
        ctx.arc(0, 0, 22, 0, 6.3); fill_ink(ctx, hexc('#8a2a22'), 4)
        ctx.restore()
        hardhat(ctx, 300, 1720, 440, 'strain' if lt > toff - 0.8 else 'smile', coat='#5a6b4a', helmet='#e8e8e0',
                arms=(-0.2, 1.0 + 0.25*math.sin(clamp(lt - toff + 0.8, 0, 1.4)*5)), look=1)
    layer(ctx, cam, 1.0, fg)

def s_two(ctx, t, lt):
    k = sstep((lt - 0.6)/2.2)
    cam = (lerp(1.0, 1.55, k), lerp(0, -250, k), lerp(0, -60, k))
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 200, 260, 1.0), cloud(ctx, 800, 180, 0.8)))
    def mid():
        treeline(ctx, 740, seed=4, col='#557a52')
        river_strip(ctx, 780, 960, t)
        rock_face(ctx, 960, 1260)
        # American Falls: small, straight (left)
        curtain(ctx, 70, 420, 960, 1260, t, 1.0, foam=False)
        talus(ctx, 70, 420, 1280, 110, seed=9)
        # Goat Island between
        ctx.rectangle(420, 900, 170, 380); fill_ink(ctx, hexc('#6f8f4a'), 4)
        for dx in (450, 505, 560): ctx.arc(dx, 880, 50, 0, 6.3); fill_ink(ctx, hexc('#3f6b4a'), 4)
        # Horseshoe Falls: big curved (right)
        ctx.save()
        ctx.move_to(590, 960); ctx.curve_to(700, 1040, 1000, 1040, 1100, 940); ctx.line_to(1100, 1300); ctx.line_to(590, 1300); ctx.close_path(); ctx.clip()
        curtain(ctx, 590, 1100, 900, 1300, t, 1.0, foam=False)
        ctx.restore()
        ctx.move_to(590, 960); ctx.curve_to(700, 1040, 1000, 1040, 1100, 940)
        ctx.set_source_rgba(1, 1, 1, 0.95); ctx.set_line_width(26); ctx.stroke()
        pool(ctx, 1280, t)
        for i in range(10):
            ctx.arc(600 + i*55, 1270 + 6*math.sin(t*5 + i), 46, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
        for i in range(6):
            ph = (t*0.3 + i/6) % 1
            ctx.arc(640 + i*85, 1200 - ph*380, 110 + 70*ph, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.35*(1 - ph)); ctx.fill()
        for i in range(7):
            ctx.arc(85 + i*55, 1255 + 5*math.sin(t*5 + i), 30, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.fill()
        flag_us(ctx, 140, 640, 0.9, t)
        flag_ca(ctx, 1000, 560, 0.9)
    layer(ctx, cam, 1.0, mid)

def s_rockfall(ctx, t, lt):
    cam = (1.25 + lt*0.04, 120, 80)
    tbs = [0.7, 1.9]
    falls_scene(ctx, cam, t, th=150)
    def mid():
        # dry rocky point on the right side of the edge, with blocks breaking off
        ctx.rectangle(860, YTOP - 60, 900, 660); fill_ink(ctx, hexc('#7f7263'), 5)
        for dx, r in ((920, 60), (1000, 75), (1090, 65)): ctx.arc(dx, YTOP - 90, r, 0, 6.3); fill_ink(ctx, hexc('#3f6b4a'), 4)
        for i, (bx, by, tb) in enumerate(((890, YTOP + 40, tbs[0]), (930, YTOP + 230, tbs[1]))):
            u = lt - tb
            crack = clamp((lt - tb + 0.6)/0.6)
            if u < 0:
                ctx.set_source_rgb(*INK); ctx.set_line_width(6)
                ctx.move_to(bx + 160, by - 50); ctx.line_to(bx + 140, by + 30); ctx.line_to(bx + 160, by + 110); ctx.stroke()
            else:
                y = by + 0.5*2600*u*u; x = bx - 120*u
                if y < YBOT + 40:
                    chunk(ctx, x + 70, y, 85, u*3, '#8a7a6a')
                else:
                    for k in range(8):
                        ctx.arc(bx - 40 + k*25, YBOT + 20 - 160*clamp(1 - (u - 0.65)*2.5)*abs(math.sin(k)), 22, 0, 6.3)
                        ctx.set_source_rgba(1, 1, 1, 0.9*clamp(1 - (u - 0.65)*2)); ctx.fill()
            if u < 0:
                chunk(ctx, bx + 70 - 14*crack, by + 30, 85, 0.0, '#8a7a6a')
    layer(ctx, cam, 1.0, mid)

def s_talus(ctx, t, lt):
    k = sstep(lt/4.0)
    cam = (1.0 + lt*0.03, 0, 40)
    falls_scene(ctx, cam, t, th=lerp(60, 330, k))

def s_engineers(ctx, t, lt):
    cam = (1.05 + lt*0.035, 0, 0)
    falls_scene(ctx, cam, t, th=330)
    def fg():
        railing(ctx, 1470)
        hardhat(ctx, 250, 1710, 480, 'scared', coat='#5a6b4a', helmet='#e8e8e0', arms=(-0.2, 0.25), prop=clipboard, look=1)
        hardhat(ctx, 800, 1710, 500, 'stern', coat='#41506b', helmet='#e8e8e0', arms=(-2.2 + 0.1*math.sin(lt*3), 0.1), look=-1)
    layer(ctx, cam, 1.0, fg)

def s_trucks(ctx, t, lt):
    cam = (1.0 + lt*0.035, 0, 60)
    gy = 1260; wl = 1340
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 200, 300, 1.0), cloud(ctx, 780, 230, 0.8)))
    def mid():
        treeline(ctx, 1150, seed=7, col='#557a52')
        # river (left) with current streaks
        ctx.rectangle(-1500, wl, 4100, 3000); fill_ink(ctx, hexc('#3f7fa8'), 5)
        ctx.set_source_rgba(1, 1, 1, 0.55); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(14):
            xx = ((k*173 - t*240) % 1700) - 500; yy = wl + 40 + (k*61 % 520)
            ctx.move_to(xx, yy); ctx.line_to(xx + 80, yy); ctx.stroke()
        # the growing rock dam in the water
        grow = clamp(lt/4.6)
        ctx.move_to(-1500, wl + 120); ctx.line_to(-1500, wl - 90*grow)
        ctx.line_to(340, wl - 110*grow - 10); ctx.line_to(380, wl + 140); ctx.close_path(); fill_ink(ctx, hexc('#7d766f'), 5)
        rnd = random.Random(4)
        for k in range(int(30*grow) + 4):
            chunk(ctx, rnd.uniform(-200, 360), wl - rnd.uniform(-10, 100*grow), rnd.uniform(20, 36), k)
        # bank (right)
        ctx.move_to(380, wl + 300); ctx.line_to(340, gy); ctx.line_to(2600, gy); ctx.line_to(2600, wl + 3000); ctx.line_to(380, wl + 3000); ctx.close_path(); fill_ink(ctx, hexc('#8a7d66'), 5)
        ctx.rectangle(340, gy, 2300, 20); fill_ink(ctx, hexc('#6f8f4a'), 3)
        # one truck at a time: drive in, tip, drive out
        cyc = 1.55; ph = (lt % cyc)/cyc; n = int(lt // cyc)
        if ph < 0.35: x = lerp(1150, 400, sstep(ph/0.35)); tip = 0; load = 1
        elif ph < 0.7: x = 400; tip = 0.75*math.sin(math.pi*(ph - 0.35)/0.35); load = clamp(1 - (ph - 0.45)/0.15)
        else: x = lerp(400, 1150, sstep((ph - 0.7)/0.3)); tip = 0; load = 0
        if 0.42 < ph < 0.75:
            u = (ph - 0.42)*cyc
            for k in range(6):
                uk = u - k*0.05
                if uk > 0: chunk(ctx, 385 - 60*uk - k*10, gy - 110 + 0.5*2400*uk*uk, 24, u*4 + k)
        truck(ctx, x, gy + 10, tip, 1.0, load)
    layer(ctx, cam, 1.0, mid)

def s_divert(ctx, t, lt):
    k = sstep((lt - 1.6)/2.2)
    cam = (1.0 + lt*0.03, lerp(-60, 120, k), 0)
    dam = sstep(lt/1.6)
    def mid():
        ctx.rectangle(-1500, -1500, 4100, 5000); ctx.set_source_rgb(*hexc('#6f9a55')); ctx.fill()
        ctx.translate(540, 1000); ctx.scale(0.66, 0.66); ctx.translate(-560, -1000)
        rnd = random.Random(2)
        for i in range(70):
            ctx.arc(rnd.uniform(-400, 1500), rnd.uniform(-300, 2200), rnd.uniform(22, 40), 0, 6.3); fill_ink(ctx, hexc('#3f6b4a'), 3)
        # gorge below the edges
        ctx.rectangle(-1500, 1480, 4100, 3000); fill_ink(ctx, hexc('#2e6a7a'), 5)
        # upper river
        ctx.move_to(200, -1500); ctx.line_to(940, -1500); ctx.line_to(1000, 760); ctx.line_to(150, 760); ctx.close_path(); fill_ink(ctx, hexc('#3f7fa8'), 5)
        # left channel to the American Falls
        ctx.move_to(150, 740); ctx.line_to(400, 740); ctx.line_to(360, 1480); ctx.line_to(60, 1480); ctx.close_path()
        ctx.set_source_rgb(*hexc('#3f7fa8')); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        # dried bed below the dam
        dry = sstep((lt - 1.0)/1.6)
        ctx.move_to(146, 960); ctx.line_to(388, 960); ctx.line_to(360, 1480); ctx.line_to(60, 1480); ctx.close_path()
        ctx.set_source_rgba(*hexc('#7a6a58'), dry); ctx.fill()
        # right channel to the Horseshoe
        ctx.move_to(520, 740); ctx.line_to(1000, 740); ctx.line_to(1080, 1380); ctx.curve_to(960, 1200, 640, 1220, 560, 1420); ctx.close_path(); fill_ink(ctx, hexc('#3f7fa8'), 5)
        ctx.move_to(1080, 1380); ctx.curve_to(960, 1200, 640, 1220, 560, 1420); ctx.set_source_rgba(1, 1, 1, 0.95); ctx.set_line_width(30); ctx.stroke()
        # flow dashes
        ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(8)
        for j in range(24):
            ph = (t*0.5 + j/24) % 1
            x = lerp(300, 820, (j*0.37) % 1) ; y = -200 + ph*960
            ctx.set_source_rgba(1, 1, 1, 0.7); ctx.move_to(x, y); ctx.line_to(x + 8, y + 60); ctx.stroke()
        for j in range(14):
            ph = (t*0.6 + j/14) % 1; v = (j*0.41) % 1
            x = lerp(620, 960, v) + ph*60; y = 780 + ph*(420 + 120*v)
            ctx.set_source_rgba(1, 1, 1, 0.75); ctx.move_to(x, y); ctx.line_to(x + 10, y + 60); ctx.stroke()
        for j in range(8):
            ph = (t*0.6 + j/8) % 1
            x = lerp(200, 330, (j*0.37) % 1) - ph*40; y = 1000 + ph*440
            ctx.set_source_rgba(1, 1, 1, 0.75*(1 - dry)); ctx.move_to(x, y); ctx.line_to(x - 4, y + 60); ctx.stroke()
        # the dam: rock band across the left channel
        if dam > 0:
            ctx.move_to(146, 910); ctx.line_to(146 + 245*dam, 910); ctx.line_to(146 + 245*dam, 990); ctx.line_to(146, 990); ctx.close_path(); fill_ink(ctx, hexc('#8a837b'), 5)
            rnd2 = random.Random(6)
            for i in range(int(10*dam)): chunk(ctx, 160 + i*24, 950 + rnd2.uniform(-14, 14), 24, i)
        # Goat Island
        ctx.move_to(420, 760); ctx.curve_to(520, 720, 540, 900, 540, 1000); ctx.line_to(560, 1420); ctx.line_to(360, 1480); ctx.line_to(400, 760); ctx.close_path(); fill_ink(ctx, hexc('#6f9a55'), 5)
        for (x, y) in ((450, 860), (480, 1000), (450, 1150), (490, 1300)): ctx.arc(x, y, 36, 0, 6.3); fill_ink(ctx, hexc('#3f6b4a'), 3)
        # mist at the Horseshoe
        for i in range(7):
            ph = (t*0.35 + i/7) % 1
            ctx.arc(620 + i*70, 1420 - ph*200, 80 + 50*ph, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.4*(1 - ph)); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_quiet(ctx, t, lt):
    u = lt - 0.15
    cam = (1.08 + lt*0.04, 0, 0)
    ys = YTOP + (0.5*2200*u*u if u > 0 else 0)
    falls_scene(ctx, cam, t, flow=1.0, ys=ys, dry=sstep(u/1.2), wet=sstep(u/1.2), th=330)

def drips(ctx, t, n=14, y0=YTOP, y1=YBOT, seed=3, a=1.0):
    rnd = random.Random(seed)
    for k in range(n):
        x = rnd.uniform(WX0 + 20, WX1 - 20); sp = rnd.uniform(0.7, 1.3); ph = (t*0.8*sp + rnd.random()) % 1
        y = y0 + 6 + ph*ph*(y1 - y0)
        ctx.move_to(x, y - 22); ctx.curve_to(x + 12, y, x + 12, y + 14, x, y + 14); ctx.curve_to(x - 12, y + 14, x - 12, y, x, y - 22)
        ctx.close_path(); fill_ink(ctx, hexc('#9fd0ea'), 3)
        ctx.set_source_rgba(0.1, 0.1, 0.15, 0.25*a); ctx.set_line_width(10)
        ctx.move_to(x, y0); ctx.line_to(x, y0 + 60 + (k % 3)*40); ctx.stroke()

def s_dry(ctx, t, lt):
    cam = (1.45 + lt*0.04, 0, -120)
    falls_scene(ctx, cam, t, flow=0, dry=1.0, wet=1.0, th=330)
    layer(ctx, cam, 1.0, lambda: drips(ctx, t))

def s_crowd(ctx, t, lt):
    cam = (1.04 + lt*0.025, 0, 0)
    falls_scene(ctx, cam, t, flow=0, dry=1.0, wet=0.8, th=330)
    def fg():
        railing(ctx, 1500)
        cols = ['#41506b', '#c9665a', '#3d6b52', '#a65b3c', '#7a4a6b']
        hats = ['cap', 'bonnet', None, 'bowler', 'bonnet']
        for i in range(3):
            x = 240 + i*300; ht = 390 + (i % 2)*20
            def cam_prop(c2, ex, ey, hh):
                rrect(c2, ex - 6, ey - 34, 66, 46, 8); fill_ink(c2, hexc('#2c2a2e'), 3)
                c2.arc(ex + 26, ey - 10, 13, 0, 6.3); fill_ink(c2, hexc('#9fc0d8'), 2.5)
                if int(t*3 + i) % 5 == 0: c2.arc(ex + 50, ey - 30, 10, 0, 6.3); c2.set_source_rgb(1, 1, 0.8); c2.fill()
            arms = (-0.2, 2.15) if i == 1 else (-0.15, 0.15)
            person(ctx, x, 1720 + (i % 2)*10, ht, cols[i], hats[i], ('smile', 'smile', 'neutral')[i], arms=arms,
                   prop=cam_prop if i == 1 else None, look=0.5*math.sin(t + i), blink=((int(t*10) + i*7) % 23 == 0))
    layer(ctx, cam, 1.0, fg)

def s_lucky(ctx, t, lt):
    tu = T[11] - T[10]
    unl = lt > tu
    cam = (1.04 + lt*0.02, 0, 0)
    falls_scene(ctx, cam, t, flow=0, dry=1.0, wet=0.6, th=330, glow=(0.5 + 0.5*math.sin((lt - tu)*5)) if unl and lt > tu + 0.9 else 0.0)
    def fg():
        railing(ctx, 1420)
        hardhat(ctx, 760, 1660, 480, ('shock' if unl else 'smile'), coat='#41506b', helmet='#e8e8e0',
                arms=(-2.3, 0.1) if unl else (-0.2, 0.25), prop=None if unl else clipboard, look=-1)
    layer(ctx, cam, 1.0, fg)

def s_books(ctx, t, lt):
    cam = (1.04 + lt*0.02, 0, 0)
    tp = char_t(12, "Pull") - T[12] + 0.1
    pull = sstep((lt - tp)/0.6)
    def mid():
        ctx.set_source_rgb(*hexc('#e8d7b4')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        ctx.set_source_rgba(*hexc('#c7b28a'), 0.6)
        for i in range(-10, 30): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()
        ctx.rectangle(-1000, 1640, 3000, 1200); fill_ink(ctx, hexc('#8a5a36'))
        # shelf
        ctx.rectangle(-400, 1250, 1160, 34); fill_ink(ctx, hexc("#a0703e"), 5)
        for bx in (40, 700): ctx.move_to(bx, 1284); ctx.line_to(bx + 50, 1284); ctx.line_to(bx, 1360); ctx.close_path(); fill_ink(ctx, hexc('#7a4a2c'), 4)
        # row of books leaning right onto the end books
        cols = ['#c9362c', '#3f6fa8', '#d9a22e', '#3d6b52', '#7a4a6b', '#a65b3c', '#41506b', '#c9665a']
        n = 8; w = 52; x0 = -50
        fall = sstep((lt - tp - 0.35)/0.9)
        for i in range(n):
            # sequential slide/topple, rightmost first
            d = clamp(fall*1.6 - (n - 1 - i)*0.08)
            ang = lerp(0.18, 0.75, d)
            px = x0 + i*w + w + d*30
            ctx.save(); ctx.translate(px + (n - 1 - i)*0, 1250); ctx.rotate(ang)
            ctx.rectangle(-w + 6, -230 + (i % 3)*20, w - 6, 230 - (i % 3)*20); fill_ink(ctx, hexc(cols[i]), 4)
            ctx.set_source_rgba(1, 1, 1, 0.5); ctx.rectangle(-w + 14, -170 + (i % 3)*20, w - 22, 10); ctx.fill()
            ctx.restore()
        # the person: left arm reaches left to the end books and pulls them away (to the right, toward him)
        aa = lerp(-1.22, -1.9, pull)
        px_, gy_ = 800, 1640; ht = 700; hh = ht/3.5; tw = hh*0.82
        sx = px_ - tw*0.42; sy = gy_ - 1.45*hh - 1.05*hh + hh*0.18
        angv = -0.35 + aa
        hx = sx + math.sin(angv)*hh*1.15; hy = sy + math.cos(angv)*hh*1.15
        person(ctx, px_, gy_, ht, '#5c7fa3', 'glasses', 'smile', arms=(aa, 0.1), look=-1)
        # end books (a short stack held upright) in the hand
        ex = lerp(x0 + n*w + 60, hx, 1.0)
        for j in range(3):
            ctx.rectangle(hx - 104 + j*34, lerp(1250, hy + 10, pull) - 200 + (j % 2)*20, 32, 200 - (j % 2)*20); fill_ink(ctx, hexc(['#2f5e7e', '#8a4b3a', '#5a6b4a'][j]), 4)
        ctx.arc(hx, hy, hh*0.1, 0, 6.3); ctx.set_source_rgb(*PLUM); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_brace(ctx, t, lt):
    cam = (1.05 + lt*0.035, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky_day(ctx))
    def mid():
        gy = 1500
        # cross-section: hard cap rock on top, softer rock below, talus wedge at the foot (left)
        ctx.move_to(420, 700); ctx.line_to(2600, 700); ctx.line_to(2600, 3000); ctx.line_to(560, 3000); ctx.line_to(560, 900); ctx.close_path(); fill_ink(ctx, hexc('#6a5d50'), 6)
        ctx.rectangle(400, 640, 2300, 120); fill_ink(ctx, hexc('#9a8a76'), 6)
        ctx.rectangle(400, 560, 2300, 80); ctx.set_source_rgb(*hexc('#7a6a58')); ctx.fill()
        ctx.set_source_rgba(0, 0, 0, 0.22); ctx.set_line_width(4)
        for k in range(1, 9): ctx.move_to(560, 760 + k*85); ctx.line_to(2600, 760 + k*85); ctx.stroke()
        # pool
        ctx.rectangle(-1500, gy, 2100, 3000); fill_ink(ctx, hexc('#2e6a7a'), 5)
        # talus wedge
        ctx.move_to(-100, gy + 10); ctx.line_to(560, 980); ctx.line_to(560, gy + 10); ctx.close_path(); fill_ink(ctx, hexc('#6d665f'), 5)
        rnd = random.Random(7)
        for k in range(26):
            y = rnd.uniform(1030, gy); xmax = 560; xmin = lerp(560, -100, (y - 980)/(gy - 980))
            chunk(ctx, rnd.uniform(xmin + 30, xmax - 30), y, rnd.uniform(26, 44), k, ['#8a837b', '#77706a', '#9a938a'][k % 3])
        # push arrows from the wedge into the cliff (pulse)
        a = 0.5 + 0.5*math.sin(lt*5)
        for k, y in enumerate((1100, 1250, 1400)):
            x = 380 + 30*a + (k - 1)*20
            ctx.move_to(x, y - 26); ctx.line_to(x + 110, y - 26); ctx.line_to(x + 110, y - 52); ctx.line_to(x + 170, y); ctx.line_to(x + 110, y + 52); ctx.line_to(x + 110, y + 26); ctx.line_to(x, y + 26); ctx.close_path()
            fill_ink(ctx, hexc('#f2c230'), 5)
    layer(ctx, cam, 1.0, mid)

def s_bolt(ctx, t, lt):
    tn = char_t(14, "November") - T[14] - 0.2
    if lt < tn:
        cam = (1.35 + lt*0.04, 0, 160)
        falls_scene(ctx, cam, t, flow=0, dry=1.0, wet=0.4, th=330, bolts=clamp(lt/tn + 0.2))
        def mid():
            for i, (x, fy) in enumerate(((330, 1150), (700, 1060))):
                def drill(c2, ex, ey, hh):
                    rrect(c2, ex - 18, ey - 90, 40, 100, 10); fill_ink(c2, hexc('#c9362c'), 4)
                    c2.move_to(ex + 2, ey - 90); c2.line_to(ex + 2 + 3*math.sin(t*40), ey - 140); c2.set_source_rgb(*INK); c2.set_line_width(8); c2.stroke()
                hardhat(ctx, x, fy, 300, 'strain', arms=(-0.2, 2.2 + 0.06*math.sin(t*20 + i)), prop=drill, look=1)
        layer(ctx, cam, 1.0, mid)
    else:
        u = lt - tn
        cam = (1.02 + lt*0.03, 0, 0)
        ye = YTOP + 0.5*2200*u*u
        falls_scene(ctx, cam, t, flow=1.0, dry=1 - sstep(u/0.4), ye=ye, th=330)

def s_sensors(ctx, t, lt):
    cam = (1.06 + lt*0.035, 0, 0)
    falls_scene(ctx, cam, t, flow=1.0, th=330, sky_fn=sky_gold, sensors=1.0)

def s_coins(ctx, t, lt):
    cam = (1.05 + lt*0.035, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_gold(ctx), cloud(ctx, 160, 260, 1.0, (1, 0.95, 0.88)), cloud(ctx, 760, 170, 0.8, (1, 0.95, 0.88))))
    def mid():
        treeline(ctx, 820, seed=11, col='#557a52')
        ctx.rectangle(-1500, 860, 4100, 3000)
        g = cairo.LinearGradient(0, 860, 0, 1900); g.add_color_stop_rgb(0, *hexc('#8a7a64')); g.add_color_stop_rgb(1, *hexc('#6d5f4e'))
        ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        rnd = random.Random(13)
        for k in range(5):
            ctx.save(); ctx.translate(rnd.uniform(0, 1080), rnd.uniform(950, 1300)); ctx.scale(1, 0.3)
            ctx.arc(0, 0, rnd.uniform(70, 120), 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#4f86a8'), 3)
        for k in range(30): chunk(ctx, rnd.uniform(-100, 1180), rnd.uniform(900, 1800), rnd.uniform(16, 34), k, '#7d766f')
        for k in range(40):
            coin(ctx, rnd.uniform(40, 1040), rnd.uniform(1000, 1850), rnd.uniform(14, 20), t, k, silver=(k % 3 == 0))
        def held(c2, ex, ey, hh):
            coin(c2, ex, ey - 34, 30, t*2, 1)
        person(ctx, 330, 1640, 520, '#c9665a', 'bonnet', 'smile', arms=(-0.2, 2.3), prop=held, look=0.6)
        person(ctx, 780, 1700, 520, '#41506b', 'cap', 'smile', arms=(-0.3, 0.3), look=-0.8)
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_two), (T[2]-0.1, s_rockfall), (T[3]-0.1, s_talus), (T[4]-0.1, s_engineers),
         (T[5]-0.1, s_trucks), (T[6]-0.1, s_divert), (T[7]-0.1, s_quiet), (T[8]-0.1, s_dry), (T[9]-0.1, s_crowd),
         (T[10]-0.1, s_lucky), (T[12]-0.1, s_books), (T[13]-0.1, s_brace), (T[14]-0.1, s_bolt),
         (T[15]-0.1, s_sensors), (T[16]-0.1, s_coins), (END, None)]

_tb = [T[2] - 0.1 + 0.7, T[2] - 0.1 + 1.9]
_land = [_tb[0] + 0.66, _tb[1] + 0.53]
_tp12 = char_t(12, "Pull") + 0.1
KICKS += [(_land[0], 14), (_land[1], 12), (_tp12 + 0.6, 8)]
RUMBLE = [(T[5] - 0.1, T[6] - 0.1, 2.5)]
