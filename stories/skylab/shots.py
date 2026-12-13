# ---------------------------------------------------------------- story: Skylab falls on Western Australia (11 Jul 1979)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)
def lt_of(i, word): return char_t(i, word) - (T[i] - 0.1)

FLASH_AT = [T[1] - 0.05]
GOLD = '#d9b25a'; PANEL = '#2f4f8a'; GRIDC = '#9cb8e8'; WHITE = '#eef0f2'; DARK = '#2c2a2e'
DIRT = '#c4683a'; DIRT2 = '#a9552e'; SCRUB = '#6f7f45'; RANGER = '#4f6b4a'

def sky_night(ctx): sky(ctx, '#23264f', '#7a5f86', -900, 1500)
def sky_day(ctx): sky(ctx, '#3e7fd2', '#b8d0ec', -900, 1500)
def sky_dawn(ctx): sky(ctx, '#ffb86b', '#f6d9a8', -900, 1500)
def sky_space(ctx): sky(ctx, '#05060f', '#141a3a', -900, 1800)

def stars(ctx, seed=1, n=120, t=0.0):
    rnd = random.Random(seed)
    for k in range(n):
        x = rnd.uniform(-600, 1700); y = rnd.uniform(-600, 2200); r = rnd.uniform(1.5, 4.0)
        a = 0.55 + 0.45*math.sin(t*rnd.uniform(1, 3) + k)
        ctx.arc(x, y, r, 0, 6.3); ctx.set_source_rgba(1, 1, 0.95, a); ctx.fill()

# ---------------------------------------------------------------- Earth
def earth(ctx, cx, cy, R, atm=1.0, t=0.0, hot=0.0):
    # atmosphere halo (thicker = puffed up)
    for k in range(8, 0, -1):
        rr = R + atm*k*9
        ctx.arc(cx, cy, rr, 0, 6.3); ctx.set_source_rgba(*mixc((0.45, 0.72, 1.0), (1.0, 0.6, 0.3), hot), 0.10); ctx.fill()
    ctx.arc(cx, cy, R, 0, 6.3)
    g = cairo.RadialGradient(cx - R*0.3, cy - R*0.5, R*0.1, cx, cy, R)
    g.add_color_stop_rgb(0, *hexc('#3d8fd8')); g.add_color_stop_rgb(1, *hexc('#123a78'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.save(); ctx.arc(cx, cy, R - 3, 0, 6.3); ctx.clip()
    rnd = random.Random(4)
    off = t*0.02
    for k in range(14):
        a = rnd.uniform(0, 2*math.pi) + off; d = rnd.uniform(0.15, 0.92)*R
        x = cx + math.cos(a)*d; y = cy + math.sin(a)*d
        ctx.save(); ctx.translate(x, y); ctx.rotate(rnd.uniform(0, 3)); ctx.scale(1, rnd.uniform(0.45, 0.8))
        ctx.arc(0, 0, R*rnd.uniform(0.07, 0.16), 0, 6.3); ctx.restore()
        fill_ink(ctx, hexc(rnd.choice(['#5f9a52', '#7aa35a', '#b8955a'])), 3)
    for k in range(16):
        a = rnd.uniform(0, 2*math.pi) + off*1.5; d = rnd.uniform(0.1, 0.95)*R
        x = cx + math.cos(a)*d; y = cy + math.sin(a)*d
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.3); ctx.arc(0, 0, R*rnd.uniform(0.05, 0.12), 0, 6.3); ctx.restore()
        ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()
    # night-side shade
    g = cairo.LinearGradient(cx - R, 0, cx + R, 0)
    g.add_color_stop_rgba(0, 0, 0, 0.1, 0.0); g.add_color_stop_rgba(1, 0.02, 0.02, 0.12, 0.45)
    ctx.set_source(g); ctx.paint()
    ctx.restore()

# ---------------------------------------------------------------- the hero: Skylab
def solar_panel(ctx, x, y, w, h, heat=0.0):
    ctx.rectangle(x, y, w, h); fill_ink(ctx, mixc(hexc(PANEL), (0.9, 0.35, 0.1), heat), 4)
    ctx.set_source_rgba(*hexc(GRIDC), 0.8); ctx.set_line_width(2)
    for k in range(1, 4): ctx.move_to(x + w*k/4, y); ctx.line_to(x + w*k/4, y + h); ctx.stroke()
    n = max(2, int(abs(h)//34))
    for k in range(1, n): ctx.move_to(x, y + h*k/n); ctx.line_to(x + w, y + h*k/n); ctx.stroke()

def skylab(ctx, x, y, s, ang=0.0, glow=0.0, broken=0.0, heat=0.0, t=0.0):
    """Side view, about 420*s long. Origin at the middle of the workshop/airlock join."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    if glow > 0:
        g = cairo.RadialGradient(-40, 0, 40, -40, 0, 380)
        g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.85*glow); g.add_color_stop_rgba(0.5, 1, 0.45, 0.1, 0.45*glow); g.add_color_stop_rgba(1, 1, 0.3, 0.1, 0)
        ctx.set_source(g); ctx.arc(-40, 0, 380, 0, 6.3); ctx.fill()
    b = broken
    def part(dx, dy, da, fn):
        ctx.save(); ctx.translate(dx*b, dy*b); ctx.rotate(da*b); fn(); ctx.restore()
    def atm():
        ctx.move_to(110, -28); ctx.line_to(110, -80); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
        for k in range(4):
            a = math.pi/4 + k*math.pi/2
            ctx.save(); ctx.translate(110, -110); ctx.rotate(a)
            ctx.move_to(40, 0); ctx.line_to(60, 0); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
            solar_panel(ctx, 60, -26, 130, 52, heat); ctx.restore()
        ctx.save(); ctx.translate(110, -110)
        ctx.move_to(42, 0)
        for k in range(1, 9): ctx.line_to(42*math.cos(k*math.pi/4), 42*math.sin(k*math.pi/4))
        ctx.close_path(); ctx.restore(); fill_ink(ctx, mixc(hexc(WHITE), (0.95, 0.5, 0.2), heat), 5)
        ctx.arc(110, -110, 16, 0, 6.3); fill_ink(ctx, hexc(GOLD), 3)
    def wing():
        ctx.move_to(-105, -55); ctx.line_to(-105, -75); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
        solar_panel(ctx, -170, -265, 130, 190, heat)
    def workshop():
        rrect(ctx, -215, -58, 235, 116, 22)
        g = cairo.LinearGradient(0, -58, 0, 58)
        c = mixc(hexc(GOLD), (0.55, 0.25, 0.12), heat)
        g.add_color_stop_rgb(0, *mixc(c, (1, 1, 1), 0.35)); g.add_color_stop_rgb(0.5, *c); g.add_color_stop_rgb(1, *mixc(c, (0.1, 0.1, 0.25), 0.4))
        ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(3)
        for xx in (-160, -100, -40): ctx.move_to(xx, -56); ctx.line_to(xx, 56); ctx.stroke()
        rrect(ctx, -228, -40, 16, 80, 6); fill_ink(ctx, mixc(hexc(WHITE), (0.6, 0.3, 0.15), heat), 4)
    def front():
        ctx.rectangle(20, -36, 72, 72); fill_ink(ctx, mixc(hexc('#c8ccd2'), (0.9, 0.45, 0.2), heat), 5)
        rrect(ctx, 90, -28, 62, 56, 8); fill_ink(ctx, mixc(hexc(WHITE), (0.9, 0.45, 0.2), heat), 5)
        ctx.rectangle(150, -14, 20, 28); fill_ink(ctx, hexc(DARK), 4)
    part(-60, -160, -0.9, wing)
    part(170, -150, 1.3, atm)
    part(-50, 70, -0.35, workshop)
    part(130, 80, 0.7, front)
    ctx.restore()

def trail(ctx, x, y, dx, dy, L, w, t=0.0, a=1.0):
    n = math.hypot(dx, dy); dx /= n; dy /= n; px, py = -dy, dx
    fl = 1 + 0.08*math.sin(t*37)
    ctx.move_to(x + px*w, y + py*w); ctx.line_to(x - dx*L*fl, y - dy*L*fl); ctx.line_to(x - px*w, y - py*w)
    ctx.arc(x, y, w, math.atan2(-py, -px), math.atan2(py, px)); ctx.close_path()
    g = cairo.LinearGradient(x, y, x - dx*L, y - dy*L)
    g.add_color_stop_rgba(0, 1, 0.97, 0.8, a); g.add_color_stop_rgba(0.25, 1, 0.65, 0.2, 0.85*a); g.add_color_stop_rgba(1, 0.8, 0.2, 0.15, 0)
    ctx.set_source(g); ctx.fill()
    ctx.arc(x, y, w*0.65, 0, 6.3); ctx.set_source_rgba(1, 1, 0.92, a); ctx.fill()

def debris(ctx, x, y, s, ang=0.0, kind=0, heat=0.0, smoke_t=None):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    col = mixc(hexc('#6a625a'), (0.95, 0.45, 0.15), heat)
    if kind == 0:   # round oxygen tank, charred
        rrect(ctx, -110, -65, 220, 130, 60); fill_ink(ctx, col, 6)
        ctx.set_source_rgba(0, 0, 0, 0.35)
        for k in range(5):
            ctx.arc(-70 + k*35, -10 + 18*math.sin(k*2), 12 + 6*(k % 2), 0, 6.3); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.2); ctx.set_line_width(8); ctx.move_to(-70, -40); ctx.line_to(40, -44); ctx.stroke()
    elif kind == 1:  # bent sheet panel
        ctx.move_to(-120, -30); ctx.line_to(-30, -60); ctx.line_to(40, -20); ctx.line_to(120, -45); ctx.line_to(110, 20); ctx.line_to(20, 40); ctx.line_to(-110, 25); ctx.close_path()
        fill_ink(ctx, mixc(hexc('#9aa0a8'), (0.95, 0.45, 0.15), heat), 6)
        ctx.set_source_rgba(0, 0, 0, 0.3); ctx.set_line_width(4)
        for xx in (-60, 0, 60): ctx.move_to(xx, -45); ctx.line_to(xx + 8, 30); ctx.stroke()
    else:            # twisted strut
        ctx.move_to(-110, 10); ctx.curve_to(-40, -50, 30, 50, 110, -10)
        ctx.set_source_rgb(*INK); ctx.set_line_width(26); ctx.stroke()
        ctx.move_to(-110, 10); ctx.curve_to(-40, -50, 30, 50, 110, -10)
        ctx.set_source_rgb(*col); ctx.set_line_width(14); ctx.stroke()
    ctx.restore()
    if smoke_t is not None:
        for k in range(6):
            ph = (smoke_t*0.5 + k/6) % 1
            px = x + 20*math.sin(k*1.7 + smoke_t) + ph*60; py = y - 40*s - ph*320
            rr = (30 + ph*70)*max(s, 0.6)
            g = cairo.RadialGradient(px, py, 0, px, py, rr)
            g.add_color_stop_rgba(0, 0.35, 0.33, 0.36, 0.45*(1 - ph)); g.add_color_stop_rgba(1, 0.35, 0.33, 0.36, 0)
            ctx.set_source(g); ctx.arc(px, py, rr, 0, 6.3); ctx.fill()

def dust(ctx, x, y, age, r=240, n=12, seed=3, a=0.75, col=(0.85, 0.6, 0.45)):
    if age < 0 or age > 2.4: return
    rnd = random.Random(seed)
    for k in range(n):
        ang = rnd.uniform(math.pi, 2*math.pi); sp = rnd.uniform(0.4, 1.0)
        d = r*sp*sstep(age/1.1)
        rr = (35 + 45*rnd.random())*(0.6 + age*0.5)
        px, py = x + math.cos(ang)*d, y + math.sin(ang)*d*0.5
        g = cairo.RadialGradient(px, py, 0, px, py, rr*1.3)
        g.add_color_stop_rgba(0, *col, a*(1 - age/2.4)); g.add_color_stop_rgba(0.6, *col, 0.6*a*(1 - age/2.4)); g.add_color_stop_rgba(1, *col, 0)
        ctx.set_source(g); ctx.arc(px, py, rr*1.3, 0, 6.3); ctx.fill()

# ---------------------------------------------------------------- outback town
def ozhouse(ctx, x, gy, w, h, col, roof='#a8473a', lit=False, seed=0):
    ctx.rectangle(x, gy - h, w, h); fill_ink(ctx, hexc(col), 4.5)
    ctx.set_source_rgba(0.15, 0.12, 0.3, 0.15); ctx.rectangle(x + w*0.85, gy - h, w*0.15, h); ctx.fill()
    ctx.move_to(x - 35, gy - h + 6); ctx.line_to(x + w*0.5, gy - h - h*0.6); ctx.line_to(x + w + 35, gy - h + 6); ctx.close_path()
    fill_ink(ctx, hexc(roof), 4.5)
    ctx.save(); ctx.move_to(x - 35, gy - h + 6); ctx.line_to(x + w*0.5, gy - h - h*0.6); ctx.line_to(x + w + 35, gy - h + 6); ctx.close_path(); ctx.clip()
    ctx.set_source_rgba(0, 0, 0, 0.15); ctx.set_line_width(3)
    for xx in range(int(x - 40), int(x + w + 40), 22): ctx.move_to(xx, gy - h - h*0.7); ctx.line_to(xx, gy - h + 8); ctx.stroke()
    ctx.restore()
    for k, fx in enumerate((0.18, 0.62)):
        wx = x + w*fx; wy = gy - h*0.72
        ctx.rectangle(wx, wy, w*0.2, h*0.32); fill_ink(ctx, hexc('#ffd27a') if lit else hexc('#3b4a63'), 3.5)
        ctx.set_source_rgb(*INK); ctx.set_line_width(2); ctx.move_to(wx + w*0.1, wy); ctx.line_to(wx + w*0.1, wy + h*0.32); ctx.stroke()
    ctx.rectangle(x + w*0.42, gy - h*0.55, w*0.15, h*0.55); fill_ink(ctx, hexc('#5a3a26'), 3.5)

def outback_ground(ctx, gy, col=DIRT, night=False):
    ctx.rectangle(-3000, gy, 9000, 4000); fill_ink(ctx, hexc(col), 4.5)
    rnd = random.Random(8)
    for k in range(70):
        x = rnd.uniform(-1500, 2600); y = gy + 30 + rnd.uniform(0, 900)
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.35); ctx.arc(0, 0, rnd.uniform(6, 14), 0, 6.3); ctx.restore()
        ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill()
    if night:
        ctx.rectangle(-3000, gy, 9000, 4000); ctx.set_source_rgba(0.1, 0.08, 0.3, 0.45); ctx.fill()

def bush(ctx, x, y, s=1.0, night=False):
    c = hexc(SCRUB) if not night else mixc(hexc(SCRUB), (0.1, 0.1, 0.3), 0.45)
    for dx, dy, r in ((-40, 0, 38), (0, -22, 46), (42, 0, 36)):
        ctx.arc(x + dx*s, y + dy*s, r*s, 0, 6.3); fill_ink(ctx, c, 3.5)

def far_hills(ctx, gy, col, seed=1.0):
    ctx.move_to(-3000, gy + 10)
    for i in range(0, 60):
        x = -1500 + i*80
        ctx.line_to(x, gy - 50 - 40*abs(math.sin(i*0.37 + seed)) - 20*math.sin(i*1.3))
    ctx.line_to(6000, gy + 10); ctx.line_to(6000, gy + 3000); ctx.line_to(-3000, gy + 3000); ctx.close_path()
    fill_ink(ctx, hexc(col), 3.5)

def ticket_pad(ctx, ex, ey, hh):
    ctx.save(); ctx.translate(ex + hh*0.05, ey - hh*0.15); ctx.rotate(-0.15)
    ctx.rectangle(-hh*0.18, -hh*0.32, hh*0.38, hh*0.5); fill_ink(ctx, hexc('#f6f0e2'), 3)
    ctx.set_source_rgba(0, 0, 0, 0.4); ctx.set_line_width(2.5)
    for k in range(4): ctx.move_to(-hh*0.12, -hh*0.2 + k*hh*0.09); ctx.line_to(hh*0.14, -hh*0.2 + k*hh*0.09); ctx.stroke()
    ctx.rectangle(-hh*0.18, -hh*0.32, hh*0.38, hh*0.07); ctx.set_source_rgb(*hexc('#c94f5f')); ctx.fill()
    ctx.restore()

def town_night(ctx, cam, lit=True):
    layer(ctx, cam, 0.2, lambda: (sky_night(ctx), stars(ctx, 3, 90)))
    def far():
        far_hills(ctx, 1200, '#4a3a5c', 0.4)
    layer(ctx, cam, 0.4, far)
    def mid():
        outback_ground(ctx, 1380, DIRT, night=True)
        ozhouse(ctx, 40, 1380, 300, 230, '#d8c9a6', '#8a3d34', lit, 1)
        ozhouse(ctx, 640, 1380, 320, 250, '#c9d2c0', '#5c6a7a', lit, 2)
        ctx.rectangle(-3000, -3000, 9000, 9000); ctx.set_source_rgba(0.1, 0.08, 0.3, 0.25); ctx.fill()
    return mid

# ---------------------------------------------------------------- 0: hook
_hk_land = 2.25
def s_hook(ctx, t, lt):
    cam = (1.0 + lt*0.03, 0, 0)
    mid = town_night(ctx, cam)
    def fg():
        mid()
        # fire streaks across the night sky
        for k, (x0, y0, d) in enumerate(((-200, 120, 0.0), (-350, 380, 0.5), (-150, -60, 0.9))):
            u = lt - d
            if 0 <= u < 3.0:
                trail(ctx, x0 + u*560, y0 + u*240, 560, 240, 420, 18 - k*3, t, 0.9)
        # the big chunk lands
        if lt < _hk_land:
            u = clamp(lt/_hk_land)
            x = lerp(-150, 280, u); y = lerp(150, 1520, u*u)
            trail(ctx, x, y, 430/_hk_land, 2700*u/_hk_land + 1, 520, 40, t, 1.0)
            debris(ctx, x, y, 0.8, lt*2, 0, heat=1.0)
        else:
            dust(ctx, 280, 1540, lt - _hk_land, seed=2)
            debris(ctx, 280, 1520, 0.9, 0.12, 0, heat=clamp(1 - (lt - _hk_land)*0.4), smoke_t=t)
        bush(ctx, 120, 1640, 1.1, True)
        face = 'shock' if _hk_land - 0.2 < lt < _hk_land + 0.9 else ('stern' if lt > _hk_land else 'neutral')
        person(ctx, 640, 1700, 560, RANGER, 'cap', face, look=-1,
               arms=(-0.1, lerp(0.15, 1.3, sstep((lt - _hk_land - 0.9)/0.5))), prop=ticket_pad if lt > _hk_land + 0.9 else None)
        shadow(ctx, 640, 1700, 100)
    layer(ctx, cam, 1.0, fg)

# ---------------------------------------------------------------- 1: setting, in orbit
def space_bg(ctx, cam, t, cy=1500, R=2300, atm=1.0, hot=0.0):
    layer(ctx, cam, 0.15, lambda: (sky_space(ctx), stars(ctx, 5, 160, t)))
    layer(ctx, cam, 0.5, lambda: earth(ctx, 540, cy + R, R, atm, t, hot))

def s_setting(ctx, t, lt):
    cam = (1.0 + lt*0.03, 0, 0)
    space_bg(ctx, cam, t, cy=1380)
    layer(ctx, cam, 1.0, lambda: skylab(ctx, 500 + lt*20, 860, 1.45, -0.08 + lt*0.012))

# ---------------------------------------------------------------- 2: the last crew leaves
def apollo(ctx, x, y, s, ang=0.0, faces=True):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.rectangle(0, -45, 130, 90); fill_ink(ctx, hexc('#c8ccd2'), 5)
    ctx.set_source_rgba(0, 0, 0, 0.2); ctx.rectangle(0, 20, 130, 25); ctx.fill()
    ctx.move_to(130, -30); ctx.line_to(165, -50); ctx.line_to(165, 50); ctx.line_to(130, 30); ctx.close_path(); fill_ink(ctx, hexc(DARK), 4)
    ctx.move_to(0, -50); ctx.line_to(-110, -12); ctx.line_to(-110, 12); ctx.line_to(0, 50); ctx.close_path(); fill_ink(ctx, hexc(WHITE), 5)
    rrect(ctx, -122, -10, 14, 20, 4); fill_ink(ctx, hexc(DARK), 3)
    ctx.rectangle(-60, -18, 34, 22); fill_ink(ctx, hexc('#2c4a6b'), 3)
    if faces:
        ctx.arc(-43, -6, 8, 0, 6.3); fill_ink(ctx, hexc('#f3e3cf'), 2, PLUM)
    ctx.restore()

def s_crew(ctx, t, lt):
    cam = (1.0 + lt*0.025, 0, 0)
    space_bg(ctx, cam, t, cy=1500)
    def mid():
        skylab(ctx, 700, 700, 1.0, 0.05)
        u = sstep(lt/4.5)
        x = lerp(470, 190, u); y = lerp(900, 1080, u)
        # thruster puffs
        for k in range(4):
            ph = (lt*2 + k/4) % 1
            ctx.arc(x + 95 + ph*90, y - 40 + k*25, 10 + ph*20, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.5*(1 - ph)); ctx.fill()
        apollo(ctx, x, y, 0.9, 0.15)
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- 3: the shuttle keeps getting delayed
def shuttle(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-200, -40); ctx.line_to(-320, -230); ctx.line_to(-250, -230); ctx.line_to(-140, -60); ctx.close_path(); fill_ink(ctx, hexc(WHITE), 5)
    ctx.move_to(-260, 20); ctx.line_to(250, 20); ctx.curve_to(330, 20, 360, -10, 370, -40); ctx.curve_to(340, -80, 300, -90, 240, -90)
    ctx.line_to(-260, -90); ctx.close_path(); fill_ink(ctx, hexc(WHITE), 5)
    ctx.move_to(-260, 20); ctx.line_to(250, 20); ctx.curve_to(330, 20, 360, -10, 370, -40); ctx.line_to(-260, -10); ctx.close_path()
    ctx.set_source_rgb(*hexc('#2c2a2e')); ctx.fill()
    ctx.move_to(-150, 20); ctx.line_to(160, 20); ctx.line_to(60, 60); ctx.line_to(-170, 60); ctx.close_path(); fill_ink(ctx, hexc('#c8ccd2'), 4)
    for k in range(3):
        ctx.rectangle(255 + k*26, -78, 20, 16); fill_ink(ctx, hexc('#2c4a6b'), 2.5)
    for dy in (-70, -30):
        ctx.move_to(-260, dy); ctx.line_to(-300, dy - 12); ctx.line_to(-300, dy + 22); ctx.line_to(-260, dy + 14); ctx.close_path(); fill_ink(ctx, hexc(DARK), 3)
    ctx.restore()

def s_delay(ctx, t, lt):
    cam = (1.02 + lt*0.04, 0, 0)
    def mid():
        ctx.rectangle(-3000, -3000, 9000, 9000); ctx.set_source_rgb(*hexc('#6f7a86')); ctx.fill()
        ctx.set_source_rgba(0, 0, 0, 0.12); ctx.set_line_width(5)
        for k in range(-10, 30): ctx.move_to(k*120, -3000); ctx.line_to(k*120 + 400, 1500); ctx.stroke()
        ctx.rectangle(-3000, 1480, 9000, 3000); fill_ink(ctx, hexc('#55606b'), 5)
        # scaffold + the unfinished shuttle
        for xx in (560, 820, 1040):
            ctx.rectangle(xx, 700, 18, 780); fill_ink(ctx, hexc('#d9a441'), 3)
        ctx.rectangle(520, 760, 560, 16); fill_ink(ctx, hexc('#d9a441'), 3)
        shuttle(ctx, 700, 1180, 0.85)
        ctx.rectangle(520, 1300, 560, 16); fill_ink(ctx, hexc('#d9a441'), 3)
        # wall calendar, pages tearing off
        rrect(ctx, 130, 420, 280, 300, 10); fill_ink(ctx, hexc('#f6f0e2'), 5)
        ctx.rectangle(130, 420, 280, 60); ctx.set_source_rgb(*hexc('#c94f5f')); ctx.fill()
        ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(2)
        for r in range(4):
            for c in range(5): ctx.rectangle(150 + c*50, 500 + r*52, 40, 40); ctx.stroke()
        for k in range(5):
            u = lt - 0.2 - k*0.32
            if u > 0:
                ctx.save(); ctx.translate(270 - u*500, 570 - u*380 + u*u*120); ctx.rotate(-u*3)
                ctx.rectangle(-140, -150, 280, 300); fill_ink(ctx, hexc('#f6f0e2'), 4)
                ctx.rectangle(-140, -150, 280, 60); ctx.set_source_rgb(*hexc('#c94f5f')); ctx.fill()
                ctx.restore()
        person(ctx, 300, 1620, 560, '#e8e8f0', 'glasses', 'bored', look=-1, arms=(-0.2, 0.25))
        shadow(ctx, 300, 1620, 100)
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- 4: the stormy Sun puffs up the atmosphere
def sun(ctx, x, y, R, t, storm=1.0):
    for k in range(5, 0, -1):
        ctx.arc(x, y, R + k*30, 0, 6.3); ctx.set_source_rgba(1, 0.7, 0.2, 0.07); ctx.fill()
    ctx.arc(x, y, R, 0, 6.3)
    g = cairo.RadialGradient(x - R*0.3, y - R*0.3, R*0.1, x, y, R)
    g.add_color_stop_rgb(0, 1, 0.97, 0.7); g.add_color_stop_rgb(1, 1, 0.55, 0.15)
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*hexc('#7a2f1a')); ctx.set_line_width(5); ctx.stroke()
    for k in range(6):
        a = k*1.05 + 0.3*math.sin(t + k)
        h = R*(0.25 + 0.2*storm*(0.5 + 0.5*math.sin(t*3 + k*2)))
        ctx.save(); ctx.translate(x, y); ctx.rotate(a)
        ctx.move_to(R - 5, -30); ctx.curve_to(R + h, -50, R + h, 50, R - 5, 30)
        ctx.set_source_rgba(1, 0.6, 0.15, 0.9); ctx.set_line_width(12); ctx.stroke(); ctx.restore()

def s_sun(ctx, t, lt):
    cam = (1.0 + lt*0.02, 0, 0)
    atm = lerp(1.0, 4.5, sstep((lt - 1.2)/2.0))
    layer(ctx, cam, 0.15, lambda: (sky_space(ctx), stars(ctx, 6, 140, t)))
    def mid():
        sun(ctx, 300, 420, 175, t)
        # waves of heat travelling to the Earth
        for k in range(4):
            ph = (lt*0.5 + k/4) % 1
            r = 220 + ph*1100
            ctx.arc(300, 420, r, 0.25, 1.35); ctx.set_source_rgba(1, 0.65, 0.2, 0.55*(1 - ph)); ctx.set_line_width(14); ctx.stroke()
        earth(ctx, 610, 1430, 330, atm, t, hot=0.15*clamp(atm - 1))
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- 5: drag, Skylab sinks
def wind(ctx, t, y0, y1, a=0.45, speed=900, n=16, seed=3, lw=7, col=(1, 1, 1)):
    rnd = random.Random(seed)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(n):
        y = rnd.uniform(y0, y1); sp = speed*rnd.uniform(0.8, 1.3)
        x = ((rnd.random()*1800 + t*sp) % 1800) - 400
        ctx.move_to(x, y); ctx.curve_to(x + 60, y - 12, x + 120, y + 12, x + 190, y)
        ctx.set_source_rgba(*col, a); ctx.set_line_width(lw); ctx.stroke()

def s_drag(ctx, t, lt):
    cam = (1.0 + lt*0.03, 0, 0)
    space_bg(ctx, cam, t, cy=1250, atm=4.5, hot=0.3)
    def mid():
        u = lt/2.8
        x = lerp(360, 620, u); y = lerp(640, 930, u)
        ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(5); ctx.set_dash([18, 16])
        ctx.move_to(-200, 400); ctx.curve_to(100, 450, 250, 560, x - 120, y - 30); ctx.stroke(); ctx.set_dash([])
        skylab(ctx, x, y, 0.95, 0.12 + 0.05*math.sin(t*2), glow=0.25)
        wind(ctx, t, y - 330, y + 260, 0.5, -1400, 14, 4, 6, (0.75, 0.9, 1.0))
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- 6: the world waits
def umbrella(ctx, ex, ey, hh):
    ctx.move_to(ex, ey); ctx.line_to(ex, ey - hh*2.0); ctx.set_source_rgb(*INK); ctx.set_line_width(hh*0.06); ctx.stroke()
    ctx.move_to(ex - hh*1.0, ey - hh*1.75); ctx.curve_to(ex - hh*0.9, ey - hh*2.6, ex + hh*0.9, ey - hh*2.6, ex + hh*1.0, ey - hh*1.75)
    for k in range(4): ctx.curve_to(ex + hh*(0.75 - k*0.5), ey - hh*1.9, ex + hh*(0.6 - k*0.5), ey - hh*1.9, ex + hh*(0.5 - k*0.5), ey - hh*1.75)
    ctx.close_path(); fill_ink(ctx, hexc('#c94f5f'), 4)

def pot_hat(ctx, x, gy, ht):
    hh = ht/3.5; top = gy - ht
    ctx.rectangle(x - hh*0.55, top - hh*0.12, hh*1.1, hh*0.5); fill_ink(ctx, hexc('#9aa3ad'), 4)
    ctx.move_to(x + hh*0.55, top + hh*0.05); ctx.line_to(x + hh*1.15, top - hh*0.05); ctx.set_source_rgb(*INK); ctx.set_line_width(hh*0.1); ctx.stroke()

def s_wait(ctx, t, lt):
    cam = (1.0 + lt*0.035, 0, -40)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 100, 300, 0.8), cloud(ctx, 760, 200, 0.6)))
    def far():
        ozhouse(ctx, -120, 1300, 380, 260, '#d9cdb4', '#a8473a', seed=3)
        ozhouse(ctx, 700, 1300, 380, 280, '#c9b48e', '#5c6a7a', seed=4)
        ctx.rectangle(-3000, 1300, 9000, 3000); ctx.set_source_rgb(*hexc('#7fa86a')); ctx.fill()
    layer(ctx, cam, 0.5, far)
    def mid():
        street(ctx, 1460)
        # a speck crossing the sky
        sx = 100 + lt*180
        ctx.arc(sx, 330, 7, 0, 6.3); ctx.set_source_rgb(1, 1, 0.9); ctx.fill()
        for i, (x, coat, hat, face, prop) in enumerate(((190, '#41506b', None, 'scared', None), (480, '#c9665a', 'bonnet', 'shock', umbrella), (890, '#4f6b4a', 'cap', 'scared', None))):
            person(ctx, x, 1720, 420, coat, hat, face, look=0.5*math.sin(t*1.5 + i), arms=((-0.2, 0.2) if prop is None else (-0.2, 0.9)), prop=prop)
            shadow(ctx, x, 1720, 75)
            if i == 0: pot_hat(ctx, x, 1720, 420)
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- 7: mission control aims for the ocean
def world_map(ctx, x, y, w, h, prog=0.0):
    rrect(ctx, x, y, w, h, 14); fill_ink(ctx, hexc('#14304f'), 6)
    ctx.save(); rrect(ctx, x, y, w, h, 14); ctx.clip()
    def blob(cx, cy, rx, ry, rot=0.0):
        ctx.save(); ctx.translate(x + cx*w, y + cy*h); ctx.rotate(rot); ctx.scale(rx*w, ry*h); ctx.arc(0, 0, 1, 0, 6.3); ctx.restore()
        ctx.set_source_rgb(*hexc('#3f8a5f')); ctx.fill()
    blob(0.12, 0.42, 0.08, 0.22, 0.2)     # africa
    blob(0.35, 0.15, 0.3, 0.13)           # asia
    blob(0.78, 0.72, 0.13, 0.13, -0.2)    # australia
    blob(0.62, 0.38, 0.05, 0.1)
    ctx.set_source_rgba(1, 1, 1, 0.12); ctx.set_line_width(2)
    for k in range(1, 6): ctx.move_to(x, y + h*k/6); ctx.line_to(x + w, y + h*k/6); ctx.stroke()
    for k in range(1, 8): ctx.move_to(x + w*k/8, y); ctx.line_to(x + w*k/8, y + h); ctx.stroke()
    # target in the empty ocean
    tx, ty = x + w*0.36, y + h*0.72
    for r in (18, 40): ctx.arc(tx, ty, r, 0, 6.3); ctx.set_source_rgb(*hexc('#ff6b5a')); ctx.set_line_width(5); ctx.stroke()
    # predicted track
    ctx.set_dash([12, 10]); ctx.move_to(x - 20, y + h*0.2); ctx.curve_to(x + w*0.15, y + h*0.35, x + w*0.28, y + h*0.6, tx, ty)
    ctx.set_source_rgba(1, 0.9, 0.5, 0.8); ctx.set_line_width(4); ctx.stroke(); ctx.set_dash([])
    # the blip
    u = prog
    bx = lerp(x + w*0.02, tx, u); by = lerp(y + h*0.25, ty, u*u)
    ctx.arc(bx, by, 12, 0, 6.3); ctx.set_source_rgb(1, 0.95, 0.6); ctx.fill()
    ctx.restore()

def s_control(ctx, t, lt):
    cam = (1.0 + lt*0.03, 0, 0)
    tb = lt_of(7, "tumbling")
    def mid():
        ctx.rectangle(-3000, -3000, 9000, 9000); ctx.set_source_rgb(*hexc('#2a3348')); ctx.fill()
        world_map(ctx, 110, 240, 860, 560, prog=sstep((lt - tb)/3.0)*0.85)
        ctx.rectangle(-3000, 1500, 9000, 3000); fill_ink(ctx, hexc('#1d2433'), 5)
        # controller at the console
        press = clamp((lt - tb + 0.4)/0.3) - clamp((lt - tb - 0.3)/0.3)
        person(ctx, 380, 1760, 600, '#e8e8f0', 'glasses', 'strain' if lt < tb + 0.5 else 'smile', look=1,
               arms=(-0.15, lerp(0.9, 1.6, press)))
        person(ctx, 850, 1600, 380, '#3d4f6b', None, 'scared', look=-0.5, arms=(-0.1, 0.2), legs_hidden=1)
        # console in front
        ctx.rectangle(-3000, 1430, 9000, 600); fill_ink(ctx, hexc('#59626f'), 6)
        ctx.rectangle(-3000, 1430, 9000, 30); fill_ink(ctx, hexc('#7d8794'), 4)
        for k in range(8):
            ctx.arc(80 + k*130, 1560, 16, 0, 6.3); fill_ink(ctx, hexc(['#ff6b5a', '#ffd27a', '#7fd49a'][k % 3]), 3)
        ctx.arc(590, 1460, 34, math.pi, 2*math.pi); fill_ink(ctx, hexc('#ff4b3a' if press > 0.5 else '#c9352a'), 4)
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- 8: breaking up, over Western Australia
_tbreak = char_t(8, "broke") + 0.2
def s_breakup(ctx, t, lt):
    cam = (1.0 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#0b1030', '#d9744a', -600, 1500), stars(ctx, 9, 60)))
    layer(ctx, cam, 0.5, lambda: earth(ctx, 540, 1250 + 4200, 4200, 2.0, t, hot=0.4))
    def mid():
        lb = t - _tbreak
        u = lt/4.4
        x = lerp(220, 640, u); y = lerp(420, 980, u)
        b = sstep(lb/1.6) if lb > 0 else 0
        trail(ctx, x, y, 420, 560, 700, 120, t, 0.85)
        if lb > 0:
            for k, (ox, oy) in enumerate(((-260, -120), (240, -60), (-80, 220), (200, 240))):
                trail(ctx, x + ox*b, y + oy*b, 420, 560, 360, 26, t + k, 0.8*b)
        skylab(ctx, x, y, 0.75, 0.9 + lt*0.6, glow=1.0, broken=b*1.4, heat=0.85)
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- 9: chunks rain on Esperance
_t9_land = T[9] - 0.1 + 1.4
def s_esperance(ctx, t, lt):
    cam = (1.0 + lt*0.035, 0, 0)
    mid = town_night(ctx, cam)
    def fg():
        mid()
        for k, (x0, y0, d) in enumerate(((-100, -50, 0.0), (300, -200, 0.4), (-300, 250, 0.8), (500, -100, 1.3))):
            u = lt - d
            if 0 <= u < 2.6:
                trail(ctx, x0 + u*420, y0 + u*520, 420, 520, 380, 20, t + k, 0.9)
        land = t - _t9_land
        if land < 0:
            u = clamp((lt)/(_t9_land - T[9] + 0.1))
            x = lerp(800, 560, u); y = lerp(-100, 1480, u)
            trail(ctx, x, y, -240, 1580, 560, 34, t, 1.0)
            debris(ctx, x, y, 0.6, lt*3, 1, heat=1.0)
        else:
            dust(ctx, 560, 1500, land, seed=5, col=(0.6, 0.45, 0.45))
            debris(ctx, 560, 1490, 0.7, 0.1, 1, heat=clamp(1 - land*0.5), smoke_t=t)
        person(ctx, 210, 1760, 500, '#7a8fb0', None, 'shock' if land > -0.2 else 'scared', look=1, arms=(-2.4, 2.4) if land > 0 else (-0.2, 0.2))
        shadow(ctx, 210, 1760, 90)
        bush(ctx, 900, 1700, 1.1, True)
    layer(ctx, cam, 1.0, fg)

# ---------------------------------------------------------------- 10: luckily nobody was hurt
def s_lucky(ctx, t, lt):
    cam = (1.02 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_dawn(ctx), cloud(ctx, 700, 300, 0.7, (1, 0.9, 0.8))))
    layer(ctx, cam, 0.45, lambda: far_hills(ctx, 1250, '#b07a5a', 1.3))
    def mid():
        outback_ground(ctx, 1400)
        debris(ctx, 540, 1560, 0.75, -0.1, 0, smoke_t=t)
        for i, (x, coat, hat) in enumerate(((230, '#41506b', 'cap'), (800, '#c9665a', 'bonnet'))):
            wave = 0.3*math.sin(t*7 + i)
            person(ctx, x, 1760, 470, coat, hat, 'smile', look=(1 if i == 0 else -1),
                   arms=((-2.3 + wave, 0.2) if i == 0 else (-0.2, 2.3 + wave)))
            shadow(ctx, x, 1760, 85)
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- 11: the littering ticket
def s_ticket(ctx, t, lt):
    cam = (1.0 + lt*0.02, 0, -40)
    th = lt_of(11, "littering") - 0.6
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 200, 260, 0.8)))
    layer(ctx, cam, 0.45, lambda: (far_hills(ctx, 1250, '#c08a62', 0.2), ozhouse(ctx, 640, 1260, 300, 200, '#d8c9a6', '#8a3d34', seed=5)))
    def mid():
        outback_ground(ctx, 1400)
        debris(ctx, 540, 1470, 0.95, 0.08, 0)
        give = sstep((lt - th)/0.5)
        person(ctx, 250, 1760, 520, RANGER, 'cap', 'stern', look=1, arms=(-0.1, lerp(0.4, 1.35, give)), prop=ticket_pad)
        shadow(ctx, 250, 1760, 95)
        person(ctx, 810, 1760, 520, '#e8e8f0', 'glasses', 'shock' if lt > th + 0.5 else 'smile', look=-1,
               arms=(-0.2, 0.2) if lt < th + 0.5 else (-2.3, 2.3))
        shadow(ctx, 810, 1760, 95)
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- 12: analogy, running laps / swimming pool
def s_laps(ctx, t, lt):
    cam = (1.0 + lt*0.03, 0, 0)
    tp = lt_of(12, "puffed") - 0.3
    wl = sstep((lt - tp)/1.0)            # water level 0..1
    speed = lerp(900, 180, wl)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 300 - lt*20, 250, 0.8)))
    def far():
        ctx.rectangle(-3000, 760, 9000, 400); fill_ink(ctx, hexc('#8a93a0'), 4)
        rnd = random.Random(2)
        for r in range(4):
            for k in range(-10, 30):
                x = k*60 - (lt*speed*0.3) % 60 + (r % 2)*30
                ctx.arc(x, 820 + r*80, 18, 0, 6.3); ctx.set_source_rgb(*hexc(rnd.choice(['#c94f5f', '#41506b', '#d9a441', '#4f6b4a']))); ctx.fill()
        ctx.rectangle(-3000, 1150, 9000, 3000); ctx.set_source_rgb(*hexc('#7fa86a')); ctx.fill()
    layer(ctx, cam, 0.5, far)
    def mid():
        ctx.rectangle(-3000, 1280, 9000, 3000); fill_ink(ctx, hexc('#c4553a'), 5)
        off = (lt*speed) % 240
        ctx.set_source_rgba(1, 1, 1, 0.8)
        for yy in (1380, 1560, 1740):
            ctx.rectangle(-3000, yy, 9000, 8); ctx.fill()
        for k in range(-2, 10):
            ctx.rectangle(k*240 - off, 1840, 120, 10); ctx.fill()
        ph = t*lerp(12, 4, wl)
        person(ctx, 540, 1660, 620, '#c94f5f', 'cap', 'strain' if wl > 0.3 else 'smile', run=ph, lean=lerp(0.2, 0.35, wl), look=1)
        shadow(ctx, 540, 1660, 100)
        if wl > 0:
            top = lerp(2000, 1250, wl) + 12*math.sin(t*3)
            ctx.move_to(-3000, top)
            for x in range(-600, 1800, 40): ctx.line_to(x, top + 10*math.sin(x*0.03 + t*4))
            ctx.line_to(3000, 4000); ctx.line_to(-3000, 4000); ctx.close_path()
            ctx.set_source_rgba(0.25, 0.6, 0.9, 0.55); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(5); ctx.stroke()
            rnd = random.Random(3)
            for k in range(10):
                ph2 = (lt*0.8 + rnd.random()) % 1
                ctx.arc(480 + rnd.uniform(-60, 140), lerp(1700, top + 20, ph2), 8 + 6*rnd.random(), 0, 6.3)
                ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(3); ctx.stroke()
            # pool lane rope
            ctx.set_source_rgb(*hexc('#ffd27a'))
            for k in range(-2, 30):
                ctx.arc(k*44 - off*0.5, top + 4, 11, 0, 6.3); ctx.fill()
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- 13: slower means lower
def s_spiral(ctx, t, lt):
    cam = (1.0 + lt*0.02, 0, 0)
    layer(ctx, cam, 0.15, lambda: (sky_space(ctx), stars(ctx, 11, 150, t)))
    cx, cy, R = 540, 1000, 250
    def mid():
        earth(ctx, cx, cy, R, 3.0, t*8, hot=0.2)
        ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(4); ctx.set_dash([14, 12])
        th0 = -math.pi/2
        for k in range(0, 181):
            a = th0 + k*0.06; r = lerp(R + 190, R + 30, k/180)
            px, py = cx + math.cos(a)*r, cy + math.sin(a)*r*0.95
            (ctx.move_to if k == 0 else ctx.line_to)(px, py)
        ctx.stroke(); ctx.set_dash([])
        u = clamp(lt/3.6)
        k = u*180; a = th0 + k*0.06; r = lerp(R + 190, R + 30, u)
        px, py = cx + math.cos(a)*r, cy + math.sin(a)*r*0.95
        if u > 0.5:
            trail(ctx, px, py, -math.sin(a), math.cos(a), 120*u, 16, t, (u - 0.5)*1.6)
        skylab(ctx, px, py, 0.2, a + math.pi/2, glow=clamp((u - 0.4)*1.5), heat=clamp((u - 0.5)*1.6))
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- 14: the teenager and the prize
def plane(ctx, x, y, s):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-40, -10); ctx.line_to(-110, -110); ctx.line_to(-70, -110); ctx.line_to(40, -10); ctx.close_path(); fill_ink(ctx, hexc('#c8ccd2'), 4)
    rrect(ctx, -220, -40, 440, 70, 35); fill_ink(ctx, hexc(WHITE), 5)
    ctx.move_to(-200, -30); ctx.line_to(-250, -130); ctx.line_to(-200, -130); ctx.line_to(-140, -30); ctx.close_path(); fill_ink(ctx, hexc('#c94f5f'), 4)
    for k in range(8): ctx.arc(-120 + k*36, -10, 8, 0, 6.3); ctx.set_source_rgb(*hexc('#2c4a6b')); ctx.fill()
    ctx.move_to(-40, 10); ctx.line_to(-110, 110); ctx.line_to(-70, 110); ctx.line_to(40, 10); ctx.close_path(); fill_ink(ctx, hexc('#c8ccd2'), 4)
    ctx.restore()

def bucket_piece(ctx, ex, ey, hh):
    ctx.save(); ctx.translate(ex + hh*0.25, ey - hh*0.2); ctx.rotate(0.3)
    ctx.move_to(-hh*0.35, -hh*0.15); ctx.line_to(hh*0.3, -hh*0.25); ctx.line_to(hh*0.35, hh*0.15); ctx.line_to(-hh*0.25, hh*0.2); ctx.close_path()
    fill_ink(ctx, hexc('#5a524a'), 3); ctx.restore()

def s_teen(ctx, t, lt):
    tf = lt_of(14, "flew") - 0.2
    if lt < tf:
        cam = (1.02 + lt*0.035, 0, 0)
        layer(ctx, cam, 0.2, lambda: (sky_dawn(ctx), cloud(ctx, 200, 300, 0.7, (1, 0.9, 0.8))))
        def far():
            ozhouse(ctx, 520, 1300, 420, 300, '#d8c9a6', '#8a3d34', seed=7)
            ctx.rectangle(-3000, 1300, 9000, 3000); ctx.set_source_rgb(*hexc('#b8863a')); ctx.fill()
        layer(ctx, cam, 0.5, far)
        def mid():
            ctx.rectangle(-3000, 1420, 9000, 3000); fill_ink(ctx, hexc('#9aa65a'), 5)
            for k in range(-3, 14):
                ctx.rectangle(k*110, 1250, 22, 190); fill_ink(ctx, hexc('#c9a46a'), 3)
            ctx.rectangle(-3000, 1290, 9000, 18); fill_ink(ctx, hexc('#c9a46a'), 3)
            debris(ctx, 290, 1640, 0.45, 0.3, 1, smoke_t=t)
            debris(ctx, 880, 1580, 0.35, -0.5, 2)
            bend = sstep(lt/0.8) - sstep((lt - 1.4)/0.6)
            person(ctx, 590, 1780, 520, '#d9a441', 'cap', 'smile', look=-1, lean=-0.25*bend, arms=(-0.2, lerp(0.3, 1.6, 1 - bend)), prop=bucket_piece)
            shadow(ctx, 590, 1780, 90)
        layer(ctx, cam, 1.0, mid)
    else:
        l2 = lt - tf
        cam = (1.0 + l2*0.03, 0, 0)
        layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 900 - l2*120, 300, 0.9), cloud(ctx, 300 - l2*80, 700, 0.6)))
        def sea():
            ctx.rectangle(-3000, 1350, 9000, 3000); ctx.set_source_rgb(*hexc('#2f6fae')); ctx.fill()
            ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(5)
            for k in range(30):
                x = (k*173 - l2*200) % 1600 - 300; y = 1420 + (k*97) % 500
                ctx.move_to(x, y); ctx.line_to(x + 60, y); ctx.stroke()
        layer(ctx, cam, 0.5, sea)
        def mid():
            plane(ctx, lerp(380, 760, sstep(l2/3.0)), lerp(1000, 760, sstep(l2/3.0)), 1.15)
            for k in range(4):
                cloud(ctx, ((k*400 - l2*500) % 1800) - 400, 1250 + k*60, 0.5)
        layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- 15: Mir steered into the empty Pacific
def mir(ctx, x, y, s, ang=0.0, heat=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    c = lambda h: mixc(hexc(h), (0.95, 0.5, 0.2), heat)
    for (mx, my, mw, mh) in ((-260, -30, 240, 60), (20, -30, 200, 60), (-30, -260, 60, 230), (-30, 30, 60, 200)):
        rrect(ctx, mx, my, mw, mh, 14); fill_ink(ctx, c('#dfe2e6'), 5)
    ctx.arc(0, 0, 50, 0, 6.3); fill_ink(ctx, c('#c8ccd2'), 5)
    for (px, py, w, h) in ((-200, -140, 70, 110), (60, 40, 120, 60), (-140, 40, 70, 120), (70, -110, 120, 60)):
        solar_panel(ctx, px, py, w, h, heat)
    ctx.restore()

def s_mir(ctx, t, lt):
    cam = (1.0 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#3e7fd2', '#f0d9b8', -900, 1200), cloud(ctx, 150, 500, 0.6)))
    def sea():
        ctx.rectangle(-3000, 1100, 9000, 3000)
        g = cairo.LinearGradient(0, 1100, 0, 2000); g.add_color_stop_rgb(0, *hexc('#3d7fc0')); g.add_color_stop_rgb(1, *hexc('#1d4a82'))
        ctx.set_source(g); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(5)
        for k in range(40):
            x = (k*151 + lt*30) % 1700 - 300; y = 1140 + (k*67) % 800
            ctx.move_to(x, y); ctx.line_to(x + 40 + (y - 1100)*0.08, y); ctx.stroke()
    layer(ctx, cam, 0.5, sea)
    def mid():
        u = clamp(lt/3.4)
        x = lerp(330, 820, u); y = lerp(500, 1080, u*u)
        if u < 1:
            trail(ctx, x, y, 640, 1660*u + 300, 420, 45, t, 0.9)
            mir(ctx, x, y, lerp(0.9, 0.45, u), lt*0.5, heat=0.7)
        else:
            sp = lt - 3.4
            for k in range(3):
                ctx.save(); ctx.translate(820 + (k - 1)*40, 1095); ctx.scale(1, 0.5)
                ctx.arc(0, -sp*120, 30 + sp*60 - k*8, 0, 6.3); ctx.restore()
                ctx.set_source_rgba(1, 1, 1, clamp(0.8 - sp*0.5)); ctx.fill()
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- 16: the radio host pays the ticket
def headphones(ctx, x, gy, ht):
    hh = ht/3.5; cy = gy - 2.98*hh; hw = hh*1.06
    ctx.arc(x, cy - hh*0.05, hw*0.6, math.pi*1.05, math.pi*1.95); ctx.set_source_rgb(*INK); ctx.set_line_width(hh*0.09); ctx.stroke()
    for s in (-1, 1):
        rrect(ctx, x + s*hw*0.6 - hh*0.1, cy - hh*0.15, hh*0.2, hh*0.3, hh*0.08); fill_ink(ctx, hexc('#2c2a2e'), 3)

def s_radio(ctx, t, lt):
    cam = (1.0 + lt*0.025, 0, 0)
    tpay = lt_of(16, "and paid") - 0.2
    def mid():
        ctx.rectangle(-3000, -3000, 9000, 9000); ctx.set_source_rgb(*hexc('#6b4a5c')); ctx.fill()
        for r in range(-4, 30):
            for c in range(-4, 20):
                rrect(ctx, c*90 + (r % 2)*45, r*90, 70, 70, 14); ctx.set_source_rgba(0, 0, 0, 0.12); ctx.fill()
        ctx.translate(0, 220)
        # on-air lamp
        rrect(ctx, 700, 300, 220, 90, 20); fill_ink(ctx, hexc('#ff4b3a') if int(t*2) % 2 == 0 else hexc('#b8352a'), 5)
        # host
        person(ctx, 330, 1500, 640, '#41506b', 'glasses', 'smile', look=1, arms=(-0.2, lerp(0.5, 1.7, sstep((lt - tpay)/0.4))))
        headphones(ctx, 330, 1500, 640)
        # desk + mic
        ctx.rectangle(-3000, 1180, 9000, 3000); fill_ink(ctx, hexc('#8a5a32'), 5)
        ctx.move_to(520, 1180); ctx.line_to(520, 960); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
        rrect(ctx, 490, 880, 60, 110, 28); fill_ink(ctx, hexc('#5c6068'), 4)
        # jar filling with bills
        fillv = sstep(lt/max(0.5, tpay))
        jx, jy = 790, 1170
        ctx.rectangle(jx - 120, jy - 330*fillv, 240, 330*fillv); ctx.set_source_rgb(*hexc('#7fae6a')); ctx.fill()
        rnd = random.Random(4)
        for k in range(int(12*fillv)):
            ctx.save(); ctx.translate(jx + rnd.uniform(-90, 90), jy - rnd.uniform(10, 320*fillv)); ctx.rotate(rnd.uniform(-0.6, 0.6))
            ctx.rectangle(-40, -16, 80, 32); fill_ink(ctx, hexc('#9fd08a'), 2.5); ctx.restore()
        ctx.move_to(jx - 130, jy - 380); ctx.line_to(jx - 125, jy); ctx.line_to(jx + 125, jy); ctx.line_to(jx + 130, jy - 380)
        ctx.set_source_rgba(0.8, 0.9, 1.0, 0.25); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        # bills dropping in
        for k in range(5):
            ph = (lt*0.9 + k/5) % 1
            if lt < tpay:
                ctx.save(); ctx.translate(jx - 60 + k*30 + 20*math.sin(ph*6), lerp(-100, jy - 330*fillv, ph)); ctx.rotate(ph*4 + k)
                ctx.rectangle(-40, -16, 80, 32); fill_ink(ctx, hexc('#9fd08a'), 2.5); ctx.restore()
        # envelope flies off to Esperance
        if lt > tpay:
            e = lt - tpay
            ctx.save(); ctx.translate(lerp(560, 1400, sstep(e/1.2)), 800 - 300*math.sin(clamp(e/1.2)*math.pi)); ctx.rotate(-0.2 + e*0.5)
            ctx.rectangle(-70, -45, 140, 90); fill_ink(ctx, hexc('#f6f0e2'), 4)
            ctx.move_to(-70, -45); ctx.line_to(0, 10); ctx.line_to(70, -45); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
            ctx.restore()
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_setting), (T[2]-0.1, s_crew), (T[3]-0.1, s_delay), (T[4]-0.1, s_sun),
         (T[5]-0.1, s_drag), (T[6]-0.1, s_wait), (T[7]-0.1, s_control), (T[8]-0.1, s_breakup),
         (T[9]-0.1, s_esperance), (T[10]-0.1, s_lucky), (T[11]-0.1, s_ticket), (T[12]-0.1, s_laps),
         (T[13]-0.1, s_spiral), (T[14]-0.1, s_teen), (T[15]-0.1, s_mir), (T[16]-0.1, s_radio), (END, None)]

_t_press = T[7] - 0.1 + lt_of(7, "tumbling")
_t_mir = T[15] - 0.1 + 3.4
KICKS = [(_hk_land, 24), (_tbreak, 18), (_t9_land, 22), (_t_mir, 8)]
RUMBLE = [(0.0, _hk_land + 0.8, 2), (T[8]-0.1, T[9]-0.1, 2.5), (T[9]-0.1, T[10]-0.3, 1.5)]
