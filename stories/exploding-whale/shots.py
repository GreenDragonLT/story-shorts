# ---------------------------------------------------------------- story: The Exploding Whale (Florence, Oregon, 1970)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)

FLASH_AT = [T[1] - 0.05]
KICKS = []
RUMBLE = []
STINK = hexc('#9fc23a')
SAND = '#e3cf9e'; SEA = '#4f86a8'

def wisp(ctx, x, y, L, t, a=1.0, w=12, seed=0):
    if a <= 0: return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for lw_, col in ((w+8, INK), (w, STINK)):
        ctx.set_source_rgba(*col, a*0.9); ctx.set_line_width(lw_)
        ctx.move_to(x, y)
        for k in range(1, 13): ctx.line_to(x + 28*math.sin(k*0.8 + t*3 + seed), y - k*L/12)
        ctx.stroke()

def beach(ctx, gy, t, sea_y=None):
    sea_y = gy - 160 if sea_y is None else sea_y
    ctx.rectangle(-3000, sea_y, 9000, 400)
    g = cairo.LinearGradient(0, sea_y, 0, gy); g.add_color_stop_rgb(0, *hexc('#3f6f94')); g.add_color_stop_rgb(1, *hexc(SEA))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(10):
        xx = ((k*211 + t*30) % 1600) - 300; yy = sea_y + 30 + (k*37 % 100)
        ctx.move_to(xx, yy); ctx.line_to(xx + 80, yy); ctx.stroke()
    # surf line
    ctx.move_to(-3000, gy - 40)
    for i in range(0, 9001, 60): ctx.line_to(-3000 + i, gy - 40 + 10*math.sin(i*0.02 + t*2))
    ctx.line_to(6000, gy + 20); ctx.line_to(-3000, gy + 20); ctx.close_path(); fill_ink(ctx, (0.95, 0.97, 0.98), 4)
    ctx.rectangle(-3000, gy, 9000, 3000)
    g = cairo.LinearGradient(0, gy, 0, gy + 900); g.add_color_stop_rgb(0, *hexc(SAND)); g.add_color_stop_rgb(1, *hexc('#c9b07a'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgba(0.45, 0.35, 0.2, 0.18)
    for k in range(40): ctx.arc((k*173) % 1400 - 150, gy + 60 + (k*97 % 800), 5, 0, 6.3); ctx.fill()

def dunes(ctx, gy):
    ctx.move_to(-2000, gy)
    for i in range(0, 61): ctx.line_to(-2000 + i*100, gy - 90 - 70*math.sin(i*0.45)**2)
    ctx.line_to(4000, gy + 10); ctx.line_to(-2000, gy + 10); ctx.close_path(); fill_ink(ctx, hexc('#d6bf86'), 4)
    ctx.set_source_rgb(*hexc('#6f8f4a')); ctx.set_line_width(5)
    for i in range(30):
        x = -800 + i*110; y = gy - 100 - 60*math.sin(i*0.9)**2
        for d in (-12, 0, 12): ctx.move_to(x, y + 30); ctx.line_to(x + d, y); ctx.stroke()

def whale(ctx, x, gy, s=1.0, wet=0.0):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    body = hexc('#6f7782')
    ctx.move_to(-520, -40)
    ctx.curve_to(-380, -120, -200, -250, 0, -270)       # back towards head
    ctx.line_to(330, -270); ctx.curve_to(400, -270, 420, -230, 420, -170)  # boxy head
    ctx.line_to(420, -40); ctx.curve_to(420, 0, 380, 10, 330, 10)
    ctx.line_to(-380, 10); ctx.curve_to(-450, 10, -500, -10, -520, -40); ctx.close_path()
    g = cairo.LinearGradient(0, -270, 0, 10); g.add_color_stop_rgb(0, *mixc(body, (1, 1, 1), 0.12)); g.add_color_stop_rgb(1, *mixc(body, (0.1, 0.1, 0.25), 0.4))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    # tail flukes
    ctx.move_to(-510, -45); ctx.curve_to(-600, -120, -700, -150, -760, -110); ctx.curve_to(-680, -80, -640, -50, -640, -30)
    ctx.curve_to(-680, -10, -740, 20, -770, 60); ctx.curve_to(-680, 50, -580, 10, -510, -20); ctx.close_path(); fill_ink(ctx, mixc(body, (0.1, 0.1, 0.25), 0.2), 6)
    # wrinkles
    ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(4)
    for i in range(9):
        xx = -300 + i*70; ctx.move_to(xx, -200 + abs(i-4)*8); ctx.curve_to(xx + 15, -150, xx - 10, -100, xx + 5, -60); ctx.stroke()
    # jaw + closed eye (it's long dead: X-free, just a closed lid)
    ctx.set_source_rgb(*INK); ctx.set_line_width(5)
    ctx.move_to(400, -30); ctx.line_to(140, -20); ctx.stroke()
    ctx.move_to(200, -120); ctx.curve_to(215, -110, 235, -110, 250, -120); ctx.stroke()
    ctx.restore()

def crate(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.rectangle(-60, -60, 120, 60); fill_ink(ctx, hexc('#a0703e'), 4)
    ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(3)
    ctx.move_to(-60, -30); ctx.line_to(60, -30); ctx.stroke()
    for k in range(3): rrect(ctx, -44 + k*30, -100, 24, 46, 6); fill_ink(ctx, hexc('#c9362c'), 3)
    ctx.restore()

def plunger(ctx, x, y, down=0.0):
    ctx.rectangle(x-60, y-90, 120, 90); fill_ink(ctx, hexc('#7a4a2c'), 5)
    py = y - 90 - 120*(1 - down)
    ctx.move_to(x, y-90); ctx.line_to(x, py); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
    rrect(ctx, x-70, py-20, 140, 26, 8); fill_ink(ctx, hexc('#3a3a42'), 4)

def hardhat_worker(ctx, x, gy, ht, face='neutral', **kw):
    person(ctx, x, gy, ht, '#e07a2e', None, face, **kw)
    hh = ht/3.5
    hy = gy - 1.45*hh - 1.05*hh - 0.48*hh   # head centre
    ctx.save(); ctx.translate(x, gy); ctx.rotate(kw.get('lean', 0.0)); ctx.translate(-x, -gy)
    ctx.arc(x, hy - hh*0.18, hh*0.56, math.pi, 2*math.pi); ctx.close_path(); fill_ink(ctx, hexc('#f2c230'), max(3, hh*0.07), PLUM)
    ctx.rectangle(x - hh*0.7, hy - hh*0.2, hh*1.4, hh*0.1); fill_ink(ctx, hexc('#f2c230'), max(3, hh*0.05), PLUM)
    ctx.restore()

def car(ctx, x, gy, s=1.0, crush=0.0):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    col = hexc('#3f8f8a')
    rrect(ctx, -300, -150, 600, 110, 30); fill_ink(ctx, col, 6)
    roof = -260 + 90*crush
    ctx.move_to(-170, -150); ctx.line_to(-110, roof); ctx.line_to(130, roof + 20*crush); ctx.line_to(190, -150); ctx.close_path(); fill_ink(ctx, col, 6)
    if crush < 0.7:
        ctx.move_to(-140, -150); ctx.line_to(-95, roof + 18); ctx.line_to(0, roof + 18); ctx.line_to(0, -150); ctx.close_path(); fill_ink(ctx, hexc('#bcd8ea'), 4)
        ctx.move_to(20, -150); ctx.line_to(20, roof + 18); ctx.line_to(115, roof + 18 + 15*crush); ctx.line_to(160, -150); ctx.close_path(); fill_ink(ctx, hexc('#bcd8ea'), 4)
    ctx.rectangle(-300, -95, 600, 14); fill_ink(ctx, hexc('#d9d9d9'), 3)
    for wx in (-180, 180):
        ctx.arc(wx, -40, 60, 0, 6.3); fill_ink(ctx, hexc('#2a2a33'), 6)
        ctx.arc(wx, -40, 26, 0, 6.3); fill_ink(ctx, hexc('#c8ccd2'), 4)
    ctx.restore()

def chunk(ctx, x, y, r, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.move_to(r, 0)
    for k in range(1, 8):
        a = k*2*math.pi/7; rr = r*(0.75 + 0.25*math.sin(k*2.3))
        ctx.line_to(rr*math.cos(a), rr*math.sin(a))
    ctx.close_path(); fill_ink(ctx, hexc('#7d7a80'), max(3, r*0.12))
    ctx.arc(r*0.15, -r*0.1, r*0.35, 0, 6.3); ctx.set_source_rgb(*hexc('#d8c8b8')); ctx.fill()
    ctx.restore()

def gull(ctx, x, y, s, flap):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    f = 30*math.sin(flap)
    ctx.move_to(-60, -f); ctx.curve_to(-35, -20 - f*0.3, -12, -10, 0, 6); ctx.curve_to(12, -10, 35, -20 - f*0.3, 60, -f)
    ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke_preserve()
    ctx.set_source_rgb(0.97, 0.97, 0.97); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()

def boom(ctx, x, y, u, big=1.0):
    """explosion growing with u in 0..1"""
    if u <= 0: return
    r = (120 + 520*sstep(u))*big
    a = clamp(1.3 - u)
    for k in range(7):
        ang = k*0.9 + 0.3
        ctx.arc(x + math.cos(ang)*r*0.5, y + math.sin(ang)*r*0.35 - r*0.2, r*0.45, 0, 6.3)
        ctx.set_source_rgba(0.55, 0.52, 0.5, 0.9*a); ctx.fill()
    ctx.move_to(x + r*0.8, y)
    for k in range(1, 25):
        ang = k*math.pi/12; rr = r*(0.8 if k % 2 == 0 else 0.45)
        ctx.line_to(x + rr*math.cos(ang), y + rr*math.sin(ang)*0.8)
    ctx.close_path(); ctx.set_source_rgba(1, 0.72, 0.2, a); ctx.fill_preserve(); ctx.set_source_rgba(*INK, a); ctx.set_line_width(6); ctx.stroke()
    ctx.arc(x, y, r*0.25, 0, 6.3); ctx.set_source_rgba(1, 0.95, 0.7, a); ctx.fill()

def overcast():
    pass

def sky_nov(ctx, y0=-600, y1=1300):
    sky(ctx, '#7f9fbf', '#d3dde6', y0, y1)

# ---------------------------------------------------------------- shots
def s_hook(ctx, t, lt):
    gy = 1350
    cam = (1.1 + lt*0.035, 0, 220)
    layer(ctx, cam, 0.2, lambda: (sky_nov(ctx), cloud(ctx, 120, 260, 1.2, (0.92, 0.94, 0.97)), cloud(ctx, 760, 160, 1.0, (0.92, 0.94, 0.97))))
    def mid():
        beach(ctx, gy, t)
        whale(ctx, 420, gy + 120, 0.9)
        for k in range(5): crate(ctx, 120 + k*125, gy + 260, 0.9)
        for k in range(3): crate(ctx, 180 + k*125, gy + 190, 0.9)
        hardhat_worker(ctx, 900, gy + 420, 420, 'smile', arms=(-0.2, -1.0), look=-1)
    layer(ctx, cam, 1.0, mid)

def s_setting(ctx, t, lt):
    gy = 1200
    k = sstep(lt/4.5)
    cam = (lerp(1.3, 1.0, k), lerp(-180, 0, k), lerp(120, 0, k))
    layer(ctx, cam, 0.15, lambda: (sky_nov(ctx), cloud(ctx, 80, 300, 1.3, (0.92, 0.94, 0.97)), cloud(ctx, 700, 200, 1.0, (0.92, 0.94, 0.97))))
    layer(ctx, cam, 0.45, lambda: dunes(ctx, gy - 140))
    def mid():
        beach(ctx, gy, t, gy - 120)
        whale(ctx, 520, gy + 260, 1.0)
        for j in range(4): wisp(ctx, 220 + j*170, gy + 40, 360 + 200*k, t, 0.5 + 0.4*k, seed=j)
        gull(ctx, 200 + 30*math.sin(t), 700, 0.8, t*8); gull(ctx, 860, 620 + 20*math.sin(t*1.3), 0.7, t*8 + 1)
    layer(ctx, cam, 1.0, mid)

def s_highway(ctx, t, lt):
    gy = 1350
    tb = 1.6
    cam = (1.08 + lt*0.035, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky(ctx, '#3e7fd2', '#b8d0ec', -600, 1400))
    def far():
        ctx.move_to(-1200, gy - 100)
        for i in range(25): ctx.line_to(-1200 + i*150, gy - 260 - 200*abs(math.sin(i*0.55)))
        ctx.line_to(2600, gy); ctx.line_to(-1200, gy); ctx.close_path(); fill_ink(ctx, hexc('#6f8f6a'), 4)
        for i in range(14):
            x = -300 + i*130; y = gy - 140 - (i*37 % 80)
            ctx.move_to(x, y - 120); ctx.line_to(x + 45, y); ctx.line_to(x - 45, y); ctx.close_path(); fill_ink(ctx, hexc('#3f6b4a'), 3)
    layer(ctx, cam, 0.45, far)
    def mid():
        ctx.rectangle(-2000, gy, 6000, 900); fill_ink(ctx, hexc('#8a8378'), 5)
        ctx.rectangle(-2000, gy + 140, 6000, 200); fill_ink(ctx, hexc('#4a4a52'), 4)
        ctx.set_source_rgb(0.95, 0.85, 0.3)
        for i in range(10): ctx.rectangle(-200 + i*220, gy + 230, 110, 16); ctx.fill()
        if lt < tb:
            ctx.move_to(380, gy + 160); ctx.curve_to(380, gy - 40, 720, gy - 60, 720, gy + 160); ctx.close_path(); fill_ink(ctx, hexc('#8f8a84'), 6)
            ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(5); ctx.move_to(450, gy + 40); ctx.line_to(520, gy + 90); ctx.stroke()
        else:
            u = lt - tb
            boom(ctx, 550, gy + 80, u/0.6, 0.6)
            rnd = random.Random(3)
            for k in range(9):
                vx = rnd.uniform(-900, 900); vy = rnd.uniform(-1400, -700)
                chunk(ctx, 550 + vx*u, gy + 80 + vy*u + 1600*u*u, 22 + rnd.random()*20, u*5)
        plunger(ctx, 790, gy + 120, 1.0 if lt > tb - 0.1 else 0.0)
        hardhat_worker(ctx, 880, gy + 140, 380, 'smile' if lt > tb + 0.4 else 'neutral', arms=(-0.2, -1.6), look=-1)
    layer(ctx, cam, 1.0, mid)

def s_boulder(ctx, t, lt):
    gy = 1300
    cam = (1.15 + lt*0.05, 0, 200)
    layer(ctx, cam, 0.2, lambda: sky_nov(ctx))
    def mid():
        beach(ctx, gy, t)
        whale(ctx, 380, gy + 300, 1.1)
        # chalk "X" painted on the whale like a boulder marked for blasting
        a = clamp((lt - 0.3)*3)
        ctx.set_source_rgba(0.98, 0.98, 0.95, a); ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(300, gy + 60); ctx.line_to(440, gy + 200); ctx.move_to(440, gy + 60); ctx.line_to(300, gy + 200); ctx.stroke()
        def brush(ctx2, ex, ey, hh):
            ctx2.move_to(ex, ey); ctx2.line_to(ex - 40, ey - 90); ctx2.set_source_rgb(*INK); ctx2.set_line_width(8); ctx2.stroke()
            rrect(ctx2, ex - 62, ey - 120, 44, 40, 8); fill_ink(ctx2, hexc('#f4f1ea'), 4)
        hardhat_worker(ctx, 860, gy + 420, 520, 'smile', arms=(-0.2, -2.2 + 0.3*math.sin(lt*8)), prop=brush, look=-1)
    layer(ctx, cam, 1.0, mid)

def s_dynamite(ctx, t, lt):
    gy = 1300
    cam = (1.12 + lt*0.04, 0, 260)
    layer(ctx, cam, 0.2, lambda: sky_nov(ctx))
    def mid():
        beach(ctx, gy, t)
        whale(ctx, 520, gy + 210, 1.0)
        n = min(8, int(lt*3) + 2)
        for k in range(n):
            crate(ctx, 160 + (k % 5)*150, gy + 300 - (k // 5)*70, 1.0)
        for i in range(2):
            x = 120 + i*300 + ((lt*160 + i*150) % 300)
            def carry(ctx2, ex, ey, hh): crate(ctx2, ex - 20, ey + 30, 0.7)
            hardhat_worker(ctx, x + 300, gy + 560, 360, 'strain', run=lt*7 + i, lean=0.06, arms=(0.3, -1.2), prop=carry)
    layer(ctx, cam, 1.0, mid)

def s_plan(ctx, t, lt):
    gy = 1500
    cam = (1.05 + lt*0.04, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky_nov(ctx))
    def mid():
        beach(ctx, gy, t)
        hardhat_worker(ctx, 760, gy + 280, 640, 'smile', arms=(-0.3, -2.75), look=-1)
        # thought bubble with the plan: tiny bits + happy gulls
        for r, (bx, by) in ((26, (640, 1060)), (40, (560, 980))):
            ctx.arc(bx, by, r, 0, 6.3); fill_ink(ctx, (1, 1, 1), 4)
        ctx.new_path()
        ctx.save(); ctx.translate(400, 600); ctx.scale(1.0, 0.72)
        for k in range(10):
            a = k*2*math.pi/10
            ctx.arc(330*math.cos(a), 330*math.sin(a), 110, 0, 6.3); fill_ink(ctx, (1, 1, 1), 5)
        ctx.arc(0, 0, 340, 0, 6.3); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.restore()
        rnd = random.Random(5)
        for k in range(14):
            chunk(ctx, 200 + rnd.random()*400, 600 + rnd.random()*180, 10 + rnd.random()*6, k)
        for k in range(4):
            gx = 180 + k*130 + 30*math.sin(t*2 + k); gy2 = 470 + 25*math.sin(t*3 + k)
            gull(ctx, gx, gy2, 0.7, t*9 + k)
    layer(ctx, cam, 1.0, mid)

def s_crowd(ctx, t, lt):
    gy = 1350
    cam = (1.1 + lt*0.04, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky_nov(ctx))
    layer(ctx, cam, 0.45, lambda: dunes(ctx, gy - 100))
    def mid():
        ctx.rectangle(-2000, gy - 100, 6000, 2000); fill_ink(ctx, hexc(SAND), 5)
        cols = ['#41506b', '#7a4a6b', '#3d6b52', '#a65b3c', '#5c7fa3', '#c9665a']
        hats = ['cap', 'bonnet', None, 'cap', 'bowler', 'bonnet']
        for i in range(7):
            x = 60 + i*140
            person(ctx, x, gy + 130 + (i % 2)*30, 380, cols[i % 6], hats[i % 6], 'smile', blink=((int(t*10) + i*7) % 23 == 0))
        # rope line
        ctx.set_source_rgb(*INK); ctx.set_line_width(8)
        ctx.move_to(-200, gy + 120); ctx.curve_to(300, gy + 160, 700, gy + 160, 1300, gy + 120); ctx.stroke()
        for x in (0, 520, 1040): ctx.rectangle(x - 10, gy + 80, 20, 200); fill_ink(ctx, hexc('#7a4a2c'), 4)
        # TV camera on tripod
        cx, cy = 820, gy + 380
        ctx.set_source_rgb(*INK); ctx.set_line_width(10)
        for d in (-90, 0, 90): ctx.move_to(cx, cy); ctx.line_to(cx + d, cy + 300); ctx.stroke()
        rrect(ctx, cx - 120, cy - 110, 220, 120, 14); fill_ink(ctx, hexc('#3a3a42'), 5)
        ctx.arc(cx - 140, cy - 50, 48, 0, 6.3); fill_ink(ctx, hexc('#5a5a66'), 5)
        ctx.arc(cx - 140, cy - 50, 22, 0, 6.3); fill_ink(ctx, hexc('#9fc0d8'), 3)
        if int(t*2) % 2 == 0: ctx.arc(cx + 70, cy - 85, 12, 0, 6.3); ctx.set_source_rgb(0.9, 0.15, 0.1); ctx.fill()
        person(ctx, cx + 200, gy + 700, 420, '#5b6b7a', 'cap', 'neutral', arms=(-0.2, -1.5), look=-1)
    layer(ctx, cam, 1.0, mid)

def s_blast(ctx, t, lt):
    gy = 1350
    tp = char_t(7, "Chunks") - T[7] - 0.5
    u = lt - tp
    cam = (1.0 + lt*0.03, 0, lerp(120, -150, sstep(u/1.5)) if u > 0 else 120)
    layer(ctx, cam, 0.2, lambda: (sky_nov(ctx, -900, 1300), cloud(ctx, 150, 100, 1.2, (0.92, 0.94, 0.97))))
    def mid():
        beach(ctx, gy, t)
        if u < 0.05:
            whale(ctx, 540, gy + 250, 0.95)
            for k in range(6): crate(ctx, 260 + k*110, gy + 330, 0.8)
        else:
            # what is left at the bottom
            ctx.save(); ctx.translate(540, gy + 250); ctx.scale(1, 0.4)
            ctx.arc(0, 0, 300, math.pi, 2*math.pi); ctx.restore(); fill_ink(ctx, hexc('#6f7782'), 6)
            # lingering smoke column
            sm = clamp(u/0.5)*clamp(2.6 - u)
            for k in range(6):
                ctx.arc(540 + 80*math.sin(k*1.7), gy + 100 - k*170 - u*60, 170 + k*25, 0, 6.3)
                ctx.set_source_rgba(0.62, 0.6, 0.58, 0.55*sm); ctx.fill()
            boom(ctx, 540, gy + 150, u/1.6, 1.7)
            rnd = random.Random(11)
            for k in range(44):
                vx = rnd.uniform(-900, 900); vy = rnd.uniform(-2300, -900)
                x = 540 + vx*u; y = gy + 150 + vy*u + 950*u*u
                chunk(ctx, x, y, 26 + rnd.random()*40, u*(3 + k % 4))
        # plunger in the corner
        plunger(ctx, 980, gy + 560, 1.0 if lt > tp - 0.2 else 0.0)
    layer(ctx, cam, 1.0, mid)

def s_rain(ctx, t, lt):
    gy = 1450
    tc = char_t(8, "one huge") - T[8]
    cam = (1.05 + lt*0.03, lerp(0, 220, sstep((lt - tc + 0.6)/0.8)), 0)
    layer(ctx, cam, 0.2, lambda: sky_nov(ctx))
    layer(ctx, cam, 0.45, lambda: dunes(ctx, gy - 120))
    def mid():
        ctx.rectangle(-2000, gy - 120, 6000, 2000); fill_ink(ctx, hexc('#b8b0a0'), 5)  # parking lot
        cols = ['#41506b', '#7a4a6b', '#3d6b52', '#a65b3c', '#5c7fa3']
        for i in range(5):
            x = 40 + i*150 - lt*80*(1 + i % 2)
            person(ctx, x, gy + 150, 360, cols[i], ['cap', 'bonnet', None, 'cap', 'bowler'][i], 'scared', run=lt*13 + i, lean=-0.12, arms=(-2.6, 2.6))
        crush = sstep((lt - tc - 0.25)/0.15)
        car(ctx, 1060, gy + 220, 1.0, crush)
        # big piece falling onto the roof
        fy = lerp(-900, gy - 40 + 90*crush, clamp((lt - tc + 0.6)/0.85)**2)
        chunk(ctx, 1040, fy, 120, 0.3)
        rnd = random.Random(21)
        for k in range(16):
            x = rnd.random()*1300 - 100; sp = 900 + rnd.random()*700
            y = ((lt*sp + rnd.random()*2400) % 2400) - 600
            chunk(ctx, x, y, 14 + rnd.random()*18, lt*3 + k)
    layer(ctx, cam, 1.0, mid)

def s_lucky(ctx, t, lt):
    tu = T[10] - T[9]
    unl = lt > tu
    gy = 1500
    cam = (1.15 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky_nov(ctx))
    def mid():
        ctx.rectangle(-2000, gy - 200, 6000, 2000); fill_ink(ctx, hexc(SAND), 5)
        cols = ['#41506b', '#7a4a6b', '#3d6b52']
        for i, (x, hat) in enumerate([(220, 'cap'), (540, 'bonnet'), (860, 'bowler')]):
            person(ctx, x, gy + 200, 620, cols[i], hat, 'strain' if unl else 'smile')
            if unl:
                rnd = random.Random(i)
                for k in range(7):
                    ctx.arc(x + rnd.uniform(-90, 90), gy + 200 - rnd.uniform(150, 560), 10 + rnd.random()*10, 0, 6.3)
                    ctx.set_source_rgb(*hexc('#7d7a80')); ctx.fill()
                wisp(ctx, x - 50, gy - 300, 500, t, clamp((lt - tu)*2), seed=i)
                wisp(ctx, x + 60, gy - 280, 450, t, clamp((lt - tu)*2), seed=i + 3)
        if unl:
            ctx.set_source_rgba(*STINK, 0.15*clamp((lt - tu)/1.2)); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_balloon(ctx, t, lt):
    tp = char_t(11, "Pop it") - T[11] + 0.5
    cam = (1.1 + lt*0.035, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#e8d7b4')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        ctx.set_source_rgba(*hexc('#c7b28a'), 0.6)
        for i in range(-10, 30): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()
        ctx.rectangle(-1000, 1300, 3000, 1200); fill_ink(ctx, hexc('#8a5a36'))
        u = lt - tp
        if u < 0:
            wob = 1 + 0.03*math.sin(lt*6)
            ctx.save(); ctx.translate(540, 1080); ctx.scale(wob, 1/wob)
            ctx.move_to(0, -230); ctx.curve_to(200, -230, 220, 100, 0, 210); ctx.curve_to(-220, 100, -200, -230, 0, -230); ctx.close_path()
            fill_ink(ctx, hexc('#e0503a'), 6)
            ctx.set_source_rgba(1, 1, 1, 0.45); ctx.arc(-70, -110, 36, 0, 6.3); ctx.fill()
            ctx.restore()
            # pin poking from below
            py = 1500 - 160*clamp((lt - tp + 0.8)/0.8)
            ctx.move_to(540, py); ctx.line_to(540, py + 260); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
            ctx.arc(540, py + 270, 26, 0, 6.3); fill_ink(ctx, hexc('#3f7fd2'), 4)
        else:
            rnd = random.Random(4)
            for k in range(40):
                ang = -math.pi/2 + rnd.uniform(-1.3, 1.3); sp = rnd.uniform(500, 1500)
                x = 540 + math.cos(ang)*sp*u; y = 1150 + math.sin(ang)*sp*u + 1400*u*u
                ctx.arc(x, y, 14 + rnd.random()*16, 0, 6.3); fill_ink(ctx, hexc('#7fb3e0'), 3)
            for k in range(6):
                a = k*1.05
                ctx.move_to(540, 1150); ctx.line_to(540 + math.cos(a)*120*min(1, u*6), 1150 + math.sin(a)*90*min(1, u*6))
            ctx.set_source_rgb(*hexc('#e0503a')); ctx.set_line_width(14); ctx.stroke()
        person(ctx, 900, 1700, 640, '#7a4a6b', 'bonnet', 'shock' if u > 0 else 'neutral', legs_hidden=1, look=-1)
    layer(ctx, cam, 1.0, mid)

def s_wet(ctx, t, lt):
    gy = 1500
    cam = (1.0 + lt*0.03, 0, -100)
    layer(ctx, cam, 0.2, lambda: sky_nov(ctx, -900, 1500))
    def mid():
        beach(ctx, gy, t)
        # slow-motion big pieces arcing over the beach
        rnd = random.Random(9)
        for k in range(7):
            ph = (lt*0.22 + k/7) % 1
            x = -100 + ph*1300; y = gy - 200 - math.sin(ph*math.pi)*(700 + rnd.random()*500)
            chunk(ctx, x, y, 60 + rnd.random()*50, ph*4 + k)
            ctx.set_source_rgba(*hexc('#7fb3e0'), 0.8)
            for j in range(3): ctx.arc(x - 70 - j*40, y + 20 + j*16, 10, 0, 6.3); ctx.fill()
        gull(ctx, 820, 500, 0.9, t*10)
    layer(ctx, cam, 1.0, mid)

def s_bury(ctx, t, lt):
    gy = 1350
    tb = char_t(13, "Workers") - T[13]
    cam = (1.08 + lt*0.04, 0, 200)
    layer(ctx, cam, 0.2, lambda: sky_nov(ctx))
    def mid():
        beach(ctx, gy, t)
        # leftover pile shrinking under sand
        cover = sstep((lt - tb)/1.6)
        ctx.save(); ctx.translate(540, gy + 300); ctx.scale(1, 0.45)
        ctx.arc(0, 0, 330, math.pi, 2*math.pi); ctx.restore(); fill_ink(ctx, mixc(hexc('#6f7782'), hexc(SAND), cover), 6)
        # gulls flying off up and away
        for k in range(5):
            x = 300 + k*120 + lt*260; y = 900 - k*40 - lt*170
            gull(ctx, x, y, 0.8, t*11 + k)
        if lt > tb - 0.2:
            for i, x in enumerate((220, 880)):
                def shovel(ctx2, ex, ey, hh):
                    ctx2.move_to(ex, ey); ctx2.line_to(ex - 90, ey + 120); ctx2.set_source_rgb(*INK); ctx2.set_line_width(9); ctx2.stroke()
                    ctx2.move_to(ex - 120, ey + 110); ctx2.line_to(ex - 60, ey + 150); ctx2.line_to(ex - 80, ey + 190); ctx2.line_to(ex - 140, ey + 160); ctx2.close_path(); fill_ink(ctx2, hexc('#9aa3ad'), 4)
                hardhat_worker(ctx, x, gy + 520, 420, 'strain', arms=(0.2, -0.6 + 0.4*math.sin(lt*7 + i*2)), prop=shovel, look=1 if i == 0 else -1)
    layer(ctx, cam, 1.0, mid)

def s_today(ctx, t, lt):
    gy = 1350
    cam = (1.05 + lt*0.04, 0, 220)
    layer(ctx, cam, 0.2, lambda: sky(ctx, '#ffb86b', '#f6d9a8', -600, 1400))
    def mid():
        beach(ctx, gy, t)
        # small excavator pushing sand over a long mound
        ctx.save(); ctx.translate(360, gy + 340); ctx.scale(1, 0.4)
        ctx.arc(0, 0, 340, math.pi, 2*math.pi); ctx.restore(); fill_ink(ctx, hexc('#d6bf86'), 6)
        ex = 860 - 40*math.sin(lt*2)
        rrect(ctx, ex - 140, gy + 230, 280, 140, 20); fill_ink(ctx, hexc('#f2c230'), 6)
        rrect(ctx, ex - 60, gy + 130, 140, 110, 14); fill_ink(ctx, hexc('#f2c230'), 6)
        ctx.rectangle(ex - 40, gy + 150, 70, 60); fill_ink(ctx, hexc('#9fc0d8'), 4)
        rrect(ctx, ex - 170, gy + 360, 340, 60, 30); fill_ink(ctx, hexc('#3a3a42'), 6)
        ctx.move_to(ex - 120, gy + 260); ctx.line_to(ex - 300, gy + 180); ctx.line_to(ex - 380, gy + 330)
        ctx.set_source_rgb(*INK); ctx.set_line_width(30); ctx.stroke()
        ctx.move_to(ex - 120, gy + 260); ctx.line_to(ex - 300, gy + 180); ctx.line_to(ex - 380, gy + 330)
        ctx.set_source_rgb(*hexc('#f2c230')); ctx.set_line_width(18); ctx.stroke()
        ctx.move_to(ex - 430, gy + 300); ctx.line_to(ex - 330, gy + 300); ctx.line_to(ex - 350, gy + 380); ctx.line_to(ex - 420, gy + 380); ctx.close_path(); fill_ink(ctx, hexc('#5a5a66'), 5)
        hardhat_worker(ctx, 140, gy + 560, 380, 'smile', look=1)
    layer(ctx, cam, 1.0, mid)

def s_park(ctx, t, lt):
    gy = 1350
    cam = (1.12 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#3e7fd2', '#b8d0ec', -600, 1400), cloud(ctx, 200, 300, 1.1), cloud(ctx, 760, 200, 0.9)))
    def mid():
        ctx.rectangle(-2000, gy, 6000, 2000); fill_ink(ctx, hexc('#7fae55'), 5)
        for i, x in enumerate((-40, 1020)):
            ctx.rectangle(x - 20, gy - 380, 40, 400); fill_ink(ctx, hexc('#6b4a33'), 4)
            for dx, dy, r in [(0, -480, 150), (-100, -400, 100), (100, -400, 110)]:
                ctx.arc(x + dx, gy + dy, r, 0, 6.3); fill_ink(ctx, hexc('#4f7f3a'), 5)
        # sign: a smiling whale mascot, no words
        ctx.rectangle(330, gy - 420, 24, 440); fill_ink(ctx, hexc('#7a4a2c'), 4)
        ctx.rectangle(726, gy - 420, 24, 440); fill_ink(ctx, hexc('#7a4a2c'), 4)
        rrect(ctx, 280, gy - 700, 520, 320, 30); fill_ink(ctx, hexc('#2f5e7e'), 6)
        ctx.save(); ctx.translate(540, gy - 520); ctx.scale(0.32, 0.32)
        whale(ctx, 0, 140, 1.0)
        ctx.restore()
        ctx.set_source_rgb(*INK); ctx.set_line_width(4)
        ctx.arc(598, gy - 548, 14, 0.2, math.pi - 0.2); ctx.stroke()   # smile on the mascot
        ctx.arc(610, gy - 568, 5, 0, 6.3); ctx.fill()
        # picnic table and visitors
        ctx.rectangle(300, gy + 260, 480, 40); fill_ink(ctx, hexc('#a0703e'), 5)
        for x in (340, 720): ctx.rectangle(x, gy + 300, 24, 140); fill_ink(ctx, hexc('#7a4a2c'), 4)
        person(ctx, 220, gy + 480, 400, '#5c7fa3', 'cap', 'smile', blink=(int(t*10) % 19 == 0))
        person(ctx, 880, gy + 480, 400, '#c9665a', 'bonnet', 'smile', look=-1)
        gull(ctx, 540 + 80*math.sin(t*0.8), 520, 0.8, t*9)
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_setting), (T[2]-0.1, s_highway), (T[3]-0.1, s_boulder), (T[4]-0.1, s_dynamite),
         (T[5]-0.1, s_plan), (T[6]-0.1, s_crowd), (T[7]-0.1, s_blast), (T[8]-0.1, s_rain),
         (T[9]-0.1, s_lucky), (T[11]-0.1, s_balloon), (T[12]-0.1, s_wet), (T[13]-0.1, s_bury),
         (T[14]-0.1, s_today), (T[15]-0.1, s_park), (END, None)]

_tp = T[7] - 0.1 + (char_t(7, "Chunks") - T[7] - 0.5)
KICKS += [(T[2] - 0.1 + 1.6, 12), (_tp, 26), (_tp + 0.2, 14), (char_t(8, "one huge") + 0.25, 22),
          (T[10] - 0.05, 10), (char_t(11, "Pop it") + 0.5, 12)]
RUMBLE = [(_tp, _tp + 2.0, 7)]
