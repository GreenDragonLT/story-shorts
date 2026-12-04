# ---------------------------------------------------------------- story: Galloping Gertie (Tacoma Narrows, 1940)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)

FLASH_AT = [T[1] - 0.05]
KICKS = []
RUMBLE = []
STEEL = '#5f8f7e'      # the bridge's green-grey steel
ROAD = '#8b8780'
WATER = '#3f6f8a'

def sky_grey(ctx, y0=-900, y1=1300): sky(ctx, '#7d8fa6', '#cfd6dd', y0, y1)

def hills(ctx, gy, col='#4f6b5a', seed=0):
    ctx.move_to(-2500, gy)
    for i in range(0, 70): ctx.line_to(-2500 + i*90, gy - 120 - 90*math.sin(i*0.37 + seed)**2 - 40*math.sin(i*1.3))
    ctx.line_to(4000, gy + 10); ctx.line_to(-2500, gy + 10); ctx.close_path(); fill_ink(ctx, hexc(col), 4)
    for i in range(40):
        x = -1500 + i*95; y = gy - 70 - 60*math.sin(i*0.37*0.9 + seed)**2
        ctx.move_to(x, y - 90); ctx.line_to(x + 30, y); ctx.line_to(x - 30, y); ctx.close_path(); fill_ink(ctx, hexc('#2f4f3e'), 3)

def water(ctx, wy, t, col=WATER, rough=0.0):
    ctx.rectangle(-3000, wy, 9000, 4000)
    g = cairo.LinearGradient(0, wy, 0, wy + 1200); g.add_color_stop_rgb(0, *hexc(col)); g.add_color_stop_rgb(1, *mixc(hexc(col), (0.05, 0.08, 0.2), 0.5))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.45 + 0.2*rough); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(16):
        xx = ((k*233 + t*(40 + 120*rough)) % 1800) - 400; yy = wy + 30 + (k*61 % 500)
        ctx.move_to(xx, yy); ctx.line_to(xx + 70 + 40*rough, yy - 8*rough); ctx.stroke()

def wind_lines(ctx, t, a=1.0, n=14, sp=900, y0=200, y1=1500):
    if a <= 0: return
    rnd = random.Random(7)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(n):
        y = rnd.uniform(y0, y1); L = rnd.uniform(140, 320); x = ((t*sp*rnd.uniform(0.8, 1.3) + rnd.random()*2000) % 2000) - 500
        ctx.move_to(x, y); ctx.curve_to(x + L*0.4, y - 14, x + L*0.7, y + 10, x + L, y)
        ctx.set_source_rgba(1, 1, 1, 0.65*a); ctx.set_line_width(7); ctx.stroke()

def bridge(ctx, dy, t, xa=140, xb=940, bounce=0.0, twist=0.0, gone=0.0, open_deck=False, col=STEEL):
    """side view. dy = deck centre line. bounce: vertical wave amp. twist: twisting amp. gone: centre falls (0..1+)"""
    top = dy - 430
    def deck_c(x):
        if xa <= x <= xb:
            u = (x - xa)/(xb - xa)
            return dy + bounce*math.sin(2*math.pi*u)*math.sin(t*5)
        return dy
    def tw(x):
        if xa <= x <= xb:
            u = (x - xa)/(xb - xa)
            return twist*math.sin(math.pi*u)*math.sin(t*4.2)
        return 0.0
    gap0, gap1 = lerp(xa, xb, 0.28), lerp(xa, xb, 0.72)
    # main cables
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for (x0, x1, y0, y1, sag) in ((-700, xa, dy - 20, top, 0.15), (xa, xb, top, top, 1.0), (xb, 1800, top, dy - 20, 0.15)):
        ctx.move_to(x0, y0)
        for i in range(1, 41):
            u = i/40; x = lerp(x0, x1, u); y = lerp(y0, y1, u) + sag*370*4*u*(1 - u)
            ctx.line_to(x, y)
        ctx.set_source_rgb(*INK); ctx.set_line_width(11); ctx.stroke_preserve() if False else ctx.stroke()
    # hangers
    ctx.set_source_rgb(*INK); ctx.set_line_width(3)
    for x in range(int(xa) + 30, int(xb), 36):
        if gone > 0 and gap0 < x < gap1: continue
        u = (x - xa)/(xb - xa); cy_ = top + 370*4*u*(1 - u)
        ctx.move_to(x, cy_); ctx.line_to(x, deck_c(x) - 14 - abs(tw(x))); ctx.stroke()
    # deck
    def band(x0, x1, off=0.0, rot=0.0, piv=None):
        ctx.save()
        if piv: ctx.translate(*piv); ctx.rotate(rot); ctx.translate(-piv[0], -piv[1])
        ctx.translate(0, off)
        xs = [x0 + (x1 - x0)*i/60 for i in range(61)]
        # road surface (shows when the deck tips toward us)
        for i in range(60):
            xm = (xs[i] + xs[i+1])/2; s = tw(xm); c = deck_c(xm)
            yt = c - 14 - max(0, s); yb = c + 14 + max(0, -s)
            ctx.rectangle(xs[i], yt, xs[i+1] - xs[i] + 1, yb - yt)
            ctx.set_source_rgb(*(hexc(ROAD) if s > 2 else hexc(col) if s > -2 else mixc(hexc(col), (0.1, 0.1, 0.2), 0.4))); ctx.fill()
        ctx.move_to(xs[0], deck_c(xs[0]) - 14 - max(0, tw(xs[0])))
        for x in xs: ctx.line_to(x, deck_c(x) - 14 - max(0, tw(x)))
        for x in reversed(xs): ctx.line_to(x, deck_c(x) + 14 + max(0, -tw(x)))
        ctx.close_path(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        if open_deck:
            ctx.set_line_width(3)
            for x in range(int(x0), int(x1) - 20, 30):
                c = deck_c(x); ctx.move_to(x, c + 14); ctx.line_to(x + 15, c + 40); ctx.line_to(x + 30, c + 14); ctx.stroke()
            ctx.move_to(x0, deck_c(x0) + 40); ctx.line_to(x1, deck_c(x1) + 40); ctx.stroke()
        ctx.restore()
    if gone <= 0:
        band(-700, 1800)
    else:
        g2 = gone*gone
        band(-700, gap0 - 10, 0, -0.08*min(1, gone), (gap0, dy))
        band(gap1 + 10, 1800, 0, 0.08*min(1, gone), (gap1, dy))
        band(gap0, gap1, 1300*g2, 0.25*gone, ((gap0 + gap1)/2, dy))
    # towers
    for x in (xa, xb):
        for d in (-18, 18):
            ctx.rectangle(x + d - 11, top - 30, 22, dy - top + 520); fill_ink(ctx, hexc(col), 5)
        for yy in (top - 20, top + 150, dy + 40):
            ctx.rectangle(x - 30, yy, 60, 18); fill_ink(ctx, hexc(col), 4)

def deck_end(ctx, cx, cy, ang, s=1.0, open_deck=False, car_on=False, cable_top=-800):
    """end-on view of the deck, rotating about its centre"""
    hw = 260*s
    # hanger lines to the deck edges (they stretch as it twists)
    ex = [(-hw*math.cos(ang) + 0*math.sin(ang), -hw*math.sin(ang)), (hw*math.cos(ang), hw*math.sin(ang))]
    ctx.set_source_rgb(*INK); ctx.set_line_width(6)
    for (dx, dy_) in ex: ctx.move_to(cx + dx, cable_top); ctx.line_to(cx + dx, cy + dy_); ctx.stroke()
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang); ctx.scale(s, s)
    ctx.rectangle(-260, -10, 520, 26); fill_ink(ctx, hexc(ROAD), 6)
    if open_deck:
        ctx.set_line_width(5)
        for x0 in (-260, 220):
            ctx.rectangle(x0, -10, 40, 130); ctx.set_source_rgb(*INK); ctx.stroke()
            ctx.move_to(x0, -10); ctx.line_to(x0 + 40, 120); ctx.move_to(x0 + 40, -10); ctx.line_to(x0, 120); ctx.stroke()
    else:
        for x0 in (-262, 236):
            ctx.rectangle(x0, -110, 26, 230); fill_ink(ctx, hexc(STEEL), 6)
    if car_on:
        ctx.save(); ctx.translate(-60, -10)
        rrect(ctx, -70, -70, 140, 60, 16); fill_ink(ctx, hexc('#2f3f5a'), 5)
        rrect(ctx, -50, -110, 100, 50, 14); fill_ink(ctx, hexc('#2f3f5a'), 5)
        ctx.rectangle(-36, -100, 72, 30); fill_ink(ctx, hexc('#bcd8ea'), 3)
        ctx.restore()
    ctx.restore()

def car(ctx, x, gy, s=1.0, rot=0.0, dog=False, col='#2f3f5a'):
    ctx.save(); ctx.translate(x, gy); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -230, -130, 460, 100, 40); fill_ink(ctx, hexc(col), 6)
    ctx.move_to(-150, -125); ctx.curve_to(-120, -230, 110, -230, 150, -125); ctx.close_path(); fill_ink(ctx, hexc(col), 6)
    ctx.move_to(-125, -128); ctx.curve_to(-100, -205, -10, -205, -10, -205); ctx.line_to(-10, -128); ctx.close_path(); fill_ink(ctx, hexc('#bcd8ea'), 4)
    ctx.move_to(10, -128); ctx.line_to(10, -205); ctx.curve_to(90, -200, 115, -170, 128, -128); ctx.close_path(); fill_ink(ctx, hexc('#bcd8ea'), 4)
    if dog:
        ctx.save(); ctx.translate(-70, -160)
        ctx.arc(0, 0, 26, 0, 6.3); fill_ink(ctx, hexc('#1c1a1e'), 3)
        ctx.save(); ctx.translate(-18, 6); ctx.scale(0.5, 1); ctx.arc(0, 0, 16, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#1c1a1e'), 3)
        ctx.arc(8, -4, 4, 0, 6.3); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.restore()
    for wx in (-140, 140):
        ctx.arc(wx, -30, 46, 0, 6.3); fill_ink(ctx, hexc('#222228'), 6)
        ctx.arc(wx, -30, 18, 0, 6.3); fill_ink(ctx, hexc('#c8ccd2'), 3)
    ctx.restore()

def flag(ctx, x, y, t, amp=1.0, col='#c9362c', L=320, Hh=190):
    ctx.rectangle(x - 10, y - 30, 20, 1400); fill_ink(ctx, hexc('#c8c8cc'), 5)
    ctx.arc(x, y - 36, 18, 0, 6.3); fill_ink(ctx, hexc('#e2c04a'), 4)
    def yy(u): return amp*u*40*math.sin(u*7 - t*11)
    ctx.move_to(x + 10, y)
    for i in range(1, 21): u = i/20; ctx.line_to(x + 10 + L*u, y + yy(u))
    for i in range(20, -1, -1): u = i/20; ctx.line_to(x + 10 + L*u, y + Hh + yy(u))
    ctx.close_path(); fill_ink(ctx, hexc(col), 5)
    ctx.set_source_rgba(1, 1, 1, 0.25)
    for i in range(20): u = i/20; ctx.rectangle(x + 10 + L*u, y + Hh*0.42 + yy(u), L/20 + 1, Hh*0.16); ctx.fill()

def fish(ctx, x, y, s, col, d=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*d, s)
    ctx.move_to(-50, 0); ctx.curve_to(-20, -30, 30, -30, 50, 0); ctx.curve_to(30, 30, -20, 30, -50, 0); ctx.close_path(); fill_ink(ctx, hexc(col), 4)
    ctx.move_to(-48, 0); ctx.line_to(-80, -22); ctx.line_to(-80, 22); ctx.close_path(); fill_ink(ctx, hexc(col), 4)
    ctx.arc(28, -6, 5, 0, 6.3); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()

def crowd_row(ctx, gy, ht, n, x0, dx, faces='smile', t=0.0, look=0.0):
    cols = ['#41506b', '#7a4a6b', '#3d6b52', '#a65b3c', '#5c7fa3', '#c9665a']
    hats = ['bowler', 'bonnet', 'cap', 'top', 'bonnet', 'cap']
    for i in range(n):
        person(ctx, x0 + i*dx, gy + (i % 2)*24, ht, cols[i % 6], hats[i % 6], faces if isinstance(faces, str) else faces[i % len(faces)],
               blink=((int(t*10) + i*7) % 23 == 0), look=look)

# ---------------------------------------------------------------- shots
def s_hook(ctx, t, lt):
    wy = 1300
    cam = (1.0 + lt*0.035, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_grey(ctx), cloud(ctx, 100, 300, 1.2, (0.9, 0.92, 0.95)), cloud(ctx, 760, 220, 1.0, (0.9, 0.92, 0.95))))
    layer(ctx, cam, 0.45, lambda: hills(ctx, wy - 40))
    def mid():
        water(ctx, wy, t, rough=1.0)
        bridge(ctx, 1000, t, twist=60 + 30*min(1, lt/2), bounce=10)
        wind_lines(ctx, t, 1.0)
    layer(ctx, cam, 1.0, mid)

def s_setting(ctx, t, lt):
    wy = 1320
    k = sstep(lt/4.0)
    cam = (lerp(1.35, 1.0, k), lerp(-150, 0, k), lerp(-260, 0, k))
    layer(ctx, cam, 0.15, lambda: (sky(ctx, '#3e7fd2', '#b8d0ec', -900, 1300), cloud(ctx, 120, 300, 1.2), cloud(ctx, 720, 200, 1.0)))
    layer(ctx, cam, 0.45, lambda: hills(ctx, wy - 40, '#5f8a5a'))
    def mid():
        water(ctx, wy, t)
        bridge(ctx, 1020, t)
        for i, x in enumerate((60, 1020)):
            ctx.save(); ctx.translate(x, 0); ctx.scale(0.35, 0.35); flag(ctx, 0, 1500, t, 0.6, ['#c9362c', '#3f6fb0'][i]); ctx.restore()
        # little cars crossing
        for i in range(3):
            x = ((lt*180 + i*420) % 1600) - 300
            car(ctx, x, 1006, 0.12, col=['#c9362c', '#2f3f5a', '#e0a030'][i])
    layer(ctx, cam, 1.0, mid)

def s_thin(ctx, t, lt):
    cam = (1.05 + lt*0.04, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky(ctx, '#3e7fd2', '#b8d0ec', -600, 1600))
    def mid():
        water(ctx, 1500, t)
        deck_end(ctx, 540, 960, 0.0, 1.3, car_on=True)
        # wind hits the solid side wall and piles up
        a = clamp(lt - 1.0)
        rnd = random.Random(2)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(6):
            ph = (lt*0.9 + k/6) % 1; y = 820 + k*40
            x = -200 + ph*420
            ctx.move_to(x, y); ctx.line_to(x + 140, y); ctx.set_source_rgba(1, 1, 1, 0.8*a); ctx.set_line_width(8); ctx.stroke()
            ctx.move_to(x + 140, y); ctx.line_to(x + 110, y - 18); ctx.move_to(x + 140, y); ctx.line_to(x + 110, y + 18); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_gertie(ctx, t, lt):
    wy = 1320
    cam = (1.25 + lt*0.04, 80, -60)
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#3e7fd2', '#b8d0ec', -900, 1300), cloud(ctx, 160, 260, 1.1)))
    layer(ctx, cam, 0.45, lambda: hills(ctx, wy - 40, '#5f8a5a'))
    def mid():
        water(ctx, wy, t)
        bridge(ctx, 1000, t, bounce=40)
        for i in range(2):
            x = ((lt*220 + i*500) % 1400) - 200
            u = (x - 140)/800; yb = 1000 + (40*math.sin(2*math.pi*u)*math.sin(t*5) if 0 <= u <= 1 else 0)
            car(ctx, x, yb - 8, 0.16, rot=0.25*math.cos(2*math.pi*u)*math.sin(t*5) if 0 <= u <= 1 else 0, col=['#c9362c', '#e0a030'][i])
        crowd_row(ctx, 1700, 420, 3, 160, 380, 'smile', t)
    layer(ctx, cam, 1.0, mid)

def s_tunnel(ctx, t, lt):
    cam = (1.08 + lt*0.04, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#d9cfb8')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        ctx.set_source_rgba(*hexc('#c2b597'), 0.6)
        for i in range(-10, 30): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()
        # wind tunnel box
        rrect(ctx, 60, 520, 960, 560, 30); fill_ink(ctx, hexc('#5a6270'), 6)
        ctx.rectangle(110, 570, 860, 460); fill_ink(ctx, hexc('#cfe0ea'), 5)
        # fan at left
        ctx.save(); ctx.translate(110, 800)
        for k in range(4):
            ctx.save(); ctx.rotate(t*14 + k*math.pi/2); ctx.scale(1, 0.4); ctx.arc(0, -90, 50, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#8a9099'), 4)
        ctx.arc(0, 0, 22, 0, 6.3); fill_ink(ctx, hexc('#3a3a42'), 4); ctx.restore()
        ctx.save(); ctx.rectangle(110, 570, 860, 460); ctx.clip()
        wind_lines(ctx, t, 0.9, 10, 1200, 600, 1000)
        ctx.restore()
        ang = 0.45*math.sin(t*4.5)*clamp(lt/1.5)
        ctx.save(); ctx.translate(0, 0)
        deck_end(ctx, 640, 820, ang, 0.45, cable_top=570)
        ctx.restore()
        person(ctx, 820, 1900, 800, '#5b4a3c', 'glasses', 'shock' if lt > 2.2 else 'neutral', arms=(-0.3, -2.0), look=-1, legs_hidden=1)
        # table
        ctx.rectangle(-200, 1080, 1500, 50); fill_ink(ctx, hexc('#8a5a36'), 5)
    layer(ctx, cam, 1.0, mid)

def s_nov(ctx, t, lt):
    wy = 1300
    cam = (1.05 + lt*0.04, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_grey(ctx), cloud(ctx, ((lt*120) % 1400) - 300, 250, 1.3, (0.85, 0.87, 0.9)), cloud(ctx, ((lt*160 + 700) % 1400) - 300, 400, 1.0, (0.85, 0.87, 0.9))))
    layer(ctx, cam, 0.45, lambda: hills(ctx, wy - 40))
    def mid():
        water(ctx, wy, t, rough=1.0)
        bridge(ctx, 1000, t, bounce=25)
        # bending tree in the foreground
        b = 0.25 + 0.1*math.sin(t*6)
        ctx.save(); ctx.translate(900, 1900); ctx.rotate(b)
        ctx.rectangle(-18, -500, 36, 500); fill_ink(ctx, hexc('#5a3f2a'), 5)
        for dx, dy_, r in ((0, -560, 130), (-80, -470, 90), (80, -480, 100)): ctx.arc(dx, dy_, r, 0, 6.3); fill_ink(ctx, hexc('#3f6b4a'), 5)
        ctx.restore()
        wind_lines(ctx, t, 1.0, 18, 1100)
    layer(ctx, cam, 1.0, mid)

def s_twist(ctx, t, lt):
    cam = (1.0 + lt*0.035, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky_grey(ctx, -600, 1600))
    def mid():
        water(ctx, 1500, t, rough=1.0)
        a = clamp(lt/1.5)
        ang = 0.78*a*math.sin(t*3.2)
        deck_end(ctx, 540, 1000, ang, 1.4, car_on=True)
        wind_lines(ctx, t, 1.0, 16, 1100, 300, 1400)
    layer(ctx, cam, 1.0, mid)

def s_crawl(ctx, t, lt):
    td = char_t(7, "His daughter") - T[7]
    ang = 0.12*math.sin(t*3.2)
    cam = (1.05 + lt*0.03, lerp(0, 60, sstep((lt - td + 0.3)/0.8)), 0)
    layer(ctx, cam, 0.2, lambda: sky_grey(ctx, -600, 1600))
    def mid():
        ctx.save(); ctx.translate(540, 1300); ctx.rotate(ang); ctx.translate(-540, -1300)
        ctx.rectangle(-1500, 1300, 4000, 900); fill_ink(ctx, hexc(ROAD), 6)
        ctx.set_source_rgb(0.95, 0.85, 0.3)
        for i in range(8): ctx.rectangle(-600 + i*300, 1500, 150, 16); ctx.fill()
        ctx.rectangle(-1500, 1100, 4000, 200); fill_ink(ctx, hexc(STEEL), 6)   # solid side girder
        car(ctx, 300, 1420, 0.9, rot=0.06, dog=True)
        # the editor crawling away on hands and knees
        x = 440 + max(0, lt - 0.6)*40
        person(ctx, x, 1660, 380, '#41506b', 'bowler', 'scared', lean=1.0, arms=(0.75, 0.65), run=t*4)
        ctx.restore()
        wind_lines(ctx, t, 0.9, 12, 1000, 300, 1200)
    layer(ctx, cam, 1.0, mid)

def s_collapse(ctx, t, lt):
    wy = 1300
    tc = 1.0
    u = clamp((lt - tc)/1.6, 0, 1.2)
    cam = (1.0 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky_grey(ctx))
    layer(ctx, cam, 0.45, lambda: hills(ctx, wy - 40))
    def mid():
        water(ctx, wy, t, rough=1.0)
        bridge(ctx, 1000, t, twist=70 if u <= 0 else 20, gone=u)
        if u > 0.55:
            v = (u - 0.55)/0.65
            rnd = random.Random(5)
            for k in range(26):
                ang = -math.pi/2 + rnd.uniform(-1.2, 1.2); sp = rnd.uniform(400, 1100)
                x = 540 + rnd.uniform(-200, 200) + math.cos(ang)*sp*v; y = wy + math.sin(ang)*sp*v + 900*v*v
                if y < wy + 20:
                    ctx.arc(x, y, 16 + rnd.random()*20, 0, 6.3); fill_ink(ctx, (0.92, 0.96, 1.0), 3)
    layer(ctx, cam, 1.0, mid)

def s_lucky(ctx, t, lt):
    tu = T[10] - T[9]
    unl = lt > tu
    if not unl:
        cam = (1.12 + lt*0.03, 0, 0)
        layer(ctx, cam, 0.2, lambda: sky_grey(ctx))
        def mid():
            ctx.rectangle(-2000, 1250, 6000, 2000); fill_ink(ctx, hexc('#6f8f5a'), 5)
            crowd_row(ctx, 1600, 560, 4, 150, 260, ['smile', 'neutral', 'smile', 'shock'], t)
        layer(ctx, cam, 1.0, mid)
    else:
        v = lt - tu
        cam = (1.1 + v*0.02, 0, 0)
        layer(ctx, cam, 0.2, lambda: sky(ctx, '#6b7686', '#b9c0c8', -600, 1300))
        def mid():
            water(ctx, 1150, t, '#4a6a80')
            # one quiet ring on the water
            for k in range(3):
                r = ((v*60 + k*80) % 240) + 20
                ctx.save(); ctx.translate(540, 1300); ctx.scale(1, 0.25); ctx.arc(0, 0, r*3, 0, 6.3); ctx.restore()
                ctx.set_source_rgba(1, 1, 1, 0.5*(1 - r/260)); ctx.set_line_width(5); ctx.stroke()
        layer(ctx, cam, 1.0, mid)

def s_flag(ctx, t, lt):
    cam = (1.1 + lt*0.04, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#3e7fd2', '#b8d0ec', -600, 1600), cloud(ctx, 120, 300, 1.0), cloud(ctx, 700, 500, 0.8)))
    def mid():
        ctx.rectangle(-2000, 1500, 6000, 2000); fill_ink(ctx, hexc('#7fae55'), 5)
        flag(ctx, 300, 640, t, 0.4 + 0.8*clamp(lt/2.0), '#3f6fb0', 520, 320)
        wind_lines(ctx, t, 0.8, 10, 900, 400, 1300)
        person(ctx, 820, 1780, 520, '#7a4a6b', 'bonnet', 'smile', look=-1)
    layer(ctx, cam, 1.0, mid)

def s_feedback(ctx, t, lt):
    cam = (1.05 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky_grey(ctx, -600, 1600))
    def mid():
        water(ctx, 1500, t, rough=1.0)
        a = 0.15 + 0.6*clamp(lt/4.0)
        ang = a*math.sin(t*3.4)
        deck_end(ctx, 540, 960, ang, 1.3)
        # wind arrows pushing on the up-tilted side
        s = math.cos(t*3.4)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(4):
            y = 860 + k*50 - 120*math.sin(ang)
            x = 80 + ((lt*300 + k*60) % 140)
            ctx.set_source_rgba(1, 1, 1, 0.85); ctx.set_line_width(10 + 6*a)
            ctx.move_to(x, y); ctx.line_to(x + 140 + 80*a, y - 60*s*a); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_film(ctx, t, lt):
    ts_ = char_t(13, "Engineering") - T[13] - 0.2
    if lt < ts_:
        cam = (1.1 + lt*0.04, 0, 0)
        layer(ctx, cam, 0.2, lambda: sky_grey(ctx))
        def mid():
            ctx.rectangle(-2000, 1300, 6000, 2000); fill_ink(ctx, hexc('#6f8f5a'), 5)
            ctx.save(); ctx.translate(-200, 200); ctx.scale(0.8, 0.8); bridge(ctx, 1000, t, twist=60); ctx.restore()
            cx, cy = 420, 1450
            ctx.set_source_rgb(*INK); ctx.set_line_width(10)
            for d in (-80, 0, 80): ctx.move_to(cx, cy); ctx.line_to(cx + d, cy + 300); ctx.stroke()
            rrect(ctx, cx - 90, cy - 120, 180, 120, 14); fill_ink(ctx, hexc('#3a3a42'), 5)
            for k in range(2):
                ctx.save(); ctx.translate(cx - 40 + k*80, cy - 170); ctx.rotate(t*6)
                ctx.arc(0, 0, 50, 0, 6.3); fill_ink(ctx, hexc('#5a5a66'), 4)
                for j in range(3): ctx.arc(28*math.cos(j*2.1), 28*math.sin(j*2.1), 9, 0, 6.3); ctx.set_source_rgb(*INK); ctx.fill()
                ctx.restore()
            ctx.rectangle(cx - 160, cy - 85, 70, 50); fill_ink(ctx, hexc('#5a5a66'), 4)
            person(ctx, 680, 1800, 560, '#5b4a3c', 'glasses', 'shock', arms=(-0.3, -1.6), look=-1)
        layer(ctx, cam, 1.0, mid)
    else:
        v = lt - ts_
        cam = (1.05 + v*0.04, 0, 0)
        def mid():
            ctx.set_source_rgb(*hexc('#2a2633')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
            rrect(ctx, 90, 300, 900, 640, 10); fill_ink(ctx, hexc('#e8e4d8'), 6)
            ctx.save(); ctx.rectangle(110, 320, 860, 600); ctx.clip()
            ctx.translate(110, 320); ctx.scale(0.8, 0.55)
            sky(ctx, '#b5b5b5', '#e0e0e0', 0, 1100); water(ctx, 920, t, '#777777'); bridge(ctx, 700, t, twist=60, col='#666666')
            ctx.restore()
            # projector beam
            ctx.move_to(540, 1900); ctx.line_to(90, 300); ctx.line_to(990, 300); ctx.close_path()
            ctx.set_source_rgba(1, 1, 0.85, 0.08); ctx.fill()
            cols = ['#41506b', '#7a4a6b', '#3d6b52', '#a65b3c', '#5c7fa3']
            for i in range(5):
                person(ctx, 120 + i*210, 2050 + (i % 2)*40, 620, cols[i], ['cap', None, 'glasses', None, 'cap'][i], 'shock' if i % 2 else 'neutral', legs_hidden=1)
        layer(ctx, cam, 1.0, mid)

def s_newbridge(ctx, t, lt):
    wy = 1320
    cam = (1.05 + lt*0.035, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#3e7fd2', '#b8d0ec', -900, 1300), cloud(ctx, 120, 300, 1.2), cloud(ctx, 700, 200, 1.0)))
    layer(ctx, cam, 0.45, lambda: hills(ctx, wy - 40, '#5f8a5a'))
    def mid():
        water(ctx, wy, t)
        bridge(ctx, 960, t, open_deck=True, col='#4f7f9a')
        # wind passing straight through the open truss
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(8):
            x = ((lt*600 + k*170) % 1500) - 300; y = 960 + 20 + (k % 3)*8
            ctx.move_to(x, y); ctx.line_to(x + 90, y); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(5); ctx.stroke()
        for i in range(2):
            x = ((lt*200 + i*560) % 1500) - 200
            car(ctx, x, 948, 0.12, col=['#c9362c', '#2f9f6a'][i])
        person(ctx, 820, 1800, 520, '#5c7fa3', 'cap', 'smile', look=-1)
    layer(ctx, cam, 1.0, mid)

def s_reef(ctx, t, lt):
    cam = (1.08 + lt*0.03, 0, 0)
    def mid():
        g = cairo.LinearGradient(0, 0, 0, 1920); g.add_color_stop_rgb(0, *hexc('#3f8fb0')); g.add_color_stop_rgb(1, *hexc('#123a55'))
        ctx.set_source(g); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        # light rays
        for k in range(5):
            ctx.move_to(100 + k*220, -100); ctx.line_to(180 + k*220, -100); ctx.line_to(60 + k*260, 1500); ctx.line_to(0 + k*260, 1500); ctx.close_path()
            ctx.set_source_rgba(1, 1, 1, 0.06); ctx.fill()
        ctx.rectangle(-2000, 1550, 6000, 1000); fill_ink(ctx, hexc('#8a7f62'), 5)
        # sunken deck section with girders, tilted, encrusted
        ctx.save(); ctx.translate(540, 1480); ctx.rotate(-0.12)
        ctx.rectangle(-520, -30, 1040, 60); fill_ink(ctx, hexc('#5f6f62'), 6)
        ctx.rectangle(-520, -160, 1040, 130); fill_ink(ctx, hexc('#6f7f6a'), 6)
        for x in range(-480, 500, 120): ctx.rectangle(x, -160, 16, 130); fill_ink(ctx, hexc('#5a6a5a'), 3)
        rnd = random.Random(3)
        for k in range(22):
            x = rnd.uniform(-500, 500); y = rnd.uniform(-170, 20)
            ctx.arc(x, y, 10 + rnd.random()*16, 0, 6.3); fill_ink(ctx, hexc(rnd.choice(['#e07a5a', '#f2c230', '#c96aa0', '#f0e6d0'])), 3)
        ctx.restore()
        # kelp
        for k in range(6):
            x = 60 + k*190
            ctx.move_to(x, 1600)
            for j in range(1, 12): ctx.line_to(x + 25*math.sin(j*0.6 + t*1.5 + k), 1600 - j*45)
            ctx.set_source_rgb(*hexc('#3f7a3a')); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        for k in range(7):
            x = ((lt*(60 + k*12) + k*190) % 1400) - 200; y = 500 + k*110 + 20*math.sin(t*2 + k)
            fish(ctx, x, y, 0.8 + (k % 3)*0.2, ['#f2c230', '#e07a5a', '#7fb3e0', '#f0e6d0'][k % 4])
        # bubbles
        ctx.set_source_rgba(1, 1, 1, 0.5)
        for k in range(10):
            y = 1500 - ((lt*200 + k*170) % 1500); ctx.arc(820 + 20*math.sin(y*0.02), y, 8, 0, 6.3); ctx.fill()
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_setting), (T[2]-0.1, s_thin), (T[3]-0.1, s_gertie), (T[4]-0.1, s_tunnel),
         (T[5]-0.1, s_nov), (T[6]-0.1, s_twist), (T[7]-0.1, s_crawl), (T[8]-0.1, s_collapse),
         (T[9]-0.1, s_lucky), (T[11]-0.1, s_flag), (T[12]-0.1, s_feedback), (T[13]-0.1, s_film),
         (T[14]-0.1, s_newbridge), (T[15]-0.1, s_reef), (END, None)]

_tc = T[8] - 0.1 + 1.0
KICKS += [(0.6, 10), (T[6] + 0.6, 12), (_tc, 22), (_tc + 1.0, 26), (_tc + 1.25, 12), (T[4] - 0.1 + 2.2, 8)]
RUMBLE = [(T[6] - 0.1, T[6] + 3.0, 4), (_tc, _tc + 2.2, 7)]
