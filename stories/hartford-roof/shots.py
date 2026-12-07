# ---------------------------------------------------------------- story: The Hartford Civic Center roof collapse (1978)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)

FLASH_AT = [T[1] - 0.05]
KICKS = []
RUMBLE = []

GY = 1250            # top of court / front row base (interior)
ROOF_Y = 540         # top chord of the roof (interior)
ROOF_D = 110
COLS = (80, 1000)
NIGHT = ('#23264f', '#7a5f86')
DAY = ('#3e7fd2', '#b8d0ec')
FANC = ['#41506b', '#7a4a6b', '#3d6b52', '#a65b3c', '#5c7fa3', '#c9665a', '#2e6f8e', '#8a6b2e']

# ---------------------------------------------------------------- hero: the space-frame roof
def roof(ctx, x0, x1, y, D=ROOF_D, sag=0.0, fold=0.0, snow=0.0, buckle=None, col='#9aa6b2',
         strong=False, red=(), redp=0.0, board=False, t=0.0, fold_depth=850, fold_w=440):
    cx = (x0 + x1)/2; half = (x1 - x0)/2
    def disp(x):
        u = (x - cx)/half
        s = sag*90*(1 - u*u)
        f = fold*fold_depth*max(0.0, 1 - abs(x - cx)/fold_w)**1.3
        return s + f
    step = 70 if not strong else 80
    xs = [x0 + i*20 for i in range(int((x1 - x0)/20) + 1)]
    def chord(off, dy, lw, c):
        ctx.move_to(xs[0] + off[0], y + dy + disp(xs[0]) + off[1])
        for x in xs[1:]: ctx.line_to(x + off[0], y + dy + disp(x) + off[1])
        ctx.set_source_rgb(*c); ctx.set_line_width(lw); ctx.stroke()
    def members(off, lw, c, inkw):
        n = int((x1 - x0)/step)
        for i in range(n):
            xa = x0 + i*step; xm = xa + step/2; xb = xa + step
            for (pa, pb, k) in (((xa, 0), (xm, D), 2*i), ((xm, D), (xb, 0), 2*i + 1)):
                ax, ay = pa[0] + off[0], y + pa[1] + disp(pa[0]) + off[1]
                bx, by = pb[0] + off[0], y + pb[1] + disp(pb[0]) + off[1]
                b = 0.0
                if buckle is not None: b = buckle(k) if callable(buckle) else buckle
                b = max(b, fold*1.2 if abs(xm - cx) < fold_w else 0)
                rnd = random.Random(k*7 + 3)
                bow = b*rnd.uniform(18, 40)*(1 if k % 2 else -1)
                mx, my = (ax + bx)/2 + bow, (ay + by)/2 + bow*0.3
                for w_, cc in ((inkw, INK), (lw, c)):
                    ctx.move_to(ax, ay); ctx.curve_to(mx, my, mx, my, bx, by)
                    ctx.set_source_rgb(*cc); ctx.set_line_width(w_); ctx.stroke()
            if strong:
                for w_, cc in ((inkw, INK), (lw, c)):
                    ctx.move_to(xa + off[0], y + disp(xa) + off[1]); ctx.line_to(xa + off[0], y + D + disp(xa) + off[1])
                    ctx.set_source_rgb(*cc); ctx.set_line_width(w_); ctx.stroke()
    ctx.save(); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    base = hexc(col); back = mixc(base, (0.15, 0.13, 0.3), 0.45)
    # back layer (depth)
    members((26, -24), 5, back, 9)
    chord((26, -24), 0, 9, back); chord((26, -24), D, 9, back)
    # front layer
    members((0, 0), 7 if not strong else 10, base, 14 if not strong else 18)
    for dy in (0, D):
        chord((0, 0), dy, 20 if not strong else 28, INK)
        chord((0, 0), dy, 11 if not strong else 17, mixc(base, (1, 1, 1), 0.15))
    # snow load on top
    if snow > 0:
        top = [(x, y + disp(x) - 6) for x in xs]
        ctx.move_to(*top[0])
        for x, yy in top: ctx.line_to(x, yy)
        for x, yy in reversed(top): ctx.line_to(x, yy - snow*60 - 10*snow*math.sin(x*0.05))
        ctx.close_path(); fill_ink(ctx, (0.96, 0.97, 1.0), 4)
    # weak spots
    for rx in red:
        ry = y + D/2 + disp(rx)
        a = 0.5 + 0.5*math.sin(redp*7)
        g = cairo.RadialGradient(rx, ry, 5, rx, ry, 90)
        g.add_color_stop_rgba(0, 1, 0.2, 0.1, 0.85*a); g.add_color_stop_rgba(1, 1, 0.2, 0.1, 0)
        ctx.set_source(g); ctx.arc(rx, ry, 90, 0, 6.3); ctx.fill()
    # hanging scoreboard
    if board:
        by = min(y + D + disp(cx), GY + 150)
        ctx.set_source_rgb(*INK); ctx.set_line_width(5)
        ctx.move_to(cx - 60, by); ctx.line_to(cx - 60, by + 40); ctx.move_to(cx + 60, by); ctx.line_to(cx + 60, by + 40); ctx.stroke()
        rrect(ctx, cx - 110, by + 40, 220, 110, 12); fill_ink(ctx, hexc('#2b2f3a'), 5)
        for j in range(3):
            for i in range(6):
                on = (i*3 + j + int(t*3)) % 5 != 0
                ctx.arc(cx - 75 + i*30, by + 70 + j*26, 7, 0, 6.3)
                ctx.set_source_rgb(*(hexc('#ffd27a') if on else hexc('#4a4f5c'))); ctx.fill()
    ctx.restore()
    return disp

def column(ctx, x, ytop, ybot, w=80):
    ctx.rectangle(x - w/2, ytop, w, ybot - ytop)
    g = cairo.LinearGradient(x - w/2, 0, x + w/2, 0)
    g.add_color_stop_rgb(0, *hexc('#d8d2c4')); g.add_color_stop_rgb(1, *hexc('#8f8a9c'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()

def snowfall(ctx, t, n=110, sp=170, seed=1, a=1.0):
    rnd = random.Random(seed)
    for k in range(n):
        x0 = rnd.random()*1200 - 60; y0 = rnd.random()*2100; r = 4 + rnd.random()*6; v = sp*(0.6 + rnd.random()*0.8)
        yy = (y0 + t*v) % 2100 - 90; xx = x0 + 30*math.sin(t*1.3 + k)
        ctx.arc(xx, yy, r, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.85*a); ctx.fill()

def dust(ctx, x, y, u, big=1.0):
    if u <= 0 or u > 3.5: return
    a = clamp(1 - u/3.5)
    rnd = random.Random(5)
    for k in range(14):
        ang = rnd.uniform(math.pi*1.05, math.pi*1.95) if k % 3 else rnd.uniform(0, math.pi*2)
        d = (120 + 420*rnd.random())*sstep(min(1, u/1.2))*big
        px = x + math.cos(ang)*d*1.4; py = y + math.sin(ang)*d*0.5 - 40*u
        r = (90 + 80*rnd.random())*big*(0.6 + 0.4*sstep(min(1, u)))
        g = cairo.RadialGradient(px, py, r*0.2, px, py, r)
        g.add_color_stop_rgba(0, 0.78, 0.74, 0.68, 0.75*a); g.add_color_stop_rgba(1, 0.78, 0.74, 0.68, 0)
        ctx.set_source(g); ctx.arc(px, py, r, 0, 6.3); ctx.fill()

def stands(ctx, gy, t, fans=0.0, cheer=0.0, seed=2):
    rnd = random.Random(seed)
    for r in range(5, -1, -1):
        ry = gy - r*68
        ctx.rectangle(-300, ry - 68, 1700, 68)
        g = cairo.LinearGradient(0, ry - 68, 0, ry)
        c = mixc(hexc('#b7b0a2'), hexc('#6f6a80'), r/7)
        g.add_color_stop_rgb(0, *c); g.add_color_stop_rgb(1, *mixc(c, (0, 0, 0), 0.25))
        ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
        for i in range(-3, 22):
            x = i*62 + (31 if r % 2 else 0)
            if fans > 0 and rnd.random() < fans:
                ci = rnd.randrange(8); ph = rnd.random()*6
                up = cheer*(0.5 + 0.5*math.sin(t*9 + ph))
                arms = (-0.2 - 2.4*up, 0.2 + 2.4*up) if cheer > 0 else None
                person(ctx, x, ry + 22, 150, FANC[ci], ['cap', None, 'bonnet', None, 'glasses', None][ci % 6],
                       'smile' if cheer > 0 else 'neutral', arms=arms, legs_hidden=1, look=rnd.uniform(-1, 1))
            else:
                rnd.random(); rnd.random(); rnd.random()
            rrect(ctx, x - 24, ry - 34, 48, 34, 6); fill_ink(ctx, hexc('#3d6b9e'), 3)

def court(ctx, gy):
    ctx.rectangle(-300, gy, 1700, 420)
    g = cairo.LinearGradient(0, gy, 0, gy + 420); g.add_color_stop_rgb(0, *hexc('#d9a466')); g.add_color_stop_rgb(1, *hexc('#b9824a'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgba(0.45, 0.25, 0.1, 0.25); ctx.set_line_width(3)
    for k in range(1, 7): ctx.move_to(-300, gy + k*60); ctx.line_to(1400, gy + k*60); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(7)
    ctx.move_to(540, gy + 30); ctx.line_to(540, gy + 400); ctx.stroke()
    ctx.save(); ctx.translate(540, gy + 215); ctx.scale(1, 0.35); ctx.arc(0, 0, 130, 0, 6.3); ctx.restore(); ctx.stroke()
    ctx.rectangle(-300, gy + 420, 1700, 1200); fill_ink(ctx, hexc('#3b3346'), 5)   # front barrier / floor edge
    ctx.rectangle(-300, gy + 420, 1700, 26); fill_ink(ctx, hexc('#c25a3a'), 4)

def hoop(ctx, x, gy, d=1):
    ctx.move_to(x, gy + 330); ctx.line_to(x, gy - 140); ctx.line_to(x + d*70, gy - 140)
    ctx.set_source_rgb(*INK); ctx.set_line_width(16); ctx.stroke()
    ctx.move_to(x, gy + 330); ctx.line_to(x, gy - 140); ctx.line_to(x + d*70, gy - 140)
    ctx.set_source_rgb(*hexc('#5a5f6e')); ctx.set_line_width(8); ctx.stroke()
    rrect(ctx, x + d*70 - 10, gy - 240, 20, 150, 4); fill_ink(ctx, (0.95, 0.96, 0.98), 4)
    ctx.save(); ctx.translate(x + d*125, gy - 150); ctx.scale(1, 0.3); ctx.arc(0, 0, 45, 0, 6.3); ctx.restore()
    ctx.set_source_rgb(*hexc('#e0572a')); ctx.set_line_width(7); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(3)
    for k in range(5):
        ctx.move_to(x + d*125 - 40 + k*20, gy - 148); ctx.line_to(x + d*125 - 25 + k*12, gy - 90); ctx.stroke()

def ball(ctx, x, y, r=26, rot=0.0):
    ctx.arc(x, y, r, 0, 6.3); fill_ink(ctx, hexc('#e0702a'), 4)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.set_source_rgb(*INK); ctx.set_line_width(3)
    ctx.move_to(-r, 0); ctx.line_to(r, 0); ctx.move_to(0, -r); ctx.line_to(0, r); ctx.stroke()
    ctx.restore()

def backwall(ctx, night=False):
    ctx.rectangle(-300, ROOF_Y + ROOF_D - 20, 1700, GY - 5*68 - (ROOF_Y + ROOF_D) + 30)
    g = cairo.LinearGradient(0, ROOF_Y, 0, GY - 400)
    c = hexc('#4a4560') if not night else hexc('#2a2840')
    g.add_color_stop_rgb(0, *c); g.add_color_stop_rgb(1, *mixc(c, (1, 1, 1), 0.12))
    ctx.set_source(g); ctx.fill()
    # light fixtures
    for i in range(6):
        x = 120 + i*170
        ctx.arc(x, ROOF_Y + ROOF_D + 60, 16, 0, 6.3)
        ctx.set_source_rgb(*(hexc('#fff2c0') if not night else hexc('#5a5670'))); ctx.fill()

def interior(ctx, t, sag=0.0, fold=0.0, snow=0.0, fans=0.0, cheer=0.0, night=False, sky_cols=NIGHT,
             buckle=None, red=(), redp=0.0, board=True, extra=None):
    sky(ctx, *sky_cols, -200, ROOF_Y + 200)
    backwall(ctx, night)
    stands(ctx, GY, t, fans, cheer)
    court(ctx, GY)
    hoop(ctx, 250, GY, 1); hoop(ctx, 830, GY, -1)
    if extra: extra()
    for x in COLS: column(ctx, x, ROOF_Y + ROOF_D - 10, GY + 420)
    roof(ctx, -150, 1230, ROOF_Y, sag=sag, fold=fold, snow=snow, buckle=buckle, red=red, redp=redp, board=board, t=t)
    if night:
        ctx.set_source_rgba(0.04, 0.05, 0.2, 0.35); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()

def exterior(ctx, t, gy, sag=0.0, fold=0.0, snow=0.0, night=True, lit=False, ry=None):
    ry = 900 if ry is None else ry
    # walls
    ctx.rectangle(60, ry + ROOF_D - 10, 960, gy - ry - ROOF_D + 10)
    g = cairo.LinearGradient(60, 0, 1020, 0); g.add_color_stop_rgb(0, *hexc('#cfc8b8')); g.add_color_stop_rgb(1, *hexc('#9b95a6'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    for i in range(9):
        x = 110 + i*105
        ctx.rectangle(x, ry + ROOF_D + 20, 22, gy - ry - ROOF_D - 20); fill_ink(ctx, hexc('#b3ad9f'), 3)
    ctx.rectangle(60, gy - 230, 960, 110); fill_ink(ctx, hexc('#ffd27a') if lit else hexc('#3b4a63'), 4)
    for i in range(10):
        ctx.move_to(60 + i*96, gy - 230); ctx.line_to(60 + i*96, gy - 120)
    ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
    rrect(ctx, 470, gy - 120, 140, 120, 6); fill_ink(ctx, hexc('#4a3226'), 4)
    # roof, clipped at the wall top so a caved-in roof reads as a notch in the skyline
    ctx.save(); ctx.rectangle(-2000, -3000, 5000, 3000 + ry + ROOF_D + 4); ctx.clip()
    roof(ctx, 20, 1060, ry, sag=sag, fold=fold, snow=snow, fold_depth=420, fold_w=380, t=t)
    ctx.restore()
    ctx.move_to(60, ry + ROOF_D - 10); ctx.line_to(1020, ry + ROOF_D - 10); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()

def ground(ctx, gy, snow=0.0):
    ctx.rectangle(-2000, gy, 5000, 1500)
    g = cairo.LinearGradient(0, gy, 0, gy + 900)
    c0 = mixc(hexc('#8d8478'), (0.95, 0.96, 1.0), snow); g.add_color_stop_rgb(0, *c0); g.add_color_stop_rgb(1, *mixc(c0, (0.3, 0.3, 0.45), 0.3))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()

def lamp(ctx, x, gy, h=520):
    ctx.rectangle(x - 9, gy - h, 18, h); fill_ink(ctx, hexc('#3a3a42'), 3)
    g = cairo.RadialGradient(x, gy - h + 10, 5, x, gy - h + 10, 220)
    g.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.55); g.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
    ctx.set_source(g); ctx.arc(x, gy - h + 10, 220, 0, 6.3); ctx.fill()
    rrect(ctx, x - 30, gy - h - 10, 60, 30, 8); fill_ink(ctx, hexc('#ffe2a1'), 3)

def player(ctx, x, gy, ht, col, num_col, **kw):
    person(ctx, x, gy, ht, col, None, **kw)

# ---------------------------------------------------------------- shots
def s_hook(ctx, t, lt):
    tc = char_t(0, "fell down") - T[0]
    u = lt - tc
    fold = clamp(u/0.55)**2 if u > 0 else 0.0
    cam = (1.04 + lt*0.03, 0, 60)
    def mid():
        interior(ctx, t, sag=0.4 + 0.9*sstep(lt/max(0.5, tc)), fold=fold, snow=0.8, night=True, buckle=0.35*sstep(lt/max(0.5, tc)))
        dust(ctx, 540, GY + 100, u - 0.5, 1.4)
        if u > 1.2:
            bx = 560 + (u - 1.2)*180
            ball(ctx, min(bx, 900), GY + 330, 26, u*4)
    layer(ctx, cam, 1.0, mid)

def s_setting(ctx, t, lt):
    gy = 1500
    k = sstep(lt/4.5)
    ry = lerp(gy - ROOF_D - 10, 820, k)
    cam = (1.06 + lt*0.025, 0, 40)
    layer(ctx, cam, 0.2, lambda: (sky(ctx, *DAY, -600, 1500), cloud(ctx, 120, 260, 1.2), cloud(ctx, 760, 180, 1.0)))
    def mid():
        ground(ctx, gy)
        for x in (180, 900):
            # lift tower (lattice) next to the column
            tx = x + (70 if x < 500 else -70)
            for d in (-26, 26):
                ctx.move_to(tx + d, gy); ctx.line_to(tx + d, 700)
            ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()
            for j in range(16):
                yy = gy - j*50
                ctx.move_to(tx - 26, yy); ctx.line_to(tx + 26, yy - 50)
            ctx.set_source_rgb(*hexc('#e0a32e')); ctx.set_line_width(5); ctx.stroke()
            column(ctx, x, 820 + ROOF_D - 10, gy)
        roof(ctx, -60, 1140, ry, t=t)
        for i, x in enumerate((330, 540, 760)):
            person(ctx, x, gy + 260, 300, '#e07a2e', 'cap', 'smile' if k > 0.6 else 'neutral', arms=(-0.3, -2.4) if k > 0.9 else (-0.2, -1.2), look=(i - 1)*0.6)
    layer(ctx, cam, 1.0, mid)

def s_computer(ctx, t, lt):
    cam = (1.05 + lt*0.04, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#d8cfb4')); ctx.rectangle(-500, -500, 2100, 3000); ctx.fill()
        ctx.set_source_rgba(*hexc('#b9ad8a'), 0.55)
        for i in range(-6, 20): ctx.rectangle(i*90, -500, 40, 3000); ctx.fill()
        ctx.rectangle(-500, 1450, 2100, 1000); fill_ink(ctx, hexc('#7a6a58'))
        for i, x in enumerate((60, 330)):
            rrect(ctx, x, 620, 240, 830, 10); fill_ink(ctx, hexc('#c9ccd2'), 6)
            for j in range(2):
                cx, cy = x + 120, 760 + j*230
                ctx.arc(cx, cy, 88, 0, 6.3); fill_ink(ctx, hexc('#3a3a42'), 5)
                ctx.save(); ctx.translate(cx, cy); ctx.rotate(t*(3 if j else -2.5) + i)
                for s in range(3):
                    ctx.rotate(2.09); ctx.rectangle(-10, -70, 20, 45); ctx.set_source_rgb(*hexc('#8a8f99')); ctx.fill()
                ctx.restore()
                ctx.arc(cx, cy, 22, 0, 6.3); fill_ink(ctx, hexc('#d9d9d9'), 3)
            for j in range(10):
                on = (j*7 + int(t*6) + i) % 3 == 0
                ctx.arc(x + 40 + (j % 5)*40, 1260 + (j//5)*50, 11, 0, 6.3)
                ctx.set_source_rgb(*(hexc('#ff6a4a') if on else hexc('#6a6f7a'))); ctx.fill()
        # printer + printout with the roof plan and a check mark
        rrect(ctx, 600, 1180, 300, 270, 12); fill_ink(ctx, hexc('#b8bcc4'), 6)
        L = 120 + 380*sstep(lt/2.2)
        ctx.rectangle(630, 1190 - L, 240, L); fill_ink(ctx, (0.98, 0.97, 0.92), 4)
        if L > 300:
            ctx.save(); ctx.rectangle(630, 1190 - L, 240, L); ctx.clip()
            ctx.translate(750, 1190 - L + 120); ctx.scale(0.17, 0.17)
            roof(ctx, -560, 560, -55, t=t)
            ctx.restore()
            a = clamp((lt - 2.0)*3)
            ctx.set_source_rgba(0.15, 0.6, 0.25, a); ctx.set_line_width(16); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(700, 1190 - L + 230); ctx.line_to(740, 1190 - L + 270); ctx.line_to(810, 1190 - L + 190); ctx.stroke()
        person(ctx, 810, 1700, 600, '#5c7fa3', 'glasses', 'smile', arms=(-0.2, -1.4), look=-1)
    layer(ctx, cam, 1.0, mid)

def s_weak(ctx, t, lt):
    th = char_t(3, "heavier") - T[3]
    hv = sstep((lt - th)/0.8)
    cam = (1.55 + lt*0.04, 0, -330)
    layer(ctx, cam, 0.2, lambda: (sky(ctx, *DAY, -600, 1500), cloud(ctx, 200, 140, 1.1)))
    def mid():
        roof(ctx, -150, 1230, ROOF_Y, sag=0.15 + 0.35*hv, red=(340 if lt > 0.3 else -999, 560 if lt > 0.7 else -999, 760 if lt > 1.1 else -999),
             redp=lt, t=t)
        # heavy steel plates loading the roof
        for i, x in enumerate((340, 540, 740)):
            yy = lerp(-200, ROOF_Y - 70 + 0.15*90 + 0.35*90*hv*(1 - ((x - 540)/690)**2), sstep((lt - th - i*0.15)/0.45))
            rrect(ctx, x - 70, yy, 140, 64, 8); fill_ink(ctx, hexc('#5a5f6e'), 5)
            ctx.set_source_rgba(1, 1, 1, 0.3); ctx.rectangle(x - 60, yy + 10, 120, 8); ctx.fill()
        for x in COLS: column(ctx, x, ROOF_Y + ROOF_D - 10, 1400)
    layer(ctx, cam, 1.0, mid)

def s_sagging(ctx, t, lt):
    sag = lerp(0.2, 1.3, sstep(lt/2.2))
    cam = (1.12 + lt*0.03, 0, 140)
    def mid():
        def worker():
            def broom(c2, ex, ey, hh):
                c2.move_to(ex, ey - 40); c2.line_to(ex + 40, ey + 200); c2.set_source_rgb(*INK); c2.set_line_width(9); c2.stroke()
                c2.move_to(ex + 5, ey + 200); c2.line_to(ex + 85, ey + 190); c2.line_to(ex + 95, ey + 240); c2.line_to(ex + 5, ey + 250); c2.close_path(); fill_ink(c2, hexc('#c9a24a'), 4)
            person(ctx, 560 + 30*math.sin(lt*2), GY + 360, 380, '#6b5a8a', 'cap', 'bored', arms=(0.2, -0.3 + 0.2*math.sin(lt*6)), prop=broom)
        interior(ctx, t, sag=sag, sky_cols=DAY, extra=worker)
    layer(ctx, cam, 1.0, mid)

def s_snow(ctx, t, lt):
    gy = 1600
    sn = lerp(0.15, 1.0, sstep(lt/3.0))
    cam = (1.08 + lt*0.035, 0, 60)
    layer(ctx, cam, 0.2, lambda: sky(ctx, *NIGHT, -600, 1500))
    def mid():
        ground(ctx, gy, 0.6 + 0.4*sn)
        exterior(ctx, t, gy, sag=0.6 + 0.3*sn, snow=sn, ry=930)
        lamp(ctx, 20, gy + 40); lamp(ctx, 1060, gy + 40)
    layer(ctx, cam, 1.0, mid)
    snowfall(ctx, t, 140, 240, 3)

def s_game(ctx, t, lt):
    cam = (1.0 + lt*0.03, 0, 100)
    def mid():
        def play():
            bh = abs(math.sin(lt*5))
            px = 400 + 40*math.sin(lt*1.2)
            player(ctx, px, GY + 330, 380, '#2a4f9e', None, face='smile', arms=(-0.2, -0.9 + 0.3*bh), look=1)
            ball(ctx, px + 95, GY + 330 - 30 - 170*bh, 26, lt*3)
            player(ctx, 730, GY + 340, 380, '#8a2f3a', None, face='strain', arms=(-0.9, 0.9), look=-1)
        interior(ctx, t, sag=0.85, snow=1.0, fans=0.9, cheer=0.6, sky_cols=NIGHT, extra=play)
    layer(ctx, cam, 1.0, mid)
    snowfall(ctx, t, 30, 200, 4, 0.0)

def s_collapse(ctx, t, lt):
    tf = char_t(7, "folded") - T[7] + 0.1
    tc = char_t(7, "crashed") - T[7] - 0.05
    pre = 0.18*sstep((lt - tf)/0.6)
    fold = pre + (1 - pre)*clamp((lt - tc)/0.45)**2 if lt > tc else pre
    cam = (1.06 + lt*0.03, 0, 80)
    def mid():
        def clock():
            cx, cy = 540, GY - 5*68 - 120
            ctx.arc(cx, cy, 52, 0, 6.3); fill_ink(ctx, (0.92, 0.92, 0.88), 5)
            ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(cx, cy); ctx.line_to(cx + 28, cy); ctx.stroke()
            ctx.move_to(cx, cy); ctx.line_to(cx, cy - 40); ctx.stroke()
        interior(ctx, t, sag=0.9, fold=fold, snow=1.0, night=True, buckle=lambda k: (0.3 if k in (16, 19, 21) else 0.05)*sstep((lt - tf)/0.6), extra=clock)
        dust(ctx, 540, GY + 120, lt - tc - 0.35, 1.5)
    layer(ctx, cam, 1.0, mid)
    snowfall(ctx, t, 50, 260, 5, clamp((lt - tc - 0.3)*2))

def s_wreck(ctx, t, lt):
    ga = clamp((lt - 0.8)/0.8)*clamp((3.4 - lt)/0.8)
    cam = (1.12 + lt*0.03, lerp(-60, 60, sstep(lt/3.6)), 120)
    def mid():
        sky(ctx, '#ffb86b', '#f6d9a8', -200, ROOF_Y + 200)
        backwall(ctx, False)
        stands(ctx, GY, t, 0)
        if ga > 0:
            ctx.push_group(); stands(ctx, GY, t, 0.85, 0.5); ctx.pop_group_to_source(); ctx.paint_with_alpha(0.45*ga)
        court(ctx, GY)
        hoop(ctx, 250, GY, 1); hoop(ctx, 830, GY, -1)
        for x in COLS: column(ctx, x, ROOF_Y + ROOF_D - 10, GY + 420)
        roof(ctx, -150, 1230, ROOF_Y, sag=0.9, fold=1.0, snow=0.5, board=True, t=t)
        # light beams through the hole
        for k in range(3):
            ctx.move_to(420 + k*90, -100); ctx.line_to(500 + k*90, -100); ctx.line_to(620 + k*110, GY + 200); ctx.line_to(480 + k*110, GY + 200); ctx.close_path()
            ctx.set_source_rgba(1, 0.92, 0.7, 0.12); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_lucky(ctx, t, lt):
    gy = 1600
    cam = (1.1 + lt*0.035, 0, 60)
    layer(ctx, cam, 0.2, lambda: sky(ctx, '#ffb86b', '#f6d9a8', -600, 1500))
    def mid():
        ground(ctx, gy, 0.9)
        exterior(ctx, t, gy, sag=0.9, fold=1.0, snow=0.7, night=False, ry=930)
        # empty parking lot: just snow-covered lines and a lamp
        lamp(ctx, 20, gy + 40); lamp(ctx, 1060, gy + 40)
        ctx.set_source_rgba(0.4, 0.4, 0.55, 0.35); ctx.set_line_width(8)
        for i in range(8): ctx.move_to(40 + i*140, gy + 120); ctx.line_to(80 + i*140, gy + 300); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_hockey(ctx, t, lt):
    cam = (1.25 + lt*0.03, -110, 330)
    def mid():
        sky(ctx, *DAY, -200, ROOF_Y + 200)
        backwall(ctx, False); stands(ctx, GY, t, 0); court(ctx, GY)
        for x in COLS: column(ctx, x, ROOF_Y + ROOF_D - 10, GY + 420)
        roof(ctx, -150, 1230, ROOF_Y, sag=0.9, fold=1.0, snow=0.3, board=True, t=t)
        def stick(c2, ex, ey, hh):
            c2.move_to(ex, ey - 30); c2.line_to(ex + 30, ey + 260); c2.line_to(ex + 80, ey + 270)
            c2.set_source_rgb(*INK); c2.set_line_width(18); c2.stroke()
            c2.move_to(ex, ey - 30); c2.line_to(ex + 30, ey + 260); c2.line_to(ex + 80, ey + 270)
            c2.set_source_rgb(*hexc('#c9a24a')); c2.set_line_width(9); c2.stroke()
        droop = sstep((lt - 0.8)/0.8)
        px = 265; pgy = GY + 560
        person(ctx, px, pgy, 520, '#2e7d4f', None, 'bored' if droop > 0.5 else 'neutral', lean=0.08*droop, look=1, prop=stick)
        hh = 520/3.5; hy = pgy - 1.45*hh - 1.05*hh - 0.48*hh
        ctx.save(); ctx.translate(px, pgy); ctx.rotate(0.08*droop); ctx.translate(-px, -pgy)
        ctx.arc(px, hy - hh*0.1, hh*0.58, math.pi, 2*math.pi); ctx.close_path(); fill_ink(ctx, hexc('#2e7d4f'), 5, PLUM)
        ctx.restore()
        ctx.save(); ctx.translate(400, pgy + 10); ctx.scale(1, 0.35); ctx.arc(0, 0, 34, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#1f1d22'), 4)
    layer(ctx, cam, 1.0, mid)

def s_straw(ctx, t, lt):
    tq = char_t(11, "Squeeze") - T[11]
    cam = (1.08 + lt*0.03, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#e8d7b4')); ctx.rectangle(-500, -500, 2100, 3000); ctx.fill()
        ctx.set_source_rgba(*hexc('#c7b28a'), 0.6)
        for i in range(-6, 20): ctx.rectangle(i*90, -500, 40, 3000); ctx.fill()
        ctx.rectangle(-500, 1300, 2100, 1200); fill_ink(ctx, hexc('#8a5a36'))
        pull = sstep((lt - 0.6)/0.5)*(1 - sstep((lt - tq)/0.3))
        sq = sstep((lt - tq - 0.1)/0.5)
        half = 290 + 25*pull - 70*sq
        bow = 0 if sq < 0.25 else 300*sstep((sq - 0.25)/0.35)
        y = 1000
        def path():
            ctx.move_to(540 - half, y)
            ctx.curve_to(540 - half*0.4, y - bow*1.3, 540 + half*0.4, y - bow*1.3, 540 + half, y)
        ctx.set_line_cap(cairo.LINE_CAP_BUTT)
        path(); ctx.set_source_rgb(*INK); ctx.set_line_width(52); ctx.stroke()
        path(); ctx.set_source_rgb(0.98, 0.98, 0.98); ctx.set_line_width(42); ctx.stroke()
        path(); ctx.set_source_rgb(*hexc('#d8383a')); ctx.set_line_width(42); ctx.set_dash([26, 26]); ctx.stroke(); ctx.set_dash([])
        for s in (-1, 1):
            hx = 540 + s*(half + 40)
            ctx.move_to(hx, y + 30); ctx.line_to(hx + s*160, y + 1000)
            ctx.set_source_rgb(*PLUM); ctx.set_line_width(40); ctx.stroke()
            ctx.arc(hx, y, 52, 0, 6.3); fill_ink(ctx, hexc('#f3e3cf'), 5, PLUM)
            a = pull if lt < tq else sq
            if a > 0.05:
                if lt < tq: ax0, ax1 = hx - s*10, hx + s*100      # outward: pulling
                else: ax0, ax1 = hx + s*150, hx + s*60             # inward: squeezing
                yy = y - 150
                ctx.set_source_rgba(*hexc('#2f6fb0'), a); ctx.set_line_width(20); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
                dd = 1 if ax1 > ax0 else -1
                ctx.move_to(ax0, yy); ctx.line_to(ax1 - dd*20, yy); ctx.stroke()
                ctx.move_to(ax1 + dd*15, yy); ctx.line_to(ax1 - dd*35, yy - 35); ctx.line_to(ax1 - dd*35, yy + 35); ctx.close_path(); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_chain(ctx, t, lt):
    def bk(k):
        if k < 14 or k > 26: return 0.0
        j = abs(k - 20)
        return 1.5*sstep((lt - 0.4 - j*0.5)/0.35)
    cam = (2.0 + lt*0.03, 0, -330)
    layer(ctx, cam, 0.2, lambda: sky(ctx, *NIGHT, -600, 1500))
    def mid():
        roof(ctx, -150, 1230, ROOF_Y, sag=0.6 + 0.3*sstep(lt/4.5), snow=1.0, buckle=bk,
             red=[-150 + (k//2)*70 + 17.5 + (k % 2)*35 for k in range(14, 27) if 0.05 < bk(k) < 1.45], redp=lt*2, t=t)
    layer(ctx, cam, 1.0, mid)
    snowfall(ctx, t, 60, 200, 6)

def s_rebuild(ctx, t, lt):
    gy = 1500
    k = sstep((lt - 0.3)/2.8)
    ry = lerp(gy - 480, 700, k)
    cam = (1.06 + lt*0.03, 0, 30)
    layer(ctx, cam, 0.2, lambda: (sky(ctx, *DAY, -600, 1500), cloud(ctx, 160, 240, 1.1), cloud(ctx, 780, 160, 0.9)))
    def mid():
        ground(ctx, gy)
        for x in (180, 900): column(ctx, x, 700 + 150, gy, 90)
        roof(ctx, -60, 1140, ry, D=160, strong=True, col='#c25a3a', t=t)
        for i, x in enumerate((330, 750)):
            person(ctx, x, gy + 230, 330, '#e07a2e', 'cap', 'smile', arms=(-0.3, -2.5) if k > 0.95 else (-0.2, -1.0), look=(1 if i == 0 else -1))
    layer(ctx, cam, 1.0, mid)

def s_lesson(ctx, t, lt):
    cam = (1.05 + lt*0.03, 0, 90)
    def mid():
        ctx.set_source_rgb(*hexc('#cfd8c4')); ctx.rectangle(-500, -500, 2100, 3000); ctx.fill()
        ctx.rectangle(-500, 1500, 2100, 1000); fill_ink(ctx, hexc('#7a6a58'))
        rrect(ctx, 80, 380, 920, 640, 14); fill_ink(ctx, hexc('#6d4a2c'), 6)
        ctx.rectangle(110, 410, 860, 580); fill_ink(ctx, hexc('#2f5a46'), 4)
        ctx.set_source_rgba(0.96, 0.96, 0.92, 0.95); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        p1 = sstep((lt - 0.3)/1.0); p2 = sstep((lt - 1.4)/0.8); p3 = sstep((lt - 2.6)/1.0)
        # computer box with two check marks
        if p1 > 0:
            ctx.rectangle(170, 470, 200*p1, 150); ctx.stroke()
            ctx.rectangle(200, 495, 140*p1, 90); ctx.stroke()
        if p2 > 0:
            for j in range(2):
                bx = 420 + j*110
                ctx.move_to(bx, 545); ctx.line_to(bx + 30*min(1, p2*2), 545 + 30*min(1, p2*2))
                if p2 > 0.5: ctx.line_to(bx + 30 + 50*(p2 - 0.5)*2, 575 - 80*(p2 - 0.5)*2)
                ctx.stroke()
        # a bar braced so it can't bow
        if p3 > 0:
            ctx.move_to(200, 840); ctx.line_to(200 + 700*p3, 840); ctx.stroke()
            for j in range(4):
                if p3 > (j + 1)/5:
                    bx = 200 + j*175
                    ctx.move_to(bx, 840); ctx.line_to(bx + 175, 720); ctx.line_to(bx + 175, 840); ctx.stroke()
        person(ctx, 800, 1760, 620, '#7a4a6b', 'glasses', 'smile', arms=(-0.2, -2.3), look=-1)
        for i, x in enumerate((190, 410, 630)):
            person(ctx, x, 1960, 380, FANC[i + 2], ['cap', 'bonnet', None][i], 'neutral', legs_hidden=1, blink=((int(t*10) + i*5) % 21 == 0))
            rrect(ctx, x - 120, 1690, 240, 70, 8); fill_ink(ctx, hexc('#a0703e'), 5)
            ctx.rectangle(x - 100, 1760, 24, 300); fill_ink(ctx, hexc('#7a4a2c'), 4)
            ctx.rectangle(x + 76, 1760, 24, 300); fill_ink(ctx, hexc('#7a4a2c'), 4)
    layer(ctx, cam, 1.0, mid)

def s_win(ctx, t, lt):
    tw = char_t(15, "won") - T[15]
    cam = (1.0 + lt*0.03, 0, 100)
    sh = clamp((lt - tw + 0.9)/0.9)
    def mid():
        def play():
            px = 600
            shooting = sh > 0
            player(ctx, px, GY + 330, 380, '#2a4f9e', None, face='smile', arms=(-0.3, -2.7) if shooting else (-0.2, -0.9), look=1)
            if sh < 1:
                bx = lerp(px + 60, 830 - 125, sh); by = lerp(GY - 30, GY - 150, sh) - math.sin(sh*math.pi)*330
                if not shooting: bx, by = px + 95, GY + 300 - 170*abs(math.sin(lt*5))
                ball(ctx, bx, by, 26, lt*5)
            else:
                d = lt - tw
                ball(ctx, 830 - 125, min(GY - 120 + d*600, GY + 300), 26, lt*5)
            player(ctx, 320, GY + 340, 380, '#8a2f3a', None, face='shock' if sh >= 1 else 'strain', arms=(-0.9, 0.9), look=1)
        cheer = 0.3 + 0.7*clamp((lt - tw)*3)
        interior(ctx, t, sag=0.85, snow=1.0, fans=0.9, cheer=cheer, sky_cols=NIGHT, extra=play)
        if lt > tw:
            rnd = random.Random(8)
            for k in range(50):
                x = rnd.random()*1200 - 60; sp = 250 + rnd.random()*250
                y = -100 + (lt - tw)*sp + rnd.random()*300 + 600
                ctx.save(); ctx.translate(x + 20*math.sin(t*3 + k), y); ctx.rotate(t*4 + k)
                ctx.rectangle(-9, -5, 18, 10); ctx.set_source_rgb(*hexc(['#f2c230', '#2a4f9e', '#ffffff', '#e0572a'][k % 4])); ctx.fill()
                ctx.restore()
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_setting), (T[2]-0.1, s_computer), (T[3]-0.1, s_weak), (T[4]-0.1, s_sagging),
         (T[5]-0.1, s_snow), (T[6]-0.1, s_game), (T[7]-0.1, s_collapse), (T[8]-0.1, s_wreck),
         (T[9]-0.1, s_lucky), (T[10]-0.1, s_hockey), (T[11]-0.1, s_straw), (T[12]-0.1, s_chain),
         (T[13]-0.1, s_rebuild), (T[14]-0.1, s_lesson), (T[15]-0.1, s_win), (END, None)]

_hook_c = char_t(0, "fell down") - T[0] + 0.55
_col_c = char_t(7, "crashed") - 0.15 + 0.45
KICKS += [(_hook_c, 22), (_col_c, 26), (_col_c + 0.2, 14), (char_t(11, "Squeeze") + 0.35, 10),
          (char_t(3, "heavier") + 0.45, 9), (char_t(15, "won") + 0.05, 8)]
RUMBLE = [(_hook_c, _hook_c + 1.4, 6), (_col_c, _col_c + 2.0, 7)]
