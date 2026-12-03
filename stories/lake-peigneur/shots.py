# ---------------------------------------------------------------- story: The Lake That Went Down the Drain (Lake Peigneur, 1980)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)

FLASH_AT = [T[1] - 0.05]
KICKS = []
RUMBLE = []
LAKE = '#4f8fb0'; LAKE2 = '#2f6787'; SALTW = '#3d8f96'
MUD = '#6b5236'; SALT = '#e4dccf'; SALT2 = '#c9bfae'
GRASS = '#6f9f4f'

def sky_day(ctx, y0=-600, y1=1300): sky(ctx, '#3e7fd2', '#b8d0ec', y0, y1)

def water(ctx, y, t, col=LAKE, col2=LAKE2, x0=-3000, x1=6000, depth=3000):
    ctx.move_to(x0, y)
    for i in range(0, int(x1 - x0) + 1, 40): ctx.line_to(x0 + i, y + 6*math.sin(i*0.02 + t*2))
    ctx.line_to(x1, y + depth); ctx.line_to(x0, y + depth); ctx.close_path()
    g = cairo.LinearGradient(0, y, 0, y + 700); g.add_color_stop_rgb(0, *hexc(col)); g.add_color_stop_rgb(1, *hexc(col2))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.45); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(9):
        xx = ((k*233 + t*25) % 1500) - 200; yy = y + 40 + (k*53 % 220)
        ctx.move_to(xx, yy); ctx.line_to(xx + 70, yy); ctx.stroke()

def tree(ctx, x, gy, s=1.0):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    ctx.move_to(-22, 0); ctx.line_to(-14, -200); ctx.line_to(14, -200); ctx.line_to(22, 0); ctx.close_path(); fill_ink(ctx, hexc('#6b4a33'), 4)
    for dx, dy, r in [(0, -270, 120), (-110, -210, 90), (110, -210, 95), (-50, -330, 80), (60, -330, 85)]:
        ctx.arc(dx, dy, r, 0, 6.3); fill_ink(ctx, hexc('#4f7f3a'), 5)
    ctx.set_source_rgba(0.75, 0.78, 0.7, 0.85); ctx.set_line_width(6)   # spanish moss
    for dx in (-120, -60, 70, 130):
        ctx.move_to(dx, -180); ctx.line_to(dx + 4, -120); ctx.stroke()
    ctx.restore()

def rig(ctx, x, y, s=1.0, tilt=0.0, pipe=0.0):
    """drilling rig on a barge; y = waterline"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt); ctx.scale(s, s)
    ctx.move_to(-230, -50); ctx.line_to(230, -50); ctx.line_to(200, 30); ctx.line_to(-200, 30); ctx.close_path(); fill_ink(ctx, hexc('#8a4a3a'), 6)
    ctx.rectangle(-210, -80, 420, 30); fill_ink(ctx, hexc('#9aa3ad'), 5)
    ctx.rectangle(110, -170, 90, 90); fill_ink(ctx, hexc('#d9cdb4'), 5)
    ctx.rectangle(130, -150, 30, 30); fill_ink(ctx, hexc('#9fc0d8'), 3)
    # derrick lattice
    ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-130, -80); ctx.line_to(-25, -560); ctx.move_to(70, -80); ctx.line_to(-25 + 50, -560); ctx.stroke()
    ctx.set_source_rgb(*hexc('#d84a3a')); ctx.set_line_width(7)
    ctx.move_to(-130, -80); ctx.line_to(-25, -560); ctx.move_to(70, -80); ctx.line_to(25, -560); ctx.stroke()
    ctx.set_line_width(5)
    for k in range(6):
        y1 = -80 - k*80; y2 = y1 - 80
        xl1 = lerp(-130, -25, k/6); xr1 = lerp(70, 25, k/6); xl2 = lerp(-130, -25, (k+1)/6); xr2 = lerp(70, 25, (k+1)/6)
        ctx.move_to(xl1, y1); ctx.line_to(xr2, y2); ctx.move_to(xr1, y1); ctx.line_to(xl2, y2); ctx.move_to(xl2, y2); ctx.line_to(xr2, y2)
    ctx.stroke()
    rrect(ctx, -45, -600, 90, 40, 8); fill_ink(ctx, hexc('#f2c230'), 4)
    # drill pipe going down
    if pipe > 0:
        ctx.move_to(-30, -80); ctx.line_to(-30, pipe); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
        ctx.move_to(-30, -80); ctx.line_to(-30, pipe); ctx.set_source_rgb(*hexc('#7a7f88')); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()

def barge(ctx, x, y, s=1.0, rot=0.0, col='#5a6b7a'):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-200, -40); ctx.line_to(200, -40); ctx.line_to(175, 30); ctx.line_to(-175, 30); ctx.close_path(); fill_ink(ctx, hexc(col), 6)
    ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(4)
    for k in range(-3, 4): ctx.move_to(k*50, -40); ctx.line_to(k*48, 30)
    ctx.stroke()
    ctx.restore()

def tug(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(-150, -40); ctx.line_to(170, -40); ctx.curve_to(170, 0, 120, 30, 80, 30); ctx.line_to(-130, 30); ctx.close_path(); fill_ink(ctx, hexc('#c9362c'), 6)
    ctx.rectangle(-80, -130, 130, 90); fill_ink(ctx, hexc('#f4f1ea'), 5)
    ctx.rectangle(-60, -110, 36, 30); fill_ink(ctx, hexc('#9fc0d8'), 3)
    ctx.rectangle(0, -110, 36, 30); fill_ink(ctx, hexc('#9fc0d8'), 3)
    ctx.rectangle(-30, -190, 40, 60); fill_ink(ctx, hexc('#2c2a2e'), 4)
    ctx.restore()

def vortex(ctx, cx, cy, r, t, a=1.0, sq=0.38):
    """whirlpool seen at an angle: dark centre + spiral foam arms"""
    if r <= 0: return
    ctx.save(); ctx.translate(cx, cy); ctx.scale(1, sq)
    for k, (rr, col) in enumerate([(1.0, '#3f7f9f'), (0.75, '#2f6787'), (0.5, '#1f4a63'), (0.28, '#0f2433')]):
        ctx.arc(0, 0, r*rr, 0, 6.3); ctx.set_source_rgba(*hexc(col), a); ctx.fill()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for arm in range(5):
        ctx.new_path()
        for i in range(40):
            u = i/39; ang = arm*2*math.pi/5 + u*4.5 + t*3.2
            rr = r*(1.0 - 0.8*u)
            (ctx.move_to if i == 0 else ctx.line_to)(rr*math.cos(ang), rr*math.sin(ang))
        ctx.set_source_rgba(1, 1, 1, 0.75*a); ctx.set_line_width(r*0.05 + 3); ctx.stroke()
    ctx.arc(0, 0, r, 0, 6.3); ctx.set_source_rgba(*INK, a); ctx.set_line_width(5/sq*0.6); ctx.stroke()
    ctx.restore()

def strata(ctx, top, t, hole=0.0, hole_x=540, flood=0.0, dissolve=0.0, miners=None):
    """underground cut-away: mud layer then salt dome with mine rooms. hole = 0..1 water shaft reaching the mine"""
    salt_top = top + 380
    ctx.rectangle(-3000, top, 9000, salt_top - top);
    g = cairo.LinearGradient(0, top, 0, salt_top); g.add_color_stop_rgb(0, *hexc('#7a5e3e')); g.add_color_stop_rgb(1, *hexc(MUD))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgba(0, 0, 0, 0.15)
    for k in range(30): ctx.arc((k*157) % 1500 - 200, top + 40 + (k*71 % 300), 7, 0, 6.3); ctx.fill()
    ctx.rectangle(-3000, salt_top, 9000, 4000)
    g = cairo.LinearGradient(0, salt_top, 0, salt_top + 1200); g.add_color_stop_rgb(0, *hexc(SALT)); g.add_color_stop_rgb(1, *hexc(SALT2))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgba(0.55, 0.5, 0.45, 0.25); ctx.set_line_width(3)
    for k in range(14):
        yy = salt_top + 60 + k*70; ctx.move_to(-300, yy)
        for i in range(0, 1800, 60): ctx.line_to(-300 + i, yy + 12*math.sin(i*0.01 + k))
        ctx.stroke()
    # mine rooms: big rectangles separated by pillars
    ry = salt_top + 300; rh = 260 + 120*dissolve
    for k in range(-3, 6):
        x = k*300 + 40
        rrect(ctx, x - dissolve*30, ry - dissolve*60, 220 + dissolve*60, rh, 14 + dissolve*30)
        ctx.set_source_rgb(*hexc('#3a3340')); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ctx.arc(x + 110, ry + 30, 8, 0, 6.3); ctx.set_source_rgb(1, 0.85, 0.45); ctx.fill()
    if flood > 0:
        ctx.save()
        for k in range(-3, 6):
            x = k*300 + 40
            rrect(ctx, x - dissolve*30, ry - dissolve*60, 220 + dissolve*60, rh, 14 + dissolve*30)
        ctx.clip()
        lvl = ry + rh - (rh + 60)*flood
        water(ctx, lvl, t, LAKE, LAKE2, depth=800)
        ctx.restore()
    if miners:
        for (mx, face, run) in miners:
            person(ctx, mx, ry + rh - 10, 200, '#3d4a5a', 'cap', face, run=run, lean=0.08 if run is not None else 0)
            ctx.arc(mx + 8, ry + rh - 10 - 200*0.86, 7, 0, 6.3); ctx.set_source_rgb(1, 0.95, 0.6); ctx.fill()
    if hole > 0:
        w = 16 + 120*dissolve
        bot = lerp(top, ry + 10, hole)
        ctx.rectangle(hole_x - w/2, top - 10, w, bot - top + 10); ctx.set_source_rgb(*hexc(LAKE)); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(4)
        for k in range(6):
            yy = top + ((k*90 + t*900) % max(1, bot - top))
            ctx.move_to(hole_x - w*0.3, yy); ctx.line_to(hole_x - w*0.3, yy + 40); ctx.stroke()
    return ry, rh

def lake_scene(ctx, t, wy, level=1.0, island=True, col=LAKE, col2=LAKE2):
    """side view: far shore with trees, lake water"""
    ctx.rectangle(-3000, wy - 60, 9000, 120); fill_ink(ctx, hexc(GRASS), 4)
    if island:
        ctx.move_to(-600, wy + 5); ctx.curve_to(-300, wy - 130, 120, wy - 140, 360, wy + 5); ctx.close_path(); fill_ink(ctx, hexc('#7fae55'), 5)
        tree(ctx, -100, wy - 70, 0.55); tree(ctx, 120, wy - 60, 0.5)
        ctx.rectangle(-330, wy - 160, 150, 100); fill_ink(ctx, hexc('#f4f1ea'), 4)
        ctx.move_to(-345, wy - 160); ctx.line_to(-255, wy - 220); ctx.line_to(-165, wy - 160); ctx.close_path(); fill_ink(ctx, hexc('#8a4b3a'), 4)
    if level > 0:
        water(ctx, wy + 40 + (1 - level)*600, t, col, col2)

def gull(ctx, x, y, s, flap):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    f = 30*math.sin(flap)
    ctx.move_to(-60, -f); ctx.curve_to(-35, -20 - f*0.3, -12, -10, 0, 6); ctx.curve_to(12, -10, 35, -20 - f*0.3, 60, -f)
    ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke_preserve()
    ctx.set_source_rgb(0.97, 0.97, 0.97); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()

def hardhat(ctx, x, gy, ht, coat='#e07a2e', face='neutral', **kw):
    person(ctx, x, gy, ht, coat, None, face, **kw)
    hh = ht/3.5; hy = gy - 1.45*hh - 1.05*hh - 0.48*hh
    ctx.save(); ctx.translate(x, gy); ctx.rotate(kw.get('lean', 0.0)); ctx.translate(-x, -gy)
    ctx.arc(x, hy - hh*0.18, hh*0.56, math.pi, 2*math.pi); ctx.close_path(); fill_ink(ctx, hexc('#f2c230'), max(3, hh*0.07), PLUM)
    ctx.rectangle(x - hh*0.7, hy - hh*0.2, hh*1.4, hh*0.1); fill_ink(ctx, hexc('#f2c230'), max(3, hh*0.05), PLUM)
    ctx.restore()

def funnel(ctx, cx, wy, depth, width, t):
    """side cut-away of the whirlpool: a dip in the water surface"""
    ctx.move_to(-3000, wy)
    for i in range(0, 241):
        x = -3000 + i*40
        d = depth*math.exp(-((x - cx)/width)**2)
        ctx.line_to(x, wy + d + 6*math.sin(x*0.02 + t*3))
    ctx.line_to(6000, wy + 3000); ctx.line_to(-3000, wy + 3000); ctx.close_path()
    g = cairo.LinearGradient(0, wy, 0, wy + depth + 300); g.add_color_stop_rgb(0, *hexc(LAKE)); g.add_color_stop_rgb(1, *hexc('#1f4a63'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(12):
        u = ((k/12 + t*0.6) % 1)
        side = 1 if k % 2 else -1
        x = cx + side*width*1.6*(1 - u)
        d = depth*math.exp(-((x - cx)/width)**2)
        ctx.move_to(x, wy + d + 20); ctx.line_to(x - side*50, wy + depth*math.exp(-((x - side*50 - cx)/width)**2) + 26); ctx.stroke()

def surf_y(cx, wy, depth, width, x): return wy + depth*math.exp(-((x - cx)/width)**2)

# ---------------------------------------------------------------- shots
def s_hook(ctx, t, lt):
    wy = 1150
    cam = (1.1 + lt*0.035, 0, 120)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 120, 260, 1.2), cloud(ctx, 760, 160, 1.0)))
    def mid():
        lake_scene(ctx, t, wy - 40, island=True, level=0)
        dep = 220 + lt*140
        funnel(ctx, 560, wy, dep, 260, t)
        sx = 560 + 330 - lt*55
        tl = 0.25 + lt*0.05
        rig(ctx, sx, surf_y(560, wy, dep, 260, sx) + 10, 0.85, tl, 0)
        barge(ctx, 260 + lt*40, surf_y(560, wy, dep, 260, 260 + lt*40) + 5, 0.6, -0.08 - lt*0.03)
        hardhat(ctx, 200, 1900, 520, face='shock', arms=(-2.6, 2.6), look=1)
    layer(ctx, cam, 1.0, mid)

def s_setting(ctx, t, lt):
    wy = 1150
    k = sstep(lt/6.0)
    cam = (lerp(1.25, 1.0, k), lerp(-150, 0, k), lerp(80, 0, k))
    layer(ctx, cam, 0.15, lambda: (sky_day(ctx), cloud(ctx, 80, 300, 1.3), cloud(ctx, 700, 200, 1.0)))
    def mid():
        ctx.rectangle(-3000, wy - 80, 9000, 120); fill_ink(ctx, hexc(GRASS), 4)
        for x in (-300, -60, 1050, 1250): tree(ctx, x, wy - 40, 0.6)
        water(ctx, wy, t)
        # island in the foreground left with garden + gazebo
        ctx.move_to(-400, 1950); ctx.curve_to(-200, 1450, 400, 1400, 620, 1950); ctx.close_path(); fill_ink(ctx, hexc('#7fae55'), 6)
        tree(ctx, 30, 1620, 0.9)
        for i, c in enumerate(('#e0503a', '#f2c230', '#d86fa0', '#e0503a', '#f2c230')):
            ctx.arc(200 + i*60, 1700 + (i % 2)*25, 18, 0, 6.3); fill_ink(ctx, hexc(c), 3)
        person(ctx, 420, 1830, 380, '#5c7fa3', 'bonnet', 'smile', look=1, blink=(int(t*10) % 23 == 0))
        # little fishing boat drifting
        bx = 700 + lt*25
        ctx.move_to(bx - 90, wy + 160); ctx.line_to(bx + 90, wy + 160); ctx.line_to(bx + 60, wy + 200); ctx.line_to(bx - 60, wy + 200); ctx.close_path(); fill_ink(ctx, hexc('#a0703e'), 4)
        person(ctx, bx, wy + 165, 150, '#3d6b52', 'cap', 'smile', legs_hidden=1)
        gull(ctx, 300 + 30*math.sin(t), 700, 0.7, t*8); gull(ctx, 860, 620 + 20*math.sin(t*1.3), 0.6, t*8 + 1)
    layer(ctx, cam, 1.0, mid)

def s_rig(ctx, t, lt):
    wy = 1250
    cam = (1.05 + lt*0.04, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 160, 300, 1.0)))
    def mid():
        ctx.rectangle(-3000, wy - 60, 9000, 120); fill_ink(ctx, hexc(GRASS), 4)
        for x in (-100, 150, 900, 1150): tree(ctx, x, wy - 20, 0.45)
        water(ctx, wy, t)
        bob = 6*math.sin(t*1.6)
        rig(ctx, 520, wy + 170 + bob, 1.45, 0.0, 300)
        hardhat(ctx, 300, wy + 100 + bob, 260, face='smile', look=1)
        hardhat(ctx, 760, wy + 100 + bob, 260, coat='#41506b', face='neutral', look=-1, arms=(-0.2, -1.3))
    layer(ctx, cam, 1.0, mid)

def s_mine(ctx, t, lt):
    k = sstep(lt/2.5)
    cam = (1.0 + lt*0.03, 0, lerp(-500, 250, k))
    def mid():
        sky_day(ctx, -1400, 300)
        water(ctx, 120, t, depth=300)
        rig(ctx, 540, 150, 0.8, 0, 380)
        strata(ctx, 420, t, miners=[(150 + (lt*60) % 200, 'smile', lt*8), (720, 'neutral', None), (1000, 'smile', None)])
    layer(ctx, cam, 1.0, mid)

def s_maps(ctx, t, lt):
    tst = char_t(4, "the drill stuck") - T[4]
    cam = (1.12 + lt*0.04, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#d9cdb4')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        ctx.set_source_rgba(*hexc('#bfae8e'), 0.6)
        for i in range(-10, 30): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()
        # window to the rig
        rrect(ctx, 560, 380, 420, 520, 16); fill_ink(ctx, hexc('#8fb8dc'), 8)
        ctx.save(); rrect(ctx, 560, 380, 420, 520, 16); ctx.clip()
        water(ctx, 780, t, depth=300)
        shake = 10*math.sin(lt*60) if lt > tst else 0
        rig(ctx, 770 + shake, 800, 0.6, 0, 200)
        ctx.restore()
        ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.move_to(770, 380); ctx.line_to(770, 900); ctx.move_to(560, 640); ctx.line_to(980, 640); ctx.stroke()
        # table with a map
        ctx.rectangle(-200, 1350, 1500, 50); fill_ink(ctx, hexc('#8a5a36'), 6)
        ctx.rectangle(-200, 1400, 1500, 600); fill_ink(ctx, hexc('#6b4a33'), 6)
        ctx.save(); ctx.translate(380, 1300); ctx.rotate(-0.06)
        rrect(ctx, -280, -60, 560, 120, 8); fill_ink(ctx, hexc('#f4ecd0'), 5)
        ctx.set_source_rgba(0.3, 0.4, 0.6, 0.6); ctx.set_line_width(4)
        for k in range(5): ctx.move_to(-250, -40 + k*20); ctx.curve_to(-100, -50 + k*24, 100, -30 + k*18, 250, -40 + k*22); ctx.stroke()
        # X marks sit in two different spots
        ctx.set_source_rgb(0.85, 0.2, 0.15); ctx.set_line_width(8)
        for (xx, yy) in ((-120, 0), (90, -10)):
            ctx.move_to(xx - 18, yy - 18); ctx.line_to(xx + 18, yy + 18); ctx.move_to(xx + 18, yy - 18); ctx.line_to(xx - 18, yy + 18)
        ctx.stroke()
        ctx.restore()
        f = 'shock' if lt > tst else 'neutral'
        hardhat(ctx, 200, 1950, 900, face=f, arms=(-0.3, -1.9), look=1)
    layer(ctx, cam, 1.0, mid)

def s_punch(ctx, t, lt):
    tp = char_t(5, "The bit") - T[5]
    u = lt - tp
    cam = (1.25 + lt*0.04, 0, 520)
    def mid():
        sky_day(ctx, -1400, 300)
        water(ctx, 120, t, depth=300)
        dip = 60*sstep(u/0.25) if u > 0 else 0
        jolt = 14*math.sin(lt*50) if lt < tp else 0
        ry, rh = strata(ctx, 420, t, miners=[(820, 'shock' if u > 0.2 else 'neutral', None), (1060, 'scared' if u > 0.3 else 'neutral', None)])
        ctx.move_to(540 + jolt, 120); ctx.line_to(540 + jolt, ry - 40 + dip); ctx.set_source_rgb(*INK); ctx.set_line_width(18); ctx.stroke()
        ctx.move_to(540 + jolt, 120); ctx.line_to(540 + jolt, ry - 40 + dip); ctx.set_source_rgb(*hexc('#7a7f88')); ctx.set_line_width(10); ctx.stroke()
        # bit
        by = ry - 40 + dip
        ctx.move_to(540 + jolt - 22, by); ctx.line_to(540 + jolt + 22, by); ctx.line_to(540 + jolt, by + 40); ctx.close_path(); fill_ink(ctx, hexc('#f2c230'), 4)
        if u > 0:
            rnd = random.Random(2)
            for k in range(14):
                vx = rnd.uniform(-300, 300); vy = rnd.uniform(-100, 300)
                ctx.arc(540 + vx*u, ry + 10 + vy*u + 900*u*u, 8 + rnd.random()*8, 0, 6.3); fill_ink(ctx, hexc(SALT2), 3)
    layer(ctx, cam, 1.0, mid)

def s_pour(ctx, t, lt):
    d = sstep(lt/3.4)
    cam = (1.12 + lt*0.04, 0, 450)
    def mid():
        sky_day(ctx, -1400, 300)
        water(ctx, 120 + 30*d, t, depth=300)
        strata(ctx, 420, t, hole=1.0, flood=0.15 + 0.5*d, dissolve=d,
               miners=[(900 + lt*120, 'scared', lt*12), (1080 + lt*120, 'scared', lt*12 + 1)])
        # waterfall plume into the mine room
        ry = 420 + 380 + 300
        w = 20 + 110*d
        ctx.rectangle(540 - w/2, ry - 70*d, w, 300); ctx.set_source_rgba(*hexc(LAKE), 0.95); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(5)
        for k in range(5):
            yy = ry + ((k*70 + t*700) % 260)
            ctx.move_to(540 - w*0.3 + k*w*0.15, yy); ctx.line_to(540 - w*0.3 + k*w*0.15, yy + 40); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_whirl(ctx, t, lt):
    k = sstep(lt/3.3)
    cam = (1.0 + lt*0.04, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky_day(ctx, -800, 700))
    def mid():
        # high angle: lake fills most of the frame
        ctx.rectangle(-3000, 420, 9000, 200); fill_ink(ctx, hexc(GRASS), 4)
        for x in (-100, 160, 420, 700, 980, 1200): tree(ctx, x, 520, 0.4)
        ctx.rectangle(-3000, 560, 9000, 3000);
        g = cairo.LinearGradient(0, 560, 0, 1920); g.add_color_stop_rgb(0, *hexc('#6aa6c4')); g.add_color_stop_rgb(1, *hexc(LAKE))
        ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        vortex(ctx, 540, 1180, 120 + 420*k, t, 1.0, 0.42)
        ang = t*0.9
        r = 520 - 120*k
        rig(ctx, 540 + r*math.cos(ang), 1180 + r*0.42*math.sin(ang), 0.45, 0.25*math.sin(ang))
        barge(ctx, 540 + (r + 80)*math.cos(ang + 2.2), 1180 + (r + 80)*0.42*math.sin(ang + 2.2), 0.45, 0.3*math.sin(ang + 2))
        tug(ctx, 540 + (r + 60)*math.cos(ang + 4.1), 1180 + (r + 60)*0.42*math.sin(ang + 4.1), 0.5, 0.2*math.sin(ang + 4))
    layer(ctx, cam, 1.0, mid)

def s_swallow(ctx, t, lt):
    wy = 1000
    cam = (1.0 + lt*0.03, 0, 200)
    layer(ctx, cam, 0.2, lambda: sky_day(ctx))
    def mid():
        lake_scene(ctx, t, wy - 40, island=False, level=0)
        # part of the island slumping in on the right
        sl = sstep((lt - 2.6)/0.8)
        ctx.move_to(800, wy + 10); ctx.curve_to(900, wy - 160, 1300, wy - 180, 1500, wy + 10); ctx.close_path(); fill_ink(ctx, hexc('#7fae55'), 5)
        tree(ctx, 1080 - 120*sl, wy - 100 + 300*sl, 0.5)
        dep = 520
        funnel(ctx, 540, wy, dep, 340, t)
        cx = 540
        items = [(0.0, 'rig'), (0.7, 'barge'), (1.3, 'barge2'), (1.9, 'tug')]
        for t0, kind in items:
            u = clamp((lt - t0)/1.8)
            side = -1 if kind in ('barge', 'tug') else 1
            x = cx + side*lerp(560, 60, sstep(u))
            y = surf_y(cx, wy, dep, 340, x) + 40*sstep(u)
            rot = side*-0.9*sstep(u)
            if u >= 1: continue
            if kind == 'rig': rig(ctx, x, y, 0.6, rot*0.8)
            elif kind == 'tug': tug(ctx, x, y, 0.6, rot)
            else: barge(ctx, x, y, 0.6, rot, '#5a6b7a' if kind == 'barge' else '#7a6b5a')
    layer(ctx, cam, 1.0, mid)

def s_lucky(ctx, t, lt):
    tu = T[10] - T[9]
    unl = lt > tu
    cam = (1.12 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky_day(ctx))
    def mid():
        gy = 1500
        if not unl:
            ctx.rectangle(-3000, gy - 200, 9000, 3000); fill_ink(ctx, hexc('#9a8f7a'), 5)
            # mine headframe
            ctx.set_source_rgb(*INK); ctx.set_line_width(16)
            ctx.move_to(780, gy - 200); ctx.line_to(880, gy - 700); ctx.line_to(980, gy - 200); ctx.stroke()
            ctx.set_source_rgb(*hexc('#7a7f88')); ctx.set_line_width(8)
            ctx.move_to(780, gy - 200); ctx.line_to(880, gy - 700); ctx.line_to(980, gy - 200); ctx.stroke()
            ctx.arc(880, gy - 700, 50, 0, 6.3); fill_ink(ctx, hexc('#c9ccd2'), 5)
            for i in range(5):
                x = 700 - i*150 - lt*120 + 200
                person(ctx, x, gy + 20 + (i % 2)*40, 360, '#3d4a5a', 'cap', 'smile', run=lt*9 + i, lean=-0.05, arms=(-2.5, 2.5) if i % 2 else None)
        else:
            u = lt - tu
            ctx.rectangle(-3000, gy - 500, 9000, 3000)
            g = cairo.LinearGradient(0, gy - 500, 0, gy + 400); g.add_color_stop_rgb(0, *hexc('#7a6448')); g.add_color_stop_rgb(1, *hexc('#5a4630'))
            ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            ctx.set_source_rgba(0.25, 0.4, 0.5, 0.5)
            for k in range(6): ctx.save(); ctx.translate(100 + k*190, gy - 300 + (k*83 % 300)); ctx.scale(1, 0.25); ctx.arc(0, 0, 70, 0, 6.3); ctx.restore(); ctx.fill()
            # dock ending in the air
            ctx.rectangle(-200, gy - 520, 700, 40); fill_ink(ctx, hexc('#a0703e'), 5)
            for x in (0, 200, 400): ctx.rectangle(x, gy - 480, 24, 500); fill_ink(ctx, hexc('#7a4a2c'), 4)
            person(ctx, 380, gy - 520, 420, '#3d6b52', 'cap', 'shock', look=1, arms=(0.0, -2.0), prop=lambda c, ex, ey, hh: (c.move_to(ex, ey), c.line_to(ex + 260, ey - 200), c.set_source_rgb(*INK), c.set_line_width(6), c.stroke(), c.move_to(ex + 260, ey - 200), c.line_to(ex + 260, gy - 300), c.set_line_width(2), c.stroke()))
            # flopping fish
            for k in range(3):
                fx = 640 + k*150; fy = gy - 120 + k*60 - abs(math.sin(t*6 + k))*60
                ctx.save(); ctx.translate(fx, fy); ctx.rotate(math.sin(t*8 + k)*0.6)
                ctx.save(); ctx.scale(1, 0.5); ctx.arc(0, 0, 50, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#9fb7c4'), 4)
                ctx.move_to(-45, 0); ctx.line_to(-85, -25); ctx.line_to(-85, 25); ctx.close_path(); fill_ink(ctx, hexc('#9fb7c4'), 4)
                ctx.arc(25, -5, 5, 0, 6.3); ctx.set_source_rgb(*INK); ctx.fill()
                ctx.restore()
    layer(ctx, cam, 1.0, mid)

def s_sugar(ctx, t, lt):
    tp = char_t(11, "Pour") - T[11]
    u = clamp((lt - tp)/2.5)
    cam = (1.1 + lt*0.035, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#e8d7b4')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        ctx.set_source_rgba(*hexc('#c7b28a'), 0.6)
        for i in range(-10, 30): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()
        # counter + sink basin (cut-away)
        ctx.rectangle(-500, 1050, 2100, 60); fill_ink(ctx, hexc('#cfd6dc'), 6)
        ctx.rectangle(-500, 1110, 2100, 900); fill_ink(ctx, hexc('#8a5a36'), 6)
        rrect(ctx, 200, 1080, 680, 420, 40); fill_ink(ctx, hexc('#e6ecf0'), 6)
        ctx.rectangle(510, 1500, 60, 120); fill_ink(ctx, hexc('#9aa3ad'), 5)
        # sugar heap with channel cut through it
        top = 1120 + 160*u
        ctx.move_to(240, 1480); ctx.curve_to(300, 1180, 780, 1180, 840, 1480); ctx.close_path(); ctx.set_source_rgb(1, 1, 1); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        ctx.set_source_rgba(0.75, 0.75, 0.8, 0.8)
        for k in range(40): ctx.rectangle(300 + (k*67 % 480), 1250 + (k*41 % 200), 8, 8); ctx.fill()
        if lt > tp:
            w = 30 + 220*u
            ctx.move_to(540 - w/2, 1180); ctx.curve_to(540 - w/2, 1300, 540 - w*0.25, 1480, 540 - w*0.15, 1500)
            ctx.line_to(540 + w*0.15, 1500); ctx.curve_to(540 + w*0.25, 1480, 540 + w/2, 1300, 540 + w/2, 1180); ctx.close_path()
            ctx.set_source_rgb(*hexc('#7fb3e0')); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
            ctx.rectangle(525, 700, 30, 520); ctx.set_source_rgba(*hexc('#7fb3e0'), 0.9); ctx.fill()
        # tap
        ctx.move_to(540, 700); ctx.line_to(540, 560); ctx.line_to(820, 560); ctx.line_to(820, 1050)
        ctx.set_source_rgb(*INK); ctx.set_line_width(46); ctx.stroke()
        ctx.move_to(540, 700); ctx.line_to(540, 560); ctx.line_to(820, 560); ctx.line_to(820, 1050)
        ctx.set_source_rgb(*hexc('#c8ccd2')); ctx.set_line_width(34); ctx.stroke()
        person(ctx, 140, 1900, 900, '#7a4a6b', 'bonnet', 'shock' if lt > tp + 1.0 else 'neutral', look=1, legs_hidden=1, arms=(-0.2, -1.2))
    layer(ctx, cam, 1.0, mid)

def s_salt(ctx, t, lt):
    d = 0.4 + 0.6*sstep(lt/4.5)
    cam = (1.05 + lt*0.035, 0, 300)
    def mid():
        sky_day(ctx, -1400, 300)
        dep = 200 + 300*d
        funnel(ctx, 540, 120, dep, 120 + 80*d, t)
        ry, rh = strata(ctx, 420 + dep*0.3, t, hole=1.0, flood=0.6 + 0.4*d, dissolve=d)
        w = 16 + 120*d
        # extra widening cone in the mud
        ctx.move_to(540 - w*1.6, 420 + dep*0.3); ctx.line_to(540 + w*1.6, 420 + dep*0.3); ctx.line_to(540 + w/2, ry); ctx.line_to(540 - w/2, ry); ctx.close_path()
        ctx.set_source_rgb(*hexc(LAKE)); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(6)
        for k in range(8):
            yy = 420 + dep*0.3 + ((k*60 + t*900) % 400)
            ctx.move_to(540 - w*0.4 + (k % 3)*w*0.4, yy); ctx.line_to(540 - w*0.4 + (k % 3)*w*0.4, yy + 50); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_canal(ctx, t, lt):
    cam = (1.05 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky_day(ctx))
    def mid():
        # canal arriving from the left, spilling over a muddy cliff into the empty lake bed
        lip = 760
        ctx.rectangle(-3000, 560, 9000, 200); fill_ink(ctx, hexc(GRASS), 4)
        ctx.move_to(-3000, lip); ctx.line_to(620, lip); ctx.curve_to(660, 1100, 640, 1500, 700, 2400); ctx.line_to(-3000, 2400); ctx.close_path(); fill_ink(ctx, hexc('#7a6448'), 5)
        ctx.rectangle(700, 1700, 3000, 900); fill_ink(ctx, hexc('#5a4630'), 5)
        # canal water
        ctx.rectangle(-3000, lip - 70, 3640, 70); ctx.set_source_rgb(*hexc(SALTW)); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(5)
        for k in range(8):
            xx = ((k*140 + t*500) % 1100) - 500; ctx.move_to(xx, lip - 40); ctx.line_to(xx + 60, lip - 40); ctx.stroke()
        # waterfall
        ctx.move_to(600, lip - 70); ctx.curve_to(760, lip - 60, 820, 900, 830, 1720); ctx.line_to(660, 1720); ctx.curve_to(660, 1100, 640, lip, 600, lip)
        ctx.close_path(); g = cairo.LinearGradient(0, lip, 0, 1720); g.add_color_stop_rgb(0, *hexc(SALTW)); g.add_color_stop_rgb(1, *hexc('#a8d4e0'))
        ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(6)
        for k in range(10):
            yy = lip + ((k*95 + t*1200) % 950); xx = 680 + (k % 4)*35 + (yy - lip)*0.06
            ctx.move_to(xx, yy); ctx.line_to(xx + 4, yy + 70); ctx.stroke()
        for k in range(8):
            a = clamp(0.8 - ((t*2 + k*0.3) % 1))
            ctx.arc(740 + (k - 4)*55, 1700 - ((t*120 + k*40) % 120), 40 + k*4, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.6*a); ctx.fill()
        # boat being pulled toward the edge
        bx = 100 + lt*60
        ctx.move_to(bx - 110, lip - 70); ctx.line_to(bx + 110, lip - 70); ctx.line_to(bx + 80, lip - 20); ctx.line_to(bx - 80, lip - 20); ctx.close_path(); fill_ink(ctx, hexc('#a0703e'), 4)
        person(ctx, bx, lip - 65, 170, '#3d6b52', 'cap', 'scared', legs_hidden=1, arms=(-2.5, 2.5))
        person(ctx, 200, 1900, 560, '#5c7fa3', 'glasses', 'shock', look=1)
    layer(ctx, cam, 1.0, mid)

def s_refill(ctx, t, lt):
    wy = 1150
    k = sstep(lt/3.0)
    cam = (1.05 + lt*0.035, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#ffb86b', '#f6d9a8', -600, 1400), cloud(ctx, 180, 280, 1.0, (1, 0.95, 0.9))))
    def mid():
        ctx.rectangle(-3000, wy - 80, 9000, 3000); fill_ink(ctx, hexc('#7a6448'), 5)
        for x in (-100, 160, 900, 1150): tree(ctx, x, wy - 40, 0.55)
        water(ctx, lerp(wy + 650, wy, k), t, SALTW, '#24636a')
        # sun glints
        person(ctx, 820, 1900, 560, '#3d6b52', 'cap', 'smile', look=-1)
        gull(ctx, 300 + 40*math.sin(t*0.7), 600, 0.7, t*9); gull(ctx, 500, 520 + 20*math.sin(t), 0.6, t*9 + 2)
    layer(ctx, cam, 1.0, mid)

POPS = [0.9, 1.6, 2.2]
def s_corks(ctx, t, lt):
    wy = 1250
    cam = (1.08 + lt*0.035, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#3e7fd2', '#b8d0ec', -600, 1400), cloud(ctx, 200, 300, 1.1), cloud(ctx, 760, 200, 0.9)))
    def mid():
        ctx.rectangle(-3000, wy - 60, 9000, 120); fill_ink(ctx, hexc(GRASS), 4)
        for x in (-100, 160, 900, 1150): tree(ctx, x, wy - 20, 0.5)
        water(ctx, wy, t, SALTW, '#24636a')
        for i, (x, tp) in enumerate(zip((260, 560, 860), POPS)):
            u = lt - tp
            if u < 0: continue
            y = wy + 60 - 260*math.exp(-u*3)*abs(math.cos(u*7)) + 8*math.sin(t*2 + i)
            barge(ctx, x, y, 0.55, 0.15*math.sin(u*6)*math.exp(-u*2), ['#5a6b7a', '#7a6b5a', '#6a5a7a'][i])
            sp = clamp(1 - u*1.5)
            if sp > 0:
                for k in range(8):
                    a = -math.pi/2 + (k - 3.5)*0.3
                    ctx.arc(x + math.cos(a)*200*u, wy + math.sin(a)*260*u + 600*u*u, 12, 0, 6.3); ctx.set_source_rgba(1, 1, 1, sp); ctx.fill()
        person(ctx, 200, 1900, 520, '#c9665a', 'bonnet', 'smile', look=1)
        hardhat(ctx, 880, 1900, 520, face='shock' if lt < 2.5 else 'smile', look=-1)
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_setting), (T[2]-0.1, s_rig), (T[3]-0.1, s_mine), (T[4]-0.1, s_maps),
         (T[5]-0.1, s_punch), (T[6]-0.1, s_pour), (T[7]-0.1, s_whirl), (T[8]-0.1, s_swallow),
         (T[9]-0.1, s_lucky), (T[11]-0.1, s_sugar), (T[12]-0.1, s_salt), (T[13]-0.1, s_canal),
         (T[14]-0.1, s_refill), (T[15]-0.1, s_corks), (END, None)]

_tp = char_t(5, "The bit")
_tst = char_t(4, "the drill stuck")
KICKS += [(_tst, 10), (_tp, 24), (_tp + 0.2, 12), (T[8] - 0.1 + 2.0, 14), (T[8] - 0.1 + 3.0, 16)] + [(T[15] - 0.1 + p, 10) for p in POPS]
RUMBLE = [(T[6] - 0.1, T[9] - 0.1, 5), (T[0] + 0.5, T[1] - 0.1, 3)]
