# ---------------------------------------------------------------- story: The Sailing Stones (Racetrack Playa, Death Valley, 2013)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)

FLASH_AT = [T[1] - 0.05]
KICKS = []
RUMBLE = []
PLAYA = '#dccba6'; PLAYA2 = '#c4ad84'; CRACK = '#a48d68'

def sky_day(ctx): sky(ctx, '#3e7fd2', '#cfe0f0', -900, 1300)
def sky_gold(ctx): sky(ctx, '#ffb86b', '#f6d9a8', -900, 1300)
def sky_night(ctx): sky(ctx, '#23264f', '#7a5f86', -900, 1300)

def stars(ctx, n=80, seed=1, tw=0.0, a=1.0):
    rnd = random.Random(seed)
    for k in range(n):
        x = rnd.uniform(-700, 1800); y = rnd.uniform(-900, 900); r = rnd.uniform(2, 5)
        b = 0.5 + 0.5*math.sin(tw*3 + k)
        ctx.arc(x, y, r, 0, 6.3); ctx.set_source_rgba(1, 1, 0.95, (0.4 + 0.5*b)*a); ctx.fill()

def mountains(ctx, gy, seed=0.0):
    # far violet range
    ctx.move_to(-3000, gy + 1600)
    for i in range(0, 61):
        x = -3000 + i*150; y = gy - 300 - 190*abs(math.sin(i*0.21 + seed)) - 60*abs(math.sin(i*0.9 + seed))
        ctx.line_to(x, y)
    ctx.line_to(6000, gy + 1600); ctx.close_path(); fill_ink(ctx, hexc('#a98f9c'), 4)
    # near ochre range
    pts = []
    ctx.move_to(-3000, gy + 1600)
    for i in range(0, 61):
        x = -3000 + i*150; y = gy - 90 - 130*abs(math.sin(i*0.37 + seed + 1)) - 40*abs(math.sin(i*1.3 + seed))
        pts.append((x, y)); ctx.line_to(x, y)
    ctx.line_to(6000, gy + 1600); ctx.close_path()
    g = cairo.LinearGradient(0, gy - 260, 0, gy + 40)
    g.add_color_stop_rgb(0, *hexc('#b9805e')); g.add_color_stop_rgb(1, *hexc('#8f6458'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    # soft blue-violet shade on ridges
    ctx.set_source_rgba(0.25, 0.2, 0.45, 0.16)
    for k in range(1, len(pts) - 1, 2):
        x, y = pts[k]
        ctx.move_to(x, y); ctx.line_to(x + 140, gy + 40); ctx.line_to(x + 40, gy + 40); ctx.close_path(); ctx.fill()

def playa(ctx, gy, t=0.0, water=0.0, ice=0.0, crack=0.0, seed=1):
    ctx.rectangle(-3000, gy, 9000, 4000)
    g = cairo.LinearGradient(0, gy, 0, gy + 1000); g.add_color_stop_rgb(0, *hexc('#e6d8b8')); g.add_color_stop_rgb(1, *hexc(PLAYA2))
    ctx.set_source(g); ctx.fill()
    ctx.move_to(-3000, gy); ctx.line_to(6000, gy); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    # mud-crack polygons, smaller towards the horizon
    rnd = random.Random(seed)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(320):
        y = gy + 8 + (rnd.random()**1.5)*1400
        s = 0.12 + (y - gy)/650
        x = rnd.uniform(-700, 1800); a = rnd.uniform(0, 3.14); L = 70*s
        ctx.set_source_rgba(*hexc(CRACK), 0.55); ctx.set_line_width(max(1.5, 3.2*s))
        for j in range(3):
            aa = a + j*2.1
            ctx.move_to(x, y); ctx.line_to(x + math.cos(aa)*L, y + math.sin(aa)*L*0.38)
        ctx.stroke()
    if water > 0:
        ctx.rectangle(-3000, gy, 9000, 4000); ctx.set_source_rgba(0.42, 0.62, 0.84, 0.6*water); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.35*water*(1 - ice)); ctx.set_line_width(4)
        for k in range(18):
            yy = gy + 30 + (k*97 % 900); xx = ((k*211 + t*40) % 1700) - 300
            ctx.move_to(xx, yy); ctx.line_to(xx + 60 + (yy - gy)*0.12, yy); ctx.stroke()
    if ice > 0:
        ctx.rectangle(-3000, gy, 9000, 4000); ctx.set_source_rgba(0.86, 0.94, 1.0, 0.55*ice); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.5*ice); ctx.set_line_width(6)
        for k in range(8):
            xx = -200 + k*230; yy = gy + 120 + (k*173 % 700)
            ctx.move_to(xx, yy); ctx.line_to(xx + 120, yy - 30); ctx.stroke()
    if crack > 0:
        rnd2 = random.Random(seed + 50)
        ctx.set_source_rgba(0.2, 0.35, 0.55, 0.85); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        for k in range(9):
            y0 = gy + 60 + k*120 + rnd2.uniform(-30, 30); x = -400; y = y0
            ctx.set_line_width(2 + 0.006*(y0 - gy)*2)
            ctx.move_to(x, y)
            nseg = 20; shown = int(nseg*clamp(crack*1.3 - k*0.04))
            for j in range(shown):
                x += 110; y = y0 + rnd2.uniform(-40, 40)*(1 + (y0 - gy)/600)
                ctx.line_to(x, y)
            ctx.stroke()
            # cross cracks
            for j in range(shown//3):
                cx = -400 + (j*3 + 1)*110 + rnd2.uniform(-20, 20)
                ctx.move_to(cx, y0 - 10); ctx.line_to(cx + rnd2.uniform(-60, 60), y0 + 120); ctx.stroke()

# ---------------------------------------------------------------- hero element: a sliding stone, its groove trail, and the ice sheet that pushes it
def stone(ctx, x, y, r, rot=0.0, seed=0, gps=False, t=0.0, lift=0.0):
    shadow(ctx, x + r*0.1, y, r*1.15)
    ctx.save(); ctx.translate(x, y - lift)
    ctx.translate(0, -r*0.42); ctx.rotate(rot)
    ctx.move_to(r, 0)
    for k in range(1, 11):
        a = k*2*math.pi/10; rr = r*(0.84 + 0.16*math.sin(k*2.3 + seed))
        ctx.line_to(rr*math.cos(a), rr*math.sin(a)*0.62)
    ctx.close_path()
    g = cairo.RadialGradient(-r*0.35, -r*0.3, r*0.1, 0, 0, r*1.1)
    g.add_color_stop_rgb(0, *hexc('#8a7666')); g.add_color_stop_rgb(1, *hexc('#3f322c'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(max(3, r*0.055)); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.18)
    ctx.save(); ctx.translate(-r*0.3, -r*0.25); ctx.scale(1, 0.4); ctx.arc(0, 0, r*0.3, 0, 6.3); ctx.restore(); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.22)
    for (cx, cy, cr) in ((0.35, 0.15, 0.1), (-0.15, 0.25, 0.07)):
        ctx.arc(cx*r, cy*r, cr*r, 0, 6.3); ctx.fill()
    if gps:
        rrect(ctx, -r*0.2, -r*0.62, r*0.4, r*0.22, 6); fill_ink(ctx, hexc('#f2c230'), max(2.5, r*0.035))
        ctx.move_to(r*0.1, -r*0.62); ctx.line_to(r*0.16, -r*0.85); ctx.set_source_rgb(*INK); ctx.set_line_width(max(2.5, r*0.03)); ctx.stroke()
        on = (int(t*3) % 2 == 0)
        ctx.arc(-r*0.06, -r*0.51, r*0.045, 0, 6.3); ctx.set_source_rgb(*((1, 0.2, 0.2) if on else (0.4, 0.1, 0.1))); ctx.fill()
    ctx.restore()

def groove(ctx, pts, w):
    if len(pts) < 2: return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for col, ww in (('#efe4c8', 1.45), ('#a48c68', 1.0), ('#8c7656', 0.45)):
        ctx.move_to(*pts[0])
        for p in pts[1:]: ctx.line_to(*p)
        ctx.set_source_rgb(*hexc(col)); ctx.set_line_width(w*ww); ctx.stroke()

def path_pts(x0, y0, x1, y1, bend=0.0, n=16):
    pts = []
    for i in range(n + 1):
        u = i/n
        pts.append((lerp(x0, x1, u), lerp(y0, y1, u) + bend*math.sin(u*math.pi)))
    return pts

def ice_sheet(ctx, x, y, w, d, a=1.0, seed=0):
    rnd = random.Random(seed)
    pts = []
    for k in range(12):
        ang = k*2*math.pi/12
        f = 0.78 + 0.22*rnd.random()
        pts.append((x + math.cos(ang)*w*f, y + math.sin(ang)*d*f))
    # thickness edge
    ctx.move_to(pts[0][0], pts[0][1] + 10)
    for p in pts[1:]: ctx.line_to(p[0], p[1] + 10)
    ctx.close_path(); ctx.set_source_rgba(0.55, 0.72, 0.88, 0.7*a); ctx.fill()
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.close_path()
    ctx.set_source_rgba(0.86, 0.95, 1.0, 0.72*a); ctx.fill_preserve()
    ctx.set_source_rgba(1, 1, 1, 0.95*a); ctx.set_line_width(5); ctx.stroke_preserve()
    ctx.set_source_rgba(0.15, 0.3, 0.5, 0.45*a); ctx.set_line_width(2); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.8*a); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x - w*0.4, y - d*0.1); ctx.line_to(x - w*0.1, y - d*0.4)
    ctx.move_to(x + w*0.1, y + d*0.2); ctx.line_to(x + w*0.3, y - d*0.05); ctx.stroke()

def wind(ctx, t, y0, y1, a=0.45, speed=900, n=16, seed=3, lw=7):
    rnd = random.Random(seed)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(n):
        y = rnd.uniform(y0, y1); sp = speed*rnd.uniform(0.8, 1.3)
        x = ((rnd.random()*1800 + t*sp) % 1800) - 400
        ctx.move_to(x, y); ctx.curve_to(x + 60, y - 12, x + 120, y + 12, x + 190, y)
        ctx.set_source_rgba(1, 1, 1, a); ctx.set_line_width(lw); ctx.stroke()

def ranger(ctx, x, gy, ht, face='neutral', **kw):
    person(ctx, x, gy, ht, '#6b7a4a', None, face, **kw)
    hh = ht/3.5; hy = gy - 1.45*hh - 1.05*hh - 0.48*hh
    ctx.save(); ctx.translate(x, gy); ctx.rotate(kw.get('lean', 0.0)); ctx.translate(-x, -gy)
    ctx.save(); ctx.translate(x, hy - hh*0.4); ctx.scale(1, 0.2); ctx.arc(0, 0, hh*0.8, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#b08a52'), max(3, hh*0.06), PLUM)
    ctx.move_to(x - hh*0.4, hy - hh*0.42); ctx.line_to(x - hh*0.3, hy - hh*0.85); ctx.line_to(x, hy - hh*0.75); ctx.line_to(x + hh*0.3, hy - hh*0.85); ctx.line_to(x + hh*0.4, hy - hh*0.42); ctx.close_path()
    fill_ink(ctx, hexc('#b08a52'), max(3, hh*0.06), PLUM)
    ctx.restore()

def richard(ctx, x, gy, ht, face='neutral', **kw): person(ctx, x, gy, ht, '#4f6b8a', 'glasses', face, **kw)
def jim(ctx, x, gy, ht, face='neutral', **kw): person(ctx, x, gy, ht, '#a65b3c', 'cap', face, **kw)

def gps_prop(ctx, ex, ey, hh):
    rrect(ctx, ex - hh*0.05, ey - hh*0.3, hh*0.3, hh*0.2, 5); fill_ink(ctx, hexc('#f2c230'), 3)
    ctx.move_to(ex + hh*0.2, ey - hh*0.3); ctx.line_to(ex + hh*0.25, ey - hh*0.5); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()

def cam_prop(ctx, ex, ey, hh):
    rrect(ctx, ex - hh*0.1, ey - hh*0.32, hh*0.42, hh*0.26, 6); fill_ink(ctx, hexc('#2c2f38'), 3)
    ctx.arc(ex + hh*0.36, ey - hh*0.19, hh*0.08, 0, 6.3); fill_ink(ctx, hexc('#5f86c0'), 3)
    ctx.arc(ex - hh*0.02, ey - hh*0.27, hh*0.03, 0, 6.3); ctx.set_source_rgb(1, 0.2, 0.2); ctx.fill()

def phone_prop(ctx, ex, ey, hh):
    rrect(ctx, ex - hh*0.08, ey - hh*0.32, hh*0.16, hh*0.28, 4); fill_ink(ctx, hexc('#2c2f38'), 3)

def grandstand(ctx, x, gy, s=1.0):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    ctx.move_to(-170, 10)
    for k, (dx, dy) in enumerate(((-150, -50), (-110, -95), (-60, -80), (-20, -130), (40, -110), (90, -140), (130, -80), (160, -40))):
        ctx.line_to(dx, dy)
    ctx.line_to(180, 10); ctx.close_path(); fill_ink(ctx, hexc('#4a3c36'), 4)
    ctx.set_source_rgba(1, 1, 1, 0.12); ctx.move_to(-100, -80); ctx.line_to(-20, -125); ctx.line_to(-30, -60); ctx.close_path(); ctx.fill()
    ctx.restore()

def scene_bg(ctx, cam, gy, skyfn=None, seed=0.0):
    layer(ctx, cam, 0.2, lambda: ((skyfn or sky_day)(ctx), cloud(ctx, 120, 260, 1.0), cloud(ctx, 760, 160, 0.8)))
    layer(ctx, cam, 0.45, lambda: mountains(ctx, gy, seed))

# ---------------------------------------------------------------- shots
def s_hook(ctx, t, lt):
    gy = 1000
    cam = (1.06 + lt*0.03, 0, 60)
    scene_bg(ctx, cam, gy, seed=0.3)
    turn = char_t(0, "nobody") - T[0]
    def mid():
        playa(ctx, gy, t, seed=1)
        mv = lt < turn
        rx = 330 + 22*min(lt, turn)
        groove(ctx, path_pts(-300, 1140, rx - 60, 1300, -30), 30)
        stone(ctx, rx, 1310, 120, seed=1)
        ranger(ctx, 740, 1680, 620, 'bored' if mv else 'shock', look=(0.0 if mv else -1.0), arms=(None if mv else (-0.6, 0.2)))
        shadow(ctx, 740, 1680, 110)
    layer(ctx, cam, 1.0, mid)

def s_setting(ctx, t, lt):
    gy = 900
    k = sstep(lt/4.4)
    cam = (lerp(1.22, 1.04, k), lerp(-60, 0, k), lerp(-80, 0, k))
    scene_bg(ctx, cam, gy, seed=1.4)
    def mid():
        playa(ctx, gy, t, seed=2)
        grandstand(ctx, 560, gy + 60, 0.9)
        rocks = [(-100, 1000, 260, 1080, 30), (700, 960, 980, 1010, -20), (60, 1160, 420, 1240, 40), (900, 1120, 620, 1300, -30),
                 (-200, 1400, 300, 1520, 50), (1100, 1400, 760, 1560, 30)]
        for i, (x0, y0, x1, y1, b) in enumerate(rocks):
            s = 0.25 + (y1 - gy)/700
            groove(ctx, path_pts(x0, y0, x1, y1, b), 16*s)
            stone(ctx, x1, y1 + 8*s, 80*s, seed=i)
    layer(ctx, cam, 1.0, mid)

def dust_devil(ctx, x, gy, h, t, a=1.0):
    for k in range(14):
        u = k/13; y = gy - u*h; r = 40 + 220*u**1.4
        ctx.save(); ctx.translate(x + 30*math.sin(t*4 + u*3), y); ctx.scale(1, 0.25)
        ctx.arc(0, 0, r, 0, 6.3); ctx.restore()
        ctx.set_source_rgba(0.78, 0.66, 0.48, 0.28*a); ctx.fill()
    ctx.set_source_rgba(0.55, 0.45, 0.32, 0.8*a)
    for k in range(24):
        u = (k/24 + t*0.4) % 1; r = 40 + 220*u**1.4; ang = t*9 + k*1.7
        ctx.arc(x + math.cos(ang)*r + 30*math.sin(t*4 + u*3), gy - u*h + math.sin(ang)*r*0.25, 7, 0, 6.3); ctx.fill()

def s_theories(ctx, t, lt):
    gy = 1000
    cam = (1.05 + lt*0.03, 0, 60)
    p1 = char_t(2, "dust") - T[2] + 0.1; p2 = char_t(2, "even") - T[2] + 0.1
    phase = 0 if lt < p1 else (1 if lt < p2 else 2)
    scene_bg(ctx, cam, gy, (lambda c: sky(c, '#5f7fa8', '#c8d4e0', -900, 1300)) if phase == 0 else None, seed=2.2)
    def mid():
        playa(ctx, gy, t, seed=3)
        rx, ry = 700, 1330
        if phase == 2:
            ctx.save(); ctx.translate(rx, ry + 10); ctx.scale(1, 0.25); ctx.arc(0, 0, 190, 0, 6.3); ctx.restore()
            ctx.set_source_rgb(*hexc('#6fae4a')); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
            ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(5)
            for j in range(3):
                xx = rx - 120 + j*90 + 10*math.sin(t*3 + j); ctx.move_to(xx, ry + 8); ctx.line_to(xx + 30, ry + 2); ctx.stroke()
        groove(ctx, path_pts(1300, 1220, rx + 60, ry - 10, 20), 26)
        wob = 0.03*math.sin(t*14) if phase == 0 else 0
        stone(ctx, rx, ry, 105, rot=wob, seed=2)
        if phase == 0: wind(ctx, t, 1050, 1500, 0.6, 1500, 22, 4, 9)
        if phase == 1: dust_devil(ctx, rx + 40*math.sin(lt*2), ry + 20, 700, t)
        face = ['smile', 'shock', 'sniff'][phase]
        arms = [(-0.1, 2.2), (-2.4, 2.4), (-0.1, 1.2)][phase]
        person(ctx, 300, 1700, 600, '#e6e2d6', 'glasses', face, arms=arms, look=1, lean=(-0.08 if phase == 0 else 0))
        shadow(ctx, 300, 1700, 100)
    layer(ctx, cam, 1.0, mid)

def plane(ctx, x, y, t, spin=1.0):
    # small propeller plane facing left, (x, y) = wheels on the ground at the nose
    ctx.save(); ctx.translate(x, y)
    # tail wheel and main gear
    ctx.set_source_rgb(*INK); ctx.set_line_width(8)
    ctx.move_to(90, -80); ctx.line_to(80, -20); ctx.stroke()
    ctx.arc(80, -18, 22, 0, 6.3); fill_ink(ctx, hexc('#2c2a2e'), 4)
    ctx.move_to(372, -145); ctx.line_to(388, -24); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    ctx.arc(390, -14, 12, 0, 6.3); fill_ink(ctx, hexc('#2c2a2e'), 3)
    # fuselage
    ctx.move_to(20, -150); ctx.curve_to(60, -200, 200, -200, 300, -180); ctx.line_to(400, -175); ctx.line_to(400, -140)
    ctx.curve_to(300, -110, 120, -80, 40, -95); ctx.curve_to(10, -105, 5, -135, 20, -150); ctx.close_path()
    fill_ink(ctx, hexc('#d9483b'), 5)
    # tail fin
    ctx.move_to(340, -178); ctx.line_to(395, -270); ctx.line_to(420, -268); ctx.line_to(405, -175); ctx.close_path(); fill_ink(ctx, hexc('#d9483b'), 5)
    # wing
    ctx.move_to(110, -165); ctx.line_to(250, -160); ctx.line_to(240, -140); ctx.line_to(100, -145); ctx.close_path(); fill_ink(ctx, hexc('#f2c230'), 4)
    # cockpit with the pilot
    ctx.save(); ctx.move_to(120, -190); ctx.curve_to(140, -260, 220, -260, 230, -190); ctx.close_path(); ctx.clip()
    ctx.set_source_rgb(*hexc('#bfe0f2')); ctx.paint()
    person(ctx, 180, -60, 300, '#6b5a3c', 'glasses', 'smile', legs_hidden=1, look=-1)
    ctx.restore()
    ctx.move_to(120, -190); ctx.curve_to(140, -260, 220, -260, 230, -190); ctx.close_path(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    # propeller
    ctx.arc(10, -128, 16, 0, 6.3); fill_ink(ctx, hexc('#555a63'), 4)
    if spin > 0.5:
        ctx.save(); ctx.translate(2, -128); ctx.scale(0.18, 1); ctx.arc(0, 0, 95, 0, 6.3); ctx.restore()
        ctx.set_source_rgba(0.85, 0.88, 0.9, 0.55); ctx.fill()
    else:
        L = 90*math.cos(t*2)
        ctx.move_to(2, -128 - L); ctx.line_to(2, -128 + L); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
    ctx.restore()

def s_pilot(ctx, t, lt):
    gy = 1000
    cam = (1.05 + lt*0.03, 0, 60)
    scene_bg(ctx, cam, gy, seed=3.1)
    ton = 0.5; troll = 1.2
    def mid():
        playa(ctx, gy, t, seed=4)
        u = lt - troll
        plane(ctx, 560, 1460, t, 1.0 if lt > ton else 0.0)
        if lt > ton: wind(ctx, -t, 1150, 1450, 0.6, 1600, 20, 5, 9)
        for j, (x, y, r) in enumerate(((430, 1400, 70), (310, 1500, 85))):
            k = clamp(u/1.6) if u > 0 else 0
            xx = x - 100*sstep(k)
            stone(ctx, xx, y, r, rot=-k*math.pi*1.6, seed=j + 3, lift=abs(math.sin(k*math.pi*2))*12)
    layer(ctx, cam, 1.0, mid)

def s_cousins(ctx, t, lt):
    gy = 1000
    cam = (1.05 + lt*0.03, 0, 60)
    scene_bg(ctx, cam, gy, seed=4.0)
    tg = char_t(4, "GPS") - T[4]
    def mid():
        playa(ctx, gy, t, seed=5)
        stone(ctx, 545, 1480, 110, seed=5, gps=(lt > tg), t=t)
        richard(ctx, 280, 1690, 600, 'smile', arms=(-0.1, 0.35), look=1, prop=(None if lt > tg else gps_prop))
        jim(ctx, 800, 1690, 600, 'smile', arms=(-0.35, 0.1), look=-1)
        shadow(ctx, 280, 1690, 100); shadow(ctx, 800, 1690, 100)
    layer(ctx, cam, 1.0, mid)

def tumbleweed(ctx, x, y, r, rot):
    ctx.save(); ctx.translate(x, y - r); ctx.rotate(rot)
    ctx.set_source_rgb(*hexc('#9a7a4a')); ctx.set_line_width(4)
    for k in range(9):
        a = k*0.7
        ctx.arc(0, 0, r*(0.5 + 0.5*((k*37) % 10)/10), a, a + 3.6); ctx.stroke()
    ctx.restore()

def s_boring(ctx, t, lt):
    gy = 1000
    cam = (1.05 + lt*0.03, 0, 60)
    night = clamp(0.5 + 0.8*math.sin(lt*3.2 - 1.2)) if lt > 1.6 else 0.0
    def skyl():
        sky_day(ctx)
        if night > 0:
            ctx.set_source_rgba(*hexc('#23264f'), 0.9*night); ctx.rectangle(-3000, -3000, 9000, 9000); ctx.fill()
            stars(ctx, 60, 3, t, night)
        if lt > 1.6:
            a = (lt - 1.6)*3.2
            sx = 540 - 650*math.cos(a % math.pi); sy = 700 - 450*math.sin(a % math.pi)
            ctx.arc(sx, sy, 60, 0, 6.3); ctx.set_source_rgba(1, 0.92, 0.5, 0.95*(1 - night)); ctx.fill()
    layer(ctx, cam, 0.2, skyl)
    layer(ctx, cam, 0.45, lambda: mountains(ctx, gy, 4.0))
    def mid():
        playa(ctx, gy, t, seed=5)
        if night > 0:
            ctx.set_source_rgba(*hexc('#23264f'), 0.45*night); ctx.rectangle(-3000, gy, 9000, 4000); ctx.fill()
        stone(ctx, 545, 1480, 110, seed=5, gps=True, t=t)
        sway = 0.05*math.sin(t*1.3)
        richard(ctx, 280, 1690, 600, 'bored', lean=sway, look=1)
        jim(ctx, 800, 1690, 600, 'bored', lean=-sway, look=-1)
        shadow(ctx, 280, 1690, 100); shadow(ctx, 800, 1690, 100)
    layer(ctx, cam, 1.0, mid)

STONES_WIDE = [(150, 1180, 55, 0), (520, 1120, 45, 1), (820, 1260, 65, 2), (330, 1420, 80, 3), (700, 1560, 95, 4)]

def rain(ctx, t, a):
    ctx.set_source_rgba(0.85, 0.9, 1, 0.55*a); ctx.set_line_width(4)
    for k in range(70):
        x = (k*113 % 1500) - 200; y = ((k*271 + t*1600) % 2200) - 200
        ctx.move_to(x, y); ctx.line_to(x - 14, y + 60)
    ctx.stroke()

def s_pond(ctx, t, lt):
    gy = 1000
    cam = (1.05 + lt*0.03, 0, 60)
    tf = 1.5
    night = clamp((lt - tf)/0.6)
    def skyl():
        sky(ctx, '#6a7a8c', '#b8c0c8', -900, 1300)
        if night > 0:
            ctx.set_source_rgba(*hexc('#23264f'), night); ctx.rectangle(-3000, -3000, 9000, 9000); ctx.fill()
            stars(ctx, 70, 6, t, night)
        cloud(ctx, 100, 250, 1.3, (0.75, 0.78, 0.82), 0.95*(1 - night)); cloud(ctx, 650, 180, 1.2, (0.72, 0.75, 0.8), 0.95*(1 - night))
    layer(ctx, cam, 0.2, skyl)
    layer(ctx, cam, 0.45, lambda: mountains(ctx, gy, 5.0))
    def mid():
        playa(ctx, gy, t, water=clamp(lt/1.1), ice=clamp((lt - tf - 0.3)/0.9), seed=6)
        for x, y, r, s in STONES_WIDE:
            stone(ctx, x, y, r, seed=s)
        if night > 0:
            ctx.set_source_rgba(*hexc('#23264f'), 0.4*night); ctx.rectangle(-3000, gy, 9000, 4000); ctx.fill()
        if lt < tf + 0.2: rain(ctx, t, clamp(1 - (lt - tf)/0.2) if lt > tf else 1.0)
    layer(ctx, cam, 1.0, mid)

def s_crack(ctx, t, lt):
    gy = 1000
    cam = (1.05 + lt*0.03, 0, 60)
    tc = 1.0
    def skyl():
        sky_gold(ctx)
        sy = gy - 420 - 160*clamp(lt/3.5)
        ctx.arc(820, sy, 90, 0, 6.3); ctx.set_source_rgba(1, 0.95, 0.7, 1); ctx.fill()
        for k in range(12):
            a = k*math.pi/6 + lt*0.2
            ctx.move_to(820 + math.cos(a)*110, sy + math.sin(a)*110); ctx.line_to(820 + math.cos(a)*170, sy + math.sin(a)*170)
        ctx.set_source_rgba(1, 0.9, 0.6, 0.6); ctx.set_line_width(8); ctx.stroke()
    layer(ctx, cam, 0.2, skyl)
    layer(ctx, cam, 0.45, lambda: mountains(ctx, gy, 5.0))
    def mid():
        playa(ctx, gy, t, water=1.0, ice=1.0, crack=clamp((lt - tc)/1.6), seed=6)
        for x, y, r, s in STONES_WIDE:
            stone(ctx, x, y, r, seed=s)
        ctx.set_source_rgba(1, 0.75, 0.4, 0.12); ctx.rectangle(-3000, gy, 9000, 4000); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_push(ctx, t, lt):
    gy = 860
    cam = (1.04 + lt*0.03, 0, 40)
    tc = 1.1
    scene_bg(ctx, cam, gy, sky_gold, seed=6.0)
    def mid():
        playa(ctx, gy, t, water=1.0, ice=0.35, seed=7)
        ry = 1420; r = 140
        rx0 = 600
        rx = rx0 + (75*(lt - tc) if lt > tc else 0)
        sheet_right = (rx0 - r*0.9) - 90*max(0, tc - lt)*1.0
        if lt > tc: sheet_right = rx - r*0.9
        groove(ctx, [(rx0 - 40, ry - 10), (rx - 40, ry - 10)], 46)
        ice_sheet(ctx, sheet_right - 360, ry + 10, 380, 120, 1.0, seed=2)
        stone(ctx, rx, ry, r, seed=7)
        # mud piling up in front of the stone
        if lt > tc:
            k = clamp((lt - tc)/1.5)
            ctx.save(); ctx.translate(rx + r*0.95, ry - 4); ctx.scale(1, 0.45); ctx.arc(0, 0, 30*k + 4, math.pi, 2*math.pi); ctx.restore()
            fill_ink(ctx, hexc('#a48c68'), 3)
        wind(ctx, t, 1150, 1600, 0.6, 1100, 18, 7, 8)
    layer(ctx, cam, 1.0, mid)

def s_dozens(ctx, t, lt):
    gy = 920
    cam = (1.05 + lt*0.03, 0, 40)
    scene_bg(ctx, cam, gy, sky_gold, seed=7.0)
    def mid():
        playa(ctx, gy, t, water=1.0, ice=0.35, seed=8)
        rnd = random.Random(9)
        items = []
        for row in range(4):
            y = 1080 + row*150 + row*row*20
            s = 0.3 + (y - gy)/650
            for k in range(3):
                x0 = 175 + k*270 + (110 if row in (0, 2) else 0) + rnd.uniform(-30, 30)
                items.append((y, x0, s, row*4 + k))
        items.sort()
        for row in range(4):
            its = items[row*3:row*3 + 3]
            for y, x0, s, sd in its:
                x = x0 + 30*s*lt
                groove(ctx, [(x0 - 80*s, y - 4*s), (x - 40*s, y - 4*s)], 14*s)
                ice_sheet(ctx, x - 150*s, y + 4*s, 95*s, 36*s, 0.9, seed=sd)
            for y, x0, s, sd in its:
                stone(ctx, x0 + 30*s*lt, y, 55*s, seed=sd)
        wind(ctx, t, 1000, 1700, 0.45, 1000, 16, 8, 6)
    layer(ctx, cam, 1.0, mid)

def s_lucky(ctx, t, lt):
    gy = 1000
    cam = (1.05 + lt*0.03, 0, 60)
    scene_bg(ctx, cam, gy, sky_gold, seed=8.0)
    def mid():
        playa(ctx, gy, t, water=1.0, ice=0.35, seed=9)
        for j, (x0, y) in enumerate(((150, 1120), (460, 1180), (780, 1110))):
            x = x0 + 25*lt; s = 0.3 + (y - gy)/650
            groove(ctx, [(x0 - 120, y - 3), (x - 30, y - 3)], 12*s)
            ice_sheet(ctx, x - 130*s, y + 3, 100*s, 30*s, 0.9, seed=j)
            stone(ctx, x, y, 45*s, seed=j)
        # cousins on the dry shore in front
        ctx.rectangle(-3000, 1420, 9000, 3000); ctx.set_source_rgb(*hexc('#cdb88e')); ctx.fill()
        ctx.move_to(-3000, 1420); ctx.line_to(6000, 1420); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        richard(ctx, 270, 1700, 600, 'smile', arms=(-0.1, 2.0), look=0.5, prop=cam_prop)
        jim(ctx, 810, 1700, 600, 'shock', arms=(-2.3, 0.1), look=-0.6)
        shadow(ctx, 270, 1700, 100); shadow(ctx, 810, 1700, 100)
    layer(ctx, cam, 1.0, mid)

def s_unlucky(ctx, t, lt):
    gy = 1000
    cam = (1.05 + lt*0.025, 0, 60)
    scene_bg(ctx, cam, gy, seed=9.0)
    def mid():
        playa(ctx, gy, t, water=0.7, ice=0.2, seed=10)
        x = 470 + 22*lt
        groove(ctx, [(300, 1296), (x - 40, 1296)], 24)
        ice_sheet(ctx, x - 170, 1306, 120, 36, 0.35, seed=4)
        stone(ctx, x, 1300, 80, seed=10)
        person(ctx, 250, 1700, 600, '#d9a03b', 'cap', 'smile', arms=(-0.1, 2.3), look=0.6, prop=phone_prop)
        person(ctx, 820, 1700, 580, '#7a4a6b', 'bonnet', 'smile', arms=(-0.2, 0.15), look=-0.6)
        shadow(ctx, 250, 1700, 100); shadow(ctx, 820, 1700, 100)
    layer(ctx, cam, 1.0, mid)

def boat(ctx, x, wy, sail, t):
    ctx.save(); ctx.translate(x, wy + 6*math.sin(t*2))
    # sailor behind the hull
    person(ctx, -90, 20, 260, '#41506b', 'cap', 'smile', legs_hidden=1, look=1)
    # mast and sail
    mh = lerp(220, 640, sail)
    ctx.rectangle(-8, -mh - 20, 16, mh + 20); fill_ink(ctx, hexc('#7a4a2c'), 4)
    sw = lerp(110, 360, sail)
    ctx.move_to(14, -mh - 10); ctx.curve_to(14 + sw*0.9, -mh*0.6, 14 + sw*0.9, -mh*0.3, 14 + sw, -40); ctx.line_to(14, -40); ctx.close_path()
    fill_ink(ctx, (0.98, 0.97, 0.93), 5)
    ctx.set_source_rgba(0.15, 0.12, 0.3, 0.12); ctx.move_to(14, -mh*0.5); ctx.line_to(14 + sw*0.8, -mh*0.35); ctx.line_to(14 + sw, -40); ctx.line_to(14, -40); ctx.close_path(); ctx.fill()
    # heavy hull
    ctx.move_to(-260, -40); ctx.line_to(260, -40); ctx.curve_to(240, 30, 180, 70, 120, 70); ctx.line_to(-170, 70); ctx.curve_to(-220, 60, -250, 20, -260, -40); ctx.close_path()
    fill_ink(ctx, hexc('#5a3a2a'), 6)
    ctx.set_source_rgba(1, 1, 1, 0.25); ctx.rectangle(-240, -30, 480, 10); ctx.fill()
    ctx.restore()

def s_sailboat(ctx, t, lt):
    wy = 1250
    cam = (1.04 + lt*0.03, 0, 40)
    tb = char_t(12, "if the") - T[12]
    sail = sstep((lt - tb)/0.7) if lt > tb else 0.0
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 150, 300, 1.0), cloud(ctx, 760, 200, 0.8)))
    layer(ctx, cam, 0.45, lambda: mountains(ctx, wy - 80, 1.0))
    def mid():
        ctx.rectangle(-3000, wy, 9000, 3000)
        g = cairo.LinearGradient(0, wy, 0, wy + 700); g.add_color_stop_rgb(0, *hexc('#5fa3d0')); g.add_color_stop_rgb(1, *hexc('#2f6f9f'))
        ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ctx.set_source_rgba(1, 1, 1, 0.4); ctx.set_line_width(5)
        for k in range(14):
            yy = wy + 40 + (k*83 % 600); xx = ((k*197 - t*60) % 1600) - 300
            ctx.move_to(xx, yy); ctx.line_to(xx + 70, yy); ctx.stroke()
        pos = 30*lt + (220*(lt - tb - 0.3)**1.3 if lt > tb + 0.3 else 0)
        bx = 330 + min(pos, 160)
        boat(ctx, bx, wy + 160, sail, t)
        wind(ctx, t, 500, 1300, 0.5, 900, 16, 9, 7)
    layer(ctx, cam, 1.0, mid)

def s_icesail(ctx, t, lt):
    gy = 820
    cam = (1.04 + lt*0.03, 0, 40)
    scene_bg(ctx, cam, gy, sky_gold, seed=10.0)
    def mid():
        playa(ctx, gy, t, water=1.0, ice=0.35, seed=11)
        ry = 1400; r = 120
        rx = 640 + 40*lt
        groove(ctx, [(380, ry - 8), (rx - 40, ry - 8)], 40)
        ice_sheet(ctx, rx - r*0.9 - 470, ry + 10, 480, 150, 1.0, seed=5)
        stone(ctx, rx, ry, r, seed=12)
        k = clamp(lt/2.5)
        ctx.save(); ctx.translate(rx + r*0.95, ry - 4); ctx.scale(1, 0.45); ctx.arc(0, 0, 24 + 26*k, math.pi, 2*math.pi); ctx.restore()
        fill_ink(ctx, hexc('#a48c68'), 3)
        # wind landing on the whole sheet
        wind(ctx, t, 1200, 1500, 0.75, 1000, 26, 11, 8)
    layer(ctx, cam, 1.0, mid)

def s_nothief(ctx, t, lt):
    gy = 1000
    cam = (1.05 + lt*0.03, 0, 60)
    tl = char_t(14, "The ice") - T[14]
    scene_bg(ctx, cam, gy, seed=11.0)
    def mid():
        playa(ctx, gy, t, water=(0.6 if lt > tl else 0.0), ice=(0.2 if lt > tl else 0.0), seed=12)
        groove(ctx, path_pts(-200, 1260, 520, 1400, -40), 30)
        if lt > tl:
            u = lt - tl
            ice_sheet(ctx, 470 + 60*u, 1400, 90, 30, 1.0, seed=8)
        else:
            # a dark empty end of the trail
            ctx.save(); ctx.translate(530, 1400); ctx.scale(1, 0.3); ctx.arc(0, 0, 26, 0, 6.3); ctx.restore(); ctx.set_source_rgb(*hexc('#8c7656')); ctx.fill()
        face = 'stern' if lt < tl else 'shock'
        ranger(ctx, 820, 1700, 620, face, look=-1, arms=(-0.5, 0.1) if lt < tl else (-0.1, 0.1))
        shadow(ctx, 820, 1700, 110)
    layer(ctx, cam, 1.0, mid)

def jeep(ctx, x, gy, t, moving=1.0):
    ctx.save(); ctx.translate(x, gy)
    for wx in (70, 290):
        ctx.save(); ctx.translate(wx, -50); ctx.rotate(-t*8*moving)
        ctx.arc(0, 0, 52, 0, 6.3); fill_ink(ctx, hexc('#2c2a2e'), 5)
        ctx.arc(0, 0, 22, 0, 6.3); fill_ink(ctx, hexc('#9aa3ad'), 3)
        ctx.move_to(-22, 0); ctx.line_to(22, 0); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        ctx.restore()
    rrect(ctx, 0, -200, 360, 120, 18); fill_ink(ctx, hexc('#3d7a52'), 6)
    ctx.move_to(130, -200); ctx.line_to(160, -300); ctx.line_to(330, -300); ctx.line_to(345, -200); ctx.close_path(); fill_ink(ctx, hexc('#3d7a52'), 6)
    ctx.move_to(170, -205); ctx.line_to(190, -280); ctx.line_to(320, -280); ctx.line_to(330, -205); ctx.close_path(); fill_ink(ctx, hexc('#bfe0f2'), 4)
    ctx.rectangle(-10, -150, 30, 40); fill_ink(ctx, hexc('#f2e6a0'), 4)
    ctx.restore()

def s_rule(ctx, t, lt):
    gy = 1000
    cam = (1.05 + lt*0.025, 0, 60)
    ts_ = 1.4
    scene_bg(ctx, cam, gy, seed=12.0)
    def mid():
        playa(ctx, gy, t, seed=13)
        groove(ctx, path_pts(-150, 1090, 110, 1175, -15), 16)
        stone(ctx, 135, 1180, 55, seed=13)
        k = sstep(lt/ts_)
        jx = lerp(1150, 610, k)
        jeep(ctx, jx, 1640, t, 1.0 if lt < ts_ else 0.0)
        if lt < ts_ + 0.4:
            for j in range(4):
                ctx.arc(jx + 380 + j*40, 1600 - j*20, 30 + j*10, 0, 6.3); ctx.set_source_rgba(0.85, 0.78, 0.62, 0.5 - j*0.1); ctx.fill()
        up = lt > 0.5
        ranger(ctx, 380, 1720, 600, 'stern', arms=((-1.2, 1.3) if up else None), look=1)
        shadow(ctx, 380, 1720, 100)
    layer(ctx, cam, 1.0, mid)

def s_twist(ctx, t, lt):
    gy = 1000
    cam = (1.05 + lt*0.03, 0, 60)
    scene_bg(ctx, cam, gy, sky_gold, seed=13.0)
    tj = char_t(16, "It took") - T[16]
    def mid():
        playa(ctx, gy, t, seed=14)
        groove(ctx, path_pts(-200, 1300, 480, 1440, -30), 28)
        stone(ctx, 540, 1450, 100, seed=5, gps=True, t=t)
        happy = lt > tj
        j1 = 70*abs(math.sin((lt - tj)*6)) if happy else 0
        j2 = 70*abs(math.sin((lt - tj)*6 + 1.2)) if happy else 0
        richard(ctx, 280, 1690 - j1, 600, 'smile' if happy else 'bored', arms=((-2.4, 2.4) if happy else None), look=1)
        jim(ctx, 800, 1690 - j2, 600, 'smile' if happy else 'bored', arms=((-2.4, 2.4) if happy else None), look=-1)
        shadow(ctx, 280, 1690, 100 - j1*0.4); shadow(ctx, 800, 1690, 100 - j2*0.4)
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_setting), (T[2]-0.1, s_theories), (T[3]-0.1, s_pilot), (T[4]-0.1, s_cousins),
         (T[5]-0.1, s_boring), (T[6]-0.1, s_pond), (T[7]-0.1, s_crack), (T[8]-0.1, s_push),
         (T[9]-0.1, s_dozens), (T[10]-0.1, s_lucky), (T[11]-0.1, s_unlucky), (T[12]-0.1, s_sailboat),
         (T[13]-0.1, s_icesail), (T[14]-0.1, s_nothief), (T[15]-0.1, s_rule), (T[16]-0.1, s_twist), (END, None)]

_troll = T[3] - 0.1 + 1.2
_tcrack = T[7] - 0.1 + 1.0
_tpush = T[8] - 0.1 + 1.1
_tstop = T[15] - 0.1 + 1.4
KICKS += [(_troll, 12), (_tcrack, 16), (_tpush, 14), (_tstop, 12)]
RUMBLE = [(_tpush, _tpush + 1.6, 3), (T[9]-0.1, T[9]+2.9, 3)]
