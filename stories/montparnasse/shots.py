# ---------------------------------------------------------------- story: The Montparnasse derailment (Paris, 22 Oct 1895)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)
def lt_of(i, word): return char_t(i, word) - (T[i] - 0.1)

FLASH_AT = [T[1] - 0.05]
GREEN = '#2f5d46'; BRASS = '#d9a441'; DARK = '#2c2a2e'; RED = '#8e2f2a'; TEAK = '#8a5a32'
STONE = '#d8c9a6'; STONE2 = '#b9a98a'; KIOSK = '#3f6b4f'

def sky_day(ctx): sky(ctx, '#4f8fd6', '#f0dcb4', -900, 1400)
def sky_dusk(ctx): sky(ctx, '#3a3566', '#c98a6a', -900, 1400)

# ---------------------------------------------------------------- the hero: a 2-4-0 steam engine
def loco(ctx, x, y, L, ang=0.0, spin=0.0, driver=None, sparks=0.0, t=0.0, tone=None):
    """Side view. Origin = rear-bottom (rail level) at (x, y); front (buffers) at +L along the rail; ang>0 tips the nose down."""
    u = L/100.0; lw = max(2.5, u*0.7)
    def C(c): return mixc(hexc(c), tone, 0.55) if tone else hexc(c)
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    # frame
    ctx.rectangle(4*u, -21*u, 92*u, 11*u); fill_ink(ctx, C(DARK), lw)
    # boiler
    rrect(ctx, 22*u, -43*u, 66*u, 21*u, 4*u)
    g = cairo.LinearGradient(0, -43*u, 0, -22*u)
    g.add_color_stop_rgb(0, *mixc(C(GREEN), (1, 1, 1), 0.25)); g.add_color_stop_rgb(1, *mixc(C(GREEN), (0, 0, 0.15), 0.35))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(lw); ctx.stroke()
    ctx.set_source_rgb(*C(BRASS)); ctx.set_line_width(u*1.2)
    for bx in (38, 54, 72):
        ctx.move_to(bx*u, -42.5*u); ctx.line_to(bx*u, -22.5*u); ctx.stroke()
    # smokebox + chimney
    rrect(ctx, 84*u, -44*u, 11*u, 23*u, 3*u); fill_ink(ctx, C(DARK), lw)
    ctx.move_to(87*u, -44*u); ctx.line_to(88*u, -57*u); ctx.line_to(93*u, -57*u); ctx.line_to(94*u, -44*u); ctx.close_path(); fill_ink(ctx, C(DARK), lw)
    rrect(ctx, 85.5*u, -61*u, 10*u, 4.5*u, 1.5*u); fill_ink(ctx, C(DARK), lw)
    # dome and safety valve
    ctx.arc(60*u, -43*u, 5.5*u, math.pi, 2*math.pi); ctx.close_path(); fill_ink(ctx, C(BRASS), lw)
    ctx.rectangle(31*u, -49*u, 4*u, 6*u); fill_ink(ctx, C(BRASS), lw)
    # cab: front plate, roof, posts
    ctx.rectangle(19*u, -58*u, 4*u, 36*u); fill_ink(ctx, C(GREEN), lw)
    ctx.arc(21*u, -47*u, 1.6*u, 0, 6.3); ctx.set_source_rgb(*C('#bfe0f2')); ctx.fill()
    ctx.rectangle(1*u, -54*u, 2*u, 32*u); fill_ink(ctx, C(GREEN), lw*0.8)
    rrect(ctx, -1*u, -61*u, 26*u, 4*u, 1.5*u); fill_ink(ctx, C(DARK), lw)
    if driver: driver(ctx, u)
    ctx.rectangle(0, -34*u, 23*u, 12*u); fill_ink(ctx, C(GREEN), lw)
    ctx.rectangle(2*u, -32*u, 19*u, 8*u); ctx.set_source_rgb(*C(BRASS)); ctx.set_line_width(u*0.6); ctx.stroke()
    # running plate
    ctx.rectangle(0, -23.5*u, 97*u, 3*u); fill_ink(ctx, C(DARK), lw)
    # splashers over the drivers
    for wx in (32, 58):
        ctx.arc(wx*u, -12.5*u, 14*u, math.pi*1.12, math.pi*1.88); ctx.set_source_rgb(*INK); ctx.set_line_width(lw*1.6); ctx.stroke()
        ctx.arc(wx*u, -12.5*u, 14*u, math.pi*1.12, math.pi*1.88); ctx.set_source_rgb(*C(GREEN)); ctx.set_line_width(lw*0.9); ctx.stroke()
    # buffer beam + buffers
    ctx.rectangle(95*u, -27*u, 4*u, 11*u); fill_ink(ctx, C('#b5332a'), lw)
    for by_ in (-24, -19):
        ctx.rectangle(99*u, (by_-1.2)*u, 3*u, 2.4*u); fill_ink(ctx, C(DARK), lw*0.6)
    # wheels
    for wx, r in ((32, 12.5), (58, 12.5), (85, 7)):
        cx_, cy_ = wx*u, -r*u
        ctx.arc(cx_, cy_, r*u, 0, 6.3); fill_ink(ctx, C(DARK), lw)
        ctx.arc(cx_, cy_, r*u*0.78, 0, 6.3); ctx.set_source_rgb(*C(RED)); ctx.fill()
        ctx.set_source_rgb(*C(DARK)); ctx.set_line_width(u*1.1)
        sp = spin*12.5/r
        for k in range(8 if r > 10 else 6):
            a = sp + k*math.pi/(4 if r > 10 else 3)
            ctx.move_to(cx_, cy_); ctx.line_to(cx_ + math.cos(a)*r*u*0.78, cy_ + math.sin(a)*r*u*0.78); ctx.stroke()
        ctx.arc(cx_, cy_, r*u*0.18, 0, 6.3); fill_ink(ctx, C(DARK), lw*0.6)
    # coupling rod
    p1 = (32*u + math.cos(spin)*6*u, -12.5*u + math.sin(spin)*6*u); p2 = (58*u + math.cos(spin)*6*u, -12.5*u + math.sin(spin)*6*u)
    ctx.move_to(*p1); ctx.line_to(*p2); ctx.set_source_rgb(*INK); ctx.set_line_width(u*2.6); ctx.stroke()
    ctx.move_to(*p1); ctx.line_to(*p2); ctx.set_source_rgb(*C('#9aa3ad')); ctx.set_line_width(u*1.4); ctx.stroke()
    if sparks > 0:
        rnd = random.Random(int(t*20))
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for wx in (32, 58):
            for k in range(9):
                d = rnd.uniform(4, 22)*u; a = rnd.uniform(-0.5, 0.1)
                sx, sy = wx*u - 6*u, -0.5*u
                ctx.move_to(sx, sy); ctx.line_to(sx - math.cos(a)*d, sy + math.sin(a)*d)
                ctx.set_source_rgba(1.0, rnd.uniform(0.6, 0.9), 0.2, 0.9*sparks); ctx.set_line_width(u*0.9); ctx.stroke()
    ctx.restore()

def chimney_top(x, y, L, ang):
    u = L/100.0; lx, ly = 90.5*u, -61*u
    return x + lx*math.cos(ang) - ly*math.sin(ang), y + lx*math.sin(ang) + ly*math.cos(ang)

def tender(ctx, x, y, u, ang=0.0, tone=None):
    """Origin = front-bottom; extends to the LEFT."""
    lw = max(2.5, u*0.7)
    def C(c): return mixc(hexc(c), tone, 0.55) if tone else hexc(c)
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    ctx.rectangle(-37*u, -20*u, 35*u, 9*u); fill_ink(ctx, C(DARK), lw)
    for k in range(5):
        ctx.arc(-33*u + k*7.5*u, -41*u, 4.5*u, 0, 6.3); ctx.set_source_rgb(*C('#1d1a1f')); ctx.fill()
    rrect(ctx, -38*u, -40*u, 36*u, 20*u, 2*u); fill_ink(ctx, C(GREEN), lw)
    ctx.rectangle(-36*u, -37*u, 32*u, 14*u); ctx.set_source_rgb(*C(BRASS)); ctx.set_line_width(u*0.6); ctx.stroke()
    for wx in (-31, -20, -9):
        ctx.arc(wx*u, -6.5*u, 6.5*u, 0, 6.3); fill_ink(ctx, C(DARK), lw)
        ctx.arc(wx*u, -6.5*u, 4.5*u, 0, 6.3); ctx.set_source_rgb(*C(RED)); ctx.fill()
    ctx.restore()

def carriage(ctx, x, y, u, heads=False, seed=0, tone=None):
    """Origin = front-bottom; extends 62u to the LEFT."""
    lw = max(2.5, u*0.7)
    def C(c): return mixc(hexc(c), tone, 0.55) if tone else hexc(c)
    rnd = random.Random(seed)
    ctx.save(); ctx.translate(x, y)
    ctx.rectangle(-58*u, -18*u, 54*u, 7*u); fill_ink(ctx, C(DARK), lw)
    ctx.move_to(-61*u, -46*u); ctx.curve_to(-50*u, -51*u, -12*u, -51*u, -1*u, -46*u); ctx.line_to(-1*u, -44*u); ctx.line_to(-61*u, -44*u); ctx.close_path(); fill_ink(ctx, C('#4a4250'), lw)
    rrect(ctx, -61*u, -45*u, 60*u, 27*u, 2*u); fill_ink(ctx, C(TEAK), lw)
    for k in range(6):
        wx = -57*u + k*9.6*u
        rrect(ctx, wx, -41*u, 6.5*u, 9*u, 1.5*u); fill_ink(ctx, C('#f3dca0'), lw*0.7)
        if heads and rnd.random() < 0.8:
            ctx.save(); rrect(ctx, wx, -41*u, 6.5*u, 9*u, 1.5*u); ctx.clip()
            ctx.arc(wx + 3.25*u + rnd.uniform(-1, 1)*u, -33.5*u, 2.6*u, 0, 6.3); fill_ink(ctx, C('#f3e3cf'), lw*0.5, PLUM)
            ctx.restore()
    ctx.rectangle(-61*u, -27*u, 60*u, 1.5*u); ctx.set_source_rgb(*C(BRASS)); ctx.fill()
    for wx in (-49, -13):
        ctx.arc(wx*u, -6.5*u, 6.5*u, 0, 6.3); fill_ink(ctx, C(DARK), lw)
        ctx.arc(wx*u, -6.5*u, 4.5*u, 0, 6.3); ctx.set_source_rgb(*C(RED)); ctx.fill()
    ctx.restore()

def smoke(ctx, x, y, t, n=7, s=1.0, a=0.75, dx=-1.0, rate=1.0, col=(0.92, 0.92, 0.94)):
    for k in range(n):
        ph = ((t*rate*1.6) + k/n) % 1
        px = x + dx*ph*260*s + 30*s*math.sin(k*2.1 + t); py = y - ph*240*s
        r = (24 + ph*70)*s
        ctx.arc(px, py, r, 0, 6.3); ctx.set_source_rgba(*INK, a*(1 - ph)*0.5); ctx.fill()
        ctx.arc(px, py, r - 4*s, 0, 6.3); ctx.set_source_rgba(*col, a*(1 - ph)); ctx.fill()

def wind(ctx, t, y0, y1, a=0.45, speed=900, n=16, seed=3, lw=7, col=(1, 1, 1)):
    rnd = random.Random(seed)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(n):
        y = rnd.uniform(y0, y1); sp = speed*rnd.uniform(0.8, 1.3)
        x = ((rnd.random()*1800 + t*sp) % 1800) - 400
        ctx.move_to(x, y); ctx.curve_to(x + 60, y - 12, x + 120, y + 12, x + 190, y)
        ctx.set_source_rgba(*col, a); ctx.set_line_width(lw); ctx.stroke()

def bricks(ctx, x, y, age, n=14, spread=1.0, seed=1, vx=1.0):
    if age < 0 or age > 2.0: return
    rnd = random.Random(seed)
    for k in range(n):
        vx_ = rnd.uniform(0.2, 1.0)*420*vx*spread; vy = rnd.uniform(-520, -80)*spread
        px = x + vx_*age; py = y + vy*age + 900*age*age
        ctx.save(); ctx.translate(px, py); ctx.rotate(rnd.uniform(0, 6) + age*rnd.uniform(-6, 6))
        ctx.rectangle(-18, -9, 36, 18); fill_ink(ctx, hexc(rnd.choice([STONE, STONE2, '#c9b48e'])), 3)
        ctx.restore()

def dust(ctx, x, y, age, r=260, n=14, seed=3, a=0.8):
    if age < 0 or age > 2.6: return
    rnd = random.Random(seed)
    for k in range(n):
        ang = rnd.uniform(math.pi, 2*math.pi); sp = rnd.uniform(0.4, 1.0)
        d = r*sp*sstep(age/1.2)
        rr = (40 + 50*rnd.random())*(0.6 + age*0.5)
        ctx.arc(x + math.cos(ang)*d, y + math.sin(ang)*d*0.6, rr, 0, 6.3)
        ctx.set_source_rgba(0.86, 0.8, 0.68, a*(1 - age/2.6)); ctx.fill()

# ---------------------------------------------------------------- the station, cut away from the side
FL = 1000; SY = 1430; WX0, WX1 = 460, 520; LL = 500.0; UU = LL/100; LT = 38*UU
C_END = 0.45*LL; C_FIN = 0.08*LL
A_FIN = math.asin((SY - FL)/(LL - C_FIN))

def engine_pose(fx, tip):
    """fx: front x while level (tip=0). tip 0..1 = pivoting over the wall edge."""
    if tip <= 0: return fx - LL, FL, 0.0
    a = A_FIN*(tip**1.6)
    c = lerp(C_END, C_FIN, sstep(tip))
    return WX1 - c*math.cos(a), FL - c*math.sin(a), a

def paris_far(ctx):
    for i, (x, w, h, col) in enumerate(((540, 300, 520, '#c9b48e'), (860, 280, 600, '#d9cdb4'), (1160, 320, 480, '#b5826a'), (1500, 300, 560, '#c9b48e'))):
        house(ctx, x, SY + 20, w, h, col, seed=20 + i)
    ctx.rectangle(300, SY + 10, 2000, 3000); ctx.set_source_rgb(*hexc('#8d8478')); ctx.fill()

def station_section(ctx, cam, t, fx, tip, broken=0.0, bx=-520, smashed=-1.0, driver=None, carriages=True, extra_street=None, extra_front=None):
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 700, 250, 0.9), cloud(ctx, 1150, 420, 0.7)))
    layer(ctx, cam, 0.5, lambda: paris_far(ctx))
    def mid():
        street(ctx, SY, x0=WX1 - 20, x1=6000)
        if extra_street: extra_street()
        # interior: back wall, glass roof, lamps
        ctx.rectangle(-3000, 140, 3000 + WX0, FL - 140); fill_ink(ctx, hexc('#e8dcc0'), 4)
        for k in range(-12, 3):
            x = k*230 + 40
            ctx.move_to(x, FL); ctx.line_to(x, 330); ctx.arc(x + 115, 330, 115, math.pi, 2*math.pi); ctx.line_to(x + 230, FL)
            ctx.set_source_rgba(0.55, 0.45, 0.35, 0.35); ctx.set_line_width(6); ctx.stroke()
            rrect(ctx, x + 60, 420, 110, 300, 50); ctx.set_source_rgba(0.75, 0.85, 0.95, 0.6); ctx.fill()
        ctx.rectangle(-3000, 140, 3000 + WX0, 60); fill_ink(ctx, hexc('#5c6068'), 4)
        for k in range(-12, 3):
            x = k*230 + 155
            ctx.move_to(x, 200); ctx.line_to(x, 560); ctx.set_source_rgb(*hexc('#3a3f46')); ctx.set_line_width(5); ctx.stroke()
            ctx.arc(x, 580, 18, 0, 6.3); fill_ink(ctx, hexc('#ffd27a'), 3)
        # floor slab + masonry under it
        ctx.rectangle(-3000, FL, 3000 + WX1, 40); fill_ink(ctx, hexc('#7c7468'), 4)
        ctx.rectangle(-3000, FL + 40, 3000 + WX1, 4000); fill_ink(ctx, hexc(STONE2), 4)
        ctx.set_source_rgba(0, 0, 0, 0.12); ctx.set_line_width(3)
        for r in range(0, 14):
            yy = FL + 40 + r*60; ctx.move_to(-3000, yy); ctx.line_to(WX1, yy); ctx.stroke()
            for xx in range(-3000 + (r % 2)*60, WX1, 120): ctx.move_to(xx, yy); ctx.line_to(xx, yy + 60); ctx.stroke()
        # rails
        ctx.rectangle(-3000, FL - 8, 3000 + WX0, 8); ctx.set_source_rgb(*hexc('#5c6068')); ctx.fill()
        # buffer stop
        if smashed < 0:
            ctx.rectangle(bx, FL - 120, 60, 120); fill_ink(ctx, hexc('#8a5a32'), 4)
            ctx.rectangle(bx - 30, FL - 105, 30, 22); fill_ink(ctx, hexc(DARK), 3); ctx.rectangle(bx - 30, FL - 60, 30, 22); fill_ink(ctx, hexc(DARK), 3)
        else:
            rnd = random.Random(9)
            for k in range(6):
                px = bx + 60 + 300*sstep(smashed/0.6)*rnd.uniform(0.3, 1); ang = rnd.uniform(-1.5, 1.5)*sstep(smashed/0.6)
                ctx.save(); ctx.translate(px, FL - 20 - 40*k % 90); ctx.rotate(ang); ctx.rectangle(-30, -12, 60, 24); fill_ink(ctx, hexc('#8a5a32'), 3); ctx.restore()
        # façade wall (cut section), with a hole once broken
        top = 120
        if broken <= 0:
            ctx.rectangle(WX0, top, WX1 - WX0, SY - top); fill_ink(ctx, hexc(STONE), 4.5)
        else:
            ctx.rectangle(WX0, top, WX1 - WX0, FL - 300 - top); fill_ink(ctx, hexc(STONE), 4.5)
            ctx.move_to(WX0, FL - 300); ctx.line_to(WX1, FL - 300); ctx.line_to(WX1, FL - 270); ctx.line_to(WX1 - 22, FL - 285); ctx.line_to(WX0, FL - 262); ctx.close_path(); fill_ink(ctx, hexc(STONE), 4)
            ctx.rectangle(WX0, FL + 40, WX1 - WX0, SY - FL - 40); fill_ink(ctx, hexc(STONE), 4.5)
        ctx.rectangle(WX0 - 10, top - 30, WX1 - WX0 + 50, 34); fill_ink(ctx, hexc('#e9e0c8'), 4)
        ctx.rectangle(WX1, 500, 26, 20); fill_ink(ctx, hexc('#e9e0c8'), 3)
        # the train
        rx, ry, a = engine_pose(fx, tip)
        # tender: front coupled at the engine's rear, rear wheels on the floor
        tilt = -math.asin(clamp((FL - ry)/LT, 0, 0.9))
        if carriages:
            tx = rx - LT*math.cos(tilt)
            for k in range(3): carriage(ctx, tx - 3*UU - k*64*UU, FL, UU, seed=k)
        tender(ctx, rx, ry, UU, tilt)
        loco(ctx, rx, ry, LL, a, spin=fx/(12.5*UU), driver=driver)
        if extra_front: extra_front(rx, ry, a)
    layer(ctx, cam, 1.0, mid)

# crash timeline (global time)
_tb = char_t(6, "smashed") + 0.15        # buffers hit
_tw = char_t(6, "burst") + 0.25          # wall hit
_te = T[7] - 0.1 + 0.35                  # tipping starts
_tl = _te + 0.95                         # nose lands
def crash_fx(t):
    t0 = T[6] - 0.1
    if t < _tb: return lerp(-1150, -520, clamp((t - t0)/(_tb - t0)))
    if t < _tw: return lerp(-520, WX0, (t - _tb)/(_tw - _tb))
    return lerp(WX0, LL - C_END + WX1, sstep(clamp((t - _tw)/(_te - _tw))*0.5 + 0.5)*2 - 1)
def crash_tip(t): return clamp((t - _te)/(_tl - _te))

def s_hook(ctx, t, lt):
    cam = (lerp(0.9, 0.98, sstep(lt/5)), 210, 80)
    tw = 0.45; te = 1.0; tl = 1.75
    fx = lerp(220, WX0, clamp(lt/tw)) if lt < tw else lerp(WX0, LL - C_END + WX1, clamp((lt - tw)/(te - tw)))
    tip = clamp((lt - te)/(tl - te))
    def front(rx, ry, a):
        bricks(ctx, WX1, FL - 150, lt - tw, n=16, seed=2)
        ft = (rx + LL*math.cos(a), ry + LL*math.sin(a))
        dust(ctx, ft[0], SY, lt - tl, seed=4)
        if tip < 1:
            cx_, cy_ = chimney_top(rx, ry, LL, a); smoke(ctx, cx_, cy_, t, n=6, s=0.9)
    station_section(ctx, cam, t, fx, tip, broken=1.0 if lt >= tw else 0.0, smashed=5.0, extra_front=front)

# ---------------------------------------------------------------- the station front
def s_setting(ctx, t, lt):
    cam = (1.0 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 120, 260, 0.9), cloud(ctx, 760, 170, 0.7)))
    def far():
        house(ctx, -260, 1420, 360, 620, '#c9b48e', seed=3); house(ctx, 980, 1420, 360, 660, '#b5826a', seed=4)
        ctx.rectangle(-3000, 1410, 9000, 3000); ctx.set_source_rgb(*hexc('#8d8478')); ctx.fill()
    layer(ctx, cam, 0.5, far)
    def mid():
        street(ctx, 1440)
        # main block
        ctx.rectangle(90, 520, 900, 920); fill_ink(ctx, hexc(STONE), 5)
        ctx.set_source_rgba(0.15, 0.12, 0.3, 0.15); ctx.rectangle(860, 520, 130, 920); ctx.fill()
        ctx.rectangle(70, 480, 940, 50); fill_ink(ctx, hexc('#e9e0c8'), 4)
        ctx.move_to(250, 480); ctx.line_to(540, 330); ctx.line_to(830, 480); ctx.close_path(); fill_ink(ctx, hexc('#e9e0c8'), 4)
        # clock
        ctx.arc(540, 420, 50, 0, 6.3); fill_ink(ctx, hexc('#f6f0d2'), 4)
        ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(540, 420); ctx.line_to(540 + 28*math.cos(-math.pi/2 + 2*math.pi*(4/12)), 420 + 28*math.sin(-math.pi/2 + 2*math.pi*(4/12))); ctx.stroke()
        mh = -math.pi/2 + lt*0.25
        ctx.move_to(540, 420); ctx.line_to(540 + 40*math.cos(mh), 420 + 40*math.sin(mh)); ctx.stroke()
        # huge arched window
        ctx.move_to(250, 1150); ctx.line_to(250, 820); ctx.arc(540, 820, 290, math.pi, 2*math.pi); ctx.line_to(830, 1150); ctx.close_path()
        fill_ink(ctx, hexc('#8fb0d0'), 5)
        ctx.set_source_rgb(*hexc('#e9e0c8')); ctx.set_line_width(9)
        for k in range(1, 6):
            a = math.pi + k*math.pi/6
            ctx.move_to(540, 820); ctx.line_to(540 + 290*math.cos(a), 820 + 290*math.sin(a)); ctx.stroke()
        for x in (347, 443, 637, 733): ctx.move_to(x, 820); ctx.line_to(x, 1150); ctx.stroke()
        ctx.move_to(250, 985); ctx.line_to(830, 985); ctx.stroke()
        ctx.rectangle(230, 1150, 620, 30); fill_ink(ctx, hexc('#e9e0c8'), 4)
        # doors at street level
        for x in (170, 400, 600, 830):
            ctx.move_to(x, 1440); ctx.line_to(x, 1300); ctx.arc(x + 40, 1300, 40, math.pi, 2*math.pi); ctx.line_to(x + 80, 1440); ctx.close_path(); fill_ink(ctx, hexc('#4a3226'), 4)
        # passers-by
        for i, (x0, sp, coat, hat, face) in enumerate(((200, 15, '#41506b', 'top', 'neutral'), (520, 20, '#8a4b3a', 'bonnet', 'smile'), (900, -10, '#4f6b4a', 'bowler', 'neutral'))):
            x = x0 + sp*lt
            person(ctx, x, 1720 + i*20, 330, coat, hat, face, run=t*5 + i, look=(1 if sp > 0 else -1))
            shadow(ctx, x, 1720 + i*20, 60)
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- the express on the line
def country(ctx, cam, t, speed, seed=0.0):
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 200 - (t*20 % 1600), 260, 0.9), cloud(ctx, 1300 - (t*20 % 1600), 180, 0.7)))
    def far():
        off = (t*speed*0.15) % 800
        ctx.move_to(-3000, 4000)
        for i in range(0, 61):
            x = -1200 + i*80 - off
            ctx.line_to(x, 1050 - 90*abs(math.sin(i*0.31 + seed)) - 30*math.sin(i*1.1))
        ctx.line_to(6000, 4000); ctx.close_path(); fill_ink(ctx, hexc('#7fa86a'), 4)
        for i in range(-2, 12):
            x = i*160 - (t*speed*0.15) % 160
            ctx.arc(x, 1010 - 40*abs(math.sin(i*1.7)), 50, 0, 6.3); fill_ink(ctx, hexc('#4f8a5b'), 3)
        ctx.rectangle(-3000, 1080, 9000, 3000); ctx.set_source_rgb(*hexc('#7fa86a')); ctx.fill()
    layer(ctx, cam, 0.5, far)

def track(ctx, y, t, speed):
    ctx.rectangle(-3000, y, 9000, 3000); fill_ink(ctx, hexc('#6e9a5c'), 4)
    ctx.rectangle(-3000, y - 4, 9000, 40); fill_ink(ctx, hexc('#9a8c78'), 3)
    off = (t*speed) % 90
    for k in range(-10, 40):
        ctx.rectangle(k*90 - off, y + 4, 50, 14); ctx.set_source_rgb(*hexc('#6b4a32')); ctx.fill()
    ctx.rectangle(-3000, y - 6, 9000, 8); ctx.set_source_rgb(*hexc('#5c6068')); ctx.fill()

def poles(ctx, y, t, speed, gap=520):
    off = (t*speed) % gap
    for k in range(-2, 6):
        x = k*gap - off
        ctx.rectangle(x, y - 620, 16, 620); fill_ink(ctx, hexc('#6b4a32'), 3)
        ctx.rectangle(x - 40, y - 600, 96, 12); fill_ink(ctx, hexc('#6b4a32'), 3)

def s_express(ctx, t, lt):
    cam = (1.02 + lt*0.02, 0, 0)
    country(ctx, cam, t, 900)
    def mid():
        track(ctx, 1300, t, 900)
        L = 520; u = L/100; x = 420
        cx_, cy_ = chimney_top(x, 1296, L, 0); smoke(ctx, cx_, cy_, t, n=8, s=1.0)
        for k in range(3): carriage(ctx, x - LT*u/UU - 3*u - k*64*u, 1296, u, heads=True, seed=k + 3)
        tender(ctx, x, 1296, u)
        loco(ctx, x, 1296, L, 0, spin=t*9)
        poles(ctx, 1700, t, 1500)
        wind(ctx, t, 300, 1200, 0.25, -900, 8, 2, 5)
    layer(ctx, cam, 1.0, mid)

def cab_close(ctx, t, lt, face, arms, sparks=0.0, lean=0.0, speed=1600, prop=None, shake=0.0):
    cam = (1.0 + lt*0.03, 0, 0)
    country(ctx, cam, t, speed, seed=1.5)
    def mid():
        track(ctx, 1560, t, speed)
        L = 1400; u = L/100; x = 230
        def drv(ctx, u):
            person(ctx, 11*u, -22*u, 30*u, '#3d4f6b', 'cap', face, arms=arms, look=1, lean=lean, prop=prop)
        tender(ctx, x, 1556, u)
        loco(ctx, x, 1556, L, 0, spin=t*speed/(12.5*u), driver=drv, sparks=sparks, t=t)
        wind(ctx, t, 200, 1500, 0.35, -2200, 14, 5, 7)
    layer(ctx, cam, 1.0, mid)

def s_fast(ctx, t, lt):
    cab_close(ctx, t, lt, 'strain' if lt > 1.2 else 'smile', (-0.1, 0.9), lean=0.06)

def lever(ctx, ex, ey, hh):
    px, py = hh*0.9, -hh*0.2
    ctx.move_to(ex, ey); ctx.line_to(px, py); ctx.set_source_rgb(*INK); ctx.set_line_width(hh*0.16); ctx.stroke()
    ctx.move_to(ex, ey); ctx.line_to(px, py); ctx.set_source_rgb(*hexc(BRASS)); ctx.set_line_width(hh*0.09); ctx.stroke()
    ctx.arc(ex, ey, hh*0.12, 0, 6.3); fill_ink(ctx, hexc(DARK), 3)

def s_brake(ctx, t, lt):
    tp = lt_of(4, "air") ; tb = lt_of(4, "barely")
    pull = sstep((lt - tp)/0.35)
    sp = 1600 - 250*sstep((lt - tp)/2.5)
    cab_close(ctx, t, lt, 'scared' if lt > tb else 'strain', (-0.1, lerp(0.6, 1.9, pull)), sparks=pull, lean=-0.05*pull, speed=sp, prop=lever)

# ---------------------------------------------------------------- the guard's van
def s_guard(ctx, t, lt):
    cam = (1.04 + lt*0.03, 0, 0)
    sway = math.sin(t*5)*4
    def mid():
        ctx.rectangle(-3000, -3000, 9000, 9000); ctx.set_source_rgb(*hexc('#a8754a')); ctx.fill()
        ctx.set_source_rgba(0.3, 0.18, 0.1, 0.35); ctx.set_line_width(4)
        for k in range(-10, 30): ctx.move_to(k*70, -3000); ctx.line_to(k*70, 1500); ctx.stroke()
        # window with passing countryside
        rrect(ctx, 120, 420, 360, 260, 20); fill_ink(ctx, hexc('#9cc4e4'), 6)
        ctx.save(); rrect(ctx, 120, 420, 360, 260, 20); ctx.clip()
        for i in range(-2, 6):
            x = i*120 - (t*500) % 120; ctx.arc(x, 650, 60, 0, 6.3); ctx.set_source_rgb(*hexc('#4f8a5b')); ctx.fill()
        ctx.restore()
        ctx.rectangle(-3000, 1500, 9000, 3000); fill_ink(ctx, hexc('#6b4a32'), 5)
        # parcels and mail sacks
        for (x, y, w, h, c) in ((60, 1500, 200, 150, '#c9a46a'), (90, 1350, 150, 150, '#b58a52'), (270, 1500, 150, 110, '#d6b47a')):
            ctx.rectangle(x, y - h, w, h); fill_ink(ctx, hexc(c), 4)
            ctx.move_to(x + w/2, y - h); ctx.line_to(x + w/2, y); ctx.set_source_rgb(*hexc('#7a5a32')); ctx.set_line_width(6); ctx.stroke()
        # handbrake wheel on its column (untouched)
        ctx.rectangle(890, 900, 26, 600); fill_ink(ctx, hexc(DARK), 4)
        ctx.save(); ctx.translate(903, 880); ctx.scale(1, 0.35)
        ctx.arc(0, 0, 110, 0, 6.3); ctx.set_source_rgb(*INK); ctx.set_line_width(30); ctx.stroke()
        ctx.arc(0, 0, 110, 0, 6.3); ctx.set_source_rgb(*hexc(RED)); ctx.set_line_width(18); ctx.stroke()
        ctx.restore()
        def pen(ctx, ex, ey, hh):
            ctx.move_to(ex, ey); ctx.line_to(ex - hh*0.35, ey + hh*0.35); ctx.set_source_rgb(*INK); ctx.set_line_width(hh*0.06); ctx.stroke()
        wr = 0.15*math.sin(t*14)
        person(ctx, 600, 1500, 620, '#2c3a5a', 'cap', 'bored', arms=(-0.1, 0.9 + wr), look=-1, lean=0.02*math.sin(t*5), prop=pen)
        shadow(ctx, 600, 1500, 110)
        # desk with growing paperwork
        ctx.rectangle(330, 1180, 440, 34); fill_ink(ctx, hexc('#6b4a32'), 4)
        for x in (350, 730): ctx.rectangle(x, 1214, 24, 286); fill_ink(ctx, hexc('#6b4a32'), 4)
        n = int(4 + lt*3)
        for k in range(n):
            ctx.save(); ctx.translate(430 + (k % 3)*8, 1176 - k*9); ctx.rotate(0.03*math.sin(k*2.3))
            ctx.rectangle(-70, -8, 140, 8); fill_ink(ctx, hexc('#f6f0e2'), 2.5); ctx.restore()
        ctx.rectangle(620, 1150, 110, 30); fill_ink(ctx, hexc('#f6f0e2'), 2.5)
    ctx.save(); ctx.translate(0, sway)
    layer(ctx, cam, 1.0, mid)
    ctx.restore()

# ---------------------------------------------------------------- the crash
def s_snap(ctx, t, lt):
    k = sstep(lt/2.2)
    cam = (lerp(1.0, 0.95, k) + lt*0.01, lerp(-820, 120, sstep((lt - 0.3)/3.4)), 120)
    fx = crash_fx(t)
    def front(rx, ry, a):
        bricks(ctx, WX1, FL - 150, t - _tw, n=18, seed=2)
        cx_, cy_ = chimney_top(rx, ry, LL, a); smoke(ctx, cx_, cy_, t, n=6, s=0.9)
    station_section(ctx, cam, t, fx, 0.0, broken=1.0 if t >= _tw else 0.0, smashed=(t - _tb) if t >= _tb else -1, extra_front=front)

def s_drop(ctx, t, lt):
    cam = (0.95 + lt*0.02, 120 + lt*15, 120 + lt*20)
    tip = crash_tip(t)
    def front(rx, ry, a):
        bricks(ctx, WX1, FL - 150, t - _tw, n=18, seed=2)
        ft = (rx + LL*math.cos(a), ry + LL*math.sin(a))
        dust(ctx, ft[0], SY, t - _tl, seed=4)
        if tip < 1:
            cx_, cy_ = chimney_top(rx, ry, LL, a); smoke(ctx, cx_, cy_, t, n=5, s=0.8)
    station_section(ctx, cam, t, crash_fx(t), tip, broken=1.0, smashed=5.0, extra_front=front)

FINAL_FX = LL - C_END + WX1

def tripod_cam(ctx, x, gy, s, flash):
    ctx.set_source_rgb(*hexc('#6b4a32')); ctx.set_line_width(7*s)
    for dx in (-40, 0, 40): ctx.move_to(x, gy - 200*s); ctx.line_to(x + dx*s, gy); ctx.stroke()
    ctx.rectangle(x - 55*s, gy - 290*s, 90*s, 90*s); fill_ink(ctx, hexc('#4a3226'), 4)
    ctx.rectangle(x - 85*s, gy - 268*s, 30*s, 46*s); fill_ink(ctx, hexc(DARK), 4)
    if flash > 0:
        ctx.arc(x - 20*s, gy - 330*s, 60*s*(1 + flash), 0, 6.3); ctx.set_source_rgba(1, 1, 0.85, 0.85*(1 - flash)); ctx.fill()

def s_crowd(ctx, t, lt):
    cam = (0.97 + lt*0.02, 300, 180)
    tph = lt_of(8, "Photographers")
    def st():
        pass
    def front(rx, ry, a):
        crowd = [(640, '#41506b', 'top', 0.0), (790, '#8a4b3a', 'bonnet', 0.15), (940, '#4f6b4a', 'bowler', 0.3)]
        for i, (xf, coat, hat, d) in enumerate(crowd):
            k = sstep((lt - d)/1.3)
            x = lerp(xf + 700, xf, k)
            person(ctx, x, 1800, 300, coat, hat, 'shock', run=(t*11 + i if k < 0.98 else None), look=-1,
                   arms=((-2.3, 2.3) if k >= 0.98 and i % 2 == 0 else None))
            shadow(ctx, x, 1800, 55)
        k = sstep((lt - tph)/0.8)
        if k > 0:
            x = lerp(1900, 1220, k)
            fl = ((lt - tph - 0.9) % 0.9)/0.9 if lt > tph + 0.9 else 0
            tripod_cam(ctx, x - 100, 1800, 0.9, fl)
            person(ctx, x, 1800, 320, '#2c2a2e', 'bowlerm', 'smile', run=(t*14 if k < 0.98 else None), look=-1)
            shadow(ctx, x, 1800, 60)
    station_section(ctx, cam, t, FINAL_FX, 1.0, broken=1.0, smashed=5.0, extra_front=front)

# ---------------------------------------------------------------- inside: the carriages are fine
def s_lucky(ctx, t, lt):
    cam = (1.05 + lt*0.03, -480, -80)
    def front(rx, ry, a):
        ctx.rectangle(-3000, FL - 2, 3000 + WX0, 170); fill_ink(ctx, hexc('#cfc2a4'), 4)
        ctx.rectangle(-3000, FL - 2, 3000 + WX0, 16); fill_ink(ctx, hexc('#efe6cc'), 3)
        for i, (x0, coat, hat) in enumerate(((-200, '#41506b', 'top'), (0, '#c9665a', 'bonnet'), (200, '#4f6b4a', 'bowler'), (400, '#6b3f5a', 'bonnet'))):
            k = sstep((lt - 0.2 - i*0.25)/1.6)
            x = x0 - 80*k
            person(ctx, x, FL + 140, 250, coat, hat, 'smile', run=(t*9 + i if 0 < k < 0.98 else None), look=-1,
                   arms=((-1.6, 0.2) if i == 0 and k > 0.98 else None))
            shadow(ctx, x, FL + 140, 45)
    station_section(ctx, cam, t, FINAL_FX, 1.0, broken=1.0, smashed=5.0, extra_front=front)

# ---------------------------------------------------------------- the square below
def kiosk(ctx, x, gy, s, closed=False, t=0.0):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    ctx.rectangle(-110, -340, 220, 340); fill_ink(ctx, hexc(KIOSK), 5)
    if closed:
        ctx.rectangle(-90, -300, 180, 160); fill_ink(ctx, hexc('#5c6068'), 4)
        ctx.set_source_rgba(0, 0, 0, 0.3); ctx.set_line_width(3)
        for k in range(1, 8): ctx.move_to(-90, -300 + k*20); ctx.line_to(90, -300 + k*20); ctx.stroke()
    else:
        ctx.rectangle(-90, -300, 180, 160); fill_ink(ctx, hexc('#4a4250'), 4)
        for k, c in enumerate(('#f6f0e2', '#efe0c0', '#f6f0e2')):
            ctx.rectangle(-80 + k*58, -290, 50, 70); fill_ink(ctx, hexc(c), 2.5)
            ctx.set_source_rgba(0, 0, 0, 0.35); ctx.set_line_width(2)
            for j in range(4): ctx.move_to(-74 + k*58, -275 + j*13); ctx.line_to(-38 + k*58, -275 + j*13); ctx.stroke()
        ctx.rectangle(-100, -150, 200, 18); fill_ink(ctx, hexc('#6b4a32'), 3)
    ctx.move_to(-140, -340); ctx.curve_to(-120, -470, 120, -470, 140, -340); ctx.close_path(); fill_ink(ctx, hexc('#2f4f3c'), 5)
    ctx.arc(0, -460, 16, 0, 6.3); fill_ink(ctx, hexc(BRASS), 3)
    ctx.restore()

def square_bg(ctx, cam, skyfn, dusk=False):
    layer(ctx, cam, 0.2, lambda: (skyfn(ctx), cloud(ctx, 860, 260, 0.8, (1, 0.85, 0.8) if dusk else (1, 1, 1))))
    def mid():
        street(ctx, 1500)
        ctx.rectangle(-3000, -3000, 3000 + 420, 4500); fill_ink(ctx, hexc(STONE), 5)
        ctx.set_source_rgba(0, 0, 0, 0.1); ctx.set_line_width(3)
        for r in range(-20, 26):
            yy = r*70; ctx.move_to(-3000, yy); ctx.line_to(420, yy); ctx.stroke()
            for xx in range(-600 + (r % 2)*70, 420, 140): ctx.move_to(xx, yy); ctx.line_to(xx, yy + 70); ctx.stroke()
        ctx.rectangle(-3000, 1380, 3000 + 440, 120); fill_ink(ctx, hexc(STONE2), 4)
        if dusk:
            ctx.rectangle(-3000, -3000, 9000, 9000); ctx.set_source_rgba(0.15, 0.1, 0.35, 0.3); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_unlucky(ctx, t, lt):
    cam = (1.02 + lt*0.04, 0, -40)
    square_bg(ctx, cam, sky_day)
    tf = 0.9
    def fg():
        kiosk(ctx, 680, 1640, 1.15)
        shadow(ctx, 680, 1640, 150)
        bricks(ctx, 440, 150, (lt - tf)*0.8, n=16, spread=0.9, seed=11, vx=0.35)
        dust(ctx, 620, 1600, lt - tf - 0.9, r=320, seed=6, a=0.7)
    layer(ctx, cam, 1.0, fg)

# ---------------------------------------------------------------- analogy
def trolley(ctx, x, y, s, ang, spin=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    for wx in (-110, 90):
        ctx.arc(wx, -22, 22, 0, 6.3); fill_ink(ctx, hexc(DARK), 4)
        ctx.arc(wx, -22, 8, 0, 6.3); ctx.set_source_rgb(*hexc('#9aa3ad')); ctx.fill()
    ctx.move_to(-130, -60); ctx.line_to(110, -60); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    for (bx, bw, bh, c) in ((-120, 90, 110, '#c9a46a'), (-25, 80, 150, '#b5523b'), (60, 70, 90, '#3d6fa3'), (-80, 70, 70, '#d9a441')):
        ctx.rectangle(bx, -70 - bh - (60 if c == '#d9a441' else 0), bw, bh); fill_ink(ctx, hexc(c), 4)
    ctx.move_to(-150, -230); ctx.line_to(130, -230); ctx.line_to(110, -70); ctx.line_to(-130, -70); ctx.close_path()
    ctx.set_source_rgba(0.75, 0.78, 0.82, 0.25); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    ctx.set_line_width(3)
    for k in range(1, 7): ctx.move_to(-150 + k*40, -230); ctx.line_to(-130 + k*35, -70); ctx.stroke()
    ctx.move_to(-150, -230); ctx.line_to(-200, -260); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()
    ctx.move_to(-205, -280); ctx.line_to(-195, -240); ctx.set_source_rgb(*hexc(RED)); ctx.set_line_width(14); ctx.stroke()
    ctx.restore()

SLOPE = 0.22
def slope_y(x): return 1180 + x*SLOPE
def s_trolley(ctx, t, lt):
    cam = (1.0 + lt*0.02, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 200, 280, 0.9)))
    def far():
        for i in range(-3, 14): ctx.arc(i*110, 980 - 30*abs(math.sin(i)), 70, 0, 6.3); fill_ink(ctx, hexc('#4f8a5b'), 3)
        ctx.rectangle(-3000, 980, 9000, 3000); ctx.set_source_rgb(*hexc('#7fa86a')); ctx.fill()
    layer(ctx, cam, 0.5, far)
    ang = math.atan(SLOPE)
    def mid():
        ctx.move_to(-3000, slope_y(-3000)); ctx.line_to(6000, slope_y(6000)); ctx.line_to(6000, 5000); ctx.line_to(-3000, 5000); ctx.close_path()
        fill_ink(ctx, hexc('#8d8478'), 5)
        for k in range(-4, 14):
            x = k*150; ctx.move_to(x, slope_y(x) + 60); ctx.line_to(x + 70, slope_y(x + 70) + 60)
            ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(8); ctx.stroke()
        tt = max(0, lt - 0.3)
        x = 440 + 25*tt + 8*tt*tt
        trolley(ctx, x, slope_y(x), 1.0, ang, spin=x/22)
        px = 100 + 65*tt
        person(ctx, px, slope_y(px) + 4, 420, '#c9665a', 'cap', 'strain' if tt > 1 else 'shock', run=t*12, lean=0.18, arms=(-0.1, 1.5))
        shadow(ctx, px, slope_y(px) + 4, 70)
    layer(ctx, cam, 1.0, mid)

def s_double(ctx, t, lt):
    cam = (1.0 + lt*0.02, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 800, 240, 0.8)))
    tb = 1.2                  # both start braking at the post
    def run(y, v, acc):
        dt = lt - tb
        if dt < 0: return 260 + v*dt, False, v
        tst = v/acc
        d = min(dt, tst)
        return 260 + v*d - acc*d*d/2, dt < tst, v - acc*d
    def mid():
        ctx.rectangle(-3000, 300, 9000, 5000); ctx.set_source_rgb(*hexc('#7fa86a')); ctx.fill()
        for y in (1020, 1620):
            ctx.rectangle(-3000, y - 4, 9000, 30); fill_ink(ctx, hexc('#9a8c78'), 3)
            ctx.rectangle(-3000, y - 6, 9000, 8); ctx.set_source_rgb(*hexc('#5c6068')); ctx.fill()
        # the braking post
        ctx.rectangle(250, 520, 14, 1160); fill_ink(ctx, hexc('#efeae0'), 3)
        ctx.arc(257, 520, 30, 0, 6.3); fill_ink(ctx, hexc('#c94f5f'), 4)
        L = 300; acc = 500
        for (y, v, seed) in ((1016, 350, 1), (1616, 700, 2)):
            fx, braking, vel = run(y, v, acc)
            cx_, cy_ = chimney_top(fx - L, y, L, 0)
            smoke(ctx, cx_, cy_, t, n=5, s=0.6, a=0.6*clamp(vel/350))
            tender(ctx, fx - L, y, L/100)
            loco(ctx, fx - L, y, L, 0, spin=fx/(12.5*L/100), sparks=1.0 if braking else 0.0, t=t)
            if lt > tb + v/acc:
                ctx.rectangle(fx + 20, y - 200, 10, 200); fill_ink(ctx, hexc('#efeae0'), 3)
                ctx.move_to(fx + 30, y - 200); ctx.line_to(fx + 90, y - 180); ctx.line_to(fx + 30, y - 160); ctx.close_path(); fill_ink(ctx, hexc('#d9a441'), 3)
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- quiet aftermath
def flowers(ctx, x, y):
    rnd = random.Random(5)
    for k in range(9):
        fx = x + rnd.uniform(-90, 90); fy = y - rnd.uniform(10, 60)
        ctx.move_to(fx, y); ctx.line_to(fx, fy); ctx.set_source_rgb(*hexc('#3f7a4b')); ctx.set_line_width(5); ctx.stroke()
        ctx.arc(fx, fy, 15, 0, 6.3); fill_ink(ctx, hexc(rnd.choice(['#f6f0e2', '#c94f5f', '#e8c0c8'])), 3)

def s_sad(ctx, t, lt):
    cam = (1.0 + lt*0.015, 0, -40)
    square_bg(ctx, cam, sky_dusk, dusk=True)
    def fg():
        kiosk(ctx, 680, 1640, 1.15, closed=True)
        shadow(ctx, 680, 1640, 150)
        flowers(ctx, 680, 1700)
        ph = (lt*0.35) % 1
        ctx.save(); ctx.translate(300 + ph*700, 1760 - 40*math.sin(ph*math.pi)); ctx.rotate(ph*2)
        ctx.rectangle(-45, -30, 90, 60); fill_ink(ctx, hexc('#efe8d8'), 3); ctx.restore()
        ctx.rectangle(-3000, -3000, 9000, 9000); ctx.set_source_rgba(0.12, 0.08, 0.3, 0.18); ctx.fill()
    layer(ctx, cam, 1.0, fg)

# ---------------------------------------------------------------- fines, horses, winch
def courtroom(ctx, t, lt, tg):
    cam = (1.04 + lt*0.04, 0, 0)
    def mid():
        ctx.rectangle(-3000, -3000, 9000, 9000); ctx.set_source_rgb(*hexc('#7a4f32')); ctx.fill()
        ctx.set_source_rgba(0.2, 0.1, 0.05, 0.3); ctx.set_line_width(5)
        for k in range(-5, 20): ctx.rectangle(k*180 + 20, 300, 150, 700); ctx.stroke()
        ctx.rectangle(-3000, 1560, 9000, 3000); fill_ink(ctx, hexc('#5a3a22'), 5)
        hit = lt > tg
        def gavel(ctx, ex, ey, hh):
            ctx.move_to(ex, ey); ctx.line_to(ex + hh*0.5, ey - hh*0.3); ctx.set_source_rgb(*hexc('#6b4a32')); ctx.set_line_width(hh*0.1); ctx.stroke()
            ctx.save(); ctx.translate(ex + hh*0.5, ey - hh*0.3); ctx.rotate(-0.55); rrect(ctx, -hh*0.12, -hh*0.25, hh*0.24, hh*0.5, hh*0.05); fill_ink(ctx, hexc('#6b4a32'), 3); ctx.restore()
        person(ctx, 330, 1200, 620, '#1f1d22', 'glasses', 'stern', arms=(-0.1, lerp(2.4, 1.2, sstep((lt - tg + 0.25)/0.25))), look=1, prop=gavel)
        ctx.rectangle(40, 900, 600, 660); fill_ink(ctx, hexc('#6b4226'), 5)
        ctx.rectangle(20, 880, 640, 40); fill_ink(ctx, hexc('#8a5a32'), 4)
        person(ctx, 840, 1760, 560, '#3d4f6b', 'cap', 'sniff', look=-1, arms=(-0.3, 0.3))
        shadow(ctx, 840, 1760, 100)
    layer(ctx, cam, 1.0, mid)

def horse(ctx, x, gy, s, t, strain=1.0):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k, lx in enumerate((-70, -45, 55, 80)):
        a = (0.35 if k < 2 else -0.25)*strain + 0.08*math.sin(t*8 + k)
        ctx.move_to(lx, -110); ctx.line_to(lx - math.sin(a)*110, 0); ctx.set_source_rgb(*hexc('#4a2e1e')); ctx.set_line_width(18); ctx.stroke()
    ctx.move_to(-100, -150); ctx.curve_to(-150, -130, -150, -60, -140, -40); ctx.set_source_rgb(*hexc('#2a1a12')); ctx.set_line_width(12); ctx.stroke()
    ctx.save(); ctx.translate(0, -150); ctx.scale(1, 0.48); ctx.arc(0, 0, 115, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#8a5a32'), 5)
    ctx.move_to(70, -180); ctx.line_to(120, -260); ctx.line_to(160, -240); ctx.line_to(115, -150); ctx.close_path(); fill_ink(ctx, hexc('#8a5a32'), 5)
    ctx.save(); ctx.translate(165, -245); ctx.rotate(0.5); ctx.scale(1, 0.55); ctx.arc(0, 0, 45, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#8a5a32'), 5)
    ctx.arc(160, -262, 6, 0, 6.3); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(118, -262); ctx.line_to(78, -185); ctx.set_source_rgb(*hexc('#2a1a12')); ctx.set_line_width(14); ctx.stroke()
    ctx.restore()

def s_winch(ctx, t, lt):
    tg = 0.75
    th = lt_of(14, "Fourteen") - 0.1
    if lt < th:
        courtroom(ctx, t, lt, tg); return
    l2 = lt - th
    tw = lt_of(14, "it took") - th
    cam = (0.85 + l2*0.015, 330, 140)
    def front(rx, ry, a):
        nose = (rx + LL*math.cos(a), ry + LL*math.sin(a))
        hook_y = lerp(-500, ry - 60, sstep((l2 - tw)/0.8))
        ctx.move_to(rx + 40, -2000); ctx.line_to(rx + 40, hook_y); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
        ctx.rectangle(rx + 10, hook_y - 120, 60, 90); fill_ink(ctx, hexc('#5c6068'), 4)
        ctx.arc(rx + 40, hook_y + 10, 30, -0.3, math.pi*1.1); ctx.set_source_rgb(*INK); ctx.set_line_width(16); ctx.stroke()
        # team of horses pulling to the right; a rope from the nose
        hx0 = 980
        hy = 1780
        ctx.move_to(nose[0] + 40, nose[1] - 60); ctx.line_to(hx0 - 40, hy - 110); ctx.line_to(hx0 + 1800, hy - 110)
        ctx.set_source_rgb(*hexc('#c9a46a')); ctx.set_line_width(9); ctx.stroke()
        for k in range(2):
            horse(ctx, hx0 + 40 + k*280, hy, 0.75, t + k*0.7, 1.0)
            shadow(ctx, hx0 + 40 + k*280, hy, 95)
    station_section(ctx, cam, t, FINAL_FX, 1.0, broken=1.0, smashed=5.0, extra_front=front)

# ---------------------------------------------------------------- the textbook
SEPIA = (0.55, 0.42, 0.25)
def mini_photo(ctx, x, y, w, h):
    ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip()
    ctx.translate(x, y); ctx.scale(w/700, h/900); ctx.translate(-260, -700)
    ctx.set_source_rgb(*mixc((0.85, 0.82, 0.75), SEPIA, 0.5)); ctx.paint()
    ctx.rectangle(WX0, 600, 60, SY - 600); fill_ink(ctx, mixc(hexc(STONE), SEPIA, 0.55), 4)
    ctx.rectangle(-3000, FL, 3000 + WX1, 2000); ctx.set_source_rgb(*mixc(hexc(STONE2), SEPIA, 0.55)); ctx.fill()
    ctx.rectangle(WX1, SY, 3000, 2000); ctx.set_source_rgb(*mixc(hexc('#8d8478'), SEPIA, 0.55)); ctx.fill()
    rx, ry, a = engine_pose(FINAL_FX, 1.0)
    tender(ctx, rx, ry, UU, -math.asin(clamp((FL - ry)/LT, 0, 0.9)), tone=SEPIA)
    loco(ctx, rx, ry, LL, a, tone=SEPIA)
    ctx.restore()

def s_book(ctx, t, lt):
    cam = (1.0 + lt*0.015, 0, -60)
    te = lt_of(15, "errors")
    def mid():
        ctx.rectangle(-3000, -3000, 9000, 9000); ctx.set_source_rgb(*hexc('#e3d3b0')); ctx.fill()
        ctx.set_source_rgba(0.6, 0.45, 0.3, 0.25)
        for k in range(-10, 30): ctx.rectangle(k*80, -3000, 40, 5000); ctx.fill()
        # student behind the desk
        person(ctx, 730, 1320, 760, '#4f6b4a', 'glasses', 'bored' if lt > te else 'smile', look=(0 if lt > te else -1), arms=(-0.25, 0.25))
        ctx.rectangle(-3000, 1180, 9000, 3000); fill_ink(ctx, hexc('#8a5a32'), 5)
        ctx.rectangle(-3000, 1180, 9000, 30); ctx.set_source_rgba(1, 1, 1, 0.15); ctx.fill()
        # the textbook slides in
        k = sstep(lt/0.9)
        bx = lerp(-700, 140, k)
        ctx.save(); ctx.translate(bx + 240, 1420); ctx.rotate(-0.06); ctx.scale(0.88, 0.88)
        rrect(ctx, -270, -350, 540, 700, 14); fill_ink(ctx, hexc('#2f4f6b'), 6)
        ctx.rectangle(-270, -350, 40, 700); ctx.set_source_rgba(0, 0, 0, 0.25); ctx.fill()
        ctx.rectangle(-180, -270, 380, 470); fill_ink(ctx, hexc('#f6f0e2'), 5)
        mini_photo(ctx, -165, -255, 350, 440)
        ctx.rectangle(-170, 230, 360, 22); ctx.set_source_rgb(*hexc('#d9a441')); ctx.fill()
        ctx.restore()
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_setting), (T[2]-0.1, s_express), (T[3]-0.1, s_fast), (T[4]-0.1, s_brake),
         (T[5]-0.1, s_guard), (T[6]-0.1, s_snap), (T[7]-0.1, s_drop), (T[8]-0.1, s_crowd),
         (T[9]-0.1, s_lucky), (T[10]-0.1, s_unlucky), (T[11]-0.1, s_trolley), (T[12]-0.1, s_double),
         (T[13]-0.1, s_sad), (T[14]-0.1, s_winch), (T[15]-0.1, s_book), (END, None)]

_hk_wall = 0.45; _hk_land = 1.75
_t_gavel = T[14] - 0.1 + 0.75
_t_brk = T[10] - 0.1 + 0.9 + 0.9
KICKS = [(_hk_wall, 14), (_hk_land, 24), (_tb, 12), (_tw, 18), (_tl, 26), (_t_gavel, 10), (_t_brk, 9)]
RUMBLE = [(_hk_wall, _hk_land + 1.0, 2), (T[6]-0.1, _tw, 1.5), (_tw, _tl + 1.0, 3), (T[3]-0.1, T[5]-0.1, 1)]
