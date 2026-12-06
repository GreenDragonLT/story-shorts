# ---------------------------------------------------------------- story: Dagen H (Sweden, 3 Sep 1967)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)

FLASH_AT = [T[1] - 0.05]
KICKS = []
RUMBLE = []

CARS = ['#c9463d', '#3f7fb8', '#e6c34a', '#5f9e6e', '#e8e2d0', '#2f3a4f', '#d9823b']
ASPH = '#5a5d66'; GRASS = '#7fae55'
RC = 540; LO = 150   # road centre and lane offset (top-down)
L_LEFT, L_RIGHT = RC - LO, RC + LO

def sky_day(ctx, y0=-700, y1=1500): sky(ctx, '#3e7fd2', '#b8d0ec', y0, y1)
def sky_mix(ctx, ph, y0=-900, y1=1500):
    """ph 0 = night, 1 = dawn pink"""
    top = mixc(hexc('#23264f'), hexc('#5a6fb0'), ph); hor = mixc(hexc('#7a5f86'), hexc('#ffb88a'), ph)
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *hor)
    ctx.set_source(g); ctx.rectangle(-4000, -4000, 9000, 9000); ctx.fill()

def stars(ctx, a=1.0):
    rnd = random.Random(4); ctx.set_source_rgba(1, 1, 0.9, 0.8*a)
    for k in range(40): ctx.arc(rnd.uniform(-300, 1400), rnd.uniform(-300, 700), rnd.uniform(2, 5), 0, 6.3); ctx.fill()

# ---------------------------------------------------------------- hero: 1960s car (top-down + side)
def car_top(ctx, x, y, ang, col, s=0.8, driver=True, steer=0.0):
    """ang 0 = heading up the screen. Left-hand drive: driver on the car's left."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    c = hexc(col)
    # shadow
    ctx.set_source_rgba(0.05, 0.05, 0.15, 0.25); rrect(ctx, -70, -140, 160, 300, 60); ctx.fill()
    # wheels peeking out
    for wx in (-80, 80):
        for wy in (-90, 95):
            ctx.save(); ctx.translate(wx*0.95, wy); ctx.rotate(steer if wy < 0 else 0)
            rrect(ctx, -12, -28, 24, 56, 8); fill_ink(ctx, hexc('#1d1d22'), 3); ctx.restore()
    # body
    ctx.move_to(-62, -150); ctx.curve_to(-20, -162, 20, -162, 62, -150)
    ctx.curve_to(82, -120, 84, 110, 74, 140); ctx.curve_to(30, 156, -30, 156, -74, 140)
    ctx.curve_to(-84, 110, -82, -120, -62, -150); ctx.close_path()
    g = cairo.LinearGradient(-80, 0, 80, 0)
    g.add_color_stop_rgb(0, *mixc(c, (1, 1, 1), 0.15)); g.add_color_stop_rgb(0.6, *c); g.add_color_stop_rgb(1, *mixc(c, (0.1, 0.1, 0.25), 0.4))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    # headlights + bumpers
    for hx in (-42, 42):
        ctx.arc(hx, -146, 13, 0, 6.3); fill_ink(ctx, hexc('#fff2b0'), 3)
        rrect(ctx, hx - 12, 144, 24, 10, 4); fill_ink(ctx, hexc('#d8443a'), 2.5)
    # windscreen (we see the driver through it)
    ctx.move_to(-58, -62); ctx.curve_to(-20, -78, 20, -78, 58, -62); ctx.line_to(52, -10); ctx.line_to(-52, -10); ctx.close_path()
    fill_ink(ctx, hexc('#a9cbe3'), 4)
    if driver:
        ctx.save(); ctx.rectangle(-58, -80, 116, 70); ctx.clip()
        ctx.arc(-28, -18, 26, 0, 6.3); fill_ink(ctx, hexc('#6b4a33'), 3.5)   # hair from above
        ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.arc(-28, -50, 20, math.pi, 2*math.pi); ctx.stroke()  # wheel
        ctx.restore()
    # roof
    rrect(ctx, -56, -10, 112, 104, 26)
    fill_ink(ctx, mixc(c, (1, 1, 1), 0.12), 4)
    ctx.move_to(-50, 94); ctx.line_to(50, 94); ctx.line_to(44, 118); ctx.line_to(-44, 118); ctx.close_path(); fill_ink(ctx, hexc('#8fb3cc'), 3.5)
    ctx.restore()

def car_side(ctx, x, gy, col, s=1.0, facing=1, roll=0.0, face='neutral', look=0.0, driver=True, crumple=0.0):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s*facing, s)
    c = hexc(col)
    ctx.set_source_rgba(0.05, 0.05, 0.15, 0.25); ctx.save(); ctx.scale(1, 0.12); ctx.arc(0, 0, 300, 0, 6.3); ctx.restore(); ctx.fill()
    # humpback body
    fx = 290 - 30*crumple
    ctx.move_to(-290, -60)
    ctx.curve_to(-300, -120, -240, -160, -170, -175)
    ctx.curve_to(-120, -300, 60, -300, 110, -190)
    ctx.curve_to(200, -185, fx, -160, fx, -100)
    ctx.line_to(fx, -40); ctx.line_to(-290, -40); ctx.close_path()
    g = cairo.LinearGradient(0, -300, 0, -40)
    g.add_color_stop_rgb(0, *mixc(c, (1, 1, 1), 0.18)); g.add_color_stop_rgb(1, *mixc(c, (0.1, 0.1, 0.25), 0.35))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    # windows
    ctx.move_to(-150, -178); ctx.curve_to(-110, -270, 40, -272, 88, -190); ctx.close_path()
    ctx.save(); ctx.clip_preserve(); ctx.set_source_rgb(*hexc('#a9cbe3')); ctx.fill()
    if driver:
        # driver head in the front seat (front = +x)
        hx, hy, hr = 20, -200, 34
        ctx.save(); ctx.translate(hx, hy)
        ctx.scale(1, 1.06); ctx.arc(0, 0, hr, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#f3e3cf'), 4, PLUM)
        ctx.set_source_rgb(*PLUM)
        lx = 10 + look*8
        for dx in (-9, 9):
            if face == 'bored':
                ctx.set_line_width(4); ctx.move_to(hx + lx + dx - 5, hy - 4); ctx.line_to(hx + lx + dx + 5, hy - 4); ctx.stroke()
            else:
                ctx.arc(hx + lx + dx, hy - 4, 5 if face != 'scared' else 6.5, 0, 6.3); ctx.fill()
        ctx.set_line_width(4)
        if face == 'smile': ctx.arc(hx + lx, hy + 8, 10, 0.2, math.pi - 0.2); ctx.stroke()
        elif face == 'scared':
            ctx.arc(hx + lx, hy + 16, 6, 0, 6.3); ctx.fill()
        else: ctx.move_to(hx + lx - 7, hy + 14); ctx.line_to(hx + lx + 7, hy + 14); ctx.stroke()
    ctx.restore()
    ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(-35, -265); ctx.line_to(-35, -178); ctx.set_line_width(7); ctx.stroke()
    # door line + handle
    ctx.set_source_rgba(0, 0, 0, 0.35); ctx.set_line_width(3)
    ctx.move_to(-40, -175); ctx.line_to(-40, -50); ctx.move_to(90, -180); ctx.line_to(90, -50); ctx.stroke()
    rrect(ctx, 40, -150, 34, 10, 4); fill_ink(ctx, hexc('#d0d4da'), 2)
    # chrome strip, bumpers, lights
    ctx.rectangle(-286, -108, 570, 10); fill_ink(ctx, hexc('#e3e6ea'), 2.5)
    rrect(ctx, fx - 14, -70, 34, 26, 8); fill_ink(ctx, hexc('#d0d4da'), 3)
    rrect(ctx, -306, -70, 34, 26, 8); fill_ink(ctx, hexc('#d0d4da'), 3)
    ctx.arc(fx - 16, -125, 16, 0, 6.3); fill_ink(ctx, hexc('#fff2b0'), 3)
    rrect(ctx, -296, -128, 16, 30, 5); fill_ink(ctx, hexc('#d8443a'), 2.5)
    # wheels
    for wx in (-180, 170):
        ctx.arc(wx, -40, 50, 0, 6.3); fill_ink(ctx, hexc('#1d1d22'), 5)
        ctx.arc(wx, -40, 24, 0, 6.3); fill_ink(ctx, hexc('#c8ccd2'), 3)
        ctx.set_source_rgb(*INK); ctx.set_line_width(4)
        for k in range(3):
            a = roll + k*2.09
            ctx.move_to(wx + 6*math.cos(a), -40 + 6*math.sin(a)); ctx.line_to(wx + 22*math.cos(a), -40 + 22*math.sin(a)); ctx.stroke()
    ctx.restore()

def truck_top(ctx, x, y, s=0.8):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.set_source_rgba(0.05, 0.05, 0.15, 0.25); rrect(ctx, -100, -300, 220, 640, 20); ctx.fill()
    rrect(ctx, -100, -320, 200, 160, 26); fill_ink(ctx, hexc('#3d6b52'), 6)
    rrect(ctx, -80, -300, 160, 50, 12); fill_ink(ctx, hexc('#a9cbe3'), 4)
    rrect(ctx, -110, -150, 220, 470, 10); fill_ink(ctx, hexc('#c9b98f'), 6)
    ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(4)
    for k in range(1, 6): ctx.move_to(-110, -150 + k*78); ctx.line_to(110, -150 + k*78); ctx.stroke()
    ctx.restore()

def bus_top(ctx, x, y, s=1.0, door_open=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.set_source_rgba(0.05, 0.05, 0.15, 0.25); rrect(ctx, -100, -390, 220, 800, 40); ctx.fill()
    rrect(ctx, -110, -400, 220, 800, 46); fill_ink(ctx, hexc('#d6a23a'), 6)
    rrect(ctx, -86, -380, 172, 60, 18); fill_ink(ctx, hexc('#a9cbe3'), 4)
    ctx.set_source_rgba(1, 1, 1, 0.35)
    for k in range(4): rrect(ctx, -40, -260 + k*160, 80, 70, 10); ctx.fill()
    # doors on the LEFT side (built for left-hand traffic)
    for dy in (-300, 150):
        ctx.rectangle(-118, dy, 16, 110); fill_ink(ctx, hexc('#c9463d'), 3)
        if door_open > 0:
            ctx.save(); ctx.translate(-118, dy); ctx.rotate(-1.2*door_open)
            ctx.rectangle(-4, 0, 8, 55); fill_ink(ctx, hexc('#c9463d'), 3); ctx.restore()
    ctx.restore()

def bus_side(ctx, x, gy, s=1.0, facing=1):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s*facing, s)
    rrect(ctx, -380, -340, 760, 300, 40); fill_ink(ctx, hexc('#d6a23a'), 6)
    ctx.rectangle(-380, -110, 760, 16); fill_ink(ctx, hexc('#9b2f2a'), 3)
    for k in range(6):
        rrect(ctx, -350 + k*115, -310, 95, 100, 12); fill_ink(ctx, hexc('#a9cbe3'), 4)
    for wx in (-240, 250):
        ctx.arc(wx, -40, 52, 0, 6.3); fill_ink(ctx, hexc('#1d1d22'), 5); ctx.arc(wx, -40, 22, 0, 6.3); fill_ink(ctx, hexc('#c8ccd2'), 3)
    ctx.restore()

def person_top(ctx, x, y, col, hair='#6b4a33', ang=0.0, s=1.0, arms=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.set_source_rgba(0.05, 0.05, 0.15, 0.22); ctx.arc(8, 8, 46, 0, 6.3); ctx.fill()
    if arms:
        ctx.set_source_rgb(*PLUM); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for sd in (-1, 1): ctx.move_to(sd*40, 0); ctx.line_to(sd*(50 + 20*arms), -40*arms); ctx.stroke()
    ctx.save(); ctx.scale(1, 0.55); ctx.arc(0, 0, 48, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc(col), 4, PLUM)
    ctx.arc(0, -2, 24, 0, 6.3); fill_ink(ctx, hexc(hair), 3.5, PLUM)
    ctx.restore()

def h_logo(ctx, x, y, r):
    ctx.arc(x, y, r, 0, 6.3); fill_ink(ctx, hexc('#2a5aa8'), max(3, r*0.07))
    ctx.set_source_rgb(*hexc('#f2c230'))
    w = r*0.18
    ctx.rectangle(x - r*0.42, y - r*0.5, w, r); ctx.rectangle(x + r*0.42 - w, y - r*0.5, w, r)
    ctx.rectangle(x - r*0.42, y - w/2, r*0.84, w); ctx.fill()
    # small arrow sweeping across (the change of sides)
    ctx.set_line_width(r*0.08); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.arc(x, y + r*0.05, r*0.72, 0.5, 1.6); ctx.stroke()

def road_top(ctx, t, center_dash=True, scroll=0.0, ground=GRASS, roofs=True):
    ctx.rectangle(-3000, -3000, 7000, 8000); ctx.set_source_rgb(*hexc(ground)); ctx.fill()
    # sidewalks
    for sx in (RC - 300 - 90, RC + 300):
        ctx.rectangle(sx, -3000, 90, 8000); fill_ink(ctx, hexc('#c4bcae'), 4)
    ctx.rectangle(RC - 300, -3000, 600, 8000); fill_ink(ctx, hexc(ASPH), 4)
    ctx.set_source_rgb(0.95, 0.95, 0.92)
    for sx in (RC - 285, RC + 275): ctx.rectangle(sx, -3000, 10, 8000); ctx.fill()
    if center_dash:
        for k in range(-30, 40):
            yy = k*140 + (scroll % 140)
            ctx.rectangle(RC - 7, yy, 14, 80); ctx.fill()
    if roofs:
        rnd = random.Random(8)
        cols = ['#b5523b', '#8a4b3a', '#c98a4a', '#9a6a4a']
        for side in (-1, 1):
            for k in range(-6, 12):
                yy = k*330 + rnd.uniform(-20, 20)
                xx = RC - 420 - 260 if side < 0 else RC + 420
                rrect(ctx, xx, yy, 260, 280, 6); fill_ink(ctx, hexc(cols[(k + side) % 4]), 4)
                ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(4); ctx.move_to(xx + 130, yy + 10); ctx.line_to(xx + 130, yy + 270); ctx.stroke()
                ctx.set_source_rgb(0.95, 0.95, 0.92)
        # trees
        for k in range(-4, 10):
            for tx in (RC - 345, RC + 345):
                ty = k*400 + 150
                ctx.arc(tx, ty, 55, 0, 6.3); fill_ink(ctx, hexc('#4f7f3a'), 4)
                ctx.arc(tx - 14, ty - 14, 20, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.18); ctx.fill()

def stockholm_row(ctx, gy, x0=-400, n=8, lit=False, seed=0):
    cols = ['#d9a441', '#c86a43', '#e2c99a', '#b5523b', '#d8b45f', '#a95c3e', '#e5d3a8', '#c9874a']
    rnd = random.Random(seed); x = x0
    for k in range(n):
        w = rnd.choice([250, 280, 300]); h = rnd.choice([620, 700, 780, 860])
        house(ctx, x, gy, w, h, cols[(k + seed) % len(cols)], lit=lit, seed=seed*10 + k)
        # stepped gable on some
        if k % 3 == 1:
            for j in range(3):
                ctx.rectangle(x + 30 + j*35, gy - h - 22 - (j + 1)*40, w - 60 - j*70, 42); fill_ink(ctx, hexc(cols[(k + seed) % len(cols)]), 4)
        x += w

def street_side(ctx, gy):
    ctx.rectangle(-3000, gy, 9000, 3000); fill_ink(ctx, hexc('#6a6c74'), 5)
    ctx.rectangle(-3000, gy, 9000, 40); fill_ink(ctx, hexc('#b3ab9d'), 4)
    ctx.set_source_rgba(1, 1, 1, 0.7)
    for k in range(-20, 30): ctx.rectangle(k*200, gy + 200, 110, 14); ctx.fill()

def street_clock(ctx, x, gy, minute, hour=4.0, ht=680):
    ctx.rectangle(x - 12, gy - ht + 100, 24, ht - 100); fill_ink(ctx, hexc('#2c3a35'), 4)
    cy = gy - ht
    ctx.arc(x, cy, 110, 0, 6.3); fill_ink(ctx, hexc('#2c3a35'), 6)
    ctx.arc(x, cy, 90, 0, 6.3); fill_ink(ctx, hexc('#f6f0dc'), 4)
    ctx.set_source_rgb(*INK)
    for k in range(12):
        a = k*math.pi/6; ctx.arc(x + 74*math.sin(a), cy - 74*math.cos(a), 5, 0, 6.3); ctx.fill()
    ha = (hour + minute/60)/12*2*math.pi; ma = minute/60*2*math.pi
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_width(12); ctx.move_to(x, cy); ctx.line_to(x + 45*math.sin(ha), cy - 45*math.cos(ha)); ctx.stroke()
    ctx.set_line_width(8); ctx.move_to(x, cy); ctx.line_to(x + 70*math.sin(ma), cy - 70*math.cos(ma)); ctx.stroke()
    ctx.arc(x, cy, 9, 0, 6.3); ctx.fill()

def keep_right_sign(ctx, x, gy, covered=0.0, ht=520, r=80):
    ctx.rectangle(x - 9, gy - ht, 18, ht); fill_ink(ctx, hexc('#9aa3ad'), 3.5)
    cy = gy - ht - r + 10
    ctx.arc(x, cy, r, 0, 6.3); fill_ink(ctx, hexc('#2a5aa8'), 5)
    ctx.arc(x, cy, r - 10, 0, 6.3); ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(5); ctx.stroke()
    # arrow pointing down-right (keep right)
    ctx.save(); ctx.translate(x, cy); ctx.rotate(math.pi/4)
    ctx.set_source_rgb(1, 1, 1)
    ctx.rectangle(-r*0.12, -r*0.5, r*0.24, r*0.6); ctx.fill()
    ctx.move_to(-r*0.35, r*0.05); ctx.line_to(r*0.35, r*0.05); ctx.line_to(0, r*0.5); ctx.close_path(); ctx.fill()
    ctx.restore()
    if covered > 0:
        # black plastic bag pulled down over it
        hb = (2*r + 40)*covered
        ctx.move_to(x - r - 14, cy - r - 14); ctx.curve_to(x - r - 6, cy - r - 30, x + r + 6, cy - r - 30, x + r + 14, cy - r - 14)
        ctx.line_to(x + r + 18, cy - r - 14 + hb); ctx.line_to(x - r - 18, cy - r - 14 + hb); ctx.close_path()
        fill_ink(ctx, hexc('#1c1b22'), 4)
        ctx.set_source_rgba(1, 1, 1, 0.18); ctx.set_line_width(6)
        ctx.move_to(x - r*0.5, cy - r); ctx.curve_to(x - r*0.6, cy - r + hb*0.4, x - r*0.4, cy - r + hb*0.6, x - r*0.5, cy - r + hb*0.9); ctx.stroke()

def flag(ctx, x, gy, base, cross, t, ht=700, border=None):
    ctx.rectangle(x - 8, gy - ht, 16, ht); fill_ink(ctx, hexc('#d9d9d9'), 3.5)
    fw, fh = 300, 190; fy = gy - ht + 10
    def wave(u): return 10*math.sin(u*5 - t*5)*u
    ctx.save()
    ctx.move_to(x + 8, fy + wave(0))
    for k in range(1, 11): u = k/10; ctx.line_to(x + 8 + fw*u, fy + wave(u))
    for k in range(10, -1, -1): u = k/10; ctx.line_to(x + 8 + fw*u, fy + fh + wave(u))
    ctx.close_path(); ctx.clip_preserve()
    ctx.set_source_rgb(*hexc(base)); ctx.fill()
    def band(c, w):
        ctx.set_source_rgb(*hexc(c))
        ctx.rectangle(x + 8 + fw*0.3 - w/2, fy - 40, w, fh + 80); ctx.fill()
        ctx.rectangle(x, fy + fh/2 - w/2 - 5, fw + 40, w + 10); ctx.fill()
    if border: band(border, 56)
    band(cross, 32)
    ctx.restore()
    ctx.move_to(x + 8, fy + wave(0))
    for k in range(1, 11): u = k/10; ctx.line_to(x + 8 + fw*u, fy + wave(u))
    for k in range(10, -1, -1): u = k/10; ctx.line_to(x + 8 + fw*u, fy + fh + wave(u))
    ctx.close_path(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()

# ---------------------------------------------------------------- shots
SLOTS = [(-1, 160), (1, 460), (-1, 760), (1, 1060), (-1, 1360), (1, 1660), (-1, 1960)]   # (direction, y)

def traffic_swap(ctx, u, t, s=0.72, wobble=True):
    """u: 0 = everyone on the left (old), 1 = everyone on the right (new)"""
    for k, (d, y) in enumerate(SLOTS):
        # d = -1 heading up, +1 heading down
        old = L_LEFT if d < 0 else L_RIGHT; new = L_RIGHT if d < 0 else L_LEFT
        uu = clamp(u*1.15 - (k % 3)*0.05)
        e = sstep(uu)
        x = lerp(old, new, e)
        slope = (new - old)*(e*(1 - e))*4/300   # steering angle while crossing
        ang = (0 if d < 0 else math.pi) + (math.atan(slope) if d < 0 else -math.atan(slope))
        by = (2*math.sin(t*3 + k) if wobble else 0)
        car_top(ctx, x, y + by, ang, CARS[k % len(CARS)], s)

def s_hook(ctx, t, lt):
    cam = (1.02 + lt*0.035, 0, 0)
    u = sstep((lt - 2.2)/2.0)
    def mid():
        road_top(ctx, t)
        traffic_swap(ctx, u, t)
    layer(ctx, cam, 1.0, mid)

def s_border(ctx, t, lt):
    tz = char_t(1, "most Swedish") - T[1] + 0.05
    k = sstep((lt - tz)/1.3)
    tgt_y = 1450 - 30*lt
    cam = (lerp(1.0 + lt*0.02, 2.3, k), lerp(0, L_LEFT - 540, k), lerp(0, tgt_y - 960 - 40, k))
    def mid():
        road_top(ctx, t)
        # border line across the road with booth + flags
        by = 900
        ctx.rectangle(-3000, by - 10, 7000, 20); ctx.set_source_rgb(*hexc('#f2c230')); ctx.fill()
        ctx.set_source_rgb(*INK)
        for kx in range(-30, 60): ctx.rectangle(kx*40, by - 10, 20, 20); ctx.fill()
        # lanes swap at the border: arrows painted on the road
        for x, yy, a in ((L_LEFT, 1250, 0), (L_RIGHT, 560, 0), (L_RIGHT, 1250, math.pi), (L_LEFT, 560, math.pi)):
            ctx.save(); ctx.translate(x, yy); ctx.rotate(a); ctx.set_source_rgba(1, 1, 1, 0.8)
            ctx.rectangle(-10, -10, 20, 80); ctx.fill(); ctx.move_to(-30, -10); ctx.line_to(30, -10); ctx.line_to(0, -55); ctx.close_path(); ctx.fill(); ctx.restore()
        # flags lying flat (seen from above): Norway above, Sweden below
        def flat_flag(x, y, base, cross, border=None):
            ctx.save(); ctx.rectangle(x, y, 200, 130); ctx.clip_preserve(); ctx.set_source_rgb(*hexc(base)); ctx.fill()
            if border:
                ctx.set_source_rgb(*hexc(border)); ctx.rectangle(x + 55, y, 40, 130); ctx.fill(); ctx.rectangle(x, y + 45, 200, 40); ctx.fill()
            ctx.set_source_rgb(*hexc(cross)); ctx.rectangle(x + 62, y, 26, 130); ctx.fill(); ctx.rectangle(x, y + 52, 200, 26); ctx.fill()
            ctx.restore(); ctx.rectangle(x, y, 200, 130); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        flat_flag(30, 700, '#c8323a', '#1f3c88', '#ffffff')
        flat_flag(850, 1000, '#2a6fb8', '#f2c230')
        # Norway (top): right-hand traffic
        car_top(ctx, L_RIGHT, 520 - 40*lt, 0, CARS[1], 0.72)
        car_top(ctx, L_LEFT, 150 + 40*lt, math.pi, CARS[2], 0.72)
        # Sweden (bottom): left-hand traffic, driver sits at the kerb
        car_top(ctx, L_LEFT, tgt_y, 0, CARS[0], 0.72)
        car_top(ctx, L_RIGHT, 1150 + 35*lt, math.pi, CARS[3], 0.72)
        car_top(ctx, L_LEFT, 1820 - 30*lt, 0, CARS[4], 0.72)
        # highlight ring on the driver while zoomed
        if k > 0.6:
            a = clamp((k - 0.6)*3)*(0.6 + 0.4*math.sin(t*8))
            ctx.set_source_rgba(1, 0.85, 0.2, a); ctx.set_line_width(5)
            ctx.arc(L_LEFT - 0.72*28, tgt_y - 0.72*18, 30, 0, 6.3); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_overtake(ctx, t, lt):
    cam = (1.05 + lt*0.03, 0, 0)
    tp = 1.3; tb = 2.6
    poke = sstep((lt - tp)/0.5) - sstep((lt - tb)/0.35)
    cy_car = 1250
    def mid():
        road_top(ctx, t, scroll=lt*200)
        x = L_LEFT + 95*poke
        # sight cone from the driver's head, blocked by the truck
        hx = x - 0.72*28; hy = cy_car - 0.72*18
        ctx.move_to(hx, hy); ctx.line_to(hx - 120 + 260*poke, 200); ctx.line_to(hx + 120 + 260*poke, 200); ctx.close_path()
        ctx.set_source_rgba(1, 0.95, 0.5, 0.28); ctx.fill()
        truck_top(ctx, L_LEFT, 720, 0.8)
        car_top(ctx, x, cy_car, 0.25*(sstep((lt - tp)/0.5) - sstep((lt - tb)/0.35))*(1 if lt < tb else -1), CARS[0], 0.72)
        # oncoming car flashing past in the other lane
        oy = lerp(-400, 2400, clamp((lt - 2.1)/1.2))
        if 2.0 < lt < 3.4:
            car_top(ctx, L_RIGHT + 20, oy, math.pi, CARS[1], 0.72)
            ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(6)
            for j in range(3): ctx.move_to(L_RIGHT - 40 + j*40, oy - 200); ctx.line_to(L_RIGHT - 40 + j*40, oy - 420); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_vote(ctx, t, lt):
    tg = char_t(3, "The government") - T[3]
    k = sstep((lt - tg + 0.2)/0.5)
    cam = (lerp(1.05 + lt*0.03, 1.12, k), 0, lerp(0, 260, k))
    def mid():
        ctx.set_source_rgb(*hexc('#e8d7b4')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        ctx.set_source_rgba(*hexc('#c7b28a'), 0.6)
        for i in range(-10, 30): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()
        ctx.rectangle(-1000, 1500, 3000, 1500); fill_ink(ctx, hexc('#8a5a36'))
        # pie chart on an easel: 83 % red "no"
        ctx.set_source_rgb(*INK); ctx.set_line_width(12)
        for d in (-150, 150): ctx.move_to(540, 560); ctx.line_to(540 + d, 1100); ctx.stroke()
        rrect(ctx, 290, 160, 500, 460, 20); fill_ink(ctx, hexc('#f7f2e6'), 6)
        g = sstep(lt/1.2)
        cx, cy, r = 540, 390, 170
        ctx.move_to(cx, cy); ctx.arc(cx, cy, r, -math.pi/2, -math.pi/2 + 2*math.pi*0.83*g); ctx.close_path(); fill_ink(ctx, hexc('#c9463d'), 5)
        if g > 0.99:
            ctx.move_to(cx, cy); ctx.arc(cx, cy, r, -math.pi/2 + 2*math.pi*0.83, 1.5*math.pi); ctx.close_path(); fill_ink(ctx, hexc('#5f9e6e'), 5)
        # voters shaking heads
        cols = ['#41506b', '#7a4a6b', '#3d6b52', '#a65b3c', '#5c7fa3']
        hats = ['cap', None, 'glasses', 'bowler', None]
        for i in range(4):
            person(ctx, 150 + i*260, 1640, 470, cols[i], hats[i], 'stern', look=math.sin(t*7 + i)*1.0, arms=(0.22, -0.22))
        # desk with the official
        ctx.rectangle(150, 1560, 780, 60); fill_ink(ctx, hexc('#6b4a33'), 5)
        ctx.rectangle(400, 1470, 280, 90); fill_ink(ctx, hexc('#f7f2e6'), 4)   # the decision paper
        if lt > tg + 0.5:
            sy = lerp(1200, 1420, sstep((lt - tg - 0.5)/0.18))
            ctx.rectangle(520, sy - 160, 40, 140); fill_ink(ctx, hexc('#6b4a33'), 4)
            rrect(ctx, 480, sy - 30, 120, 50, 8); fill_ink(ctx, hexc('#3a3a42'), 4)
            if lt > tg + 0.68:
                ctx.save(); ctx.translate(540, 1515); ctx.scale(0.9, 0.5); h_logo(ctx, 0, 0, 50); ctx.restore()
    layer(ctx, cam, 1.0, mid)

def boxers(ctx, x, y, s=1.0, sway=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(sway); ctx.scale(s, s)
    ctx.move_to(-110, 0); ctx.line_to(110, 0); ctx.line_to(130, 200); ctx.line_to(20, 210); ctx.line_to(0, 90)
    ctx.line_to(-20, 210); ctx.line_to(-130, 200); ctx.close_path(); fill_ink(ctx, hexc('#f4f1ea'), 5)
    ctx.rectangle(-112, 0, 224, 26); fill_ink(ctx, hexc('#2a5aa8'), 4)
    h_logo(ctx, -60, 110, 34)
    ctx.restore()

def milk(ctx, x, gy, s=1.0):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    ctx.move_to(-90, 0); ctx.line_to(-90, -300); ctx.line_to(0, -380); ctx.line_to(90, -300); ctx.line_to(90, 0); ctx.close_path(); fill_ink(ctx, hexc('#f7f7f2'), 6)
    ctx.move_to(-90, -300); ctx.line_to(90, -300); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(-90, -120, 180, 120); ctx.set_source_rgb(*hexc('#3f7fb8')); ctx.fill()
    ctx.move_to(-90, 0); ctx.line_to(-90, -120); ctx.line_to(90, -120); ctx.line_to(90, 0); ctx.set_source_rgb(*INK); ctx.stroke()
    h_logo(ctx, 0, -210, 62)
    ctx.restore()

def s_prep(ctx, t, lt):
    tu = char_t(4, "underwear") - T[4] - 0.4
    k = sstep((lt - tu)/0.8)
    cam = (1.2 + lt*0.03, lerp(-250, 250, k), 200)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 100, 300, 1.2), cloud(ctx, 800, 220, 1.0)))
    layer(ctx, cam, 0.45, lambda: stockholm_row(ctx, 1250, -900, 12, seed=2))
    def mid():
        ctx.rectangle(-3000, 1250, 9000, 3000); fill_ink(ctx, hexc(GRASS), 5)
        # kitchen table on the lawn (left), milk carton
        ctx.rectangle(-100, 1500, 600, 40); fill_ink(ctx, hexc('#a0703e'), 5)
        for x in (-60, 440): ctx.rectangle(x, 1540, 30, 260); fill_ink(ctx, hexc('#7a4a2c'), 4)
        milk(ctx, 200, 1500, 0.9)
        rrect(ctx, 360, 1380, 70, 120, 10); fill_ink(ctx, hexc('#e9f2f7'), 4)
        # clothesline (right)
        ctx.rectangle(560, 900, 22, 900); fill_ink(ctx, hexc('#7a4a2c'), 4)
        ctx.rectangle(1400, 900, 22, 900); fill_ink(ctx, hexc('#7a4a2c'), 4)
        ctx.move_to(571, 920); ctx.curve_to(800, 990, 1180, 990, 1411, 920); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        boxers(ctx, 800, 968, 1.1, 0.05*math.sin(t*2.5))
        boxers(ctx, 1150, 970, 1.0, 0.05*math.sin(t*2.5 + 1))
        person(ctx, 540, 1860, 600, '#c9665a', 'bonnet', 'smile' if lt > tu + 0.5 else 'neutral', look=1)
    layer(ctx, cam, 1.0, mid)

def s_signs(ctx, t, lt):
    cam = (1.05 + lt*0.035, 0, 120)
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#ffb86b', '#f6d9a8', -600, 1400)))
    layer(ctx, cam, 0.45, lambda: stockholm_row(ctx, 1250, -800, 12, seed=5))
    def mid():
        street_side(ctx, 1250)
        # row of covered signs fading into the distance
        for i, x in enumerate((-60, 160, 380)):
            keep_right_sign(ctx, x, 1290, 1.0, 460 - i*20, 70)
        cov = sstep((lt - 1.2)/1.5)
        keep_right_sign(ctx, 640, 1300, cov, 60, 90)
        def bag(ctx2, ex, ey, hh):
            if cov < 0.95:
                ctx2.arc(ex + 10, ey - 10, 26, 0, 6.3); fill_ink(ctx2, hexc('#1c1b22'), 3)
        person(ctx, 800, 1560, 560, '#e07a2e', 'cap', 'strain' if cov < 1 else 'smile',
               arms=(0.2, lerp(-1.9, -0.3, sstep((lt - 2.8)/0.6))), look=-1, prop=bag)
        # a stack of new signs on a cart
        rrect(ctx, 40, 1560, 340, 110, 10); fill_ink(ctx, hexc('#7a8792'), 5)
        for j in range(4): ctx.arc(110 + j*70, 1540 - (j % 2)*10, 55, 0, 6.3); fill_ink(ctx, hexc('#2a5aa8'), 4)
        for wx in (90, 330): ctx.arc(wx, 1690, 30, 0, 6.3); fill_ink(ctx, hexc('#1d1d22'), 4)
    layer(ctx, cam, 1.0, mid)

def s_stop(ctx, t, lt):
    cam = (1.04 + lt*0.035, 0, 60)
    ts_ = 2.6   # cars fully stopped
    def pos(x0, v):
        # decelerate smoothly to a stop at ts_
        u = clamp(lt/ts_); return x0 + v*ts_*(u - u*u/2)
    layer(ctx, cam, 0.2, lambda: (sky_mix(ctx, 0.15), stars(ctx)))
    layer(ctx, cam, 0.45, lambda: stockholm_row(ctx, 1150, -800, 12, lit=True, seed=7))
    def mid():
        street_side(ctx, 1150)
        street_clock(ctx, 740, 1170, 50 - 2*clamp(1 - lt/2), 4)
        x1 = pos(-120, 420); x2 = pos(-650, 420)
        car_side(ctx, x1, 1400, CARS[2], 0.9, 1, roll=(x1/45), face='bored')
        x3 = 1220 - (pos(0, 400))
        car_side(ctx, x3, 1620, CARS[5], 0.85, -1, roll=(-x3/45), face='neutral', look=1)
        # street lamps glow
        for lx in (100, 600):
            ctx.rectangle(lx - 8, 600, 16, 550); fill_ink(ctx, hexc('#2c3a35'), 3)
            g = cairo.RadialGradient(lx, 600, 10, lx, 600, 200); g.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.5); g.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
            ctx.set_source(g); ctx.arc(lx, 600, 200, 0, 6.3); ctx.fill()
            ctx.arc(lx, 600, 22, 0, 6.3); fill_ink(ctx, hexc('#ffe2a1'), 3)
    layer(ctx, cam, 1.0, mid)

def s_creep(ctx, t, lt):
    cam = (1.04 + lt*0.04, 0, 0)
    u = sstep((lt - 0.4)/2.4)
    def mid():
        road_top(ctx, t)
        # dawn tint
        traffic_swap(ctx, u, t, wobble=False)
        ctx.set_source_rgba(0.35, 0.3, 0.55, 0.28); ctx.rectangle(-3000, -3000, 7000, 8000); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_go(ctx, t, lt):
    cam = (1.05 + lt*0.035, 0, 80)
    layer(ctx, cam, 0.2, lambda: sky_mix(ctx, 0.85))
    layer(ctx, cam, 0.45, lambda: stockholm_row(ctx, 1150, -800, 12, seed=3))
    def mid():
        street_side(ctx, 1150)
        street_clock(ctx, 430, 1170, 0, 5)
        # cars driving on the right: far lane goes left, near lane goes right
        for k in range(3):
            x = ((lt*380 + k*620) % 1900) - 450
            car_side(ctx, x, 1600, CARS[(k + 2) % 7], 0.85, 1, roll=x/42, face='smile')
        for k in range(2):
            x = 1500 - ((lt*300 + k*800) % 1900)
            car_side(ctx, x, 1370, CARS[(k + 5) % 7], 0.75, -1, roll=-x/40, face='smile')
        # cheering crowd on the near sidewalk
        ctx.rectangle(-3000, 1700, 9000, 1000); fill_ink(ctx, hexc('#b3ab9d'), 4)
        cols = ['#41506b', '#7a4a6b', '#3d6b52', '#a65b3c', '#5c7fa3', '#c9665a']
        hats = ['cap', 'bonnet', None, 'bowler', 'glasses', 'bonnet']
        for i in range(4):
            hop = abs(math.sin(t*5 + i))*25
            wav = 0.25*math.sin(t*9 + i)
            person(ctx, 220 + i*215, 2050 - hop, 520, cols[i], hats[i], 'smile', arms=(-2.7 + wav, 2.7 - wav))
    layer(ctx, cam, 1.0, mid)

def s_lucky(ctx, t, lt):
    cam = (1.15 + lt*0.04, 0, 120)
    tb = 0.9
    layer(ctx, cam, 0.2, lambda: sky_day(ctx))
    layer(ctx, cam, 0.45, lambda: stockholm_row(ctx, 1150, -800, 12, seed=4))
    def mid():
        street_side(ctx, 1150)
        bump = clamp((lt - tb)/0.12)
        back = 25*math.sin(clamp((lt - tb)/0.35)*math.pi) if lt > tb else 0
        x1 = lerp(-250, 323, sstep(lt/tb)) - back
        car_side(ctx, 740 + back*0.4, 1500, CARS[3], 0.7, 1, face='scared' if tb < lt < tb + 0.7 else 'smile', look=-1)
        car_side(ctx, x1, 1500, CARS[0], 0.7, 1, roll=x1/40, face='scared' if tb < lt < tb + 0.7 else 'smile')
        if tb < lt < tb + 0.5:
            a = 1 - (lt - tb)/0.5
            ctx.set_source_rgba(1, 0.9, 0.3, a); ctx.set_line_width(8)
            for j in range(6):
                ang = j*1.05; ctx.move_to(526 + 40*math.cos(ang), 1450 + 40*math.sin(ang)); ctx.line_to(526 + 90*math.cos(ang), 1450 + 90*math.sin(ang)); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_bus(ctx, t, lt):
    cam = (1.05 + lt*0.03, 0, 0)
    tdo = 0.9
    def mid():
        road_top(ctx, t, roofs=True)
        bus_top(ctx, L_RIGHT, 980, 1.0, sstep((lt - tdo)/0.4))
        # passengers waiting on the right sidewalk, looking for a door
        for i, y in enumerate((700, 900, 1100, 1300)):
            person_top(ctx, RC + 345, y, ['#41506b', '#7a4a6b', '#a65b3c', '#5c7fa3'][i], ang=-math.pi/2 + 0.4*math.sin(t*3 + i), s=0.9)
        # a passenger stepping out on the traffic side, then jumping back
        st = sstep((lt - tdo - 0.3)/0.5)
        jump = sstep((lt - 2.0)/0.25)
        px = L_RIGHT - 130 - 80*st + 70*jump
        if lt > tdo + 0.2:
            person_top(ctx, px, 1180, '#3d6b52', ang=math.pi/2, s=0.9, arms=jump)
        # car speeding by in the left lane
        cy = lerp(-500, 2500, clamp((lt - 1.4)/1.0))
        car_top(ctx, L_LEFT - 20, cy, math.pi, CARS[4], 0.72)
    layer(ctx, cam, 1.0, mid)

def stairs(ctx, x0, y0, n, sw, sh, d=1):
    """steps going down to the right (d=1) or left (d=-1) from (x0, y0)."""
    pts = [(x0, y0)]
    for i in range(n):
        x = x0 + d*i*sw; y = y0 + i*sh
        pts += [(x + d*sw, y), (x + d*sw, y + sh)]
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.line_to(x0 + d*n*sw, 4000); ctx.line_to(x0 - d*600, 4000); ctx.line_to(x0 - d*600, y0); ctx.close_path()
    fill_ink(ctx, hexc('#a0703e'), 5)
    ctx.set_source_rgba(0, 0, 0, 0.15)
    for i in range(n): ctx.rectangle(x0 + d*i*sw + (0 if d > 0 else -sw), y0 + i*sh, sw, 12); ctx.fill()

def step_y(x, x0, y0, sw, sh, n, d=1):
    i = int(clamp((x - x0)*d/sw, 0, n - 0.001)); return y0 + i*sh

def wallpaper(ctx):
    ctx.set_source_rgb(*hexc('#e8d7b4')); ctx.rectangle(-2000, -2000, 5000, 6000); ctx.fill()
    ctx.set_source_rgba(*hexc('#c7b28a'), 0.6)
    for i in range(-10, 30): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()

def s_stairs(ctx, t, lt):
    cam = (1.05 + lt*0.035, 0, 0)
    tt_ = char_t(11, "that's when") - T[11]
    x0, y0, sw, sh, n = 110, 900, 120, 95, 9
    def mid():
        wallpaper(ctx)
        # framed picture
        rrect(ctx, 660, 380, 300, 220, 8); fill_ink(ctx, hexc('#6b4a33'), 6)
        ctx.rectangle(685, 405, 250, 170); ctx.set_source_rgb(*hexc('#9fc0d8')); ctx.fill()
        ctx.move_to(685, 575); ctx.line_to(780, 470); ctx.line_to(860, 540); ctx.line_to(935, 480); ctx.line_to(935, 575); ctx.close_path(); ctx.set_source_rgb(*hexc('#6f8f6a')); ctx.fill()
        stairs(ctx, x0, y0, n, sw, sh, 1)
        # rail
        ctx.set_source_rgb(*hexc('#6b4a33')); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(x0 + 20, y0 - 330); ctx.line_to(x0 + n*sw - 40, y0 + n*sh - 330); ctx.stroke()
        for i in range(0, n, 2):
            ctx.set_line_width(8); ctx.move_to(x0 + i*sw + 60, y0 + i*sh); ctx.line_to(x0 + i*sw + 60, y0 + i*sh - 330 + 30); ctx.stroke()
        # walker, bored, then trips
        trip = sstep((lt - tt_)/0.3)
        px = x0 + 80 + min(lt, tt_)*140 + trip*50
        gy = step_y(px, x0, y0, sw, sh, n)
        person(ctx, px, gy, 520, '#5c7fa3', 'cap', 'scared' if trip > 0.2 else 'bored',
               run=None if trip > 0.2 else lt*6, lean=0.45*trip, arms=(-2.4*trip - 0.1, 2.4*trip + 0.1) if trip > 0.2 else None)
    layer(ctx, cam, 1.0, mid)

def s_flip(ctx, t, lt):
    tn = char_t(12, "Nervous") - T[12] - 0.15
    if lt < tn:
        cam = (1.05 + lt*0.035, 0, 0)
        x0, y0, sw, sh, n = 960, 900, 120, 95, 9
        def mid():
            wallpaper(ctx)
            stairs(ctx, x0, y0, n, sw, sh, -1)
            ctx.set_source_rgb(*hexc('#6b4a33')); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(x0 - 20, y0 - 330); ctx.line_to(x0 - n*sw + 40, y0 + n*sh - 330); ctx.stroke()
            for i in range(0, n, 2):
                ctx.set_line_width(8); ctx.move_to(x0 - i*sw - 60, y0 + i*sh); ctx.line_to(x0 - i*sw - 60, y0 + i*sh - 300); ctx.stroke()
            # careful steps: move only during half the time
            prog = (lt*0.5 + 0.25*math.sin(lt*math.pi*1.2)/math.pi)
            px = x0 - 70 - prog*200
            gy = step_y(px, x0, y0, sw, sh, n, -1)
            hh = 520/3.5
            # reach the rail with the left (front) arm
            person(ctx, px, gy, 520, '#5c7fa3', 'cap', 'strain', arms=(2.0, 0.3), look=-1, lean=-0.05)
        layer(ctx, cam, 1.0, mid)
    else:
        u = lt - tn
        cam = (1.3 + u*0.04, 0, 150)
        layer(ctx, cam, 0.2, lambda: sky_day(ctx))
        layer(ctx, cam, 0.45, lambda: stockholm_row(ctx, 1150, -800, 12, seed=9))
        def mid2():
            street_side(ctx, 1150)
            x = 460 + u*60
            car_side(ctx, x, 1450, CARS[0], 0.85, 1, roll=x/40, face='scared', look=math.sin(u*5)*1.5)
            keep_right_sign(ctx, 880, 1280, 0.0, 420, 70)
        layer(ctx, cam, 1.0, mid2)

def s_graph(ctx, t, lt):
    cam = (1.05 + lt*0.035, 0, 0)
    tb = char_t(13, "Then everyone") - T[13]
    def curve(u):
        # accident rate: high, plunge after the switch, then slowly back
        if u < 0.25: return 0.8 + 0.03*math.sin(u*40)
        if u < 0.35: return lerp(0.8, 0.3, sstep((u - 0.25)/0.1))
        return lerp(0.3, 0.78, sstep((u - 0.45)/0.5)) + 0.02*math.sin(u*40)
    def mid():
        wallpaper(ctx)
        rrect(ctx, 90, 300, 900, 760, 20); fill_ink(ctx, hexc('#2f4a3f'), 8)
        ctx.set_source_rgba(1, 1, 1, 0.85); ctx.set_line_width(6)
        ctx.move_to(170, 360); ctx.line_to(170, 990); ctx.line_to(940, 990); ctx.stroke()
        # the day of the switch: a dashed yellow marker
        ctx.set_source_rgba(*hexc('#f2c230'), 0.9); ctx.set_dash([18, 14]); ctx.move_to(170 + 770*0.27, 380); ctx.line_to(170 + 770*0.27, 990); ctx.stroke(); ctx.set_dash([])
        umax = clamp(lt/(tb + 0.3))*0.42 + clamp((lt - tb - 0.3)/1.6)*0.58
        ctx.set_source_rgb(*hexc('#ff7a6a')); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        n = 80
        for i in range(int(n*umax) + 1):
            u = i/n; x = 170 + 770*u; y = 990 - 600*curve(u)
            (ctx.move_to if i == 0 else ctx.line_to)(x, y)
        ctx.stroke()
        u = umax; ctx.arc(170 + 770*u, 990 - 600*curve(u), 14, 0, 6.3); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.rectangle(-1000, 1600, 3000, 1500); fill_ink(ctx, hexc('#8a5a36'))
        def pointer(ctx2, ex, ey, hh):
            ctx2.move_to(ex, ey); ctx2.line_to(ex - 160, ey - 260); ctx2.set_source_rgb(*hexc('#6b4a33')); ctx2.set_line_width(9); ctx2.stroke()
        person(ctx, 820, 1760, 640, '#41506b', 'glasses', 'smile' if lt < tb else 'stern', arms=(0.1, -2.3), prop=pointer, look=-1)
    layer(ctx, cam, 1.0, mid)

def s_iceland(ctx, t, lt):
    cam = (1.06 + lt*0.04, 0, 100)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 150, 250, 1.1), cloud(ctx, 760, 180, 0.9)))
    def far():
        ctx.move_to(-900, 1150); ctx.line_to(250, 520); ctx.line_to(420, 470); ctx.line_to(620, 560); ctx.line_to(1900, 1150); ctx.close_path(); fill_ink(ctx, hexc('#5d6470'), 5)
        ctx.move_to(170, 570); ctx.line_to(250, 520); ctx.line_to(420, 470); ctx.line_to(620, 560); ctx.line_to(540, 600); ctx.line_to(440, 560); ctx.line_to(330, 620); ctx.close_path(); fill_ink(ctx, (0.97, 0.98, 1.0), 4)
        # wisp of steam from the volcano
        for k in range(4):
            ctx.arc(420 + 30*math.sin(t + k), 430 - k*70 - (t*20 % 70), 40 + k*12, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.5 - k*0.1); ctx.fill()
    layer(ctx, cam, 0.45, far)
    def mid():
        ctx.rectangle(-3000, 1150, 9000, 3000); fill_ink(ctx, hexc('#6f9a4e'), 5)
        ctx.rectangle(-3000, 1380, 9000, 230); fill_ink(ctx, hexc('#55585f'), 4)
        ctx.set_source_rgba(1, 1, 1, 0.8)
        for k in range(-20, 30): ctx.rectangle(k*200, 1490, 110, 12); ctx.fill()
        flag(ctx, 620, 1360, '#1f4fa0', '#d03a3a', t, 640, border='#ffffff')
        x = -300 + lt*420
        car_side(ctx, x, 1600, CARS[2], 0.85, 1, roll=x/40, face='smile')
    layer(ctx, cam, 1.0, mid)

def guitar(ctx2, ex, ey, hh):
    ctx2.save(); ctx2.translate(ex - hh*0.3, ey + hh*0.1); ctx2.rotate(-0.6)
    ctx2.rectangle(-8, -hh*1.6, 16, hh*1.3); fill_ink(ctx2, hexc('#6b4a33'), 3)
    ctx2.arc(0, 0, hh*0.42, 0, 6.3); fill_ink(ctx2, hexc('#c9463d'), 4)
    ctx2.arc(0, 0, hh*0.12, 0, 6.3); ctx2.set_source_rgb(*INK); ctx2.fill()
    ctx2.restore()

def s_song(ctx, t, lt):
    cam = (1.06 + lt*0.035, 0, 80)
    layer(ctx, cam, 0.2, lambda: sky(ctx, '#ffb86b', '#f6d9a8', -600, 1400))
    layer(ctx, cam, 0.45, lambda: stockholm_row(ctx, 1200, -800, 12, seed=6))
    def mid():
        ctx.rectangle(-3000, 1200, 9000, 3000); fill_ink(ctx, hexc('#b3ab9d'), 5)
        # stage with the logo banner
        ctx.rectangle(60, 1260, 960, 140); fill_ink(ctx, hexc('#7a4a2c'), 6)
        ctx.rectangle(80, 560, 20, 700); fill_ink(ctx, hexc('#3a3a42'), 4); ctx.rectangle(980, 560, 20, 700); fill_ink(ctx, hexc('#3a3a42'), 4)
        h_logo(ctx, 540, 540, 125)
        # notes floating up
        rnd = random.Random(3)
        for k in range(8):
            ph = (lt*0.35 + k/8) % 1
            x = 120 + rnd.random()*840 + 30*math.sin(ph*8); y = 1150 - ph*700
            a = math.sin(ph*math.pi)
            ctx.set_source_rgba(*INK, a); ctx.arc(x, y, 18, 0, 6.3); ctx.fill()
            ctx.set_line_width(6); ctx.move_to(x + 16, y); ctx.line_to(x + 16, y - 70); ctx.line_to(x + 44, y - 55); ctx.stroke()
        bob = lambda i: 12*abs(math.sin(t*4.2 + i))
        person(ctx, 300, 1260 - bob(0), 460, '#2f3a4f', None, 'smile', arms=(0.4, -0.5), prop=guitar)
        person(ctx, 540, 1260 - bob(1), 480, '#c9463d', 'glasses', 'smile', arms=(-0.3, -2.6 + 0.3*math.sin(t*8)))
        person(ctx, 780, 1260 - bob(2), 460, '#2f3a4f', None, 'smile', arms=(0.4, -0.5), prop=guitar)
        # crowd from behind, swaying
        cols = ['#41506b', '#7a4a6b', '#3d6b52', '#a65b3c', '#5c7fa3', '#c9665a', '#41506b']
        hats = ['cap', 'bonnet', None, 'bowler', None, 'bonnet', 'cap']
        for i in range(4):
            sw_ = 0.08*math.sin(t*3 + i)
            person(ctx, 220 + i*213, 2150, 560, cols[i], hats[i], 'smile', lean=sw_, arms=(-2.6, 2.6) if i % 2 else None, look=0.5)
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_border), (T[2]-0.1, s_overtake), (T[3]-0.1, s_vote), (T[4]-0.1, s_prep),
         (T[5]-0.1, s_signs), (T[6]-0.1, s_stop), (T[7]-0.1, s_creep), (T[8]-0.1, s_go),
         (T[9]-0.1, s_lucky), (T[10]-0.1, s_bus), (T[11]-0.1, s_stairs), (T[12]-0.1, s_flip),
         (T[13]-0.1, s_graph), (T[14]-0.1, s_iceland), (T[15]-0.1, s_song), (END, None)]

_duck = T[2] - 0.1 + 2.6
_stamp = char_t(3, "The government") + 0.18 - 0.1 + 0.5
_trip = char_t(11, "that's when") - 0.1 + 0.1
KICKS += [(_duck, 10), (_stamp, 16), (T[9] - 0.1 + 0.9, 9), (_trip, 14)]
RUMBLE = [(T[7] - 0.1 + 0.4, T[7] - 0.1 + 2.8, 2)]
