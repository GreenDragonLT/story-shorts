# ---------------------------------------------------------------- story: The Wobbly Bridge (London Millennium Bridge, 2000)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)

FLASH_AT = [T[1] - 0.05]
KICKS = []
RUMBLE = []
ALU = '#c9ccd1'      # aluminium deck
STEEL = '#8e959e'
WATER = '#4d7690'
COATS = ['#41506b', '#c9665a', '#3d6b52', '#a65b3c', '#5c7fa3', '#7a4a6b', '#d9a441', '#2f6f78']
HATS = ['cap', None, 'bonnet', None, 'cap', 'glasses', None, 'bowler']
W_SW = 2*math.pi*0.8     # sway frequency

def day_sky(ctx): sky(ctx, '#3e7fd2', '#b8d0ec', -700, 1100)
def gold_sky(ctx): sky(ctx, '#ffb86b', '#f6d9a8', -700, 1100)

# ---------------------------------------------------------------- landmarks
def st_pauls(ctx, x, by, s=1.0, col='#e6dcc6'):
    ctx.save(); ctx.translate(x, by); ctx.scale(s, s)
    ctx.rectangle(-260, -170, 520, 170); fill_ink(ctx, hexc(col), 5)            # body
    for k in range(7):
        ctx.rectangle(-230 + k*70, -140, 26, 110); fill_ink(ctx, mixc(hexc(col), (0.3, 0.3, 0.4), 0.25), 3)
    ctx.rectangle(-130, -250, 260, 85); fill_ink(ctx, hexc(col), 5)              # drum base
    for k in range(6):
        ctx.rectangle(-112 + k*44, -238, 16, 62); fill_ink(ctx, mixc(hexc(col), (0.3, 0.3, 0.4), 0.3), 2.5)
    ctx.move_to(-125, -250); ctx.curve_to(-125, -420, 125, -420, 125, -250); ctx.close_path()   # dome
    g = cairo.LinearGradient(-125, 0, 125, 0); g.add_color_stop_rgb(0, *hexc('#b9c3c6')); g.add_color_stop_rgb(1, *hexc('#7d8b93'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(3)
    for k in (-70, -25, 25, 70):
        ctx.move_to(k*0.9, -252); ctx.curve_to(k*0.75, -330, k*0.4, -370, 0, -376); ctx.stroke()
    ctx.rectangle(-18, -440, 36, 64); fill_ink(ctx, hexc(col), 4)                  # lantern
    ctx.arc(0, -452, 14, 0, 6.3); fill_ink(ctx, hexc('#e8c25a'), 3)
    for sx in (-210, 210):                                                         # two towers
        ctx.rectangle(sx - 36, -290, 72, 120); fill_ink(ctx, hexc(col), 4)
        ctx.move_to(sx - 36, -290); ctx.line_to(sx, -340); ctx.line_to(sx + 36, -290); ctx.close_path(); fill_ink(ctx, hexc('#9aa4a8'), 4)
    ctx.restore()

def tate(ctx, x, by, s=1.0):
    ctx.save(); ctx.translate(x, by); ctx.scale(s, s)
    ctx.rectangle(-320, -200, 640, 200); fill_ink(ctx, hexc('#9a5a3e'), 5)
    ctx.set_source_rgba(0, 0, 0, 0.15)
    for k in range(9): ctx.rectangle(-300 + k*68, -190, 10, 180); ctx.fill()
    ctx.rectangle(-320, -215, 640, 20); fill_ink(ctx, hexc('#cfd6dd'), 4)          # glass top
    ctx.rectangle(-45, -520, 90, 330); fill_ink(ctx, hexc('#8f5238'), 5)            # chimney
    ctx.rectangle(-52, -530, 104, 22); fill_ink(ctx, hexc('#cfd6dd'), 4)
    ctx.set_source_rgba(0, 0, 0, 0.15)
    for k in range(3): ctx.rectangle(-30 + k*26, -500, 8, 290); ctx.fill()
    ctx.restore()

def far_city(ctx, by, cols=('#c9b79c', '#b7a891', '#d6c7aa', '#a99c8a')):
    rnd = random.Random(4)
    x = -1600
    while x < 2800:
        w = rnd.uniform(90, 200); h = rnd.uniform(90, 260)
        ctx.rectangle(x, by - h, w, h + 900); fill_ink(ctx, hexc(cols[int(x) % len(cols)]), 3.5)
        ctx.set_source_rgba(0.2, 0.25, 0.4, 0.35)
        for r in range(int(h // 60)):
            for c in range(int(w // 50)):
                ctx.rectangle(x + 14 + c*50, by - h + 20 + r*60, 20, 26); ctx.fill()
        x += w + rnd.uniform(-10, 20)

def trees_band(ctx, by, col='#4f7f3a'):
    ctx.rectangle(-3000, by, 8000, 1200); fill_ink(ctx, hexc('#7c8a6a'), 4)
    for i in range(70):
        x = -1500 + i*62
        ctx.arc(x, by - 10, 46 + (i*13 % 20), math.pi, 2*math.pi); fill_ink(ctx, hexc(col), 3)

def river(ctx, wy, t, col=WATER, flow=1.0):
    ctx.rectangle(-3000, wy, 9000, 4000)
    g = cairo.LinearGradient(0, wy, 0, wy + 1100); g.add_color_stop_rgb(0, *mixc(hexc(col), (0.8, 0.85, 0.9), 0.25)); g.add_color_stop_rgb(1, *mixc(hexc(col), (0.05, 0.08, 0.2), 0.45))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.45); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(18):
        xx = ((k*233 + t*45*flow) % 1900) - 400; yy = wy + 25 + (k*67 % 900)
        L = 50 + (yy - wy)*0.08
        ctx.move_to(xx, yy); ctx.line_to(xx + L, yy); ctx.stroke()

# ---------------------------------------------------------------- end-on bridge (hero, perspective)
YH, YN, KZ, HW = 820, 2300, 5.0, 520
def P(u, lat, cx=540):
    z = 1 + u*KZ; s = 1/z
    return cx + lat*s, YH + (YN - YH)*s, s

def shift(u, sway): return sway*230*math.sin(math.pi*clamp(u))

def deck_end(ctx, t, sway=0.0, flags=0.0):
    """Millennium Bridge seen from its south end. sway shifts the mid span sideways."""
    us = [i/40*1.5 for i in range(41)]
    # deck side band (thickness) + underside arms
    for side in (-1, 1):
        ctx.move_to(*P(us[0], side*HW + shift(us[0], sway))[:2])
        for u in us[1:]: ctx.line_to(*P(u, side*HW + shift(u, sway))[:2])
        for u in reversed(us):
            x, y, s = P(u, side*HW + shift(u, sway)); ctx.line_to(x, y + 70*s)
        ctx.close_path(); fill_ink(ctx, hexc('#6f7780'), 4)
    # top surface
    ctx.move_to(*P(us[0], -HW + shift(us[0], sway))[:2])
    for u in us[1:]: ctx.line_to(*P(u, -HW + shift(u, sway))[:2])
    for u in reversed(us): ctx.line_to(*P(u, HW + shift(u, sway))[:2])
    ctx.close_path()
    g = cairo.LinearGradient(0, YN, 0, YH + 150); g.add_color_stop_rgb(0, *hexc(ALU)); g.add_color_stop_rgb(1, *hexc('#9ea4ab'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    # planks
    ctx.set_source_rgba(0.2, 0.22, 0.3, 0.22)
    for k in range(1, 30):
        u = k*0.05
        x0, y0, s = P(u, -HW + shift(u, sway)); x1, y1, _ = P(u, HW + shift(u, sway))
        ctx.set_line_width(max(1.5, 8*s)); ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.stroke()
    # Y arm at the far pier (u = 1)
    xc, yc, s = P(1.0, 0); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for lw_, col in ((30*s + 8, INK), (30*s, hexc(STEEL))):
        ctx.set_source_rgb(*col); ctx.set_line_width(lw_)
        ctx.move_to(xc, yc + 600*s); ctx.line_to(xc, yc + 260*s)
        ctx.line_to(xc - (HW + 90)*s, yc - 90*s); ctx.move_to(xc, yc + 260*s); ctx.line_to(xc + (HW + 90)*s, yc - 90*s); ctx.stroke()

def deck_rails(ctx, t, sway=0.0, flags=0.0, side_only=None):
    """railings + low cables, drawn after far people but they hug the edges"""
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for side in (-1, 1):
        if side_only and side != side_only: continue
        # cables (barely sagging): lateral outside the deck, low height
        for k in range(2):
            ctx.move_to(*P(0.0, side*(HW + 60 + k*25))[:2])
            for i in range(1, 41):
                u = i/40*1.5
                x, y, s = P(u, side*(HW + 60 + k*25) + shift(u, sway))
                hgt = 40 + 70*abs(math.cos(math.pi*clamp(u)/1.0))
                ctx.line_to(x, y - hgt*s)
            ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke_preserve()
            ctx.set_source_rgb(*hexc('#b9c0c8')); ctx.set_line_width(3.5); ctx.stroke()
        # balustrade
        ctx.new_path()
        for i in range(0, 31):
            u = 0.05 + i*0.048
            x, y, s = P(u, side*HW + shift(u, sway))
            ctx.move_to(x, y); ctx.line_to(x, y - 130*s)
        ctx.set_source_rgb(*hexc('#5d646c')); ctx.set_line_width(4); ctx.stroke()
        ctx.move_to(*P(0.0, side*HW)[:2])
        for i in range(0, 41):
            u = i/40*1.5; x, y, s = P(u, side*HW + shift(u, sway)); ctx.line_to(x, y - 130*s)
        ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke_preserve()
        ctx.set_source_rgb(*hexc('#d6dbe0')); ctx.set_line_width(4.5); ctx.stroke()
        if flags > 0:
            for i in range(9):
                u = 0.12 + i*0.13
                x, y, s = P(u, side*HW + shift(u, sway))
                fx = x; fy = y - 130*s
                fl = 90*s*(0.8 + 0.2*math.sin(t*9 + i))
                ctx.move_to(fx, fy); ctx.line_to(fx, fy - 160*s); ctx.set_source_rgb(*INK); ctx.set_line_width(max(2, 8*s)); ctx.stroke()
                ctx.move_to(fx, fy - 160*s); ctx.line_to(fx + side*fl, fy - 140*s + 6*s*math.sin(t*12 + i)); ctx.line_to(fx, fy - 115*s); ctx.close_path()
                fill_ink(ctx, hexc(['#c9362c', '#2f5e9e', '#f2c230'][i % 3]), max(1.5, 4*s))

# crowd rows: (u, lateral) -- spaced so nobody overlaps
CROWD = [(1.25, -380), (1.25, 380), (0.9, 0), (0.55, -330), (0.55, 330), (0.32, 0), (0.15, -330), (0.15, 330)]

def crowd(ctx, t, sway, phase, face='smile', arms_out=0.0, lean_k=0.0, step=0.0, ht=640, drift=0.0, rows=CROWD, look=0.0):
    for i, (u0, lat) in enumerate(rows):
        u = u0 + drift
        x, y, s = P(u, lat + shift(u, sway))
        ph = phase + (i*1.7 if step == 0 else 0)
        run = ph if step > 0 else None
        lean = -lean_k*math.cos(phase)
        ao = arms_out*clamp(s*4.5, 0.4, 1.0)
        ar = (-ao, ao) if arms_out else None
        if run is None and arms_out == 0:
            ar = (-0.15 + 0.05*math.sin(t*2 + i), 0.15)
        shadow(ctx, x, y, 70*s)
        f = face if isinstance(face, str) else face[i % len(face)]
        person(ctx, x, y, ht*s, COATS[i % 8], HATS[i % 8], f, run=run, lean=lean, arms=ar,
               look=look, blink=((int(t*10) + i*7) % 29 == 0))

def end_scene(ctx, t, lt, cam, sway=0.0, phase=0.0, face='smile', arms_out=0.0, lean_k=0.0, step=0.0, flags=0.0, drift=0.0, extra=None, look=0.0):
    layer(ctx, cam, 0.2, lambda: (day_sky(ctx), cloud(ctx, 120, 260, 1.1), cloud(ctx, 780, 160, 0.9)))
    def far():
        far_city(ctx, 1000)
        st_pauls(ctx, 540, 1000, 1.05)
    layer(ctx, cam, 0.45, far)
    def mid():
        trees_band(ctx, 985)
        river(ctx, 1000, t)
        deck_end(ctx, t, sway)
        deck_rails(ctx, t, sway, flags)
        crowd(ctx, t, sway, phase, face, arms_out, lean_k, step, drift=drift, look=look)
        if extra: extra()
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- side-view bridge
DY = 1180
def bridge_side(ctx, t, x0=-400, x1=1480, piers=(300, 735), col=ALU):
    # piers
    for px in piers:
        ctx.rectangle(px - 26, DY + 20, 52, 900); fill_ink(ctx, hexc('#a7a39a'), 5)
        ctx.move_to(px - 26, DY + 60); ctx.line_to(px - 80, DY + 20); ctx.line_to(px + 80, DY + 20); ctx.line_to(px + 26, DY + 60); ctx.close_path()
        fill_ink(ctx, hexc(STEEL), 4)
    # deck
    ctx.rectangle(x0, DY, x1 - x0, 24); fill_ink(ctx, hexc(col), 5)
    ctx.set_source_rgba(0, 0, 0, 0.25)
    for x in range(int(x0), int(x1), 40): ctx.rectangle(x, DY + 24, 6, 12); ctx.fill()
    # railing
    ctx.move_to(x0, DY - 34); ctx.line_to(x1, DY - 34); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.set_source_rgb(*hexc('#5d646c')); ctx.set_line_width(2.5)
    for x in range(int(x0), int(x1), 22): ctx.move_to(x, DY); ctx.line_to(x, DY - 34); ctx.stroke()
    # cables, barely sagging
    anchors = [(x0, DY - 12), (piers[0], DY - 50), (piers[1], DY - 50), (x1, DY - 12)]
    ctx.move_to(*anchors[0])
    for (ax, ay), (bx, by) in zip(anchors, anchors[1:]):
        for i in range(1, 21):
            u = i/20; ctx.line_to(lerp(ax, bx, u), lerp(ay, by, u) + 26*math.sin(math.pi*u))
    ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke_preserve(); ctx.set_source_rgb(*hexc('#d6dbe0')); ctx.set_line_width(3); ctx.stroke()

def side_scene(ctx, t, lt, cam, golden=False, people=None):
    layer(ctx, cam, 0.2, lambda: (gold_sky(ctx) if golden else day_sky(ctx), cloud(ctx, 140, 220, 1.2, (1, 0.95, 0.85) if golden else (1, 1, 1)), cloud(ctx, 760, 120, 0.9, (1, 0.95, 0.85) if golden else (1, 1, 1))))
    def far():
        far_city(ctx, 1060)
        st_pauls(ctx, 230, 1060, 0.9)
        tate(ctx, 860, 1060, 0.85)
        trees_band(ctx, 1050)
    layer(ctx, cam, 0.45, far)
    def mid():
        river(ctx, 1080, t)
        # embankments left/right
        ctx.rectangle(-2000, DY - 4, 1960, 2000); fill_ink(ctx, hexc('#b5aa96'), 5)
        ctx.rectangle(1120, DY - 4, 2500, 2000); fill_ink(ctx, hexc('#b5aa96'), 5)
        ctx.set_source_rgba(0, 0, 0, 0.12)
        for r in range(12):
            for c in range(-20, 40):
                xx = c*70 + (r % 2)*35
                if xx < -40 or xx > 1120: ctx.rectangle(xx, DY + 20 + r*55, 60, 6); ctx.fill()
        bridge_side(ctx, t)
        if people: people()
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- props
def hardhat_worker(ctx, x, gy, ht, face='neutral', coat='#e07a2e', **kw):
    person(ctx, x, gy, ht, coat, None, face, **kw)
    hh = ht/3.5
    hy = gy - 1.45*hh - 1.05*hh - 0.48*hh
    ctx.save(); ctx.translate(x, gy); ctx.rotate(kw.get('lean', 0.0)); ctx.translate(-x, -gy)
    ctx.arc(x, hy - hh*0.18, hh*0.56, math.pi, 2*math.pi); ctx.close_path(); fill_ink(ctx, hexc('#f2c230'), max(3, hh*0.07), PLUM)
    ctx.rectangle(x - hh*0.7, hy - hh*0.2, hh*1.4, hh*0.1); fill_ink(ctx, hexc('#f2c230'), max(3, hh*0.05), PLUM)
    ctx.restore()

def damper(ctx, xa, ya, xb, yb, s=1.0, ext=0.5):
    L = math.hypot(xb - xa, yb - ya); ang = math.atan2(yb - ya, xb - xa)
    ctx.save(); ctx.translate(xa, ya); ctx.rotate(ang); ctx.scale(s, s)
    ctx.rectangle(0, -9, L*(0.45 + 0.1*ext), 18); fill_ink(ctx, hexc('#c8ccd2'), 4)       # rod
    rrect(ctx, L*0.4, -26, L*0.6, 52, 12); fill_ink(ctx, hexc('#d0502f'), 5)               # cylinder
    ctx.set_source_rgba(1, 1, 1, 0.35); ctx.rectangle(L*0.45, -18, L*0.5, 9); ctx.fill()
    for e in (0, L):
        ctx.arc(e, 0, 18, 0, 6.3); fill_ink(ctx, hexc('#5d646c'), 4)
    ctx.restore()

def newspaper(ctx, x, y, s, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.rectangle(-260, -340, 520, 680); fill_ink(ctx, hexc('#f1ece0'), 6)
    ctx.set_source_rgb(*hexc('#2a2830'))
    ctx.rectangle(-220, -300, 440, 50); ctx.fill()                           # masthead block
    ctx.rectangle(-220, -230, 300, 26); ctx.fill(); ctx.rectangle(100, -230, 120, 26); ctx.fill()
    # picture: wobbly bridge with motion lines
    ctx.rectangle(-220, -185, 440, 250); fill_ink(ctx, hexc('#cfe0ee'), 4)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-200, -40)
    for i in range(1, 21): ctx.line_to(-200 + i*20, -40 + 22*math.sin(i*0.9))
    ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
    for k in range(3):
        ctx.arc(-60 + k*60, -80 + 10*math.sin(k), 12, 0, 6.3); ctx.fill()
    ctx.set_line_width(5)
    for k in range(3):
        ctx.move_to(-205 - k*8, -120 + k*30); ctx.line_to(-170 - k*8, -120 + k*30); ctx.move_to(170 + k*8, -120 + k*30); ctx.line_to(205 + k*8, -120 + k*30)
    ctx.stroke()
    ctx.set_source_rgba(0.16, 0.16, 0.2, 0.55)
    for r in range(8):
        for c in range(2):
            ctx.rectangle(-220 + c*230, 95 + r*28, 210 - (r*37 % 50), 12); ctx.fill()
    ctx.restore()

def gate_leaf(ctx, x0, x1, y0, y1):
    ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.set_source_rgba(0, 0, 0, 0); ctx.new_path()
    for xx in range(int(x0) + 10, int(x1), 42):
        ctx.rectangle(xx, y0, 14, y1 - y0); fill_ink(ctx, hexc('#2f3a44'), 3)
    for yy in (y0, (y0 + y1)/2, y1 - 24):
        ctx.rectangle(x0, yy, x1 - x0, 24); fill_ink(ctx, hexc('#2f3a44'), 3)

# ---------------------------------------------------------------- shots
def s_hook(ctx, t, lt):
    cam = (1.02 + lt*0.035, 0, 40)
    sw = 0.85*math.sin(W_SW*t)
    end_scene(ctx, t, lt, cam, sway=sw, phase=W_SW*t, face='scared', arms_out=0.9, lean_k=0.16, step=1)

def s_setting(ctx, t, lt):
    k = sstep(lt/5.0)
    cam = (lerp(1.35, 1.0, k), lerp(260, 0, k), lerp(160, 0, k))
    side_scene(ctx, t, lt, cam)
    # a little river boat
    def boat():
        bx = 1300 - lt*110
        ctx.move_to(bx - 110, 1300); ctx.line_to(bx + 110, 1300); ctx.line_to(bx + 80, 1350); ctx.line_to(bx - 90, 1350); ctx.close_path(); fill_ink(ctx, hexc('#c9362c'), 4)
        ctx.rectangle(bx - 50, 1255, 90, 45); fill_ink(ctx, hexc('#f1ece0'), 4)
    layer(ctx, cam, 1.0, boat)

def s_opening(ctx, t, lt):
    cam = (1.05 + lt*0.04, 0, 0)
    end_scene(ctx, t, lt, cam, sway=0.0, phase=t*7, face='smile', step=1, flags=1.0, drift=-0.012*lt)

def s_start(ctx, t, lt):
    cam = (1.1 + lt*0.04, 0, 40)
    a = 0.12 + 0.18*clamp(lt/2.5)
    sw = a*math.sin(W_SW*t)
    end_scene(ctx, t, lt, cam, sway=sw, phase=W_SW*t, face=['neutral', 'shock', 'neutral', 'bored'], lean_k=0.05, step=0)

def s_catch(ctx, t, lt):
    cam = (1.04 + lt*0.03, 0, 0)
    off = 70*math.sin(W_SW*t)
    layer(ctx, cam, 0.2, lambda: (day_sky(ctx), cloud(ctx, 160, 300, 1.0), cloud(ctx, 820, 200, 0.8)))
    def far():
        far_city(ctx, 1050); st_pauls(ctx, 540, 1050, 0.9)
    layer(ctx, cam, 0.45, far)
    def mid():
        trees_band(ctx, 1035)
        river(ctx, 1050, t)
        # close slab of deck sliding sideways
        gy = 1600
        ctx.save(); ctx.translate(off, 0)
        ctx.move_to(-300, gy + 320); ctx.line_to(1380, gy + 320); ctx.line_to(1080, gy - 180); ctx.line_to(0, gy - 180); ctx.close_path(); fill_ink(ctx, hexc(ALU), 6)
        ctx.set_source_rgba(0.2, 0.22, 0.3, 0.22)
        for k in range(6):
            yy = gy - 150 + k*80; ctx.rectangle(-400, yy, 1900, 8); ctx.fill()
        for sx in (-1, 1):
            bx = 540 + sx*560
            ctx.move_to(bx, gy - 180); ctx.line_to(bx + sx*260, gy + 320); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
        ctx.restore()
        # motion streaks
        ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        d = 1 if math.cos(W_SW*t) > 0 else -1
        for k in range(3):
            yy = gy + 140 + k*50; xx = 540 + off - d*(420 + k*40)
            ctx.move_to(xx, yy); ctx.line_to(xx - d*120, yy); ctx.stroke()
        # the walker: feet spread, stepping with the floor
        sp = 0.45 + 0.25*abs(math.sin(W_SW*t))
        x = 540 + off*0.85
        shadow(ctx, x, gy + 120, 220)
        person(ctx, x, gy + 120, 1050, '#5c7fa3', 'cap', 'strain', run=W_SW*t*0.5 + math.pi/2, lean=-0.1*math.sin(W_SW*t), arms=(-sp, sp))
    layer(ctx, cam, 1.0, mid)

def s_instep(ctx, t, lt):
    cam = (1.04 + lt*0.04, 0, 30)
    a = 0.35 + 0.35*clamp(lt/4.5)
    end_scene(ctx, t, lt, cam, sway=a*math.sin(W_SW*t), phase=W_SW*t, face='strain', arms_out=0.5, lean_k=0.12, step=1)

def s_swing(ctx, t, lt):
    cam = (1.0 + lt*0.035, 0, 40)
    end_scene(ctx, t, lt, cam, sway=1.0*math.sin(W_SW*t), phase=W_SW*t, face='scared', arms_out=1.1, lean_k=0.2, step=1)

def s_rails(ctx, t, lt):
    cam = (1.02 + lt*0.02, 0, 0)
    off = 35*math.sin(W_SW*t)
    layer(ctx, cam, 0.2, lambda: (day_sky(ctx), cloud(ctx, 200, 260, 1.0)))
    def far():
        far_city(ctx, 1050); tate(ctx, 820, 1050, 0.8)
    layer(ctx, cam, 0.45, far)
    def mid():
        river(ctx, 1050, t)
        ctx.save(); ctx.translate(off, 0)
        gy = 1500
        ctx.rectangle(-400, gy - 60, 1900, 900); fill_ink(ctx, hexc(ALU), 6)          # deck surface
        ppl = [(250, '#c9665a', 'bonnet', 'scared'), (540, '#41506b', 'cap', 'shock'), (830, '#3d6b52', None, 'stern')]
        for i, (x, c, h, f) in enumerate(ppl):
            person(ctx, x, gy + 40, 540, c, h, f, arms=(0.12, -0.12), look=0.0 if i != 2 else -1)
        # railing in front of them (hands on top rail)
        hh = 540/3.5
        ry = gy + 40 - 1.20*hh - 14
        ctx.set_source_rgb(*hexc('#5d646c'))
        for xx in range(-380, 1500, 46):
            ctx.rectangle(xx, ry, 12, gy + 60 - ry); ctx.fill()
        ctx.rectangle(-400, ry - 10, 1900, 28); fill_ink(ctx, hexc('#d6dbe0'), 6)
        ctx.rectangle(-400, gy + 40, 1900, 30); fill_ink(ctx, hexc('#7d838a'), 5)
        for x, *_ in ppl:
            for sd in (-1, 1):
                ctx.arc(x + sd*0.606*hh, ry + 14, hh*0.11, 0, 6.3); ctx.set_source_rgb(*PLUM); ctx.fill()
        ctx.restore()
    layer(ctx, cam, 1.0, mid)

def s_gates(ctx, t, lt):
    cam = (1.05 + lt*0.03, 0, 0)
    tc = 1.0
    layer(ctx, cam, 0.2, lambda: (day_sky(ctx), cloud(ctx, 160, 300, 1.0), cloud(ctx, 800, 220, 0.8)))
    layer(ctx, cam, 0.45, lambda: (far_city(ctx, 1000), st_pauls(ctx, 540, 1000, 1.05)))
    def mid():
        trees_band(ctx, 985); river(ctx, 1000, t); deck_end(ctx, t, 0.0); deck_rails(ctx, t, 0.0)
        # paving of the entrance plaza in front
        ctx.rectangle(-400, 1640, 1900, 600); fill_ink(ctx, hexc('#bdb3a2'), 5)
        # gate posts
        for px in (60, 1020):
            ctx.rectangle(px - 40, 900, 80, 760); fill_ink(ctx, hexc('#3a454f'), 5)
            ctx.arc(px, 895, 46, 0, 6.3); fill_ink(ctx, hexc('#3a454f'), 5)
        k = sstep(lt/tc)
        gate_leaf(ctx, 100, lerp(160, 540, k), 980, 1640)
        gate_leaf(ctx, lerp(920, 540, k), 980, 980, 1640)
        if lt > tc:
            # chain + padlock
            ctx.set_source_rgb(*INK); ctx.set_line_width(5)
            for j in range(-4, 5):
                ctx.save(); ctx.translate(540 + j*34, 1300 + 12*math.cos(j*0.4)); ctx.scale(1, 0.6); ctx.arc(0, 0, 20, 0, 6.3); ctx.restore()
                ctx.set_source_rgb(*hexc('#9aa3ad')); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.stroke()
            dy = 30*max(0, 1 - (lt - tc)*4)
            ctx.arc(540, 1310 - dy, 34, math.pi, 2*math.pi); ctx.set_line_width(14); ctx.stroke()
            rrect(ctx, 500, 1310 - dy, 80, 80, 12); fill_ink(ctx, hexc('#e8c25a'), 5)
            ctx.arc(540, 1345 - dy, 9, 0, 6.3); ctx.set_source_rgb(*INK); ctx.fill()
        # official walking away
        hardhat_worker(ctx, 860, 1700, 440, 'stern', coat='#2f3f5a', look=-1)
    layer(ctx, cam, 1.0, mid)

def s_lucky(ctx, t, lt):
    cam = (1.15 + lt*0.04, -60, 120)
    def ppl():
        for i, x in enumerate((360, 470, 580, 640)):
            person(ctx, x, DY - 4, 120, COATS[i], HATS[i], 'smile')
        # a duck paddling below
        dx = 520 + 40*math.sin(t*0.8); dy = 1420
        ctx.save(); ctx.translate(dx, dy)
        ctx.move_to(-50, 0); ctx.curve_to(-50, -40, 40, -40, 50, -10); ctx.line_to(40, 10); ctx.close_path(); fill_ink(ctx, hexc('#8a6a4a'), 4)
        ctx.arc(40, -40, 22, 0, 6.3); fill_ink(ctx, hexc('#3d6b52'), 4)
        ctx.move_to(58, -42); ctx.line_to(82, -36); ctx.line_to(58, -32); ctx.close_path(); fill_ink(ctx, hexc('#f2a23a'), 3)
        ctx.arc(46, -46, 4, 0, 6.3); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.restore()
    side_scene(ctx, t, lt, cam, people=ppl)

def s_papers(ctx, t, lt):
    cam = (1.04 + lt*0.03, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#e8d7b4')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        ctx.set_source_rgba(*hexc('#c7b28a'), 0.6)
        for i in range(-10, 30): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()
        ctx.rectangle(-1000, 1500, 3000, 1200); fill_ink(ctx, hexc('#8a5a36'))           # counter
        # stack of papers on the counter
        for k in range(6):
            ctx.rectangle(120, 1440 - k*18, 340, 20); fill_ink(ctx, hexc('#f1ece0'), 3)
        # papers slapping down onto the pile
        for k in range(3):
            tk = 0.4 + k*0.9
            u = clamp((lt - tk)/0.35)
            if lt > tk - 0.0:
                newspaper(ctx, lerp(-200 if k % 2 == 0 else 1300, 420 + k*20, sstep(u)), lerp(400, 860 + k*10, sstep(u)), 0.95, lerp(-0.8 if k % 2 == 0 else 0.8, -0.04 + 0.04*k, sstep(u)))
        # news seller holding one up, on the right
        def held(ctx2, ex, ey, hh):
            newspaper(ctx2, ex - 20, ey - 140, 0.36, 0.08)
        person(ctx, 880, 1740, 740, '#5b6b7a', 'cap', 'smile', arms=(-0.2, 0.2), look=-1)
    layer(ctx, cam, 1.0, mid)

def s_swingset(ctx, t, lt):
    cam = (1.02 + lt*0.015, 0, 0)
    PX, PY, L = 540, 620, 540
    A = lerp(0.16, 0.4, clamp(lt/4.5))
    w = 2*math.pi*0.55
    th = A*math.sin(w*lt - math.pi/2)
    layer(ctx, cam, 0.2, lambda: (day_sky(ctx), cloud(ctx, 160, 260, 1.1), cloud(ctx, 820, 160, 0.9)))
    def far():
        ctx.move_to(-1500, 1350)
        for i in range(40): ctx.line_to(-1500 + i*120, 1220 - 70*math.sin(i*0.6)**2)
        ctx.line_to(3500, 1400); ctx.line_to(3500, 2600); ctx.line_to(-1500, 2600); ctx.close_path(); fill_ink(ctx, hexc('#7fae55'), 4)
    layer(ctx, cam, 0.45, far)
    def mid():
        ctx.rectangle(-2000, 1560, 6000, 1500); fill_ink(ctx, hexc('#7fae55'), 5)
        # big tree with a branch holding the swing
        ctx.move_to(900, 1650); ctx.curve_to(885, 1200, 910, 800, 890, 560); ctx.line_to(970, 540); ctx.curve_to(980, 800, 950, 1200, 990, 1650); ctx.close_path()
        fill_ink(ctx, hexc('#6b4a33'), 6)
        ctx.move_to(900, 640); ctx.curve_to(780, 600, 600, 610, 400, 580); ctx.line_to(400, 620); ctx.curve_to(600, 650, 780, 640, 900, 700); ctx.close_path()
        fill_ink(ctx, hexc('#6b4a33'), 6)
        for dx, dy, r in [(930, 380, 210), (740, 460, 160), (520, 470, 140), (1020, 520, 130), (620, 380, 150)]:
            ctx.arc(dx, dy, r, 0, 6.3); fill_ink(ctx, hexc('#4f7f3a'), 6)
        ctx.arc(PX, PY, 12, 0, 6.3); fill_ink(ctx, hexc('#5d646c'), 3)
        # swing + kid
        sxp, syp = PX + L*math.sin(th), PY + L*math.cos(th)
        ctx.set_source_rgb(*INK); ctx.set_line_width(6)
        ctx.move_to(PX, PY); ctx.line_to(sxp, syp); ctx.stroke()
        ctx.save(); ctx.translate(sxp, syp); ctx.rotate(-th)
        rrect(ctx, -70, -6, 140, 22, 6); fill_ink(ctx, hexc('#8a5a36'), 4)
        hh = 360/3.5
        # legs sticking forward (+x) off the seat
        ctx.set_source_rgb(*PLUM); ctx.set_line_width(hh*0.11); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for d in (-10, 10):
            ctx.move_to(d, -2); ctx.line_to(60 + d, 10); ctx.line_to(80 + d, 90); ctx.stroke()
        person(ctx, 0, -6 + 1.45*hh, 360, '#f2c230', None, 'smile', legs_hidden=1, arms=(-0.35, 0.35))
        ctx.restore()
        # grown-up pushing from the left when the swing comes back
        near = clamp(1 - (sxp - (PX - L*A)) / 120)
        gx = 175
        hhp = 600/3.5
        shx = gx + hhp*0.82*0.42; shy = 1640 - 2.32*hhp
        tx, ty = sxp - 70, syp - 120
        ang_t = math.atan2(tx - shx, ty - shy)  # angle from vertical
        aa = lerp(0.1, ang_t - 0.35, near)
        shadow(ctx, gx, 1640, 110)
        person(ctx, gx, 1640, 600, '#41506b', 'cap', 'smile', arms=(-0.15, clamp(aa, -0.5, 1.9)), look=1)
    layer(ctx, cam, 1.0, mid)

def s_pushes(ctx, t, lt):
    cam = (1.08 + lt*0.04, 0, 30)
    a = 0.3 + 0.7*clamp(lt/3.5)
    ph = W_SW*t
    def rings():
        # little timed "push" pulses at everybody's feet
        q = (ph/(2*math.pi)) % 0.5 * 2
        if q < 0.6:
            for i, (u0, lat) in enumerate(CROWD):
                x, y, s = P(u0, lat + shift(u0, a*math.sin(ph)))
                ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.3)
                ctx.arc(0, 0, (60 + 200*q)*s, 0, 6.3); ctx.restore()
                ctx.set_source_rgba(1, 0.85, 0.3, 0.9*(1 - q/0.6)); ctx.set_line_width(max(2, 10*s)); ctx.stroke()
    end_scene(ctx, t, lt, cam, sway=a*math.sin(ph), phase=ph, face='strain', arms_out=0.6, lean_k=0.15, step=1, extra=rings)

def s_dampers(ctx, t, lt):
    cam = (1.02 + lt*0.02, 0, 0)
    layer(ctx, cam, 0.2, lambda: (day_sky(ctx), cloud(ctx, 760, 900, 1.0)))
    layer(ctx, cam, 0.45, lambda: (far_city(ctx, 1200), tate(ctx, 860, 1200, 0.8)))
    def mid():
        river(ctx, 1220, t)
        # underside of the deck: top band + lower steel chord
        ctx.rectangle(-400, 180, 1900, 300); fill_ink(ctx, hexc('#7d838a'), 6)
        ctx.set_source_rgba(0, 0, 0, 0.2)
        for x in range(-380, 1500, 120): ctx.rectangle(x, 190, 16, 280); ctx.fill()
        ctx.rectangle(-400, 830, 1900, 60); fill_ink(ctx, hexc(STEEL), 6)
        for x in range(-300, 1500, 300):
            ctx.rectangle(x - 14, 480, 28, 350); fill_ink(ctx, hexc(STEEL), 5)
        n = min(4, 1 + int(lt*0.8))
        spots = [(260, 0), (450, 1), (640, 0), (830, 1)]
        for k in range(n):
            x, d = spots[k]
            pop_s = clamp((lt - k/0.8)*5) if k > 0 else 1
            sc = 1 + 0.25*(1 - pop_s)*math.sin(pop_s*math.pi)
            if d: damper(ctx, x - 75, 820, x + 75, 490, sc)
            else: damper(ctx, x + 75, 820, x - 75, 490, sc)
        # scaffold platform
        ctx.rectangle(-400, 1560, 1900, 40); fill_ink(ctx, hexc('#a0703e'), 5)
        for x in range(-300, 1500, 260):
            ctx.rectangle(x, 1600, 18, 500); fill_ink(ctx, hexc('#9aa3ad'), 4)
        def wrench(ctx2, ex, ey, hh):
            ctx2.save(); ctx2.translate(ex, ey); ctx2.rotate(-0.4 + 0.5*math.sin(lt*9))
            ctx2.rectangle(-8, -110, 16, 110); fill_ink(ctx2, hexc('#9aa3ad'), 4)
            ctx2.arc(0, -120, 22, 0, 6.3); fill_ink(ctx2, hexc('#9aa3ad'), 4)
            ctx2.restore()
        hardhat_worker(ctx, 300, 1560, 620, 'strain', arms=(-0.2, 2.15), prop=wrench, look=1)
        hardhat_worker(ctx, 760, 1560, 620, 'smile', arms=(0.2, 2.15), prop=wrench, look=-1)
    layer(ctx, cam, 1.0, mid)

def s_tested(ctx, t, lt):
    cam = (1.0 + lt*0.02, 0, 0)
    def clip(ctx2, ex, ey, hh):
        rrect(ctx2, ex - 10, ey - 90, 90, 120, 8); fill_ink(ctx2, hexc('#a0703e'), 4)
        ctx2.rectangle(ex + 4, ey - 76, 62, 92); fill_ink(ctx2, (1, 1, 1), 3)
        ctx2.set_source_rgb(*INK); ctx2.set_line_width(4)
        ctx2.move_to(ex + 14, ey - 40); ctx2.line_to(ex + 28, ey - 26); ctx2.line_to(ex + 56, ey - 64); ctx2.stroke()
    def extra():
        ctx.rectangle(-400, 1700, 1900, 600); fill_ink(ctx, hexc('#bdb3a2'), 5)
        hardhat_worker(ctx, 540, 1790, 360, 'smile', coat='#e07a2e', arms=(-0.15, -0.9), prop=clip, look=0)
    end_scene(ctx, t, lt, cam, sway=0.0, phase=t*6.5, face='smile', step=1, extra=extra)

def s_end(ctx, t, lt):
    cam = (1.08 + lt*0.035, 0, 60)
    def ppl():
        for i in range(6):
            x = 100 + i*170 + lt*40*(1 if i % 2 else -1)
            person(ctx, x, DY - 4, 120, COATS[i], HATS[i], 'smile', run=t*6 + i)
        for k in range(3):
            gx = 300 + k*220 + 40*math.sin(t + k); gy = 600 + 30*math.sin(t*1.3 + k)
            ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            f = 14*math.sin(t*8 + k)
            ctx.move_to(gx - 30, gy - f); ctx.curve_to(gx - 15, gy - 12, gx - 5, gy - 6, gx, gy + 3); ctx.curve_to(gx + 5, gy - 6, gx + 15, gy - 12, gx + 30, gy - f); ctx.stroke()
    side_scene(ctx, t, lt, cam, golden=True, people=ppl)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_setting), (T[2]-0.1, s_opening), (T[3]-0.1, s_start), (T[4]-0.1, s_catch),
         (T[5]-0.1, s_instep), (T[6]-0.1, s_swing), (T[7]-0.1, s_rails), (T[8]-0.1, s_gates),
         (T[9]-0.1, s_lucky), (T[10]-0.1, s_papers), (T[11]-0.1, s_swingset), (T[12]-0.1, s_pushes),
         (T[13]-0.1, s_dampers), (T[14]-0.1, s_tested), (T[15]-0.1, s_end), (END, None)]

_lock = T[8] - 0.1 + 1.0
KICKS += [(_lock, 18)] + [(T[10] - 0.1 + 0.4 + k*0.9 + 0.35, 12) for k in range(3)] + \
         [(T[13] - 0.1 + k/0.8, 8) for k in range(1, 4)]
RUMBLE = [(0.15, T[1] - 0.1, 4), (T[5] - 0.1, T[6] - 0.1, 3), (T[6] - 0.1, T[8] - 0.1, 6)]
