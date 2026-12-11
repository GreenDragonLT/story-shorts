# ---------------------------------------------------------------- story: The Ever Given blocks the Suez Canal (Egypt, March 2021)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)

FLASH_AT = [T[1] - 0.05]
SAND = '#e6c690'; SAND2 = '#cfa56b'; WATER = '#2f8fa6'; WATER2 = '#4fb3c4'; HULL = '#2f6b4f'
BOXC = ['#b5523b', '#3d6fa3', '#d9a441', '#4f8a5b', '#8a5a9e', '#d97a3b', '#5c6b7a', '#c94f5f', '#e0c060', '#3f8f8f']

def sky_day(ctx): sky(ctx, '#3e7fd2', '#cfe0f0', -900, 1300)
def sky_gold(ctx): sky(ctx, '#ffb86b', '#f6d9a8', -900, 1300)
def sky_night(ctx): sky(ctx, '#23264f', '#7a5f86', -900, 1300)
def sky_storm(ctx): sky(ctx, '#b0703c', '#e8b87a', -900, 1300)

# ---------------------------------------------------------------- side-view world
def dunes(ctx, gy, seed=0.0, col1='#d9b27a', col2='#c49058'):
    for j, (off, amp, col) in enumerate(((-120, 90, col1), (-40, 70, col2))):
        ctx.move_to(-3000, gy + 3000)
        for i in range(0, 91):
            x = -3000 + i*100
            y = gy + off - amp*abs(math.sin(i*0.23 + seed + j)) - 25*math.sin(i*0.9 + seed)
            ctx.line_to(x, y)
        ctx.line_to(6000, gy + 3000); ctx.close_path(); fill_ink(ctx, hexc(col), 4)

def sand_ground(ctx, y, col=SAND, seed=3):
    ctx.rectangle(-3000, y, 9000, 4000)
    g = cairo.LinearGradient(0, y, 0, y + 900); g.add_color_stop_rgb(0, *hexc(col)); g.add_color_stop_rgb(1, *hexc(SAND2))
    ctx.set_source(g); ctx.fill()
    ctx.move_to(-3000, y); ctx.line_to(6000, y); ctx.set_source_rgb(*INK); ctx.set_line_width(4.5); ctx.stroke()
    rnd = random.Random(seed); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(70):
        yy = y + 20 + rnd.random()**1.3*900; xx = rnd.uniform(-300, 1400); L = 30 + (yy - y)*0.12
        ctx.move_to(xx, yy); ctx.curve_to(xx + L*0.3, yy - 8, xx + L*0.7, yy - 8, xx + L, yy)
        ctx.set_source_rgba(0.6, 0.42, 0.22, 0.35); ctx.set_line_width(3); ctx.stroke()

def water_side(ctx, y0, y1, t, col=WATER):
    ctx.rectangle(-3000, y0, 9000, y1 - y0)
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *hexc(WATER2)); g.add_color_stop_rgb(1, *hexc(col))
    ctx.set_source(g); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.4); ctx.set_line_width(4); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(16):
        yy = y0 + 15 + (k*53 % max(20, int(y1 - y0 - 20))); xx = ((k*197 + t*35) % 1700) - 300
        ctx.move_to(xx, yy); ctx.line_to(xx + 70, yy); ctx.stroke()

def side_world(ctx, cam, t, skyfn=sky_day, wl0=880, wl1=1180, seed=0.0, haze=0.0):
    layer(ctx, cam, 0.2, lambda: (skyfn(ctx), cloud(ctx, 100, 300, 0.9), cloud(ctx, 780, 180, 0.7)))
    layer(ctx, cam, 0.45, lambda: dunes(ctx, wl0 - 10, seed))
    def mid():
        ctx.rectangle(-3000, wl0 - 30, 9000, 40); fill_ink(ctx, hexc(SAND2), 3)
        water_side(ctx, wl0, wl1, t)
    layer(ctx, cam, 1.0, mid)

def ship_side(ctx, x0, wl, L, t=0.0, hull=HULL, seed=1, tiers=5, tilt=0.0):
    """Side view, bow at the LEFT (x0), stern at x0+L, waterline at wl."""
    fb = 0.075*L; tier = 0.026*L
    ctx.save(); ctx.translate(x0, wl); ctx.rotate(tilt)
    # hull
    ctx.move_to(0, -fb); ctx.line_to(L, -fb); ctx.line_to(L - 0.01*L, 0); ctx.line_to(0.05*L, 0)
    ctx.curve_to(0.02*L, -fb*0.1, -0.005*L, -fb*0.5, 0, -fb); ctx.close_path()
    g = cairo.LinearGradient(0, -fb, 0, 0); g.add_color_stop_rgb(0, *mixc(hexc(hull), (1, 1, 1), 0.12)); g.add_color_stop_rgb(1, *mixc(hexc(hull), (0, 0, 0.15), 0.35))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(max(3, L*0.005)); ctx.stroke()
    ctx.rectangle(0.04*L, -fb*0.16, 0.95*L, fb*0.16); ctx.set_source_rgb(*hexc('#8e2f2a')); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(max(2, L*0.003)); ctx.move_to(0.01*L, -fb*0.78); ctx.line_to(0.99*L, -fb*0.78); ctx.stroke()
    # containers
    rnd = random.Random(seed); cw = 0.034*L
    xb = 0.73*L
    x = 0.06*L
    while x < 0.95*L - cw:
        if xb - 0.01*L < x + cw and x < xb + 0.07*L: x += cw; continue
        n = tiers - (1 if x < 0.12*L else 0)
        for k in range(n):
            ctx.rectangle(x, -fb - (k+1)*tier, cw - 2, tier - 2)
            fill_ink(ctx, hexc(rnd.choice(BOXC)), max(1.5, L*0.0022))
        x += cw
    # bridge and funnel
    bh = 0.2*L
    ctx.rectangle(xb, -fb - bh, 0.06*L, bh); fill_ink(ctx, hexc('#efeae0'), max(2.5, L*0.004))
    ctx.rectangle(xb - 0.02*L, -fb - bh - 0.012*L, 0.1*L, 0.018*L); fill_ink(ctx, hexc('#efeae0'), max(2.5, L*0.004))
    for k in range(4):
        ctx.rectangle(xb + 0.006*L + k*0.013*L, -fb - bh + 0.012*L, 0.009*L, 0.012*L); ctx.set_source_rgb(*hexc('#3b4a63')); ctx.fill()
    ctx.rectangle(0.9*L, -fb - tiers*tier - 0.03*L, 0.035*L, tiers*tier + 0.03*L); fill_ink(ctx, hexc('#3a3f46'), max(2.5, L*0.004))
    ctx.restore()

# ---------------------------------------------------------------- top-down world
def canal_top(ctx, xc, w, t, lane2=None, seed=5):
    ctx.rectangle(-3000, -3000, 9000, 9000); ctx.set_source_rgb(*hexc(SAND)); ctx.fill()
    rnd = random.Random(seed); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(140):
        x = rnd.uniform(-800, 1900); y = rnd.uniform(-1600, 3500)
        ctx.move_to(x, y); ctx.curve_to(x + 20, y - 14, x + 50, y - 14, x + 70, y)
        ctx.set_source_rgba(0.6, 0.42, 0.22, 0.3); ctx.set_line_width(4); ctx.stroke()
    lanes = [(xc, w)] + ([lane2] if lane2 else [])
    for (lx, lw_, *rest) in lanes:
        prog = rest[0] if rest else 1.0
        y0 = -3000; y1 = lerp(-200, 2300, prog) if rest else 5000
        if prog <= 0: continue
        ctx.rectangle(lx - lw_/2 - 34, y0, lw_ + 68, y1 - y0); ctx.set_source_rgb(*hexc(SAND2)); ctx.fill()
        ctx.rectangle(lx - lw_/2, y0, lw_, y1 - y0)
        g = cairo.LinearGradient(lx - lw_/2, 0, lx + lw_/2, 0)
        g.add_color_stop_rgb(0, *hexc(WATER2)); g.add_color_stop_rgb(0.5, *hexc(WATER)); g.add_color_stop_rgb(1, *hexc(WATER2))
        ctx.set_source(g); ctx.fill()
        for s in (-1, 1):
            ctx.move_to(lx + s*(lw_/2 + 34), y0); ctx.line_to(lx + s*(lw_/2 + 34), y1)
            ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
            ctx.move_to(lx + s*lw_/2, y0); ctx.line_to(lx + s*lw_/2, y1)
            ctx.set_source_rgba(0.1, 0.25, 0.35, 0.6); ctx.set_line_width(3); ctx.stroke()
        ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(4)
        for k in range(26):
            xx = lx - lw_/2 + 20 + (k*67 % max(30, int(lw_ - 40))); yy = ((k*331 + t*30) % 3600) - 1200
            if yy > y1 - 20: continue
            ctx.move_to(xx, yy); ctx.line_to(xx, yy + 50); ctx.stroke()

def ship_top(ctx, cx, cy, ang, L, B, hull=HULL, seed=2, boxes=True):
    """Top view, bow points up when ang=0; positive ang turns the bow to the right."""
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(ang)
    # shadow
    ctx.save(); ctx.translate(10, 12); ctx.move_to(0, -L/2); ctx.curve_to(B*0.6, -L/2 + B*0.6, B/2, -L/2 + B*1.4, B/2, -L/2 + B*1.6)
    ctx.line_to(B/2, L/2); ctx.line_to(-B/2, L/2); ctx.line_to(-B/2, -L/2 + B*1.6); ctx.curve_to(-B/2, -L/2 + B*1.4, -B*0.6, -L/2 + B*0.6, 0, -L/2)
    ctx.close_path(); ctx.set_source_rgba(0.05, 0.1, 0.2, 0.25); ctx.fill(); ctx.restore()
    ctx.move_to(0, -L/2); ctx.curve_to(B*0.6, -L/2 + B*0.6, B/2, -L/2 + B*1.4, B/2, -L/2 + B*1.6)
    ctx.line_to(B/2, L/2); ctx.line_to(-B/2, L/2); ctx.line_to(-B/2, -L/2 + B*1.6); ctx.curve_to(-B/2, -L/2 + B*1.4, -B*0.6, -L/2 + B*0.6, 0, -L/2)
    ctx.close_path(); fill_ink(ctx, hexc(hull), max(2.5, B*0.06))
    if boxes:
        rnd = random.Random(seed)
        rows = int((L*0.78)/(B*0.36)); cw = B*0.36
        for r in range(rows):
            y = -L/2 + B*1.3 + r*cw
            if y + cw > L/2 - B*0.5: break
            if abs(y - (L*0.22)) < cw*1.2: continue
            for c in range(3):
                ctx.rectangle(-B*0.42 + c*B*0.28, y, B*0.27, cw*0.9); fill_ink(ctx, hexc(rnd.choice(BOXC)), max(1.2, B*0.02))
        ctx.rectangle(-B*0.45, L*0.22 - cw*0.7, B*0.9, cw*1.4); fill_ink(ctx, hexc('#efeae0'), max(2, B*0.04))
    else:
        ctx.rectangle(-B*0.25, L*0.1, B*0.5, L*0.2); fill_ink(ctx, hexc('#efeae0'), max(2, B*0.05))
    ctx.restore()

def ship_ends(cx, cy, ang, L):
    dx, dy = math.sin(ang)*L/2, -math.cos(ang)*L/2
    return (cx + dx, cy + dy), (cx - dx, cy - dy)

def tug_top(ctx, x, y, ang, t, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.set_source_rgba(1, 1, 1, 0.55)
    for k in range(5):
        ctx.arc(math.sin(t*6 + k)*6, 40 + k*22, 10 + k*4, 0, 6.3); ctx.fill()
    ctx.move_to(0, -45); ctx.curve_to(22, -40, 22, -20, 22, 0); ctx.line_to(22, 38); ctx.line_to(-22, 38); ctx.line_to(-22, 0); ctx.curve_to(-22, -20, -22, -40, 0, -45)
    ctx.close_path(); fill_ink(ctx, hexc('#c94a32'), 3.5)
    rrect(ctx, -12, -14, 24, 30, 5); fill_ink(ctx, hexc('#f2ede2'), 3)
    ctx.restore()

def burst(ctx, x, y, age, n=18, col=(0.78, 0.62, 0.38), r=200, seed=4):
    if age < 0 or age > 1.4: return
    rnd = random.Random(seed)
    for k in range(n):
        a = rnd.uniform(0, 6.3); sp = rnd.uniform(0.4, 1.0)
        d = r*sp*sstep(age/0.8)
        ctx.arc(x + math.cos(a)*d, y + math.sin(a)*d, (14 + 16*rnd.random())*(1 - age/1.4), 0, 6.3)
        ctx.set_source_rgba(*col, 0.85*(1 - age/1.4)); ctx.fill()

def wind(ctx, t, y0, y1, a=0.45, speed=900, n=16, seed=3, lw=7, col=(1, 1, 1)):
    rnd = random.Random(seed)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(n):
        y = rnd.uniform(y0, y1); sp = speed*rnd.uniform(0.8, 1.3)
        x = ((rnd.random()*1800 + t*sp) % 1800) - 400
        ctx.move_to(x, y); ctx.curve_to(x + 60, y - 12, x + 120, y + 12, x + 190, y)
        ctx.set_source_rgba(*col, a); ctx.set_line_width(lw); ctx.stroke()

# ---------------------------------------------------------------- people and props
def hardhat(ctx, x, gy, ht, lean=0.0):
    hh = ht/3.5; hw = hh*1.06; hy = gy - (1.45 + 1.05 + 0.48)*hh
    ctx.save(); ctx.translate(x, gy); ctx.rotate(lean); ctx.translate(-x, -gy)
    ctx.arc(x, hy - hh*0.22, hw*0.5, math.pi, 2*math.pi); ctx.close_path(); fill_ink(ctx, hexc('#f2b632'), max(3, hh*0.06), PLUM)
    ctx.rectangle(x - hw*0.65, hy - hh*0.26, hw*1.3, hh*0.09); fill_ink(ctx, hexc('#f2b632'), max(3, hh*0.06), PLUM)
    ctx.restore()

def pilot(ctx, x, gy, ht, face='smile', **kw): person(ctx, x, gy, ht, '#f0ede4', 'cap', face, **kw)
def worker(ctx, x, gy, ht, face='neutral', **kw):
    person(ctx, x, gy, ht, '#e07b2a', None, face, **kw); hardhat(ctx, x, gy, ht, kw.get('lean', 0.0))

def shovel_prop(ctx, ex, ey, hh):
    ctx.move_to(ex, ey - hh*0.5); ctx.line_to(ex + hh*0.1, ey + hh*0.9); ctx.set_source_rgb(*hexc('#8a5a32')); ctx.set_line_width(hh*0.09); ctx.stroke()
    ctx.move_to(ex - hh*0.12, ey + hh*0.85); ctx.line_to(ex + hh*0.32, ey + hh*0.92); ctx.line_to(ex + hh*0.24, ey + hh*1.25); ctx.line_to(ex - hh*0.04, ey + hh*1.2); ctx.close_path()
    fill_ink(ctx, hexc('#9aa3ad'), 3)

def excavator(ctx, x, gy, s, ph=0.0, t=0.0, face='smile'):
    """Small digger facing right; ph 0..1 animates the boom digging."""
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    # tracks
    rrect(ctx, -150, -62, 300, 62, 31); fill_ink(ctx, hexc('#2c2a2e'), 5)
    for k in range(7):
        ctx.arc(-120 + k*40, -31, 12, 0, 6.3); fill_ink(ctx, hexc('#6b6f78'), 3)
    # body + cab
    rrect(ctx, -140, -150, 230, 90, 12); fill_ink(ctx, hexc('#f2b632'), 5)
    ctx.rectangle(-140, -112, 230, 14); ctx.set_source_rgba(0.2, 0.15, 0.3, 0.25); ctx.fill()
    rrect(ctx, -30, -290, 120, 145, 10); fill_ink(ctx, hexc('#f2b632'), 5)
    ctx.save(); rrect(ctx, -12, -272, 86, 80, 6); ctx.clip()
    ctx.set_source_rgb(*hexc('#bfe0f2')); ctx.paint()
    hh = 34; pg = -232 + 2.98*hh
    person(ctx, 30, pg, hh*3.5, '#e07b2a', None, face, legs_hidden=1, look=1)
    hardhat(ctx, 30, pg, hh*3.5)
    ctx.restore()
    rrect(ctx, -12, -272, 86, 80, 6); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.rectangle(-120, -200, 22, 50); fill_ink(ctx, hexc('#3a3f46'), 4)
    # boom
    a1 = -0.75 + 0.35*math.sin(ph*2*math.pi)
    a2 = 1.25 + 0.45*math.sin(ph*2*math.pi + 0.8)
    px, py = 90, -180
    ex = px + math.cos(a1)*220; ey = py + math.sin(a1)*220
    bx = ex + math.cos(a1 + a2)*170; by = ey + math.sin(a1 + a2)*170
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for (p0, p1, w) in (((px, py), (ex, ey), 40), ((ex, ey), (bx, by), 30)):
        ctx.move_to(*p0); ctx.line_to(*p1); ctx.set_source_rgb(*INK); ctx.set_line_width(w + 10); ctx.stroke()
        ctx.move_to(*p0); ctx.line_to(*p1); ctx.set_source_rgb(*hexc('#f2b632')); ctx.set_line_width(w); ctx.stroke()
    ctx.save(); ctx.translate(bx, by); ctx.rotate(a1 + a2 - 0.6)
    ctx.move_to(0, -20); ctx.line_to(70, -10); ctx.line_to(60, 45); ctx.curve_to(30, 55, 5, 40, 0, 20); ctx.close_path(); fill_ink(ctx, hexc('#5c6068'), 5)
    ctx.restore()
    ctx.arc(px, py, 14, 0, 6.3); fill_ink(ctx, hexc('#3a3f46'), 4)
    ctx.restore()
    return (x + bx*s, gy + by*s)

def seagull(ctx, x, y, t, s=1.0):
    f = math.sin(t*9)*14*s
    ctx.move_to(x - 34*s, y - f); ctx.curve_to(x - 20*s, y - 16*s, x - 6*s, y - 10*s, x, y)
    ctx.curve_to(x + 6*s, y - 10*s, x + 20*s, y - 16*s, x + 34*s, y - f)
    ctx.set_source_rgb(*INK); ctx.set_line_width(5*s); ctx.stroke()

# ---------------------------------------------------------------- shots
def s_hook(ctx, t, lt):
    k = sstep(lt/6.0)
    cam = (lerp(1.0, 1.14, k), 0, 0)
    tslam = 1.2
    def mid():
        canal_top(ctx, 540, 520, t)
        # queue (top and bottom) slides in after the slam
        for j in range(4):
            arr = sstep((lt - tslam - 0.3 - j*0.35)/1.2)
            y = lerp(-500, 300 - j*230, arr)
            ship_top(ctx, 540 + (j % 2)*40 - 20, y, 0.0, 150, 34, BOXC[(j*3) % 10], seed=10 + j)
            y2 = lerp(2400, 1640 + j*230, arr)
            ship_top(ctx, 540 - (j % 2)*40 + 20, y2, math.pi, 150, 34, BOXC[(j*3 + 4) % 10], seed=20 + j)
        a = lerp(0.35, 0.92, sstep(lt/tslam))
        ship_top(ctx, 540, 960, a, 760, 104, seed=1)
        b, s_ = ship_ends(540, 960, 0.92, 760)
        burst(ctx, b[0], b[1], lt - tslam, seed=1); burst(ctx, s_[0], s_[1], lt - tslam, seed=2)
    layer(ctx, cam, 1.0, mid)

def s_setting(ctx, t, lt):
    cam = (1.04 + lt*0.025, 0, 0)
    side_world(ctx, cam, t, sky_day, seed=0.4)
    def mid():
        ship_side(ctx, lerp(180, 300, lt/5.0), 1080, 560, t, '#3d6fa3', seed=3, tiers=4)
        sand_ground(ctx, 1180, seed=2)
        pilot(ctx, 290, 1720, 560, 'smile', arms=(-0.1, 2.0 if lt > 0.6 else 0.2), look=1)
        shadow(ctx, 290, 1720, 100)
        for k in range(2): seagull(ctx, 700 + 60*k + 30*math.sin(t + k), 500 + 50*k, t + k*0.4, 0.9)
    layer(ctx, cam, 1.0, mid)

def s_evergiven(ctx, t, lt):
    cam = (1.03 + lt*0.02, 0, 40)
    side_world(ctx, cam, t, sky_day, wl0=840, seed=1.2)
    def mid():
        ship_side(ctx, lerp(130, 70, lt/4.2), 1080, 900, t, HULL, seed=1, tiers=7)
        sand_ground(ctx, 1180, seed=3)
        for i, (x, f) in enumerate(((330, 'shock'), (760, 'shock'))):
            person(ctx, x, 1640, 340, ['#41506b', '#8a4b3a'][i], ['cap', 'bonnet'][i], f, look=0.0, arms=(-2.4, 2.4) if lt > 0.8 + i*0.3 else None)
            shadow(ctx, x, 1640, 60)
    layer(ctx, cam, 1.0, mid)

def s_storm(ctx, t, lt):
    cam = (1.04 + lt*0.03, 0, 40)
    side_world(ctx, cam, t, sky_storm, wl0=840, seed=2.2)
    def mid():
        ship_side(ctx, 100, 1080, 880, t, HULL, seed=1, tiers=7)
        ctx.rectangle(-3000, -3000, 9000, 9000); ctx.set_source_rgba(0.8, 0.55, 0.3, 0.35); ctx.fill()
        sand_ground(ctx, 1180, col='#d9b27a', seed=4)
        wind(ctx, t, 300, 1700, 0.55, 1400, 30, 6, 9, (0.95, 0.8, 0.55))
        worker(ctx, 540, 1690, 520, 'scared', lean=-0.12, arms=(-2.3, 2.3))
        shadow(ctx, 540, 1690, 95)
    layer(ctx, cam, 1.0, mid)

def s_swing(ctx, t, lt):
    cam = (1.05 + lt*0.03, 0, 0)
    def mid():
        canal_top(ctx, 540, 520, t)
        a = lerp(0.0, 0.3, sstep((lt - 1.0)/3.0))
        ship_top(ctx, 540, 1000, a, 760, 104, seed=1)
        ctx.rectangle(-3000, -3000, 9000, 9000); ctx.set_source_rgba(0.85, 0.6, 0.35, 0.18); ctx.fill()
        wind(ctx, t, 200, 1800, 0.6, 1500, 26, 7, 9, (0.98, 0.88, 0.7))
    layer(ctx, cam, 1.0, mid)

def s_narrow(ctx, t, lt):
    cam = (0.92 + lt*0.03, 0, 0)
    def mid():
        canal_top(ctx, 540, 520, t)
        a = lerp(0.3, 0.55, sstep(lt/2.4))
        ship_top(ctx, 540, 960, a, 760, 104, seed=1)
        # the canal's width vs the ship's length: two ghost bars
        k = sstep((lt - 0.3)/0.6)
        ctx.set_source_rgba(1, 1, 1, 0.8*k); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(280, 1560); ctx.line_to(800, 1560); ctx.stroke()
        for x in (280, 800): ctx.move_to(x, 1535); ctx.line_to(x, 1585); ctx.stroke()
        k2 = sstep((lt - 0.9)/0.7)
        ctx.set_source_rgba(1, 0.85, 0.4, 0.9*k2)
        ctx.move_to(160, 1660); ctx.line_to(160 + 760*k2, 1660); ctx.stroke()
        ctx.move_to(160, 1635); ctx.line_to(160, 1685); ctx.stroke()
        wind(ctx, t, 200, 1800, 0.45, 1500, 18, 7, 8, (0.98, 0.88, 0.7))
    layer(ctx, cam, 1.0, mid)

L_EG = 760
def wedge_pose(lt, t1, t2):
    a0, a1, a2 = 0.55, 0.80, 0.92
    if lt < t1:
        a = lerp(a0, a1, sstep(lt/t1)); cx = lerp(540, 567, sstep(lt/t1))
        return cx, 960, a
    bow = (567 + math.sin(a1)*L_EG/2, 960 - math.cos(a1)*L_EG/2)
    a = lerp(a1, a2, sstep((lt - t1)/max(0.1, t2 - t1)))
    return bow[0] - math.sin(a)*L_EG/2, bow[1] + math.cos(a)*L_EG/2, a

def s_snap(ctx, t, lt):
    cam = (1.0 + lt*0.035, 0, 0)
    t1 = 1.0; t2 = char_t(6, "The stern") - (T[6] - 0.1) + 0.6
    def mid():
        canal_top(ctx, 540, 520, t)
        cx, cy, a = wedge_pose(lt, t1, t2)
        ship_top(ctx, cx, cy, a, L_EG, 104, seed=1)
        b, s_ = ship_ends(cx, cy, a, L_EG)
        burst(ctx, b[0], b[1], lt - t1, seed=3); burst(ctx, s_[0], s_[1], lt - t2, seed=4)
    layer(ctx, cam, 1.0, mid)

def s_queue(ctx, t, lt):
    cam = (1.0 + lt*0.03, 0, 0)
    def mid():
        ctx.save(); ctx.translate(540, 960); ctx.scale(0.5, 0.5); ctx.translate(-540, -960)
        canal_top(ctx, 540, 520, t)
        ship_top(ctx, 540, 960, 0.92, L_EG, 104, seed=1)
        for j in range(12):
            arr = sstep((lt - j*0.12)/1.4)
            y = lerp(-1900, 200 - j*230, arr)
            ship_top(ctx, 540 + ((j % 3) - 1)*110, y, 0.0, 150, 34, BOXC[(j*3) % 10], seed=30 + j)
            y2 = lerp(3900, 1720 + j*230, arr)
            ship_top(ctx, 540 - ((j % 3) - 1)*110, y2, math.pi, 150, 34, BOXC[(j*7 + 2) % 10], seed=50 + j)
        ctx.restore()
    layer(ctx, cam, 1.0, mid)

def item_barrel(ctx, x, y, s):
    rrect(ctx, x - 55*s, y - 140*s, 110*s, 140*s, 10*s); fill_ink(ctx, hexc('#d97a3b'), 4)
    for yy in (-100, -45): ctx.move_to(x - 55*s, y + yy*s); ctx.line_to(x + 55*s, y + yy*s)
    ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.arc(x + 75*s, y - 20*s, 18*s, 0, 6.3); ctx.set_source_rgb(*hexc('#1d1a1f')); ctx.fill()
def item_car(ctx, x, y, s):
    rrect(ctx, x - 140*s, y - 90*s, 280*s, 60*s, 18*s); fill_ink(ctx, hexc('#c94f5f'), 4)
    ctx.move_to(x - 80*s, y - 90*s); ctx.line_to(x - 50*s, y - 140*s); ctx.line_to(x + 60*s, y - 140*s); ctx.line_to(x + 95*s, y - 90*s); ctx.close_path(); fill_ink(ctx, hexc('#bfe0f2'), 4)
    for wx in (-80, 80): ctx.arc(x + wx*s, y - 28*s, 28*s, 0, 6.3); fill_ink(ctx, hexc('#2c2a2e'), 4)
def item_shoe(ctx, x, y, s):
    ctx.move_to(x - 120*s, y - 10*s); ctx.line_to(x - 110*s, y - 120*s); ctx.line_to(x - 40*s, y - 120*s)
    ctx.curve_to(x - 20*s, y - 70*s, x + 60*s, y - 70*s, x + 120*s, y - 40*s); ctx.curve_to(x + 135*s, y - 25*s, x + 130*s, y - 10*s, x + 110*s, y - 10*s); ctx.close_path()
    fill_ink(ctx, hexc('#efeae0'), 4)
    ctx.rectangle(x - 120*s, y - 18*s, 250*s, 18*s); fill_ink(ctx, hexc('#3d6fa3'), 3)
    ctx.move_to(x - 70*s, y - 60*s); ctx.curve_to(x - 20*s, y - 40*s, x + 30*s, y - 60*s, x + 60*s, y - 30*s)
    ctx.set_source_rgb(*hexc('#d97a3b')); ctx.set_line_width(10); ctx.stroke()
def item_sheep(ctx, x, y, s, t):
    for lx in (-50, -20, 25, 55):
        ctx.move_to(x + lx*s, y - 50*s); ctx.line_to(x + lx*s, y); ctx.set_source_rgb(*PLUM); ctx.set_line_width(9*s); ctx.stroke()
    for (dx, dy, r) in ((-50, -80, 40), (0, -95, 46), (50, -80, 40), (-25, -60, 38), (30, -60, 38)):
        ctx.arc(x + dx*s, y + dy*s, r*s, 0, 6.3); ctx.set_source_rgb(*INK); ctx.fill()
    for (dx, dy, r) in ((-50, -80, 36), (0, -95, 42), (50, -80, 36), (-25, -60, 34), (30, -60, 34)):
        ctx.arc(x + dx*s, y + dy*s, r*s, 0, 6.3); ctx.set_source_rgb(0.97, 0.96, 0.92); ctx.fill()
    hb = 4*math.sin(t*5)
    ctx.save(); ctx.translate(x + 95*s, y - 105*s + hb); ctx.scale(1, 1.25); ctx.arc(0, 0, 30*s, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#3a2f35'), 4)
    ctx.arc(x + 102*s, y - 112*s + hb, 5*s, 0, 6.3); ctx.set_source_rgb(1, 1, 1); ctx.fill()

def container_box(ctx, x, y, w, h, col, door):
    ctx.rectangle(x, y, w, h); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    if door >= 1: return
    ctx.rectangle(x, y, w, h*(1 - door)); fill_ink(ctx, hexc(col), 5)
    ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(5)
    for k in range(1, 9):
        xx = x + k*w/9; ctx.move_to(xx, y + 6); ctx.line_to(xx, y + h*(1 - door) - 6); ctx.stroke()

def s_goods(ctx, t, lt):
    cam = (1.0 + lt*0.015, 0, 0)
    words = ["oil", "cars", "sneakers", "sheep"]
    tw = [char_t(8, w) - (T[8] - 0.1) - 0.1 for w in words]
    def bg(): sky_day(ctx)
    layer(ctx, cam, 0.2, bg)
    def mid():
        ctx.rectangle(-3000, 1560, 9000, 3000); fill_ink(ctx, hexc('#8d8478'), 4.5)
        cols = ['#b5523b', '#3d6fa3', '#d9a441', '#4f8a5b']
        items = [item_barrel, item_car, item_shoe, None]
        pos = [(120, 560), (560, 560), (120, 1060), (560, 1060)]
        for i, ((x, y), col) in enumerate(zip(pos, cols)):
            door = sstep((lt - tw[i])/0.35)
            ctx.save(); ctx.rectangle(x, y, 400, 480); ctx.clip()
            if door > 0:
                ctx.rectangle(x, y, 400, 480); ctx.set_source_rgb(*hexc('#4a4250')); ctx.fill()
                if items[i]: items[i](ctx, x + 200, y + 440, 1.2)
                else: item_sheep(ctx, x + 180, y + 450, 1.4, t)
            ctx.restore()
            container_box(ctx, x, y, 400, 480, col, door)
        for x in (100, 960): ctx.rectangle(x, 520, 20, 1040)
        ctx.set_source_rgb(*hexc('#5c6068')); ctx.fill()
        ctx.rectangle(100, 1540, 880, 24); fill_ink(ctx, hexc('#5c6068'), 4)
        ctx.rectangle(100, 1040, 880, 20); fill_ink(ctx, hexc('#5c6068'), 4)
        ctx.rectangle(100, 520, 880, 40); fill_ink(ctx, hexc('#5c6068'), 4)
    layer(ctx, cam, 1.0, mid)

def stars(ctx):
    rnd = random.Random(3)
    for k in range(60):
        ctx.arc(rnd.uniform(-500, 1600), rnd.uniform(-700, 760), rnd.uniform(2, 4.5), 0, 6.3); ctx.set_source_rgba(1, 1, 0.95, 0.65); ctx.fill()

def bow_scene(ctx, cam, t, skyfn=sky_day, night=False, tide=0.0, moon=None):
    layer(ctx, cam, 0.2, lambda: (skyfn(ctx), (cloud(ctx, 80, 260, 0.9) if not night else stars(ctx))))
    if moon is not None:
        def mn():
            mx, my = moon
            for r, a in ((190, 0.08), (140, 0.12)):
                ctx.arc(mx, my, r, 0, 6.3); ctx.set_source_rgba(1, 1, 0.85, a); ctx.fill()
            ctx.arc(mx, my, 95, 0, 6.3); fill_ink(ctx, hexc('#f6f0d2'), 4)
            for (dx, dy, r) in ((-30, -20, 18), (25, 30, 14), (35, -35, 10)):
                ctx.arc(mx + dx, my + dy, r, 0, 6.3); ctx.set_source_rgba(0.7, 0.68, 0.55, 0.5); ctx.fill()
        layer(ctx, cam, 0.25, mn)
    layer(ctx, cam, 0.45, lambda: dunes(ctx, 900, 3.3, '#b99a7a' if night else '#d9b27a', '#a4846a' if night else '#c49058'))
    def mid():
        wl = 1240 - tide
        water_side(ctx, wl, 2600, t)
        # giant bow, wedged into the bank, hull going off to the right
        ship_side(ctx, 470, 1250, 2600, t, HULL, seed=1, tiers=2, tilt=-0.02)
        # sand bank piled around the bow
        ctx.move_to(-3000, 1180); ctx.line_to(300, 1180); ctx.curve_to(480, 1170, 560, 1200, 640, 1260)
        ctx.curve_to(700, 1300, 760, 1320, 820, 1330); ctx.line_to(820, 4000); ctx.line_to(-3000, 4000); ctx.close_path()
        g = cairo.LinearGradient(0, 1180, 0, 1900); g.add_color_stop_rgb(0, *hexc(SAND)); g.add_color_stop_rgb(1, *hexc(SAND2))
        ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4.5); ctx.stroke()
        if night:
            ctx.rectangle(-3000, -3000, 9000, 9000); ctx.set_source_rgba(0.1, 0.1, 0.3, 0.35); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_lucky(ctx, t, lt):
    cam = (1.04 + lt*0.04, 0, 80)
    bow_scene(ctx, cam, t)
    def fg():
        arr = sstep(lt/1.0)
        ph = (lt*0.8) % 1 if lt > 1.0 else 0
        excavator(ctx, lerp(-260, 260, arr), 1700, 1.0, ph, t)
        if lt > 1.0:
            burst(ctx, 470, 1600, (lt - 1.0) % 1.25, n=10, r=120, seed=int((lt - 1.0)/1.25))
    layer(ctx, cam, 1.0, fg)

def skyscraper(ctx, px, py, hgt, ang, a=0.85):
    ctx.save(); ctx.translate(px, py); ctx.rotate(ang)
    w = 120
    ctx.rectangle(0, -hgt, w, hgt); ctx.set_source_rgba(*hexc('#8fa3bf'), a); ctx.fill_preserve(); ctx.set_source_rgba(*INK, a); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(w*0.25, -hgt - 40, w*0.5, 40); ctx.set_source_rgba(*hexc('#8fa3bf'), a); ctx.fill_preserve(); ctx.set_source_rgba(*INK, a); ctx.stroke()
    for r in range(int(hgt//34) - 1):
        for c in range(3):
            ctx.rectangle(16 + c*34, -hgt + 18 + r*34, 18, 20); ctx.set_source_rgba(*hexc('#ffe7a0'), a*0.9); ctx.fill()
    ctx.restore()

def s_unlucky(ctx, t, lt):
    cam = (1.0 + lt*0.02, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 120, 240, 0.8)))
    layer(ctx, cam, 0.45, lambda: dunes(ctx, 1050, 2.0))
    tf = char_t(10, "longer") - (T[10] - 0.1)
    def mid():
        water_side(ctx, 1300, 3000, t)
        ship_side(ctx, 230, 1340, 760, t, HULL, seed=1, tiers=5)
        ctx.move_to(-3000, 1270); ctx.line_to(150, 1270); ctx.curve_to(220, 1275, 250, 1300, 300, 1350); ctx.line_to(300, 4000); ctx.line_to(-3000, 4000); ctx.close_path()
        fill_ink(ctx, hexc(SAND), 4)
        excavator(ctx, 120, 1300, 0.17, (lt*0.8) % 1, t)
        deck = 1340 - 0.075*760 - 5*0.026*760
        ang = -math.pi/2*sstep((lt - tf)/1.2)
        skyscraper(ctx, 845, deck, 560, ang)
    layer(ctx, cam, 1.0, mid)

def car_side(ctx, x, gy, s=1.0, t=0.0, spin=0.0):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    for wx in (-130, 130):
        ctx.save(); ctx.translate(wx, -50); ctx.rotate(spin)
        ctx.arc(0, 0, 52, 0, 6.3); fill_ink(ctx, hexc('#2c2a2e'), 5)
        ctx.arc(0, 0, 22, 0, 6.3); fill_ink(ctx, hexc('#9aa3ad'), 3)
        ctx.move_to(-22, 0); ctx.line_to(22, 0); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        ctx.restore()
    rrect(ctx, -210, -170, 420, 110, 30); fill_ink(ctx, hexc('#c94f5f'), 6)
    ctx.move_to(-120, -170); ctx.line_to(-70, -260); ctx.line_to(90, -260); ctx.line_to(150, -170); ctx.close_path(); fill_ink(ctx, hexc('#c94f5f'), 6)
    ctx.move_to(-100, -175); ctx.line_to(-62, -245); ctx.line_to(80, -245); ctx.line_to(125, -175); ctx.close_path(); fill_ink(ctx, hexc('#bfe0f2'), 4)
    ctx.restore()

def s_snowcar(ctx, t, lt):
    cam = (1.03 + lt*0.018, 0, 40)
    th = char_t(11, "wait") - (T[11] - 0.1); tp = char_t(11, "push") - (T[11] - 0.1)
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#8fb0d8', '#e6eef6', -900, 1300), cloud(ctx, 120, 280, 0.9)))
    def far():
        house(ctx, -200, 1200, 420, 520, '#b5523b', snow=1.0, seed=2); house(ctx, 300, 1200, 380, 600, '#d9cdb4', snow=1.0, seed=3)
        house(ctx, 760, 1200, 440, 480, '#8a6a4a', snow=1.0, seed=4)
        ctx.rectangle(-3000, 1200, 9000, 3000); ctx.set_source_rgb(0.95, 0.97, 1.0); ctx.fill()
    layer(ctx, cam, 0.6, far)
    def mid():
        ctx.rectangle(-3000, 1380, 9000, 3000); fill_ink(ctx, (0.96, 0.97, 1.0), 4)
        move = 40*sstep((lt - tp - 0.2)/0.9)
        car_side(ctx, 750 + move, 1640, 0.95, t, spin=move/40)
        dig = clamp((lt - 0.2)/1.6)
        for wx in (-123, 123):
            hgt = lerp(70, 18, dig) if move < 1 else 10
            ctx.save(); ctx.translate(750 + wx, 1640); ctx.scale(1, 0.55); ctx.arc(0, 0, 95, math.pi, 2*math.pi); ctx.restore()
            ctx.set_source_rgb(0.97, 0.98, 1.0); ctx.fill()
            ctx.rectangle(750 + wx - 95, 1640 - hgt, 190, hgt + 10); ctx.set_source_rgb(0.97, 0.98, 1.0); ctx.fill()
        push = lt > tp
        sw = math.sin(lt*7)
        person(ctx, 490, 1700, 500, '#3d6fa3', 'cap', 'strain' if push else 'neutral', prop=None if push else shovel_prop,
               arms=((-0.1, 1.3) if push else (-0.1, 0.5 + 0.4*sw)), lean=(0.1 if push else 0.04*sw), look=1)
        shadow(ctx, 490, 1700, 90)
        if lt > th:
            hx = lerp(-150, 210, sstep((lt - th)/0.9))
            person(ctx, hx, 1750, 500, '#4f8a5b', 'bonnet', 'strain' if push else 'smile', run=(t*12 if lt - th < 0.9 else None),
                   arms=((-0.1, 0.0) if push else None), lean=(0.05 if push else 0.1), look=1)
            shadow(ctx, hx, 1750, 90)
        if move > 1:
            burst(ctx, 750 + move - 120, 1640, lt - tp - 0.2, n=12, col=(0.97, 0.98, 1.0), r=150, seed=7)
    layer(ctx, cam, 1.0, mid)

def dredger(ctx, x, wl, t, spray=1.0):
    ctx.save(); ctx.translate(x, wl)
    ctx.move_to(-200, -70); ctx.line_to(200, -70); ctx.line_to(170, 0); ctx.line_to(-170, 0); ctx.close_path(); fill_ink(ctx, hexc('#c94a32'), 5)
    ctx.rectangle(-150, -170, 110, 100); fill_ink(ctx, hexc('#efeae0'), 4)
    ctx.rectangle(-130, -150, 70, 30); ctx.set_source_rgb(*hexc('#3b4a63')); ctx.fill()
    ctx.move_to(40, -70); ctx.line_to(80, -240); ctx.line_to(120, -70); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    ctx.move_to(-40, -110); ctx.curve_to(100, -200, 200, -190, 260, -150); ctx.set_source_rgb(*INK); ctx.set_line_width(26); ctx.stroke()
    ctx.move_to(-40, -110); ctx.curve_to(100, -200, 200, -190, 260, -150); ctx.set_source_rgb(*hexc('#5c6068')); ctx.set_line_width(16); ctx.stroke()
    ctx.restore()
    if spray > 0:
        for k in range(40):
            u = (k/40 + t*0.9) % 1
            px = x + 260 + u*900; py = wl - 150 - 520*u + 600*u*u
            ctx.arc(px, py, 10 + 8*u, 0, 6.3); ctx.set_source_rgba(0.75, 0.62, 0.42, 0.8*(1 - u*0.5)); ctx.fill()

def s_dredge(ctx, t, lt):
    cam = (1.0 + lt*0.03, 0, 40)
    tm = char_t(12, "full moon") - (T[12] - 0.1)
    rise = sstep((lt - tm + 0.4)/1.6)
    mny = lerp(720, 380, rise)
    bow_scene(ctx, cam, t, sky_night, night=True, tide=40*rise, moon=(800, mny))
    def fg():
        wl = 1660 - 50*rise
        water_side(ctx, wl, 3000, t, '#24607a')
        ctx.rectangle(-3000, wl, 9000, 3000); ctx.set_source_rgba(0.1, 0.1, 0.3, 0.3); ctx.fill()
        dredger(ctx, 360, wl + 20, t)
    layer(ctx, cam, 1.0, fg)

def s_free(ctx, t, lt):
    cam = (1.0 + lt*0.03, 0, 0)
    t0 = 0.9; t1 = 2.8
    k = sstep((lt - t0)/(t1 - t0))
    def mid():
        canal_top(ctx, 540, 520, t)
        a = lerp(0.92, 0.0, k); cx = 540; cy = lerp(960, 900, k)
        wig = 0.012*math.sin(t*30) if lt < t0 else 0
        b, s_ = ship_ends(cx, cy, a + wig, L_EG)
        ux, uy = math.sin(a), -math.cos(a)
        tugs = [(b[0] + ux*140, b[1] + uy*140, a, b), (s_[0] - ux*140, s_[1] - uy*140, a + math.pi, s_),
                (b[0] - ux*120 - uy*lerp(150, 115, k), b[1] - uy*120 + ux*lerp(150, 115, k), a - 0.6*(1 - k), (b[0] - ux*120 - uy*45, b[1] - uy*120 + ux*45)),
                (s_[0] + ux*120 + uy*lerp(150, 115, k), s_[1] + uy*120 - ux*lerp(150, 115, k), a + math.pi - 0.6*(1 - k), (s_[0] + ux*120 + uy*45, s_[1] + uy*120 - ux*45))]
        for (tx, ty, ta, anchor) in tugs:
            ctx.move_to(tx, ty); ctx.line_to(*anchor); ctx.set_source_rgb(*hexc('#f2ede2')); ctx.set_line_width(5); ctx.stroke()
        ship_top(ctx, cx, cy, a + wig, L_EG, 104, seed=1)
        for (tx, ty, ta, anchor) in tugs: tug_top(ctx, tx, ty, ta, t, 1.1)
        if lt < t0 + 0.6:
            burst(ctx, b[0], b[1], lt - t0, seed=5); burst(ctx, s_[0], s_[1], lt - t0, seed=6)
    layer(ctx, cam, 1.0, mid)

def s_lane(ctx, t, lt):
    cam = (1.0 + lt*0.025, 0, 0)
    prog = sstep(lt/2.2)
    def mid():
        canal_top(ctx, 360, 340, t, lane2=(790, 300, prog))
        k = sstep((lt - 2.2)/3.0)
        ship_top(ctx, 360, lerp(1500, 700, k), 0.0, 520, 76, seed=4)
        ship_top(ctx, 790, lerp(-500, 1250, k), math.pi, 520, 76, '#3d6fa3', seed=6)
        if prog < 0.99:
            excavator(ctx, 760, lerp(-200, 2300, prog) + 60, 0.35, (t*0.8) % 1, t)
    layer(ctx, cam, 1.0, mid)

def s_twist(ctx, t, lt):
    cam = (1.03 + lt*0.025, 0, 40)
    tm = char_t(15, "for a month") - (T[15] - 0.1)
    cyc = clamp((lt - tm)/1.4)
    night = 0.5 - 0.5*math.cos(cyc*2*math.pi*3) if 0 < cyc < 1 else 0
    def bg():
        sky(ctx, '#3e7fd2', '#cfe0f0', -900, 1300)
        if night > 0:
            ctx.rectangle(-4000, -4000, 9000, 9000); ctx.set_source_rgba(0.08, 0.09, 0.25, 0.8*night); ctx.fill()
    layer(ctx, cam, 0.2, bg)
    def far():
        ctx.move_to(-3000, 960)
        for i in range(0, 91): ctx.line_to(-3000 + i*100, 900 - 40*abs(math.sin(i*0.5)))
        ctx.line_to(6000, 4000); ctx.line_to(-3000, 4000); ctx.close_path(); fill_ink(ctx, hexc('#4f8a5b'), 4)
        for i in range(-6, 16):
            x = i*90 + 20; ctx.arc(x, 900 - 30*abs(math.sin(i*1.3)), 46, 0, 6.3); fill_ink(ctx, hexc('#3f7a4b'), 3)
    layer(ctx, cam, 0.45, far)
    def mid():
        water_side(ctx, 1000, 3000, t, '#2f6f8a')
        ship_side(ctx, 140, 1260, 820, t, HULL, seed=9, tiers=6, tilt=-0.035)
        ctx.save(); ctx.translate(560, 1265); ctx.scale(1, 0.12); ctx.arc(0, 0, 520, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#7d6a4f'), 3)
        ctx.rectangle(-3000, 1480, 9000, 3000); fill_ink(ctx, hexc('#cdb88f'), 4)
        if night > 0:
            ctx.rectangle(-3000, -3000, 9000, 9000); ctx.set_source_rgba(0.08, 0.09, 0.25, 0.45*night); ctx.fill()
        for i, (x, coat, hat) in enumerate(((300, '#41506b', 'cap'), (780, '#8a4b3a', 'glasses'))):
            face = 'shock' if lt < tm else 'bored'
            person(ctx, x, 1760, 480, coat, hat, face, look=(1 if i == 0 else -1), arms=((-2.3, 2.3) if lt < tm and i == 0 else None))
            shadow(ctx, x, 1760, 85)
        for k in range(2): seagull(ctx, 820 - 50*k + 40*math.sin(t*0.8 + k), 480 + 60*k, t + k*0.3, 0.9)
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_setting), (T[2]-0.1, s_evergiven), (T[3]-0.1, s_storm), (T[4]-0.1, s_swing),
         (T[5]-0.1, s_narrow), (T[6]-0.1, s_snap), (T[7]-0.1, s_queue), (T[8]-0.1, s_goods),
         (T[9]-0.1, s_lucky), (T[10]-0.1, s_unlucky), (T[11]-0.1, s_snowcar), (T[12]-0.1, s_dredge),
         (T[13]-0.1, s_free), (T[14]-0.1, s_lane), (T[15]-0.1, s_twist), (END, None)]

_tslam = 1.2
_tbow = T[6] - 0.1 + 1.0
_tstern = char_t(6, "The stern") + 0.6
_tfree = T[13] - 0.1 + 0.9
_tland = char_t(10, "longer") + 1.2
_tpush = char_t(11, "push") + 0.2
KICKS = [(_tslam, 20), (_tbow, 18), (_tstern, 22), (_tfree, 12), (_tland, 10), (_tpush, 9)]
RUMBLE = [(T[3]-0.1, T[4]-0.1, 2), (T[6]-0.1, T[7]-0.1, 2), (T[13]-0.1, _tfree + 2.0, 2)]
