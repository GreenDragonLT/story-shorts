# ---------------------------------------------------------------- story: The Gimli Glider (Air Canada 143, 1983)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)

FLASH_AT = [T[1] - 0.05]
KICKS = []
RUMBLE = []
JET = hexc('#eef0f3'); TAIL = hexc('#c9362c'); FUEL = hexc('#e0b04a')

def sky_high(ctx, y0=-700, y1=1500): sky(ctx, '#1f4f9a', '#8fb6e6', y0, y1)
def cloud_floor(ctx, y, t, a=1.0):
    ctx.set_source_rgba(1, 1, 1, 0.95*a)
    for k in range(16):
        x = ((k*170 - t*60) % 2600) - 700
        ctx.arc(x, y + 30*math.sin(k*1.7), 120 + 30*math.sin(k), 0, 6.3); ctx.fill()
    ctx.rectangle(-3000, y, 9000, 3000); ctx.fill()

def jet(ctx, x, y, s=1.0, pitch=0.0, eng=(1, 1), t=0.0, fuel=None, gear=0.0, nose_drop=0.0, beacon=False):
    """Boeing 767-ish side view, nose to the right; origin = fuselage centre."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(pitch + nose_drop); ctx.scale(s, s)
    # far wing + far engine
    ctx.move_to(-40, 10); ctx.line_to(-260, -70); ctx.line_to(-200, -70); ctx.line_to(60, 0); ctx.close_path(); fill_ink(ctx, hexc('#c9ced6'), 5)
    def engine(ex, ey, on, sc=1.0):
        rrect(ctx, ex - 80*sc, ey - 34*sc, 160*sc, 68*sc, 30*sc); fill_ink(ctx, hexc('#d6dae0'), 5)
        ctx.save(); ctx.translate(ex + 80*sc, ey); ctx.scale(0.35, 1)
        ctx.arc(0, 0, 34*sc, 0, 6.3); fill_ink(ctx, hexc('#3a3a42'), 5); ctx.restore()
        if on > 0:
            for k in range(3):
                xx = ex - 90*sc - k*50 - (t*600 % 50)
                ctx.arc(xx, ey, (10 + k*6)*sc, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.5*on*(1 - k/3)); ctx.fill()
    engine(-60, 40, eng[1], 0.85)
    # fuselage
    ctx.move_to(-520, -40); ctx.curve_to(-300, -70, 300, -70, 420, -60)
    ctx.curve_to(520, -50, 560, 0, 560, 10); ctx.curve_to(540, 50, 480, 60, 420, 60)
    ctx.line_to(-440, 60); ctx.curve_to(-500, 50, -540, 0, -520, -40); ctx.close_path()
    g = cairo.LinearGradient(0, -70, 0, 60); g.add_color_stop_rgb(0, 1, 1, 1); g.add_color_stop_rgb(1, *mixc(JET, (0.3, 0.3, 0.5), 0.3))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.rectangle(-500, 6, 960, 12); ctx.set_source_rgb(*TAIL); ctx.fill()
    for k in range(16):
        ctx.arc(-380 + k*48, -22, 9, 0, 6.3); ctx.set_source_rgb(*hexc('#3b4a63')); ctx.fill()
    ctx.move_to(470, -40); ctx.line_to(525, -35); ctx.line_to(535, -14); ctx.line_to(478, -18); ctx.close_path(); fill_ink(ctx, hexc('#3b4a63'), 3)
    # tail fin
    ctx.move_to(-420, -50); ctx.line_to(-540, -260); ctx.line_to(-470, -260); ctx.line_to(-300, -58); ctx.close_path(); fill_ink(ctx, TAIL, 6)
    ctx.move_to(-470, -10); ctx.line_to(-600, -30); ctx.line_to(-580, 10); ctx.line_to(-460, 20); ctx.close_path(); fill_ink(ctx, hexc('#c9ced6'), 4)
    if fuel is not None:
        rrect(ctx, -170, -10, 260, 50, 12); fill_ink(ctx, hexc('#2b2f3a'), 4)
        ctx.rectangle(-164, -4, 248*fuel, 38); ctx.set_source_rgb(*FUEL); ctx.fill()
    # near wing + near engine
    ctx.move_to(-60, 30); ctx.line_to(-200, 170); ctx.line_to(-140, 175); ctx.line_to(120, 40); ctx.close_path(); fill_ink(ctx, hexc('#dde1e7'), 5)
    engine(10, 110, eng[0])
    # gear
    if gear > 0:
        for gx, gl in ((-80, 110), (420, 100)):
            ctx.move_to(gx, 55); ctx.line_to(gx, 55 + gl*gear); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
            ctx.arc(gx, 55 + gl*gear, 26, 0, 6.3); fill_ink(ctx, hexc('#2a2a33'), 5)
    if beacon:
        ctx.arc(0, -66, 12, 0, 6.3); ctx.set_source_rgb(1, 0.2, 0.15); ctx.fill()
    ctx.restore()

def puff(ctx, x, y, u, r=60):
    if u <= 0 or u >= 1: return
    for k in range(4):
        ctx.arc(x - u*200 - k*40, y - k*12, r*(0.5 + u)*(1 - k*0.15), 0, 6.3)
        ctx.set_source_rgba(0.35, 0.35, 0.38, 0.7*(1 - u)); ctx.fill()

def cockpit(ctx, t, dark=0.0, warn=False):
    ctx.set_source_rgb(*hexc('#4a6fa5')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
    sky(ctx, '#1f4f9a', '#8fb6e6', 0, 900)
    # window frame
    ctx.set_source_rgb(*hexc('#3a3d46'))
    ctx.rectangle(-2000, 820, 5000, 3000); ctx.fill()
    ctx.move_to(-2000, -2000); ctx.line_to(3000, -2000); ctx.line_to(3000, 200); ctx.line_to(800, 120); ctx.line_to(280, 120); ctx.line_to(-2000, 200); ctx.close_path(); ctx.fill()
    ctx.rectangle(520, 100, 40, 740); ctx.fill()
    # panel
    rrect(ctx, -100, 860, 1280, 520, 30); fill_ink(ctx, hexc('#2c2e36'), 6)
    for k in range(4):
        x = 90 + k*260; y = 960
        rrect(ctx, x - 100, y, 200, 170, 14); fill_ink(ctx, hexc('#111318'), 5)
        if dark < 1:
            a = 1 - dark if k != 0 else 1.0
            ctx.rectangle(x - 86, y + 14, 172, 142); ctx.set_source_rgba(*hexc('#2f7f6a'), a); ctx.fill()
            ctx.set_source_rgba(0.7, 1, 0.8, a); ctx.set_line_width(4)
            ctx.move_to(x - 70, y + 120); ctx.line_to(x - 20, y + 60 + 20*math.sin(t*2 + k)); ctx.line_to(x + 30, y + 90); ctx.line_to(x + 70, y + 40); ctx.stroke()
    for k in range(5):
        ctx.arc(80 + k*230, 1230, 50, 0, 6.3); fill_ink(ctx, hexc('#e8e8e0'), 5)
        ctx.move_to(80 + k*230, 1230); ctx.line_to(80 + k*230 + 36*math.cos(k + t*0.3), 1230 + 36*math.sin(k + t*0.3)); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    if warn and int(t*4) % 2 == 0:
        ctx.arc(540, 900, 28, 0, 6.3); ctx.set_source_rgb(1, 0.2, 0.1); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()

def pilot(ctx, x, gy, ht, face='neutral', **kw):
    person(ctx, x, gy, ht, '#1f2a44', 'cap', face, **kw)

def runway(ctx, gy, t, x0=-3000, x1=6000):
    ctx.rectangle(x0, gy - 200, x1 - x0, 3000); fill_ink(ctx, hexc('#7fae55'), 5)
    ctx.rectangle(x0, gy, x1 - x0, 180); fill_ink(ctx, hexc('#5a5a62'), 5)
    ctx.set_source_rgb(0.95, 0.95, 0.9)
    for i in range(int(x0), int(x1), 260): ctx.rectangle(i, gy + 80, 140, 16); ctx.fill()

def race_car(ctx, x, gy, col, s=1.0):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    rrect(ctx, -110, -60, 220, 50, 20); fill_ink(ctx, hexc(col), 5)
    ctx.move_to(-40, -60); ctx.line_to(-10, -95); ctx.line_to(40, -95); ctx.line_to(60, -60); ctx.close_path(); fill_ink(ctx, hexc(col), 5)
    for wx in (-65, 70): ctx.arc(wx, -10, 28, 0, 6.3); fill_ink(ctx, hexc('#2a2a33'), 5)
    ctx.restore()

def apple(ctx, x, y, r=40):
    ctx.arc(x, y, r, 0, 6.3); fill_ink(ctx, hexc('#d9452f'), 4)
    ctx.move_to(x, y - r); ctx.line_to(x + 6, y - r - 18); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.arc(x - r*0.35, y - r*0.3, r*0.18, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()

def room(ctx):
    ctx.set_source_rgb(*hexc('#e8d7b4')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
    ctx.set_source_rgba(*hexc('#c7b28a'), 0.6)
    for i in range(-10, 30): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()
    ctx.rectangle(-1000, 1400, 3000, 1200); fill_ink(ctx, hexc('#8a5a36'))

def weight(ctx, x, y, s, col):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-60, 0); ctx.line_to(60, 0); ctx.line_to(40, -100); ctx.line_to(-40, -100); ctx.close_path(); fill_ink(ctx, hexc(col), 5)
    ctx.arc(0, -115, 22, 0, 6.3); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()

# ---------------------------------------------------------------- shots
def s_hook(ctx, t, lt):
    cam = (1.05 + lt*0.03, 0, 0)
    tq = char_t(0, "ran out") - T[0]
    u = clamp((lt - tq)/1.2)
    layer(ctx, cam, 0.2, lambda: sky_high(ctx))
    layer(ctx, cam, 0.4, lambda: cloud_floor(ctx, 1500, t))
    def mid():
        jet(ctx, 540 - lt*10, 900 + 80*u*u, 0.9, pitch=0.08*u, eng=(1 - u, 1 - u), t=t)
        puff(ctx, 540 - 40, 1000, u)
    layer(ctx, cam, 1.0, mid)

def s_setting(ctx, t, lt):
    gy = 1300
    k = sstep(lt/4.0)
    cam = (lerp(1.25, 1.0, k), lerp(150, 0, k), lerp(100, 0, k))
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#3e7fd2', '#b8d0ec', -700, 1300), cloud(ctx, 150, 300, 1.1), cloud(ctx, 760, 220, 0.9)))
    def mid():
        runway(ctx, gy + 200, t)
        jet(ctx, 520, gy, 0.95, gear=1.0, t=t, eng=(0, 0))
        for i, (x, c, h) in enumerate([(160, '#1f2a44', 'cap'), (320, '#1f2a44', 'cap'), (860, '#c9665a', 'bonnet')]):
            person(ctx, x, gy + 560, 380, c, h, 'smile', look=1 if x < 540 else -1)
    layer(ctx, cam, 1.0, mid)

def s_gauges(ctx, t, lt):
    cam = (1.08 + lt*0.04, 0, 100)
    def mid():
        cockpit(ctx, t)
        # fuel gauge: blank, with a little "broken" crack
        x, y = 90, 960
        ctx.rectangle(x - 86, y + 14, 172, 142); ctx.set_source_rgb(0.05, 0.05, 0.06); ctx.fill()
        ctx.set_source_rgb(0.8, 0.8, 0.8); ctx.set_line_width(4)
        ctx.move_to(x - 60, y + 30); ctx.line_to(x - 10, y + 80); ctx.line_to(x + 20, y + 60); ctx.line_to(x + 70, y + 140); ctx.stroke()
        def pencil(ctx2, ex, ey, hh):
            ctx2.move_to(ex, ey); ctx2.line_to(ex - 30 + 10*math.sin(lt*14), ey - 80); ctx2.set_source_rgb(*hexc('#f2c230')); ctx2.set_line_width(14); ctx2.stroke()
        rrect(ctx, 500, 1500, 360, 260, 8); fill_ink(ctx, (0.98, 0.98, 0.95), 5)
        ctx.set_source_rgba(0.2, 0.2, 0.4, 0.7); ctx.set_line_width(4)
        for r in range(int(clamp(lt/2.5)*5) + 1):
            ctx.move_to(530, 1550 + r*40); ctx.line_to(530 + 120 + 150*math.sin(r*3)**2, 1550 + r*40); ctx.stroke()
        pilot(ctx, 300, 2150, 820, 'strain', arms=(-0.2, -1.3), prop=pencil)
    layer(ctx, cam, 1.0, mid)

def s_need(ctx, t, lt):
    gy = 1350
    cam = (1.1 + lt*0.035, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky(ctx, '#3e7fd2', '#b8d0ec', -700, 1300))
    def mid():
        runway(ctx, gy + 200, t)
        jet(ctx, 700, gy, 0.95, gear=1, eng=(0, 0), t=t, fuel=0.0)
        # tall fuel column with target line
        rrect(ctx, 80, 380, 200, 800, 20); fill_ink(ctx, hexc('#2b2f3a'), 6)
        ctx.set_source_rgb(0.95, 0.3, 0.2); ctx.set_line_width(10); ctx.set_dash([24, 14]); ctx.move_to(50, 430); ctx.line_to(310, 430); ctx.stroke(); ctx.set_dash([])
        f = 0.12 + 0.1*math.sin(lt*2)
        ctx.rectangle(96, 1164 - 770*f, 168, 770*f); ctx.set_source_rgb(*FUEL); ctx.fill()
        # fuel truck
        rrect(ctx, 300, gy + 100, 360, 160, 24); fill_ink(ctx, hexc('#f2c230'), 6)
        rrect(ctx, 600, gy + 140, 120, 120, 16); fill_ink(ctx, hexc('#f2c230'), 6)
        for wx in (360, 600): ctx.arc(wx, gy + 270, 40, 0, 6.3); fill_ink(ctx, hexc('#2a2a33'), 5)
        ctx.move_to(480, gy + 100); ctx.curve_to(480, gy - 40, 640, gy - 20, 660, gy + 10); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_wrong(ctx, t, lt):
    cam = (1.08 + lt*0.04, 0, 0)
    def mid():
        room(ctx)
        # balance scale: kilo block heavy (left down) vs pound block
        tilt = 0.22*sstep(lt/1.5)
        ctx.rectangle(520, 900, 40, 500); fill_ink(ctx, hexc('#8a8f99'), 5)
        ctx.save(); ctx.translate(540, 900); ctx.rotate(-tilt)
        ctx.rectangle(-380, -12, 760, 24); fill_ink(ctx, hexc('#b8bcc4'), 5)
        ctx.restore()
        for side in (-1, 1):
            px = 540 + side*360*math.cos(tilt)
            py = 900 - side*360*math.sin(tilt)
            ctx.move_to(px, py); ctx.line_to(px, py + 160); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            ctx.save(); ctx.translate(px, py + 170); ctx.scale(1, 0.25); ctx.arc(0, 0, 150, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#b8bcc4'), 5)
            weight(ctx, px, py + 168, 1.4 if side == -1 else 0.75, '#3a3a42' if side == -1 else '#7a7f88')
        person(ctx, 880, 1900, 600, '#1f2a44', 'cap', 'smile', look=-1)
    layer(ctx, cam, 1.0, mid)

def s_takeoff(ctx, t, lt):
    gy = 1500
    cam = (1.05 + lt*0.03, 0, 0)
    u = clamp(lt/3.0)
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#3e7fd2', '#b8d0ec', -700, 1500), cloud(ctx, 120, 280, 1.2), cloud(ctx, 780, 200, 0.9)))
    def mid():
        runway(ctx, gy + 150, t)
        jet(ctx, 300 + 500*u, gy - 500*u*u, 0.85, pitch=-0.18*sstep(u*2), gear=1 - u, t=t, fuel=0.45)
    layer(ctx, cam, 1.0, mid)

def s_left(ctx, t, lt):
    ts_ = char_t(6, "Then the left") - T[6] + 0.3
    u = clamp((lt - ts_)/1.0)
    cam = (1.25 + lt*0.04, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky_high(ctx))
    layer(ctx, cam, 0.4, lambda: cloud_floor(ctx, 1450, t))
    def mid():
        jet(ctx, 540, 900, 1.0, eng=(1 - u, 1), t=t, beacon=int(t*4) % 2 == 0)
        puff(ctx, 520, 1010, u)
    layer(ctx, cam, 1.0, mid)

def s_dark(ctx, t, lt):
    cam = (1.06 + lt*0.04, 0, 100)
    d = sstep((lt - 0.6)/0.6)
    def mid():
        cockpit(ctx, t, d, warn=True)
        pilot(ctx, 250, 2050, 760, 'scared' if d > 0.5 else 'neutral')
        pilot(ctx, 830, 2050, 760, 'shock' if d > 0.5 else 'neutral', look=-1)
        ctx.rectangle(-2000, -2000, 5000, 5000); ctx.set_source_rgba(0.02, 0.02, 0.08, 0.25*d); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_glide(ctx, t, lt):
    cam = (1.0 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky_high(ctx))
    layer(ctx, cam, 0.4, lambda: cloud_floor(ctx, 1400 - lt*40, t*0.5))
    def mid():
        jet(ctx, 540, 800 + lt*30, 0.85, pitch=0.06, eng=(0, 0), t=t)
        ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(5)
        for k in range(5):
            y = 650 + k*80; x = ((lt*700 + k*200) % 1400) - 200
            ctx.move_to(x, y); ctx.line_to(x + 140, y); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_lucky(ctx, t, lt):
    tu = T[10] - T[9]
    cam = (1.1 + lt*0.03, 0, 0)
    def mid():
        cockpit(ctx, t, 1.0)
        pilot(ctx, 420, 2050, 860, 'smile')
        # thought bubble: little glider
        for r, (bx, by) in ((20, (560, 780)), (32, (620, 700))):
            ctx.arc(bx, by, r, 0, 6.3); fill_ink(ctx, (1, 1, 1), 4)
        ctx.save(); ctx.translate(780, 480); ctx.scale(1, 0.7); ctx.arc(0, 0, 230, 0, 6.3); ctx.restore(); fill_ink(ctx, (1, 1, 1), 5)
        gx = 780 + 40*math.sin(lt*1.5); gy2 = 480 + 20*math.sin(lt*2)
        ctx.save(); ctx.translate(gx, gy2); ctx.rotate(0.05*math.sin(lt*2))
        ctx.move_to(-110, 0); ctx.line_to(100, -6); ctx.curve_to(130, -4, 130, 10, 100, 12); ctx.line_to(-110, 8); ctx.close_path(); fill_ink(ctx, hexc('#f2c230'), 4)
        ctx.move_to(-20, 0); ctx.line_to(-60, -40); ctx.line_to(170, -46); ctx.line_to(30, 2); ctx.close_path(); fill_ink(ctx, hexc('#f2c230'), 4)
        ctx.move_to(-100, 0); ctx.line_to(-125, -50); ctx.line_to(-105, -50); ctx.line_to(-85, 0); ctx.close_path(); fill_ink(ctx, hexc('#f2c230'), 4)
        ctx.restore()
    layer(ctx, cam, 1.0, mid)

def s_strip(ctx, t, lt):
    gy = 1400
    cam = (1.05 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#3e7fd2', '#b8d0ec', -700, 1400), cloud(ctx, 200, 260, 1.0)))
    def mid():
        runway(ctx, gy, t)
        race_car(ctx, 200 + ((lt*500) % 900), gy + 150, '#c9362c', 0.9)
        race_car(ctx, 600 + ((lt*420) % 900) - 400, gy + 110, '#2f5fb0', 0.8)
        cols = ['#41506b', '#7a4a6b', '#3d6b52', '#a65b3c', '#5c7fa3', '#c9665a']
        for i in range(6):
            person(ctx, 60 + i*190, gy + 480 + (i % 2)*40, 360, cols[i], ['cap', 'bonnet', None, 'cap', 'glasses', 'bonnet'][i],
                   'smile' if lt < 2.5 else 'shock', look=0.5, arms=(-2.5, 2.5) if lt > 2.5 else None)
        jet(ctx, 1200 - lt*90, 300 + lt*40, 0.4, pitch=0.1, eng=(0, 0), t=t)
    layer(ctx, cam, 1.0, mid)

def s_apples(ctx, t, lt):
    cam = (1.08 + lt*0.035, 0, 0)
    def mid():
        room(ctx)
        # big pile (what was asked) vs small (what came home)
        rnd = random.Random(1)
        for k in range(12):
            apple(ctx, 160 + (k % 4)*90 + (k//4)*45, 1360 - (k//4)*70, 46)
        sh = sstep((lt - 1.5)/0.6)
        for k in range(5):
            apple(ctx, 680 + (k % 3)*90 + (k//3)*45, 1360 - (k//3)*70, 46*sh if sh > 0 else 0.01)
        person(ctx, 960, 1950, 620, '#5c7fa3', 'cap', 'smile' if lt < 2 else 'bored', look=-1)
    layer(ctx, cam, 1.0, mid)

def s_unit(ctx, t, lt):
    cam = (1.08 + lt*0.04, 0, 0)
    def mid():
        room(ctx)
        u = sstep((lt - 1.2)/1.0)
        for i, (x, f) in enumerate(((330, 0.9), (750, 0.9 - 0.48*u))):
            rrect(ctx, x - 130, 500, 260, 880, 24); fill_ink(ctx, hexc('#2b2f3a'), 6)
            ctx.rectangle(x - 114, 1364 - 848*f, 228, 848*f); ctx.set_source_rgb(*FUEL); ctx.fill()
            ctx.set_source_rgba(1, 1, 1, 0.25); ctx.rectangle(x - 100, 520, 30, 840); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_land(ctx, t, lt):
    gy = 1450
    tc = 1.6
    u = clamp(lt/tc)
    cam = (1.12 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky(ctx, '#3e7fd2', '#b8d0ec', -700, 1400))
    def mid():
        runway(ctx, gy, t)
        if lt < tc:
            jx = lerp(-100, 480, u); jy = lerp(gy - 600, gy - 110, sstep(u)); nd = 0
        else:
            v = clamp((lt - tc)/1.6)
            jx = 480 + 260*(1 - (1 - v)**2); jy = gy - 95; nd = 0.12*sstep((lt - tc)/0.3)
        jet(ctx, jx, jy, 0.8, pitch=-0.05 if lt < tc else 0, gear=1.0, eng=(0, 0), t=t, nose_drop=nd)
        if lt > tc:
            rnd = random.Random(int(t*30))
            for k in range(14):
                sx = jx + 410 + rnd.uniform(-30, 30); sy = gy + rnd.uniform(-20, 10)
                ctx.move_to(sx, sy); ctx.line_to(sx - rnd.uniform(60, 200), sy - rnd.uniform(10, 120))
                ctx.set_source_rgb(1, 0.8 + rnd.random()*0.2, 0.3); ctx.set_line_width(5); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_award(ctx, t, lt):
    gy = 1500
    cam = (1.1 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#ffb86b', '#f6d9a8', -700, 1400), cloud(ctx, 200, 260, 1.0, (1, 0.95, 0.9))))
    def mid():
        runway(ctx, gy - 300, t)
        jet(ctx, 540, gy - 330, 0.7, gear=1, eng=(0, 0), t=t)
        for i, x in enumerate((360, 720)):
            pilot(ctx, x, gy + 450, 560, 'smile', look=0.5 - i, arms=(-0.2, -2.6) if i == 0 else (2.6, 0.2))
            ctx.arc(x - 20, gy + 450 - 560*0.55, 26, 0, 6.3); fill_ink(ctx, hexc('#e0b04a'), 4)
        for k in range(16):
            ph = (lt*0.5 + k/16) % 1
            ctx.save(); ctx.translate((k*97) % 1100, ph*1800 - 200); ctx.rotate(ph*8 + k)
            ctx.rectangle(-10, -5, 20, 10); ctx.set_source_rgb(*hexc(['#c9362c', '#2f5fb0', '#f2c230', '#3d6b52'][k % 4])); ctx.fill(); ctx.restore()
    layer(ctx, cam, 1.0, mid)

def s_tags(ctx, t, lt):
    tt_ = char_t(15, "Today") - T[15]
    cam = (1.1 + lt*0.035, 0, 0)
    if lt < tt_:
        layer(ctx, cam, 0.2, lambda: sky(ctx, '#ffb86b', '#f6d9a8', -700, 1300))
        def desert():
            ctx.rectangle(-2000, 1300, 5000, 2000); fill_ink(ctx, hexc('#e3c58e'), 5)
            jet(ctx, 540, 1250, 0.9, gear=1, eng=(0, 0), t=t)
            for x in (100, 980):
                ctx.rectangle(x - 18, 1100, 36, 220); fill_ink(ctx, hexc('#4f7f3a'), 4)
                ctx.rectangle(x - 60, 1160, 30, 70); fill_ink(ctx, hexc('#4f7f3a'), 4)
        layer(ctx, cam, 1.0, desert)
    else:
        def bag():
            room(ctx)
            rrect(ctx, 240, 700, 600, 760, 40); fill_ink(ctx, hexc('#2f5e7e'), 7)
            rrect(ctx, 420, 600, 240, 120, 30); ctx.set_source_rgb(*INK); ctx.set_line_width(22); ctx.stroke()
            sw = 0.15*math.sin(lt*3)
            ctx.save(); ctx.translate(780, 760); ctx.rotate(0.3 + sw)
            ctx.move_to(0, 0); ctx.line_to(0, 120); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            rrect(ctx, -90, 120, 180, 260, 20); fill_ink(ctx, hexc('#e6e8ec'), 6)
            ctx.rectangle(-90, 300, 180, 30); ctx.set_source_rgb(*TAIL); ctx.fill()
            for k in range(3): ctx.arc(-50 + k*50, 220, 10, 0, 6.3); ctx.set_source_rgb(*hexc('#3b4a63')); ctx.fill()
            ctx.restore()
        layer(ctx, cam, 1.0, bag)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_setting), (T[2]-0.1, s_gauges), (T[3]-0.1, s_need), (T[4]-0.1, s_wrong),
         (T[5]-0.1, s_takeoff), (T[6]-0.1, s_left), (T[7]-0.1, s_dark), (T[8]-0.1, s_glide),
         (T[9]-0.1, s_lucky), (T[10]-0.1, s_strip), (T[11]-0.1, s_apples), (T[12]-0.1, s_unit),
         (T[13]-0.1, s_land), (T[14]-0.1, s_award), (T[15]-0.1, s_tags), (END, None)]

_left = T[6] - 0.1 + char_t(6, "Then the left") - T[6] + 0.3
_land = T[13] - 0.1 + 1.6
KICKS += [(_left, 14), (T[7] + 0.6, 12), (_land, 24), (_land + 0.25, 12)]
RUMBLE = [(_land, _land + 1.6, 6)]
