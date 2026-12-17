# ---------------------------------------------------------------- story: The bath toys lost at sea (North Pacific, 1992)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word); assert k >= 0, word
    return d["start"] + (d["end"]-d["start"])*k/len(txt)
def lt_of(i, word): return char_t(i, word) - (T[i] - 0.1)

FLASH_AT = [T[1] - 0.05]
KICKS = []; RUMBLE = []
TAU = 2*math.pi
TOYC = {'duck': '#ffd23e', 'beaver': '#e0473a', 'turtle': '#3f86d6', 'frog': '#57b548'}
KINDS = ('duck', 'beaver', 'turtle', 'frog')
BOXC = ['#b5523b', '#3d6fa3', '#d9a441', '#4f8a5b', '#8a5a9e', '#d97a3b', '#5c6b7a', '#c94f5f', '#3f8f8f']
CARD = '#c99a62'
DAYSEA = ('#7cc0da', '#2f7fa8'); STORMSEA = ('#5a7390', '#1f3450'); COLDSEA = ('#5f93ad', '#2b5a78')

# ---- helpers
def ell(ctx, x, y, rx, ry, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(rx, ry); ctx.new_sub_path(); ctx.arc(0, 0, 1, 0, TAU); ctx.restore()
def stroke(ctx, pts, w, col, outline=0):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for ww, c in (((w + outline*2, INK), (w, col)) if outline else ((w, col),)):
        ctx.move_to(*pts[0])
        for p in pts[1:]: ctx.line_to(*p)
        ctx.set_source_rgb(*c); ctx.set_line_width(ww); ctx.stroke()
def back(u, o=1.6):
    u = clamp(u); return 1 + (o+1)*(u-1)**3 + o*(u-1)**2
def poly(ctx, pts):
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.close_path()
def rnds(seed, n): r = random.Random(seed); return [r.random() for _ in range(n)]

# ---------------------------------------------------------------- hero element: the bath toys
def eye(ctx, x, y, r, face, look, blink):
    if blink or face == 'sleep':
        stroke(ctx, [(x - r, y), (x + r, y)], 6, INK); return
    if face == 'shock':
        ell(ctx, x, y, r*1.7, r*1.7); fill_ink(ctx, (1, 1, 1), 4); ell(ctx, x + look*r*0.7, y, r*0.75, r*0.75); ctx.set_source_rgb(*INK); ctx.fill(); return
    ell(ctx, x + look*r*0.5, y, r, r*1.1); ctx.set_source_rgb(*INK); ctx.fill()
    ell(ctx, x + look*r*0.5 + r*0.3, y - r*0.4, r*0.34, r*0.34); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    if face == 'bored':
        ctx.save(); ctx.rectangle(x - r*1.8, y - r*1.9, r*3.6, r*1.6); ctx.restore(); ctx.new_path()
        stroke(ctx, [(x - r*1.5, y - r*0.95), (x + r*1.5, y - r*0.95)], 6, INK)

def toy(ctx, kind, x, y, s=1.0, d=1, rot=0.0, fade=0.0, face='smile', look=0.0, blink=False, glasses=0.0, sy=1.0, wing=0.0):
    """plastic bath toy, about 210 wide and 190 tall at s=1. (x, y) = bottom centre, d = facing side"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s*d, s*sy)
    c = hexc(TOYC[kind])
    if kind != 'frog': c = mixc(c, hexc('#f5eedc'), fade*0.8)
    dk = mixc(c, (0.25, 0.1, 0.3), 0.25); hi = mixc(c, (1, 1, 1), 0.5); lw = 6
    if s < 0.2:    # far away: simple blob
        ell(ctx, 0, -55, 95, 55); fill_ink(ctx, c, 13)
        if kind != 'turtle': ell(ctx, 40, -130, 50, 48); fill_ink(ctx, c, 13)
        if kind == 'duck': poly(ctx, [(82, -150), (135, -130), (82, -112)]); ctx.set_source_rgb(*hexc('#f2862b')); ctx.fill()
        ctx.restore(); return
    if kind == 'duck':
        ctx.move_to(-108, -122); ctx.curve_to(-84, -84, -56, -92, -10, -98); ctx.line_to(70, -104)
        ctx.curve_to(112, -70, 100, 0, 40, 0); ctx.line_to(-46, 0); ctx.curve_to(-100, 0, -118, -60, -108, -122); ctx.close_path(); fill_ink(ctx, c, lw)
        ctx.save(); ctx.translate(16, -66); ctx.rotate(-wing); ctx.translate(-16, 66)
        ctx.move_to(22, -76); ctx.curve_to(10, -30, -50, -24, -78, -66); ctx.curve_to(-50, -62, -20, -88, 22, -76); ctx.close_path(); fill_ink(ctx, dk, 4.5); ctx.restore()
        if face == 'shock':
            ctx.move_to(86, -160); ctx.curve_to(110, -172, 134, -166, 140, -156); ctx.line_to(88, -140); ctx.close_path(); fill_ink(ctx, hexc('#f2862b'), 4.5)
            ctx.move_to(86, -130); ctx.curve_to(106, -108, 126, -110, 132, -118); ctx.line_to(88, -146); ctx.close_path(); fill_ink(ctx, hexc('#d96c1c'), 4.5)
        else:
            ctx.move_to(86, -158); ctx.curve_to(112, -162, 136, -152, 142, -138); ctx.curve_to(128, -122, 106, -116, 86, -118); ctx.close_path(); fill_ink(ctx, hexc('#f2862b'), 4.5)
            ctx.move_to(92, -136); ctx.curve_to(108, -130, 124, -132, 138, -139); ctx.set_source_rgb(*INK); ctx.set_line_width(3.5); ctx.stroke()
        ell(ctx, 45, -144, 54, 52); fill_ink(ctx, c, lw)
        ell(ctx, 24, -170, 15, 9, -0.6); ctx.set_source_rgb(*hi); ctx.fill()
        ex, ey = 64, -152
    elif kind == 'beaver':
        ctx.save(); ctx.translate(-70, -26); ctx.rotate(-0.28)
        ell(ctx, -42, 0, 50, 22); fill_ink(ctx, dk, 5); ctx.set_source_rgba(0, 0, 0, 0.3); ctx.set_line_width(3)
        for k in range(3): ctx.move_to(-70 + k*20, -12); ctx.line_to(-58 + k*20, 12)
        ctx.stroke(); ctx.restore()
        ctx.move_to(-80, -10); ctx.curve_to(-96, -90, -30, -124, 20, -116); ctx.curve_to(96, -110, 98, 0, 50, 0); ctx.line_to(-60, 0); ctx.close_path(); fill_ink(ctx, c, lw)
        ell(ctx, 40, -50, 30, 36); ctx.set_source_rgb(*hi); ctx.fill()
        for e in (4, 78): ell(ctx, e, -178, 16, 16); fill_ink(ctx, c, 5)
        ell(ctx, 42, -134, 58, 50); fill_ink(ctx, c, lw)
        for k in (0, 1): rrect(ctx, 60 + k*14, -110, 14, 24, 3); fill_ink(ctx, hexc('#fff6dd'), 3)
        ell(ctx, 73, -120, 32, 20); ctx.set_source_rgb(*hi); ctx.fill()
        ell(ctx, 88, -134, 14, 10); ctx.set_source_rgb(*INK); ctx.fill()
        if face == 'shock': ell(ctx, 70, -100, 12, 12); fill_ink(ctx, hexc('#5a1f2a'), 3)
        ex, ey = 54, -150
    elif kind == 'turtle':
        for fx, r in ((-66, 0.5), (52, -0.5)): ell(ctx, fx, -14, 36, 16, r); fill_ink(ctx, mixc(c, (1, 1, 1), 0.35), 5)
        poly(ctx, [(-92, -44), (-128, -22), (-88, -20)]); fill_ink(ctx, mixc(c, (1, 1, 1), 0.35), 5)
        ell(ctx, 104, -88, 42, 38); fill_ink(ctx, mixc(c, (1, 1, 1), 0.35), lw)
        ctx.move_to(-104, -34); ctx.curve_to(-96, -168, 76, -168, 86, -34); ctx.close_path(); fill_ink(ctx, c, lw)
        for hx, hy, r in ((-10, -96, 27), (-58, -70, 18), (40, -70, 18)):
            poly(ctx, [(hx + r*math.cos(a*TAU/6), hy + r*0.85*math.sin(a*TAU/6)) for a in range(6)]); ctx.set_source_rgb(*dk); ctx.fill()
        rrect(ctx, -112, -42, 206, 22, 11); fill_ink(ctx, hi, 5)
        if face == 'shock': ell(ctx, 122, -70, 9, 10); fill_ink(ctx, hexc('#5a1f2a'), 3)
        else: ctx.arc(112, -84, 20, 0.3, 1.9); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        ex, ey = 114, -98
    else:
        for e in (-1, 1): ell(ctx, e*72, -32, 34, 34); fill_ink(ctx, dk, 5); ell(ctx, e*60, -6, 36, 12); fill_ink(ctx, c, 5)
        ell(ctx, 0, -54, 70, 54); fill_ink(ctx, c, lw)
        ell(ctx, 0, -40, 44, 36); ctx.set_source_rgb(*mixc(c, (1, 1, 0.8), 0.6)); ctx.fill()
        for e in (-1, 1): ell(ctx, e*42, -152, 26, 26); fill_ink(ctx, c, lw)
        ell(ctx, 0, -112, 82, 48); fill_ink(ctx, c, lw)
        if face == 'shock': ell(ctx, 0, -98, 24, 18); fill_ink(ctx, hexc('#5a1f2a'), 4)
        else: ctx.move_to(-50, -112); ctx.curve_to(-30, -84, 30, -84, 50, -112); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        for e in (-1, 1): ell(ctx, e*42, -150, 18, 18); ctx.set_source_rgb(1, 1, 1); ctx.fill(); eye(ctx, e*42, -150, 10, face, look*d, blink)
        ex, ey = 0, -150
    if kind != 'frog': eye(ctx, ex, ey, 10, face, look*d, blink)
    if glasses > 0:
        ctx.save(); ctx.translate(0, -420*(1 - back(glasses, 1.0)))
        pair = [(-42, -150), (42, -150)] if kind == 'frog' else [(ex - 30, ey), (ex + 18, ey)]
        r = 29 if kind == 'frog' else 23
        for gx, gy in pair: ell(ctx, gx, gy, r, r); ctx.set_source_rgba(0.85, 0.95, 1, 0.35); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
        if kind == 'frog': stroke(ctx, [(-13, -150), (13, -150)], 7, INK)
        else: stroke(ctx, [(ex - 53, ey), (ex - 80, ey - 8)], 6, INK)
        ctx.restore()
    ctx.restore()

# ---------------------------------------------------------------- sea
class Sea:
    """stack of wave rows from the horizon to the viewer. toys ride a row, the row's own water hides their bottoms"""
    def __init__(s, y0, y1, n, cols, amp=(3, 24), wl=(60, 210), sp=1.6, pw=1.35):
        s.y0, s.y1, s.n, s.cols, s.amp, s.wl, s.sp, s.pw = y0, y1, n, [hexc(c) for c in cols], amp, wl, sp, pw
    def u(s, i): return i/(s.n - 1)
    def base(s, i): return lerp(s.y0, s.y1, s.u(i)**s.pw)
    def y(s, i, x, t):
        u = s.u(i); a = lerp(*s.amp, u); L = lerp(*s.wl, u)
        return s.base(i) + a*(math.sin(x/L + t*s.sp + i*1.7) + 0.35*math.sin(x/(L*0.43) - t*s.sp*1.3 + i))
    def slope(s, i, x, t): return (s.y(i, x + 12, t) - s.y(i, x - 12, t))/24
    def band(s, ctx, i, t):
        u = s.u(i); step = 24 if i > 2 else 14
        ctx.move_to(-700, 4200)
        for x in range(-700, 1801, step): ctx.line_to(x, s.y(i, x, t))
        ctx.line_to(1800, 4200); ctx.close_path()
        c = mixc(s.cols[0], s.cols[1], u); ctx.set_source_rgb(*c); ctx.fill()
        for x in range(-700, 1801, step): (ctx.move_to if x == -700 else ctx.line_to)(x, s.y(i, x, t) + 2)
        ctx.set_source_rgb(*mixc(c, (1, 1, 1), 0.5)); ctx.set_line_width(lerp(2.5, 8, u)); ctx.stroke()
        for x in range(-700, 1801, step): (ctx.move_to if x == -700 else ctx.line_to)(x, s.y(i, x, t) - lerp(1, 4, u))
        ctx.set_source_rgba(*INK, 0.85); ctx.set_line_width(lerp(1.5, 4, u)); ctx.stroke()
    def draw(s, ctx, t, item=None):
        for i in range(s.n):
            if item: item(i)
            s.band(ctx, i, t)
    def float(s, ctx, i, t, kind, x, sc, sink=0.2, **kw):
        toy(ctx, kind, x, s.y(i, x, t) + 190*sc*sink, sc, rot=clamp(s.slope(i, x, t)*0.7, -0.3, 0.3) + kw.pop('rot', 0), **kw)

def splash(ctx, x, y, u, s=1.0, n=9, seed=1, col=(1, 1, 1)):
    if not 0 < u < 1: return
    r = random.Random(seed); n = int(n*1.7)
    if u < 0.62:      # foam mound
        q = math.sin(math.pi*clamp(u*1.1 + 0.12))
        F = []
        for k in range(11):
            e_ = abs(k - 5)/5; F.append((x + 98*math.sin((k - 5)/5*math.pi/2)*s*(1 + 0.35*u), y + 8*s*e_ - (34*(1 - e_**1.6) + 18*r.random())*s*q, (32 - 17*e_**2)*s*(0.25 + 0.75*q)*(0.85 + 0.3*r.random())))
        for px, py, R_ in F: ell(ctx, px, py, R_ + 3.5, R_ + 3.5); ctx.set_source_rgba(*INK, 1); ctx.fill()
        for px, py, R_ in F: ell(ctx, px, py, R_, R_); ctx.set_source_rgb(*col); ctx.fill()
    for k in range(n):
        a = -math.pi/2 + (k/(n-1) - 0.5)*2.3 + r.uniform(-0.12, 0.12); v = r.uniform(90, 330)*s; sz = r.uniform(0.4, 1.05)
        px = x + math.cos(a)*v*u; py = y + math.sin(a)*v*1.5*u + 330*s*u*u
        if u < 0.1: continue
        f = clamp((1 - u)*3); z = min(s, 1.5)*sz; ell(ctx, px, py, 11*z, 15*z); ctx.set_source_rgba(*col, 0.95*f); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 0.5*f); ctx.set_line_width(2.5); ctx.stroke()

def day(ctx, t=0):
    sky(ctx, '#3e7fd2', '#c4dcf0', -400, 1200); cloud(ctx, 110 + t*7, 360, 1.1); cloud(ctx, 740 + t*7, 230, 0.9)
def grey(ctx, t=0):
    sky(ctx, '#7f93ad', '#d3dbe2', -400, 1200); cloud(ctx, 60 + t*7, 330, 1.2, (0.9, 0.92, 0.95)); cloud(ctx, 700 + t*7, 250, 1.1, (0.88, 0.9, 0.94))

def rain(ctx, t, n=90, a=0.45, slant=0.35):
    ctx.set_source_rgba(0.85, 0.92, 1, a); ctx.set_line_width(4); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    r = random.Random(9)
    for k in range(n):
        x = r.uniform(-200, 1500); y = (r.random()*2200 + t*2100*r.uniform(0.85, 1.15)) % 2200 - 150
        ctx.move_to(x - y*slant*0.4, y); ctx.line_to(x - y*slant*0.4 - 60*slant, y + 60)
    ctx.stroke()

def mountains(ctx, gy, hgt, col, seed=1, snow=True, step=330):
    rnd = random.Random(seed); x = -1400; pts = []
    while x < 2600: pts.append((x, rnd.uniform(0.6, 1.0)*hgt)); x += step*rnd.uniform(0.8, 1.2)
    ctx.move_to(-1800, gy + 2000); ctx.line_to(-1800, gy)
    for i, (px, h) in enumerate(pts):
        ctx.line_to(px, gy - h)
        if i + 1 < len(pts): ctx.line_to((px + pts[i+1][0])/2 + 20, gy - min(h, pts[i+1][1])*0.42)
    ctx.line_to(3000, gy); ctx.line_to(3000, gy + 2000); ctx.close_path(); fill_ink(ctx, hexc(col), 4.5)
    if snow:
        for i, (px, h) in enumerate(pts):
            if 0 < i < len(pts) - 1:
                lx = (px + pts[i-1][0])/2 + 20; ly = min(h, pts[i-1][1])*0.42; rx = (px + pts[i+1][0])/2 + 20; ry = min(h, pts[i+1][1])*0.42
                a = (lerp(px, lx, .34), gy - lerp(h, ly, .34)); b = (lerp(px, rx, .34), gy - lerp(h, ry, .34))
                poly(ctx, [(px, gy - h), a, (lerp(a[0], b[0], 0.3), a[1] - 14), (lerp(a[0], b[0], 0.5), max(a[1], b[1]) + 12), (lerp(a[0], b[0], 0.72), b[1] - 10), b]); fill_ink(ctx, (0.97, 0.98, 1), 3.5)
def pine(ctx, x, gy, h, col='#3f6b4a', lw=3.5):
    ctx.rectangle(x - h*0.035, gy - h*0.14, h*0.07, h*0.15); fill_ink(ctx, hexc('#6b4a33'), lw)
    for k in range(3):
        w = h*(0.27 - 0.065*k); yb = gy - h*(0.12 + 0.25*k)
        ctx.move_to(x, yb - h*0.40); ctx.line_to(x + w, yb); ctx.curve_to(x + w*0.4, yb + h*0.03, x - w*0.4, yb + h*0.03, x - w, yb); ctx.close_path()
        fill_ink(ctx, mixc(hexc(col), (1, 1, 1), 0.05*k), lw)
def forest(ctx, gy, h=170, col='#3f6b4a', seed=2, step=80):
    rnd = random.Random(seed); ctx.rectangle(-1800, gy - 20, 5200, 2000); fill_ink(ctx, hexc(col), 3.5)
    for i in range(int(3400/step)): pine(ctx, -1100 + i*step + rnd.uniform(-18, 18), gy + rnd.uniform(-12, 22), h*rnd.uniform(0.75, 1.2), col, 3)

def beach(ctx, t, y, c0='#ead3a0', c1='#cfa96e', seed=3):
    """sand in the foreground with a foam edge that breathes"""
    e = lambda x: y + 26*math.sin(t*1.5) + 14*math.sin(x/120 + t*0.8) + 8*math.sin(x/47 - t)
    for off, col in ((-34, '#ffffff'), (0, None)):
        ctx.move_to(-700, 4200)
        for x in range(-700, 1801, 20): ctx.line_to(x, e(x) + off)
        ctx.line_to(1800, 4200); ctx.close_path()
        if col: ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()
        else:
            g = cairo.LinearGradient(0, y, 0, y + 900); g.add_color_stop_rgb(0, *mixc(hexc(c1), (0.3, 0.25, 0.3), 0.2)); g.add_color_stop_rgb(0.12, *hexc(c0)); g.add_color_stop_rgb(1, *hexc(c1))
            ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    r = random.Random(seed)
    for k in range(60):
        x, yy = r.uniform(-200, 1280), y + 90 + r.random()*800
        ell(ctx, x, yy, r.uniform(4, 11), r.uniform(3, 6)); ctx.set_source_rgba(0.4, 0.28, 0.15, 0.35); ctx.fill()

# ---------------------------------------------------------------- props
def cont_side(ctx, x, y, w, h, col, lw=4):
    ctx.rectangle(x, y - h, w, h); fill_ink(ctx, hexc(col), lw)
    ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(max(2, w*0.012))
    n = 9
    for k in range(1, n): ctx.move_to(x + w*k/n, y - h*0.9); ctx.line_to(x + w*k/n, y - h*0.1)
    ctx.stroke()
def cont_end(ctx, w, h, col):
    """container door end, centred on (0, 0)"""
    ctx.rectangle(-w/2, -h/2, w, h); fill_ink(ctx, hexc(col), 5)
    ctx.set_source_rgba(*INK, 0.8); ctx.set_line_width(4); ctx.move_to(0, -h/2); ctx.line_to(0, h/2); ctx.stroke()
    for d in (-1, 1): stroke(ctx, [(d*w*0.2, -h*0.38), (d*w*0.2, h*0.38)], 5, mixc(hexc(col), (1, 1, 1), 0.55)); stroke(ctx, [(d*w*0.2, 0), (d*w*0.09, 0)], 5, mixc(hexc(col), (1, 1, 1), 0.55))

def ship(ctx, x, wl, L, rot=0.0, t=0):
    """container ship, side view, facing right; (x, wl) = middle of the waterline"""
    ctx.save(); ctx.translate(x, wl); ctx.rotate(rot); ctx.scale(L/1000, L/1000)
    r = random.Random(4)
    for c in range(8):
        for k in range(4 if c < 7 else 3): cont_side(ctx, -250 + c*88, -105 - k*42, 86, 42, BOXC[r.randrange(len(BOXC))], 3.5)
    ctx.rectangle(-430, -330, 130, 230); fill_ink(ctx, hexc('#f1ece0'), 5)
    ctx.rectangle(-450, -378, 180, 54); fill_ink(ctx, hexc('#f1ece0'), 5)
    for k in range(5): ctx.rectangle(-438 + k*33, -366, 24, 26); fill_ink(ctx, hexc('#3b4a63'), 3)
    for a in range(3):
        for b in range(3): ctx.rectangle(-416 + b*38, -300 + a*56, 22, 24); fill_ink(ctx, hexc('#3b4a63'), 3)
    ctx.rectangle(-490, -270, 50, 170); fill_ink(ctx, hexc('#c94f3f'), 5); ctx.rectangle(-490, -270, 50, 34); fill_ink(ctx, hexc('#2c2a2e'), 4)
    ctx.move_to(-500, -108); ctx.line_to(470, -108); ctx.line_to(520, -160); ctx.line_to(560, -160); ctx.curve_to(520, -60, 480, 0, 452, 70); ctx.line_to(-470, 70); ctx.curve_to(-500, 20, -506, -40, -500, -108); ctx.close_path(); fill_ink(ctx, hexc('#33507a'), 6)
    ctx.move_to(-502, -20); ctx.line_to(486, -20); ctx.line_to(452, 70); ctx.line_to(-470, 70); ctx.close_path(); ctx.set_source_rgb(*hexc('#a33b34')); ctx.fill()
    ctx.restore()

def pack(ctx, x, y, s=1.0, shown=(1, 1, 1, 1), t=0, faces='smile', card=1.0, lw=6):
    """cardboard carton with four windows; (x, y) = centre, 760 wide and 800 tall at s=1"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -380, -400, 760, 800, 26); fill_ink(ctx, hexc(CARD), lw)
    rrect(ctx, -70, -470, 140, 90, 20); fill_ink(ctx, hexc(CARD), lw); ell(ctx, 0, -432, 22, 15); fill_ink(ctx, hexc('#6d4a2a'), 4)
    for k, kd in enumerate(KINDS):
        cx = (-1 if k % 2 == 0 else 1)*182; cy = -188 if k < 2 else 192
        rrect(ctx, cx - 165, cy - 172, 330, 344, 22); fill_ink(ctx, hexc('#8fd0e6') if shown[k] > 0 else hexc('#7a5836'), 5)
        if shown[k] > 0:
            b = back(clamp(shown[k]), 2.2); toy(ctx, kd, cx + {'frog': 0, 'beaver': 30}.get(kd, -15), cy + 122, 1.12*b, face=faces)
        if s > 0.4: ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(12); ctx.move_to(cx - 140, cy - 70); ctx.line_to(cx - 70, cy - 148); ctx.stroke()
    ctx.restore()

def bear(ctx, x, gy, s=1.0, col='#8a5a38', look=0.0, face='neutral', blink=False, held=None, lookd=0.0):
    """front view bear sitting, about 560 tall at s=1; held(ctx) is drawn between body and paws"""
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    c = hexc(col); dk = mixc(c, (0.1, 0.05, 0.1), 0.3); hi = mixc(c, (1, 0.95, 0.85), 0.5)
    for d in (-1, 1): ell(ctx, d*135, -40, 78, 48, -d*0.25); fill_ink(ctx, c, 6)
    ctx.move_to(-90, -330); ctx.curve_to(-200, -240, -190, 0, -110, 0); ctx.line_to(110, 0); ctx.curve_to(190, 0, 200, -240, 90, -330); ctx.close_path(); fill_ink(ctx, c, 7)
    ell(ctx, 0, -120, 100, 110); ctx.set_source_rgb(*hi); ctx.fill()
    for d in (-1, 1): ell(ctx, d*160, -34, 44, 48); fill_ink(ctx, dk, 5); ell(ctx, d*160, -28, 24, 25); ctx.set_source_rgb(*hi); ctx.fill()
    for d in (-1, 1): ell(ctx, d*88, -498, 38, 38); fill_ink(ctx, c, 6); ell(ctx, d*88, -496, 19, 19); ctx.set_source_rgb(*hi); ctx.fill()
    ell(ctx, 0, -410, 128, 112); fill_ink(ctx, c, 7)
    mx, my = look*14, lookd*16
    ell(ctx, mx, -372 + my, 60, 46); ctx.set_source_rgb(*hi); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(3); ctx.stroke()
    ell(ctx, mx, -396 + my, 24, 17); ctx.set_source_rgb(*INK); ctx.fill()
    if face == 'shock': ell(ctx, mx, -350 + my, 17, 19); fill_ink(ctx, hexc('#5a1f2a'), 4)
    else: ctx.move_to(mx - 22, -356 + my); ctx.curve_to(mx - 8, -346 + my, mx + 8, -346 + my, mx + 22, -356 + my); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    for d in (-1, 1):
        ex, ey = mx + d*52, -434 + my
        if blink: stroke(ctx, [(ex - 13, ey), (ex + 13, ey)], 6, INK); continue
        if face == 'shock': ell(ctx, ex, ey, 22, 22); fill_ink(ctx, (1, 1, 1), 4); ell(ctx, ex, ey + 6, 9, 9)
        else: ell(ctx, ex, ey, 12, 13)
        ctx.set_source_rgb(*INK); ctx.fill()
    if held:
        held(ctx)
        for d in (-1, 1):
            stroke(ctx, [(d*142, -262), (d*176, -190), (d*104, -150)], 58, c, 6)
            ell(ctx, d*100, -148, 38, 34); fill_ink(ctx, dk, 5)
    else:
        for d in (-1, 1): stroke(ctx, [(d*140, -262), (d*172, -170), (d*140, -92)], 58, c, 6)
    ctx.restore()

def sci(ctx, x, gy, ht, face='neutral', coat='#3f7f8f', **kw):
    """the oceanographer: glasses, grey hair, jumper"""
    hh = ht/3.5; hw = hh*1.06; lw = max(3, hh*0.075); cy = gy - 2.98*hh
    for d in (-1, 1):
        for k in range(3): ell(ctx, x + d*hw*(0.46 + 0.03*k), cy - hh*(0.26 - 0.17*k), hh*0.14, hh*0.13); fill_ink(ctx, hexc('#cfd2d6'), lw*0.8, PLUM)
    person(ctx, x, gy, ht, coat, 'glasses', face, **kw)
    ctx.move_to(x - hw*0.42, cy - hh*0.3); ctx.curve_to(x - hw*0.4, cy - hh*0.68, x + hw*0.4, cy - hh*0.68, x + hw*0.42, cy - hh*0.3)
    ctx.curve_to(x + hw*0.2, cy - hh*0.46, x - hw*0.1, cy - hh*0.40, x - hw*0.42, cy - hh*0.3); ctx.close_path(); fill_ink(ctx, hexc('#cfd2d6'), lw*0.8, PLUM)

def wall(ctx, c0='#e9d9b8', c1='#dfcba3', floor=1500):
    ctx.rectangle(-800, -800, 2700, 3600); ctx.set_source_rgb(*hexc(c0)); ctx.fill()
    ctx.set_source_rgb(*hexc(c1))
    for k in range(-8, 22): ctx.rectangle(k*110, -800, 55, 3600); ctx.fill()

# ---- map of the North Pacific
def mp(lon, lat): return (lon - 138)*9.7, 330 + (72 - lat)*18
NAM = [(200,71),(196,68),(192,66),(199,64.5),(195,62),(198,59.5),(203,58.5),(200,57),(196,55),(203,56),(206,59),(209,60.5),(214,60),(220,59.5),(224,58),(228,55.5),(232,52),(235,49.5),(236,47),(236,43),(235.5,40),(238,37),(240,34.5),(243,32.5),(245,30),(248,26),(250,23),(254,19),(262,15),(330,15),(330,69),(235,69),(222,70),(210,70.5)]
ASI = [(60,73),(150,72),(162,70),(176,69.5),(184,68),(190,66),(183,65),(180,62.5),(172,60.5),(164,60),(163,57.5),(160,54),(157,51),(156,56),(160,61),(155,59.5),(143,59),(137,54.5),(140,50),(135,44),(130,42),(128,37),(122,38),(60,20)]
JAP = [(141,45),(145,43.5),(141.5,41),(141,38),(140,35.5),(135,34),(131,32),(131,34),(136,36),(139.5,39),(140,42)]
def land(ctx, pts, col='#a9c07a', lw=5):
    P = [mp(*p) for p in pts]; n = len(P); m = [((P[i][0] + P[(i+1) % n][0])/2, (P[i][1] + P[(i+1) % n][1])/2) for i in range(n)]
    ctx.move_to(*m[-1])
    for i in range(n):
        a, b, c = m[i-1], P[i], m[i]
        ctx.curve_to(a[0] + (b[0]-a[0])*0.66, a[1] + (b[1]-a[1])*0.66, c[0] + (b[0]-c[0])*0.66, c[1] + (b[1]-c[1])*0.66, c[0], c[1])
    ctx.close_path(); fill_ink(ctx, hexc(col), lw)
def npmap(ctx, lw=5):
    ctx.rectangle(-1500, -1500, 4200, 5200); g = cairo.LinearGradient(0, 200, 0, 1900); g.add_color_stop_rgb(0, *hexc('#8ccbe0')); g.add_color_stop_rgb(1, *hexc('#3d8fb8')); ctx.set_source(g); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.22); ctx.set_line_width(3)
    for k in range(-4, 16): ctx.move_to(k*146, -1500); ctx.line_to(k*146, 3700)
    for k in range(-4, 16): ctx.move_to(-1500, 330 + k*180); ctx.line_to(2700, 330 + k*180)
    ctx.stroke()
    for P in (ASI, NAM, JAP): land(ctx, P, lw=lw)
    for k in range(8): x, y = mp(172 + k*3, 52 + 0.35*max(0, k - 2)); ell(ctx, x, y, 8, 5); fill_ink(ctx, hexc('#a9c07a'), 3)
    for k, r in enumerate((6, 7, 9, 15)): x, y = mp(200.5 + k*1.6, 22 - k*0.85); ell(ctx, x, y, r, r*0.8); fill_ink(ctx, hexc('#a9c07a'), 3)
GX, GY, GRX, GRY = 520, 778, 300, 150
def gyre(a): return GX + GRX*math.cos(a), GY - GRY*math.sin(a)

# ---------------------------------------------------------------- shots
_land0 = T[0] - 0.1 + 0.75; _sci = char_t(0, "started doing")
KICKS.append((_land0, 18))
SEA0 = Sea(760, 1600, 10, DAYSEA)
def _field():
    r = random.Random(11); F = []
    for i in range(9):
        u = SEA0.u(i); sc = lerp(0.085, 1.0, u**1.25); gap = 265*sc + 22
        if i == 8: xs = [130, 955]
        elif i == 7: xs = [60, 330, 760, 1020]
        else:
            xs = []; x = -90
            while x < 1200: xs.append(x + r.uniform(-0.12, 0.12)*gap); x += gap
        for x in xs: F.append((i, x, sc*r.uniform(0.92, 1.05), KINDS[r.randrange(4)], r.choice((-1, 1)), r.uniform(-2.2, 3.4) if i < 8 else -1))
    return F
FIELD = _field()
def s_hook(ctx, t, lt):
    t0 = 0.75; tg = _sci - (T[0] - 0.1)
    cam = (1.0 + lt*0.018, 0, 0)
    layer(ctx, cam, 0.2, lambda: day(ctx, lt))
    def mid():
        ship(ctx, 690 + lt*9, 752, 250, 0.015*math.sin(t*1.4))
        pend = []
        def item(i):
            for p in pend: splash(ctx, p[0], p[1], p[2], p[3], 7, p[4])
            pend.clear()
            for (ri, x, sc, kd, d, tl) in FIELD:
                if ri != i: continue
                y = SEA0.y(i, x, t)
                if tl > 0: pend.append((x, y, (lt - tl)/0.5, sc*0.8, int(x) + 200))
                if lt >= tl:
                    b = 0.5*math.exp(-(lt - tl)*4)*math.cos((lt - tl)*11) if tl > 0 else 0
                    g = clamp((lt - tg - 0.25 - (x % 170)/500)/0.3) if sc > 0.5 else 0
                    SEA0.float(ctx, i, t, kd, x, sc, sink=0.2 + b, d=d, glasses=g, blink=((t + x*0.01) % 3.1) < 0.1)
                elif lt > tl - 0.7:
                    k = (lt - tl + 0.7)/0.7; toy(ctx, kd, x, lerp(-260, y, k**1.6), sc, d, rot=(1 - k)*5*d, face='shock')
            if i == 9:
                x = 500
                if lt < t0:
                    k = lt/t0; toy(ctx, 'duck', x, lerp(150, 1640, k**1.8), 2.9, rot=-1.1*(1 - k), face='shock')
                else:
                    e = lt - t0; b = 0.45*math.exp(-e*3)*math.cos(e*8)
                    SEA0.float(ctx, 9, t, 'duck', x, 2.9, sink=0.22 + b, face='shock' if e < 0.5 else 'smile', glasses=clamp((lt - tg)/0.32), blink=(3.1 < lt < 3.22), look=0.5 if lt > 2 else 0)
        SEA0.draw(ctx, t, item)
        splash(ctx, 500, 1570, (lt - t0)/0.75, 2.6, 13, 5)
    layer(ctx, cam, 1.0, mid)

_tub = char_t(1, "headed for")
def tub(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for d in (-1, 1): stroke(ctx, [(d*130, 100), (d*160, 140)], 24, hexc('#d9a441'), 5)
    for k in range(9): ell(ctx, -150 + k*38, -20 - 14*(k % 2), 32, 30); fill_ink(ctx, (1, 1, 1), 4)
    toy(ctx, 'duck', 10, -20, 0.95)
    for k in range(8): ell(ctx, -134 + k*38, -4 - 8*(k % 2), 26, 24); fill_ink(ctx, (1, 1, 1), 4)
    ctx.move_to(-200, 0); ctx.curve_to(-195, 130, -130, 130, 0, 130); ctx.curve_to(130, 130, 195, 130, 200, 0); ctx.close_path(); fill_ink(ctx, hexc('#f7f4ee'), 6)
    rrect(ctx, -222, -16, 444, 30, 15); fill_ink(ctx, hexc('#ffffff'), 6)
    ctx.restore()
SEA1 = Sea(1130, 1750, 6, ('#93c6c6', '#2c6f8f'), amp=(3, 18), sp=1.1)
def s_harbour(ctx, t, lt):
    cam = (1.02 + lt*0.02, 0, 0); tb = _tub - (T[1] - 0.1)
    layer(ctx, cam, 0.15, lambda: (sky(ctx, '#f59d5c', '#fbe3b8', -100, 1200), cloud(ctx, 60 + lt*8, 300, 1.0, (1, .93, .82)), ell(ctx, 880, 860, 90, 90), ctx.set_source_rgb(1, .95, .75), ctx.fill()))
    def far():
        ctx.move_to(-900, 1500); ctx.line_to(-900, 1000); ctx.curve_to(-200, 760, 100, 760, 420, 930); ctx.curve_to(700, 1020, 900, 780, 1300, 860); ctx.line_to(2000, 1000); ctx.line_to(2000, 1500); ctx.close_path(); fill_ink(ctx, hexc('#a3806f'), 4.5)
        r = random.Random(8); x = -330
        while x < 1400:
            w = r.uniform(62, 112); h = r.uniform(150, 400); c = hexc(r.choice(['#c98d6b', '#b5776b', '#d9a67c', '#95697a', '#caa08a']))
            ctx.rectangle(x, 1170 - h, w, h + 60); fill_ink(ctx, c, 4)
            nx = int(w//24)
            for a in range(int(h//32)):
                for b in range(nx): ctx.rectangle(x + 9 + b*(w - 14)/nx, 1170 - h + 14 + a*32, 12, 17); ctx.set_source_rgb(*(hexc('#ffe9ae') if r.random() < 0.5 else mixc(c, (0.2, 0.1, 0.25), 0.45))); ctx.fill()
            x += w + r.uniform(2, 20)
    layer(ctx, cam, 0.45, far)
    def mid():
        def item(i):
            if i == 3: ship(ctx, 500 + lt*16, SEA1.base(3) - 12, 820, 0.012*math.sin(t*1.5))
        SEA1.draw(ctx, t, item)
        u = back((lt - tb)/0.4, 1.2)
        if u > 0.02:
            for (bx, by, r, d) in ((585, 985, 16, 0), (610, 915, 27, 0.06)):
                v = back((lt - tb + 0.12 - d)/0.25); ell(ctx, bx, by, r*v, r*v); fill_ink(ctx, (1, 1, 1), 5)
            ctx.save(); ctx.translate(560, 590); ctx.scale(u, u)
            lobes = [(330*math.cos(a*TAU/11)*0.93, 205*math.sin(a*TAU/11)) for a in range(11)]
            for px, py in lobes: ell(ctx, px, py, 108, 98); ctx.set_source_rgb(*INK); ctx.fill()
            for px, py in lobes: ell(ctx, px, py, 102, 92); ctx.set_source_rgb(1, 1, 1); ctx.fill()
            ell(ctx, 0, 0, 340, 220); ctx.fill()
            tub(ctx, 0, 45 + 4*math.sin(t*3), 1.12); ctx.restore()
    layer(ctx, cam, 1.0, mid)

_bolt = [T[2] + 0.35, char_t(2, "the ship hit")+0.25]
KICKS += [(b, 16) for b in _bolt]; RUMBLE.append((T[2] - 0.1, T[4] - 0.1, 4))
SEA2 = Sea(1000, 1680, 6, STORMSEA, amp=(14, 74), wl=(90, 250), sp=2.6)
def storm_sky(ctx, t):
    sky(ctx, '#161b30', '#5c6885', -200, 1300)
    for k in range(6): cloud(ctx, -60 + k*210 + 10*math.sin(t + k), 190 + 90*(k % 2), 1.6, (0.2, 0.23, 0.33), 1.0)
    for k in range(5): cloud(ctx, 20 + k*230 + 12*math.sin(t*1.3 + k), 80 + 60*(k % 2), 1.7, (0.14, 0.16, 0.25), 1.0)
def bolt(ctx, x, y0, y1, seed):
    r = random.Random(seed); pts = [(x, y0)]
    for k in range(1, 7): pts.append((x + r.uniform(-70, 70), lerp(y0, y1, k/6)))
    for w, c in ((34, (0.75, 0.82, 1)), (15, (1, 1, 0.9))): stroke(ctx, pts, w, c)
    stroke(ctx, [pts[3], (pts[3][0] + 90, pts[3][1] + 110), (pts[3][0] + 80, pts[3][1] + 200)], 10, (1, 1, 0.9))
def s_storm(ctx, t, lt):
    cam = (1.04 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.15, lambda: storm_sky(ctx, t))
    for k, b in enumerate(_bolt):
        if 0 <= t - b < 0.3: layer(ctx, cam, 0.3, lambda: bolt(ctx, (250, 820)[k], 260, 1080, 3 + k))
    def mid():
        def item(i):
            if i == 3:
                x = 520 + lt*14; ship(ctx, x, SEA2.y(3, x, t) - 34, 740, clamp(SEA2.slope(3, x, t)*0.8, -0.26, 0.26))
        SEA2.draw(ctx, t, item)
    layer(ctx, cam, 1.0, mid)
    rain(ctx, t, 120)
    for b in _bolt:
        if 0 <= t - b < 0.16: ctx.set_source_rgba(0.9, 0.94, 1, 0.45*(1 - (t - b)/0.16)); ctx.rectangle(-200, -200, 1500, 2400); ctx.fill()

_snap = char_t(3, "snapped"); CW3, CH3 = 104, 100
def roll3(lt):
    ts_ = _snap - (T[3] - 0.1)
    if lt < ts_: return lerp(-0.16, 0.27, sstep(lt/ts_))
    return 0.27 - 0.13*sstep((lt - ts_)/1.3) + 0.03*math.sin((lt - ts_)*4)
def _fall3():
    r = random.Random(2); L = []; order = [(c, k) for k in (4, 3, 2) for c in (4, 3, 2, 1)]
    for j, (c, k) in enumerate(order): L.append((c, k, 0.04 + j*0.105, r.uniform(230, 400) - 25*c, r.uniform(-160, -60), r.uniform(1.5, 3.5)))
    return L
FALL3 = _fall3(); HX3, HY3 = 355, 1330
def fall_y(j):   # seconds after release until splash
    return 0.78
_spl3 = [_snap + f[2] + 0.72 for f in FALL3]
KICKS += [(_snap, 14), (_spl3[0], 12), (_spl3[4], 10), (_spl3[8], 10)]
SEA3 = Sea(1020, 1700, 6, STORMSEA, amp=(12, 46), wl=(90, 230), sp=2.4)
def s_snap(ctx, t, lt):
    ts_ = _snap - (T[3] - 0.1); cam = (1.0 + lt*0.02, 0, 0); a = roll3(lt)
    layer(ctx, cam, 0.15, lambda: storm_sky(ctx, t))
    def w2(px, py, ang): return HX3 + px*math.cos(ang) - py*math.sin(ang), HY3 + px*math.sin(ang) + py*math.cos(ang)
    def grid(c, k): return (c - 2)*CW3, -150 - CH3/2 - k*CH3
    falls = []
    def mid():
        def item(i):
            if i != 4: return
            ctx.save(); ctx.translate(HX3, HY3); ctx.rotate(a)
            # bridge behind the boxes
            ctx.rectangle(-200, -830, 400, 720); fill_ink(ctx, hexc('#e9e4d8'), 6)
            rrect(ctx, -250, -880, 500, 190, 14); fill_ink(ctx, hexc('#f4f0e6'), 6)
            ctx.save(); rrect(ctx, -215, -848, 430, 124, 10); ctx.set_source_rgb(*hexc('#ffd98a')); ctx.fill_preserve(); ctx.clip()
            for px, coat, hat in ((-95, '#2f3f63', 'cap'), (95, '#5b6b4a', None)): person(ctx, px, -848 + 124 + 205, 330, coat, hat, 'shock' if lt > ts_ - 0.2 else 'scared', arms=(-0.1, 0.1), look=1)
            ctx.restore()
            rrect(ctx, -215, -848, 430, 124, 10); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke(); ctx.rectangle(-5, -848, 10, 124); ctx.set_source_rgb(*INK); ctx.fill()
            # hull from behind
            ctx.move_to(-285, -155); ctx.line_to(285, -155); ctx.curve_to(280, 60, 200, 230, 0, 240); ctx.curve_to(-200, 230, -280, 60, -285, -155); ctx.close_path(); fill_ink(ctx, hexc('#33507a'), 7)
            ctx.rectangle(-300, -172, 600, 30); fill_ink(ctx, hexc('#50719e'), 5)
            gone = {}
            for (c, k, d0, vx, vy, sp) in FALL3: gone[(c, k)] = lt - ts_ - d0
            for k in range(5):
                for c in range(5):
                    if gone.get((c, k), -1) > 0: continue
                    gx, gy = grid(c, k); ctx.save(); ctx.translate(gx, gy); cont_end(ctx, CW3 - 4, CH3 - 3, BOXC[(c*3 + k*5) % 9]); ctx.restore()
            if lt < ts_:
                for d in (-1, 1): stroke(ctx, [(d*CW3*2.5, -150), (-d*CW3*2.5, -150 - 5*CH3)], 6, hexc('#d8d2c4'))
            elif lt < ts_ + 0.35:
                k = (lt - ts_)/0.35
                for d in (-1, 1): stroke(ctx, [(d*CW3*2.5, -150), (d*(CW3*2.5 + 160*k), -330 - 60*k), (d*(CW3*2.5 + 120*k), -420 + 200*k)], 6, hexc('#d8d2c4'))
            ctx.restore()
            for (c, k, d0, vx, vy, sp) in FALL3:
                e = lt - ts_ - d0
                if e <= 0: continue
                gx, gy = grid(c, k); a0 = roll3(ts_ + d0); x, y = w2(gx, gy, a0)
                tx = 760 + ((c*37 + k*71) % 5)*62; v = e/0.72
                X = lerp(x, tx, min(1, v*(1.05 - 0.05*v))); Y = y - 170*v + (HY3 + 60 - y + 170)*v*v
                if v < 1.5: ctx.save(); ctx.translate(X, Y); ctx.rotate(a0 + sp*v*0.8); cont_end(ctx, CW3 - 4, CH3 - 3, BOXC[(c*3 + k*5) % 9]); ctx.restore()
                if 1 < v: falls.append((tx, (e - 0.72)/0.6, c + k))
        SEA3.draw(ctx, t, item)
        for x, u, sd in falls: splash(ctx, x, SEA3.y(4, x, t), u, 1.15, 9, sd)
    layer(ctx, cam, 1.0, mid)
    rain(ctx, t, 110)

_hit4 = T[4] + 0.2; _open4 = _hit4 + 0.28; _full = char_t(4, "It was full") - 0.06
_word4 = [char_t(4, w) - 0.04 for w in ("duck", "beaver", "turtle", "frog")]
KICKS += [(_hit4, 22)] + [(w, 8) for w in _word4]
SEA4 = Sea(1060, 1640, 5, STORMSEA, amp=(12, 44), wl=(90, 230), sp=2.4)
def s_burst(ctx, t, lt):
    tn = t - (T[4] - 0.1)
    if t < _full:
        cam = (1.02 + lt*0.04, 0, 0)
        layer(ctx, cam, 0.15, lambda: storm_sky(ctx, t))
        th = _hit4 - (T[4] - 0.1); to = _open4 - (T[4] - 0.1); e = lt - th
        def mid():
            def item(i):
                if i != 2: return
                y = lerp(250, 1190, (lt/th)**1.6) if e < 0 else 1190 + 70*math.exp(-e*4)*math.sin(e*13) + 30*e
                ctx.save(); ctx.translate(400, y); ctx.rotate(lerp(-0.7, -0.2, clamp(lt/th)) + (0.02*math.sin(t*5)))
                # packs flying out of the open end
                o = sstep((lt - to)/0.16)
                if o > 0: ctx.rectangle(230, -165, 60, 330); fill_ink(ctx, hexc('#1c1a26'), 5)
                cont_side(ctx, -310, 170, 590, 340, '#3d6fa3', 7)
                for d in (-1, 1):
                    ctx.save(); ctx.translate(280, d*168); ctx.rotate(-d*o*1.15)
                    poly(ctx, [(0, 0), (0, -d*165), (34, -d*165), (34, 0)]); fill_ink(ctx, hexc('#2f5a88'), 6); ctx.restore()
                ctx.restore()
                r = random.Random(6)
                for k in range(16):
                    v = lt - to - k*0.03
                    vx, vy, sp = r.uniform(180, 560), r.uniform(-1050, -350), r.uniform(-5, 5)
                    if v > 0: 
                        px, py = 690 + vx*v, y - 60 + vy*v + 900*v*v
                        ctx.save(); ctx.translate(px, py); ctx.rotate(sp*v); pack(ctx, 0, 0, 0.2, lw=14); ctx.restore()
            SEA4.draw(ctx, t, item)
            splash(ctx, 400, 1180, e/0.7, 2.8, 15, 4)
        layer(ctx, cam, 1.0, mid); rain(ctx, t, 110)
    else:
        l2 = t - _full; cam = (1.0 + l2*0.022, 0, 0)
        def bg():
            ctx.rectangle(-600, -600, 2400, 3200); ctx.set_source_rgb(*hexc('#2a2c3c')); ctx.fill()
            for a in range(-1, 9):
                for b in range(-1, 5): pack(ctx, 60 + b*250 + (a % 2)*60, 130 + a*262, 0.3, lw=12)
            ctx.rectangle(-600, -600, 2400, 3200); ctx.set_source_rgba(0.1, 0.08, 0.2, 0.5); ctx.fill()
        layer(ctx, cam, 0.5, bg)
        def mid():
            u = back(l2/0.3, 1.2)
            pack(ctx, 540, lerp(2300, 940, u), 1.08, [clamp((t - w)/0.22) for w in _word4], t)
        layer(ctx, cam, 1.0, mid)

_apart = char_t(5, "fell apart")
SEA5 = Sea(1010, 1660, 6, DAYSEA, amp=(4, 26), sp=1.5)
def s_soggy(ctx, t, lt):
    D5 = T[6] - T[5]; cam = (1.02 + lt*0.016, 0, 0); ta = _apart - (T[5] - 0.1); w = clamp(lt/D5)
    # one day passes: day -> sunset -> night -> morning
    keys = [(0, '#3e7fd2', '#c4dcf0'), (0.3, '#3e7fd2', '#c4dcf0'), (0.45, '#e0825a', '#fbd29a'), (0.58, '#171b3c', '#3c4474'), (0.76, '#171b3c', '#3c4474'), (0.9, '#f0a070', '#fbe0b0'), (1.01, '#4f90dc', '#cfe2f2')]
    for a, b in zip(keys, keys[1:]):
        if a[0] <= w < b[0] or (b is keys[-1] and w >= a[0]):
            q = clamp((w - a[0])/(b[0] - a[0])); top = mixc(hexc(a[1]), hexc(b[1]), q); hor = mixc(hexc(a[2]), hexc(b[2]), q); break
    night = clamp(min((w - 0.45)/0.12, (0.88 - w)/0.12))
    def skyf():
        g = cairo.LinearGradient(0, -100, 0, 1150); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *hor); ctx.set_source(g); ctx.rectangle(-900, -900, 3000, 3000); ctx.fill()
        if night > 0:
            r = random.Random(3)
            for k in range(60): ell(ctx, r.uniform(-50, 1130), r.uniform(0, 950), 3.5, 3.5); ctx.set_source_rgba(1, 1, 1, 0.9*night); ctx.fill()
        for t0, t1, c, R in ((-0.35, 0.5, '#fff0a8', 78), (0.42, 0.92, '#eef0f8', 60), (0.80, 1.6, '#fff0a8', 78)):
            q = (w - t0)/(t1 - t0)
            if 0 < q < 1: x = lerp(-60, 1140, q); y = 1060 - 830*math.sin(math.pi*q); ell(ctx, x, y, R, R); fill_ink(ctx, hexc(c), 5)
    layer(ctx, cam, 0.2, skyf)
    def mid():
        s = clamp((lt - 0.35)/(ta - 0.35)); e = max(0, lt - ta + 0.1)      # soggy, then apart
        fr = sstep(e/0.75); cy = 1090 + 5*math.sin(t*2)
        def item(i):
            if i != 4: return
            yb = SEA5.base(4)
            P = 0.86; G = []
            for gy in range(4):
                for gx in range(4):
                    q = gy/4
                    x0, x1 = -380 + gx*190, -190 + gx*190; y0, y1 = -400 + gy*200, -200 + gy*200
                    def w_(x, y): return (x*(1 + 0.10*s*(y + 400)/800) + 10*s*math.sin(y*0.02 + x), y + 75*s*(1 - (y + 400)/800)*(0.5 + abs(x)/380) + 10*s*math.sin(x*0.03))
                    G.append((gx, gy, [w_(x0, y0), w_(x1, y0), w_(x1, y1), w_(x0, y1)]))
            c = mixc(hexc(CARD), hexc('#7d5a38'), s*0.75); r = random.Random(5)
            for gx, gy, pts in G:
                dx = (gx - 1.5)*115*fr*(0.7 + r.random()*0.8); dy = (r.uniform(50, 130) + (3 - gy)*175)*fr*fr + 170*fr*fr; ro = r.uniform(-0.9, 0.9)*fr; sh = 1 - 0.35*fr
                mx = sum(p[0] for p in pts)/4; my = sum(p[1] for p in pts)/4
                ctx.save(); ctx.translate(540, cy); ctx.scale(P, P); ctx.translate(mx + dx, my + dy); ctx.rotate(ro); ctx.scale(sh, sh)
                poly(ctx, [(p[0] - mx, p[1] - my) for p in pts]); ctx.set_source_rgb(*c); ctx.fill_preserve(); ctx.set_source_rgb(*mixc(c, INK, clamp(0.12 + e*6))); ctx.set_line_width(4); ctx.stroke(); ctx.restore()
            # the four toys: windows first, then free
            for k, kd in enumerate(KINDS):
                cx = (-1 if k % 2 == 0 else 1)*182; wy = -188 if k < 2 else 192
                wa = 1 - sstep(e/0.18)
                sagy = 60*s*(1 - (wy + 400)/800)
                if wa > 0:
                    ctx.save(); ctx.translate(540, cy); ctx.scale(P, P); rrect(ctx, cx - 150, wy + sagy - 160, 300, 320, 22); ctx.set_source_rgba(*mixc(hexc('#8fd0e6'), hexc('#6d8f96'), s), wa); ctx.fill_preserve(); ctx.set_source_rgba(*INK, wa); ctx.set_line_width(5); ctx.stroke(); ctx.restore()
                x0, y0 = 540 + P*(cx + {'frog': 0, 'beaver': 26}.get(kd, -12)), cy + P*(wy + sagy + 130)
                xf = (165, 410, 670, 905)[k]; j = sstep((e - 0.05*k)/0.7)
                yf = SEA5.y(4, xf, t) + 190*1.08*0.2
                hop = -120*math.sin(math.pi*j) if k < 2 else 0
                toy(ctx, kd, lerp(x0, xf, j), lerp(y0, yf, j) + hop, lerp(0.9, 0.98, j), rot=SEA5.slope(4, xf, t)*0.7*j, face='shock' if 0 < j < 0.95 else 'smile', blink=(0.7 < lt < 0.8))
        SEA5.draw(ctx, t, item)
        if e > 0.2:    # crumbs of wet card left on the water
            r = random.Random(12)
            for k in range(13):
                x = 60 + k*80 + r.uniform(-20, 20); y = SEA5.y(5, x, t) + r.uniform(12, 150)
                ctx.save(); ctx.translate(x, y); ctx.rotate(r.uniform(-0.5, 0.5)); q = sstep((e - 0.2)/0.4); ctx.rectangle(-22*q, -9*q, 44*q, 18*q); fill_ink(ctx, hexc('#8d6640'), 3.5); ctx.restore()
    layer(ctx, cam, 1.0, mid)

# 6: split view, toys rise out of the sinking container
_off = char_t(6, "So off")
def _rise():
    r = random.Random(21); L = []
    for k in range(22):
        fr = k >= 14; L.append((KINDS[k % 4], (r.uniform(-0.1, 2.0) if k > 3 else -1.2 + 0.3*k), fr))
    return L
SEA6 = Sea(930, 985, 3, ('#8fd0e0', '#5fb2cc'), amp=(7, 15), wl=(90, 150), sp=1.7)
RX6 = [(-40 + k*118) for k in range(11)]; FX6 = [(-10 + k*182) for k in range(7)]
def s_float(ctx, t, lt):
    cam = (1.02 + lt*0.02, 0, 0); tof = _off - (T[6] - 0.1)
    drift = 260*max(0, lt - tof)**1.6*0.5 + 10*lt
    layer(ctx, cam, 0.2, lambda: day(ctx, lt))
    def mid():
        def surf(kd, x, i, sc, t0, seed):
            e = lt - t0
            if e < 0: return
            y = SEA6.y(i, x, t)
            b = 1.0*math.exp(-e*4)*math.cos(e*10)
            SEA6.float(ctx, i, t, kd, x + drift, sc, sink=0.24 - 0.5*b*(t0 > 0), blink=((t + seed) % 2.7) < 0.1)
        def item(i):
            if i == 0:
                for k, x in enumerate(RX6): surf(KINDS[(k*3 + 1) % 4], x - 120, 0, 0.5, -1 if k % 3 == 0 else 0.2 + 0.17*((k*5) % 11), k)
            if i == 1:
                for k, x in enumerate(FX6): surf(KINDS[k % 4], x - 60, 1, 0.86, -1 if k % 3 == 1 else 0.35 + 0.28*((k*3) % 7), k*1.7)
        for i in range(2): item(i); SEA6.band(ctx, i, t)
        # water body
        y0 = 1000
        ctx.move_to(-700, 4000)
        for x in range(-700, 1801, 24): ctx.line_to(x, SEA6.y(2, x, t))
        ctx.line_to(1800, 4000); ctx.close_path(); g = cairo.LinearGradient(0, 960, 0, 1950); g.add_color_stop_rgb(0, *hexc('#5fb2cc')); g.add_color_stop_rgb(1, *hexc('#123a5c')); ctx.set_source(g); ctx.fill()
        for off, w, c in ((2, 8, (0.85, 0.95, 1)), (-3, 4, INK)):
            for x in range(-700, 1801, 24): (ctx.move_to if x == -700 else ctx.line_to)(x, SEA6.y(2, x, t) + off)
            ctx.set_source_rgb(*c); ctx.set_line_width(w); ctx.stroke()
        for k in range(4):   # light shafts
            x = 120 + k*270; poly(ctx, [(x, 1000), (x + 90, 1000), (x - 60, 1900), (x - 260, 1900)]); ctx.set_source_rgba(1, 1, 1, 0.06); ctx.fill()
        # sinking container
        ctx.save(); ctx.translate(640, 1570 + lt*34); ctx.rotate(0.12 + lt*0.02)
        ctx.rectangle(-60 , -150, 120, 60); ctx.set_source_rgb(*hexc('#14202e')); ctx.fill()
        cont_side(ctx, -260, 130, 520, 250, '#3d6fa3', 6)
        poly(ctx, [(-260, -120), (-190, -190), (330, -190), (260, -120)]); fill_ink(ctx, hexc('#14202e'), 6)
        poly(ctx, [(260, -120), (330, -190), (330, 60), (260, 130)]); fill_ink(ctx, hexc('#2f5a88'), 6)
        ctx.restore()
        r = random.Random(31)
        for k in range(26):   # rising toys, staggered
            t0 = -1.2 + k*0.17; dur = r.uniform(1.0, 1.35); xf = r.uniform(90, 990); kd = KINDS[k % 4]; v = (lt - t0)/dur; sd = r.random()
            if 0 < v < 1:
                x = lerp(640 + (sd - 0.5)*260, xf, sstep(v)) + 14*math.sin(t*6 + k); y = lerp(1430, 950, v)
                ctx.save(); ctx.move_to(-700, 4000)
                for xx in range(-700, 1801, 24): ctx.line_to(xx, SEA6.y(2, xx, t) + 4)
                ctx.line_to(1800, 4000); ctx.close_path(); ctx.clip()
                toy(ctx, kd, x, y + 60, 0.62*clamp(v*6), rot=0.5*math.sin(t*4 + k*2)); ctx.restore()
            for b in range(2):
                q = (lt*0.55 + r.random()) % 1; ell(ctx, 400 + 480*r.random() + 12*math.sin(t*5 + k), lerp(1450, 1030, q), 5 + 7*r.random(), 5 + 7*r.random()); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(3); ctx.stroke()
        # a fish that has questions
        fx, fy = 200, 1570 + 10*math.sin(t*2)
        ctx.save(); ctx.translate(fx, fy); ctx.rotate(-0.25)
        poly(ctx, [(-85, 0), (-135, -42 + 8*math.sin(t*9)), (-135, 42 + 8*math.sin(t*9))]); fill_ink(ctx, hexc('#e88a4a'), 5)
        ell(ctx, 0, 0, 96, 60); fill_ink(ctx, hexc('#f2a25c'), 6); poly(ctx, [(-30, 8), (-62, 44), (10, 30)]); fill_ink(ctx, hexc('#e88a4a'), 4)
        ell(ctx, 48, -16, 20, 20); fill_ink(ctx, (1, 1, 1), 4); ell(ctx, 53, -22, 9, 9); ctx.set_source_rgb(*INK); ctx.fill()
        ell(ctx, 86, 16, 9, 11); fill_ink(ctx, hexc('#5a1f2a'), 4); ctx.restore()
    layer(ctx, cam, 1.0, mid)

_squeak = char_t(7, "in Alaska") + 0.1
KICKS.append((_squeak, 7))
SEA7 = Sea(1010, 1230, 5, COLDSEA, amp=(3, 13), wl=(60, 150), sp=1.5)
ASH = [('duck', 128, 1390, .58, -1), ('turtle', 415, 1345, .48, -1), ('frog', 135, 1670, .75, -1), ('turtle', 345, 1765, .82, -1), ('frog', 905, 1315, .42, 0.2), ('beaver', 275, 1500, .66, 0.45), ('duck', 972, 1500, .52, 0.9)]
def wash(ctx, t, lt, L, sea, faded=0.25):
    for kd, x, y, sc, t0 in sorted(L, key=lambda q: q[2]):
        v = clamp((lt - t0)/0.9) if t0 >= 0 else 1
        if t0 >= 0 and lt < t0: continue
        q = 1 - (1 - v)**2; y0 = sea.base(3)
        sc2 = lerp(sc*0.45, sc, q); Y = lerp(y0, y, q)
        if v > 0.98: shadow(ctx, x, Y - 3, 105*sc2)
        toy(ctx, kd, x, Y, sc2, d=1 if x < 540 else -1, rot=0.22*math.sin(t*7 + x)*(1 - v), fade=faded, blink=((t + x*0.013) % 2.9) < 0.1)
def s_alaska(ctx, t, lt):
    cam = (1.01 + lt*0.02, 0, 0); sq = t - _squeak
    layer(ctx, cam, 0.15, lambda: grey(ctx, lt))
    layer(ctx, cam, 0.4, lambda: (mountains(ctx, 960, 470, '#8296b3', 12), forest(ctx, 1000, 150, '#3f6b55', 6, 66)))
    def mid():
        SEA7.draw(ctx, t)
        beach(ctx, t, 1270, '#b9b2a4', '#8f8778')
        back_ = [q for q in ASH if q[2] < 1600]; front = [q for q in ASH if q[2] >= 1600]
        wash(ctx, t, lt, back_, SEA7)
        shadow(ctx, 690, 1640, 230)
        sy = 1 - 0.42*math.exp(-max(0, sq)*5)*(sq >= 0)*abs(math.cos(sq*9)) if sq >= 0 else 1
        bear(ctx, 690, 1640, 1.0, look=-0.1, lookd=0.9, face='shock' if 0 <= sq < 0.75 else 'neutral', blink=(1.0 < lt < 1.1), held=lambda c: toy(c, 'duck', 0, -88, 1.0, fade=0.25, sy=sy, face='shock' if 0 <= sq < 0.5 else 'smile'))
        wash(ctx, t, lt, front, SEA7)
        if 0 <= sq < 0.4:
            for d in (-1, 1):
                for k in range(3): a = -0.5 + k*0.4; stroke(ctx, [(690 + d*(215 + 60*math.cos(a)), 1450 + 60*math.sin(a) - 40), (690 + d*(215 + 110*math.cos(a)), 1450 + 110*math.sin(a) - 40)], 9, (1, 1, 1), 3)
    layer(ctx, cam, 1.0, mid)

_exc = char_t(8, "very excited") - 0.05
KICKS.append((_exc + 0.25, 10))
def s_office(ctx, t, lt):
    cam = (1.0 + lt*0.024, 0, 0); e = t - _exc
    def bg():
        wall(ctx, '#cfdcc9', '#c2d2bb')
        # window with the sea
        ctx.save(); ctx.rectangle(90, 330, 330, 400); ctx.clip_preserve(); ctx.set_source_rgb(*hexc('#a8d2ec')); ctx.fill(); ctx.rectangle(90, 590, 330, 150); ctx.set_source_rgb(*hexc('#4f96b5')); ctx.fill(); cloud(ctx, 170, 450, 0.6); ctx.restore()
        ctx.set_source_rgb(*hexc('#f4efe2')); ctx.set_line_width(22); ctx.rectangle(90, 330, 330, 400); ctx.stroke(); ctx.set_line_width(12); ctx.move_to(255, 330); ctx.line_to(255, 730); ctx.move_to(90, 530); ctx.line_to(420, 530); ctx.stroke()
        ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.rectangle(78, 318, 354, 424); ctx.stroke()
        # wall map
        ctx.save(); ctx.rectangle(590, 320, 420, 400); ctx.clip(); ctx.translate(590, 250); ctx.scale(0.4, 0.4); npmap(ctx, 9); ctx.restore()
        ctx.rectangle(590, 320, 420, 400); ctx.set_source_rgb(*hexc('#7a5236')); ctx.set_line_width(18); ctx.stroke(); ctx.rectangle(579, 309, 442, 422); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        # low bookcase along the wall
        ctx.rectangle(-300, 1010, 1700, 1000); fill_ink(ctx, hexc('#8a6242'), 5)
        r = random.Random(4); x = -280
        while x < 1380: w = r.uniform(24, 46); h = r.uniform(150, 205); ctx.rectangle(x, 1250 - h, w, h); fill_ink(ctx, mixc(hexc(r.choice(BOXC)), (0.7, 0.6, 0.5), 0.35), 3.5); x += w
        ctx.rectangle(-300, 1250, 1700, 26); fill_ink(ctx, hexc('#a5784f'), 4)
    layer(ctx, cam, 0.6, bg)
    def mid():
        hop = 95*abs(math.sin(clamp(e/0.9)*math.pi*2)) if 0 < e < 0.9 else 0
        ht = 860; gy = 1830
        def phone(c, ex, ey, hh):
            c.save(); c.translate(ex, ey); c.rotate(0.25); stroke(c, [(0, -60), (0, 60)], 34, hexc('#c23b34'), 5)
            for q in (-1, 1): rrect(c, -44, q*62 - 24, 60, 48, 12); fill_ink(c, hexc('#c23b34'), 5)
            c.restore()
        if e < 0:
            face = 'neutral' if lt < 1.6 else 'sniff'
            sci(ctx, 470, gy + 3*math.sin(t*3), ht, face, arms=(-0.1, 2.02), prop=phone, look=0.6, blink=(0.9 < lt < 1.0))
        else:
            q = 2.15 + 0.25*math.sin(e*16); sci(ctx, 470, gy - hop, ht, 'smile', arms=(-q, q))
        # desk
        ctx.rectangle(-300, 1370, 1700, 60); fill_ink(ctx, hexc('#b07c4c'), 6); ctx.rectangle(-260, 1430, 1620, 900); fill_ink(ctx, hexc('#97663b'), 6)
        ctx.set_source_rgba(0.2, 0.1, 0, 0.25); ctx.set_line_width(5)
        for k in range(3): rrect(ctx, 60 + k*330, 1480, 290, 190, 10)
        ctx.stroke()
        for k in range(3): ell(ctx, 205 + k*330, 1575, 18, 12); fill_ink(ctx, hexc('#e0b860'), 4)
        # phone base, mug, papers, duck
        poly(ctx, [(800, 1372), (822, 1300), (958, 1300), (980, 1372)]); fill_ink(ctx, hexc('#c23b34'), 5); ell(ctx, 890, 1336, 30, 24); fill_ink(ctx, hexc('#f4ead8'), 4)
        rrect(ctx, 80, 1290, 80, 82, 10); fill_ink(ctx, hexc('#e8e2d2'), 5); ctx.arc(80, 1332, 22, math.pi/2, 1.5*math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
        for k in range(12):
            r = random.Random(40 + k); sd = -1 if k % 2 else 1; vx, vy = sd*r.uniform(260, 620), r.uniform(-1350, -800); x0 = 470 + sd*(150 + 14*k); y0 = 1362 - (k % 4)*7
            q = max(0, e - 0.1); g = sstep(q/0.16); xs, rs = 370 + (k % 3)*10, r.uniform(-0.04, 0.04)
            x, y, ro = lerp(xs, x0, g) + vx*q, y0 + vy*q + 650*q*q, rs + r.uniform(-4, 4)*q
            if y > 1500: continue
            ctx.save(); ctx.translate(x, y); ctx.rotate(ro); sc = lerp(0.14, 1, g)
            ctx.scale(1, sc); ctx.rectangle(-55, -70, 110, 140); fill_ink(ctx, hexc('#fbf8ef'), 4)
            if sc > 0.6:
                ctx.set_source_rgba(0.2, 0.2, 0.35, 0.6); ctx.set_line_width(5)
                for l in range(4): ctx.move_to(-36, -40 + l*26); ctx.line_to(30 - 14*(l % 2), -40 + l*26)
                ctx.stroke()
            ctx.restore()
    layer(ctx, cam, 1.0, mid)

_flood = char_t(9, "This was")
def bottle(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.rectangle(-9, -152, 18, 24); fill_ink(ctx, hexc('#b98650'), 4)
    ctx.move_to(-13, -134); ctx.line_to(13, -134); ctx.line_to(13, -100); ctx.curve_to(34, -84, 34, -70, 34, -50); ctx.line_to(34, 0); ctx.line_to(-34, 0); ctx.line_to(-34, -50); ctx.curve_to(-34, -70, -34, -84, -13, -100); ctx.close_path(); ctx.set_source_rgb(*hexc('#8fd1a8')); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    rrect(ctx, -15, -74, 30, 62, 8); fill_ink(ctx, hexc('#fbf4de'), 3); ctx.restore()
SEA9 = Sea(900, 1700, 8, DAYSEA, amp=(3, 24), sp=1.4)
_drops = [T[9] + 0.55, T[9] + 1.55, T[9] + 2.55]
def _crowd9():
    r = random.Random(17); L = []
    for i in range(8):
        sc = (0.17, 0.26, 0.36, 0.48, 0.6, 0.72, 0.92, 1.1)[i]; gap = 250*sc + 14; x = -60 + r.uniform(0, 40)
        while x < 1160:
            if not (i == 4 and 90 < x < 850): L.append((i, x, sc, KINDS[r.randrange(4)], r.choice((-1, 1)), r.uniform(0, 0.5) + 0.06*i))
            x += gap*r.uniform(1.0, 1.12)
    return L
CROWD9 = _crowd9()
def s_bottles(ctx, t, lt):
    cam = (1.06 + lt*0.012, 0, 0); tf = _flood - (T[9] - 0.1); e = lt - tf
    layer(ctx, cam, 0.2, lambda: day(ctx, lt))
    def mid():
        bx = 430; by = SEA9.y(4, bx, t) + 20; br = SEA9.slope(4, bx, t)*0.35
        def item(i):
            for (ri, x, sc, kd, d, dl) in CROWD9:
                if ri == i and e > dl - 0.1:
                    q = 1 - (1 - clamp((e - dl + 0.1)/0.8))**3; x0 = -300 if x < 540 else 1380
                    SEA9.float(ctx, i, t, kd, lerp(x0, x, q), sc, d=d, blink=((t + x*0.01) % 2.8) < 0.1, rot=0.25*math.sin(q*9)*(1 - q))
            if i == 4:
                # scientist in a rowing boat
                ctx.save(); ctx.translate(bx, by); ctx.rotate(br)
                k = min((abs(t - d) for d in _drops)); near = clamp(1 - k/0.35)
                arm = 0.75 + 0.45*near if e < 0 else 1.6 + 0.3*math.sin(e*6)*(e > 0.8)
                nextdrop = next((d for d in _drops if t < d), None)
                holding = e < 0 and nextdrop is not None and nextdrop - t < 0.72
                pr = (lambda c, ex, ey, hh: bottle(c, ex, ey + 70, 0.95)) if holding else None
                face = 'neutral' if e < 0 else ('sniff' if e < 0.95 else 'smile')
                sci(ctx, -20, 125, 620, face, coat='#f3f1ea', arms=(-0.2 if e < 0.95 else -1.6 - 0.3*math.sin(e*6), arm), prop=pr, look=0.8 if e < 0 else 0.3*math.sin(e*5), blink=(1.2 < lt < 1.3))
                ctx.move_to(-330, -150); ctx.curve_to(-240, -118, 240, -118, 330, -160); ctx.curve_to(300, -40, 230, 40, 150, 50); ctx.line_to(-160, 50); ctx.curve_to(-250, 40, -310, -40, -330, -150); ctx.close_path(); fill_ink(ctx, hexc('#c8563f'), 7)
                ctx.move_to(-322, -116); ctx.curve_to(-240, -84, 240, -84, 320, -124); ctx.set_source_rgb(*hexc('#f4e6cf')); ctx.set_line_width(13); ctx.stroke()
                ctx.restore()
        def bot(i):
            if i != 5 or e > 2.0: return
            for k, d in enumerate(_drops):     # dropped bottles fall, splash, then drift off to the right and back
                q = t - d
                if q < 0: continue
                hx, hy = bx + 235, by - 190
                if q < 0.38: v = q/0.38; bottle(ctx, lerp(hx, 775, v), lerp(hy + 70, SEA9.y(5, 775, t) + 30, v*v), 0.95, 0.5*v)
                else:
                    x = 775 + 50*(q - 0.38); bottle(ctx, x, SEA9.y(5, x, t) + 34 + 160*max(0, e)**1.5 + 25*math.exp(-(q - .38)*4)*math.cos((q - .38)*11), 0.95, 0.45 + 0.12*math.sin(t*2 + k))
        for i in range(SEA9.n): item(i); bot(i); SEA9.band(ctx, i, t)
        for d in _drops: splash(ctx, 775, SEA9.y(5, 775, t), (t - d - 0.38)/0.5, 0.9, 7, 2)
    layer(ctx, cam, 1.0, mid)

SEA10 = Sea(960, 1200, 5, DAYSEA, amp=(3, 13), wl=(60, 150), sp=1.5)
_rep = char_t(10, "reporting")
def envelope(ctx, x, y, s, rot, flap):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    for d in (-1, 1):
        ctx.save(); ctx.translate(d*52, -8); ctx.scale(d, 1); ctx.rotate(-0.5*flap)
        ctx.move_to(0, 0); ctx.curve_to(20, -52, 74, -56, 88, -38); ctx.curve_to(82, -18, 66, -8, 56, -4); ctx.curve_to(40, 8, 20, 12, 0, 10); ctx.close_path(); fill_ink(ctx, (1, 1, 1), 4); ctx.restore()
    ctx.rectangle(-60, -40, 120, 80); fill_ink(ctx, hexc('#fbf4de'), 5); ctx.move_to(-60, -40); ctx.line_to(0, 10); ctx.line_to(60, -40); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ell(ctx, 0, 8, 12, 12); fill_ink(ctx, hexc('#d23b34'), 3); ctx.restore()
def s_comb(ctx, t, lt):
    cam = (1.0 + lt*0.022, 0, 0); tr = _rep - (T[10] - 0.1)
    layer(ctx, cam, 0.15, lambda: day(ctx, lt))
    layer(ctx, cam, 0.4, lambda: (mountains(ctx, 950, 200, '#7fa08a', 15, False), forest(ctx, 965, 90, '#4f7d55', 3, 60)))
    def mid():
        SEA10.draw(ctx, t); beach(ctx, t, 1240)
        for k, (x, y, kd, d) in enumerate(((390, 1660, 'turtle', 1), (720, 1690, 'beaver', -1))): shadow(ctx, x, y - 3, 70); toy(ctx, kd, x, y, 0.66, d, fade=0.3)
        ppl = ((180, 1540, 540, '#c9665a', 'bonnet', 'duck', 0.0), (485, 1500, 520, '#4f7d8f', 'cap', 'frog', 0.18), (775, 1550, 540, '#8a6a9e', None, 'beaver', 0.36))
        for k in range(8):
            v = (lt - tr + 0.5 - k*0.14)/1.15
            if v > 0:
                x0 = (180, 485, 775)[k % 3]; x = lerp(x0, 170 + (k*167) % 740, v); y = lerp(1150, -90, v) ; envelope(ctx, x, y, 0.95*clamp(v*5), 0.2*math.sin(t*5 + k), math.sin(t*17 + k*2))
        for x, gy, ht, coat, hat, kd, d0 in ppl:
            u = back((lt - 0.25 - d0)/0.35, 1.3); a = 2.27 + 0.10*math.sin(t*7 + x)
            shadow(ctx, x, gy + 4, 88)
            person(ctx, x, gy - (abs(math.sin((lt - tr)*8 + x))*16 if lt > tr else 0), ht, coat, hat, 'smile', arms=(0.08, a), look=0.4, prop=lambda c, ex, ey, hh, kd=kd: toy(c, kd, ex + 14, ey + 12, 0.66, fade=0.3), blink=((t + x*0.01) % 2.3) < 0.1)
    layer(ctx, cam, 1.0, mid)

_years = char_t(11, "For years"); _stuck = char_t(11, "got stuck")
KICKS.append((_stuck, 9))
def ice_block(ctx, x, y, s, t, faces, melt=0.0, fade=0.35, blink=False):
    """(x, y) = bottom centre; about 820 x 620 at s=1"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); m = 1 - 0.0*melt
    P = [(-400, 0), (-415, -330), (-330, -560), (-90, -630), (190, -600), (385, -470), (420, -180), (380, 0)]
    poly(ctx, P); g = cairo.LinearGradient(-400, -600, 400, 0); g.add_color_stop_rgb(0, *hexc('#e2f5fb')); g.add_color_stop_rgb(1, *hexc('#8cc8de')); ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    for kd, tx, ty, sc, ro, d in (('duck', -190, -250, 1.22, -0.35, 1), ('frog', 165, -330, 1.0, 0.4, 1), ('beaver', 190, -55, 1.0, -0.25, -1), ('turtle', -195, -45, 0.95, 0.18, 1)):
        toy(ctx, kd, tx, ty, sc, d, rot=ro, fade=fade, face=faces, blink=blink)
    poly(ctx, P); ctx.set_source_rgba(0.72, 0.9, 0.97, 0.38); ctx.fill()
    poly(ctx, [(-330, -560), (-90, -630), (190, -600), (385, -470), (150, -500), (-110, -520)]); ctx.set_source_rgba(1, 1, 1, 0.55); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.75); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for a in (((-360, -120), (-350, -320), (-290, -430)), ((330, -120), (350, -260)), ((-30, -60), (10, -160), (-20, -250)), ((10, -160), (60, -200))):
        ctx.move_to(*a[0]); [ctx.line_to(*q) for q in a[1:]]
    ctx.stroke(); ctx.restore()
def s_ice(ctx, t, lt):
    cam = (1.02 + lt*0.02, 0, 0); ty = _years - (T[11] - 0.1); e = lt - ty; tk = _stuck - (T[11] - 0.1)
    def skyf():
        sky(ctx, '#0e1636', '#4a6a92', -100, 1150); r = random.Random(5)
        for k in range(70): ell(ctx, r.uniform(-60, 1140), r.uniform(0, 900), 3.2, 3.2); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()
        for b, col in enumerate(('#58e0a0', '#63c9e8', '#a98be8')):
            for k in range(-12, 170):
                x = k*8; y = 330 + b*95 + 60*math.sin(x/190 + t*0.8 + b*1.3) ; h = 190 + 60*math.sin(x/70 + t*1.5 + b)
                g = cairo.LinearGradient(0, y - h, 0, y); g.add_color_stop_rgba(0, *hexc(col), 0); g.add_color_stop_rgba(0.72, *hexc(col), 0.34); g.add_color_stop_rgba(1, *hexc(col), 0); ctx.set_source(g); ctx.rectangle(x, y - h, 8, h); ctx.fill()
        if e > 0:     # sun and moon race past
            for k in range(5):
                q = (e - k*0.26)/0.5
                if 0 < q < 1: x = lerp(-80, 1160, q); y = 780 - 480*math.sin(math.pi*q); R = 62 if k % 2 == 0 else 48; ell(ctx, x, y, R, R); fill_ink(ctx, hexc('#ffe9a0' if k % 2 == 0 else '#eef0f8'), 5)
    layer(ctx, cam, 0.15, skyf)
    def far():
        r = random.Random(3); x = -500; pts = [(-700, 1060)]
        while x < 1700: pts += [(x, 1060 - r.uniform(60, 220)), (x + r.uniform(60, 120), 1060 - r.uniform(40, 160)), (x + 190, 1050)]; x += 200
        pts += [(1900, 1060), (1900, 2400), (-700, 2400)]; poly(ctx, pts); fill_ink(ctx, hexc('#9fc6dc'), 4.5)
    layer(ctx, cam, 0.45, far)
    def mid():
        ctx.rectangle(-700, 1130, 2500, 2500); g = cairo.LinearGradient(0, 1130, 0, 1900); g.add_color_stop_rgb(0, *hexc('#eef7fb')); g.add_color_stop_rgb(1, *hexc('#a9cde0')); ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        pu = back((e + 0.05)/0.4, 1.1)
        if pu > 0.02: bear(ctx, 545, 1238 + 480*(1 - pu), 1.05, '#f3efe6', look=0, lookd=0.9, blink=(0.7 < e < 0.8))
        shadow(ctx, 540, 1512, 430)
        ice_block(ctx, 540, 1510, 1.03, t, 'shock' if lt < tk + 1.0 and e < 0 else 'bored', blink=(0.35 < e < 0.47))
        ctx.move_to(-700, 1540)
        for x in range(-700, 1801, 50): ctx.line_to(x, 1520 + 12*math.sin(x/90) + 7*math.sin(x/31))
        ctx.line_to(1800, 4000); ctx.line_to(-700, 4000); ctx.close_path(); ctx.set_source_rgb(*hexc('#dcedf5')); ctx.fill()
    layer(ctx, cam, 1.0, mid)
    r = random.Random(13)
    for k in range(80):
        x = (r.random()*1300 + 90*math.sin(t*0.8 + k) - t*120) % 1300 - 100; y = (r.random()*2050 + t*r.uniform(160, 330)) % 2050 - 60
        R = r.uniform(4, 10); ell(ctx, x, y, R, R); ctx.set_source_rgba(1, 1, 1, 0.85); ctx.fill()

def s_bath(ctx, t, lt):
    cam = (1.0 + lt*0.026, 0, 0)
    ang = 1.2*lt + 0.35*lt*lt
    def bg():
        wall(ctx, '#f2d9cf', '#ecccc0')
        ctx.rectangle(-800, 1000, 2700, 1800); fill_ink(ctx, hexc('#e9f2f2'), 5); ctx.set_source_rgba(0.35, 0.55, 0.6, 0.35); ctx.set_line_width(4)
        for k in range(-6, 20): ctx.move_to(k*100, 1000); ctx.line_to(k*100, 2400)
        for k in range(1, 12): ctx.move_to(-800, 1000 + k*100); ctx.line_to(1900, 1000 + k*100)
        ctx.stroke()
        # mirror
        ell(ctx, 215, 560, 120, 160); fill_ink(ctx, hexc('#b9dde8'), 6); ell(ctx, 215, 560, 120, 160); ctx.set_source_rgb(*hexc('#d9a441')); ctx.set_line_width(16); ctx.stroke()
        # towel
        stroke(ctx, [(770, 470), (1010, 470)], 14, hexc('#b9b3a6'), 4); ctx.rectangle(800, 470, 180, 300); fill_ink(ctx, hexc('#6fb0a8'), 5); ctx.rectangle(800, 690, 180, 26); ctx.set_source_rgb(*hexc('#f4efe2')); ctx.fill()
    layer(ctx, cam, 0.6, bg)
    def mid():
        cx, cy, rx, ry = 540, 1200, 412, 145
        a = ang*1.0
        hh = 900/3.5; sx, sy = 500 + 0.344*hh, 1480 - 2.5*hh + 0.18*hh
        aa = 0.08 + 0.15*math.sin(-ang*1.3); hxx, hyy = sx + math.sin(aa)*hh*1.15, sy + math.cos(aa)*hh*1.15
        person(ctx, 500, 1480, 900, '#7a5aa0', None, 'smile', arms=(-0.15, aa - 0.35), look=0.5, blink=(1.5 < lt < 1.6), legs_hidden=1)
        # hair
        hh = 900/3.5; hy = 1480 - 2.98*hh; hx = 500
        ctx.move_to(hx - hh*0.5, hy - hh*0.1); ctx.curve_to(hx - hh*0.62, hy - hh*0.75, hx + hh*0.62, hy - hh*0.75, hx + hh*0.5, hy - hh*0.1); ctx.curve_to(hx + hh*0.3, hy - hh*0.44, hx - hh*0.1, hy - hh*0.4, hx - hh*0.5, hy - hh*0.1); ctx.close_path(); fill_ink(ctx, hexc('#6b3f2a'), 8, PLUM)
        # tub back wall, then water
        ell(ctx, cx, cy, rx + 42, ry + 30); ctx.save(); ctx.rectangle(-400, cy - 8, 1900, 600); ctx.clip(); fill_ink(ctx, hexc('#ffffff'), 8); ctx.restore()
        # water
        ctx.save(); ell(ctx, cx, cy, rx, ry); ctx.set_source_rgb(*hexc('#7cc4dc')); ctx.fill_preserve(); ctx.clip()
        # arm reaching into the water stays visible: redraw forearm end ring
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(5):
            rr = 0.25 + 0.17*k
            for j in range(3):
                a0 = -ang*(1.3 - 0.1*k) + j*TAU/3 + k; ctx.save(); ctx.translate(cx, cy); ctx.scale(rx*rr, ry*rr); ctx.new_sub_path(); ctx.arc(0, 0, 1, a0, a0 + 1.2); ctx.restore(); ctx.set_source_rgba(1, 1, 1, 0.65); ctx.set_line_width(7); ctx.stroke()
        ctx.restore()
        # front rim
        for w, c in ((46, INK), (34, (1, 1, 1))):
            ell(ctx, cx, cy, rx + 20, ry + 16); ctx.set_source_rgb(*c); ctx.set_line_width(w); ctx.stroke()
        # his hand in the water in the middle
        stroke(ctx, [(sx, sy), (hxx, hyy)], hh*0.1, PLUM)
        ell(ctx, hxx, hyy, 46, 15); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(7); ctx.stroke()
        its = []
        for k in range(7):
            a1 = -ang + k*TAU/7; its.append((cy + ry*0.70*math.sin(a1), cx + rx*0.76*math.cos(a1), KINDS[k % 4], math.sin(a1), k))
        for y, x, kd, sn, k in sorted(its):
            sc = 0.66 + 0.1*sn; toy(ctx, kd, x, y + 24, sc, d=1 if sn > 0 else -1, rot=0.07*math.sin(t*5 + k))
            ell(ctx, x, y + 20, 92*sc, 20*sc); ctx.set_source_rgba(*hexc('#7cc4dc'), 1); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(4); ctx.stroke()
        # tub front
        def edge(f): return [(cx + (rx + 42)*math.cos(math.pi*q/30), cy + (ry + 38)*math.sin(math.pi*q/30)) for q in range(31)]
        P = edge(0); ctx.move_to(*P[0]); [ctx.line_to(*p) for p in P[1:]]
        ctx.curve_to(cx - rx + 10, 1560, cx - 250, 1660, cx, 1660); ctx.curve_to(cx + 250, 1660, cx + rx - 10, 1560, *P[0]); ctx.close_path(); fill_ink(ctx, hexc('#fbfaf6'), 8)
        ctx.move_to(cx + rx - 40, 1400); ctx.curve_to(cx + 330, 1560, cx + 210, 1620, cx + 60, 1632); ctx.set_source_rgba(0.4, 0.4, 0.65, 0.18); ctx.set_line_width(34); ctx.stroke()
        for d in (-1, 1): stroke(ctx, [(cx + d*290, 1610), (cx + d*330, 1690), (cx + d*300, 1725)], 40, hexc('#d9a441'), 6)
    layer(ctx, cam, 1.0, mid)

_lap = char_t(13, "One lap")
def calendar(ctx, x, y, s, n):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); rrect(ctx, -80, -80, 160, 160, 14); fill_ink(ctx, hexc('#fbf8ef'), 6)
    rrect(ctx, -80, -80, 160, 46, 14); fill_ink(ctx, hexc('#d23b34'), 6)
    for a in (-38, 38): stroke(ctx, [(a, -96), (a, -64)], 11, hexc('#5c6b7a'), 3)
    for a in range(4):
        for b in range(3): ctx.rectangle(-60 + a*32, -18 + b*30, 22, 19); ctx.set_source_rgb(*hexc('#b9c3cf')); ctx.fill()
    ctx.restore()
def s_gyre(ctx, t, lt):
    cam = (1.0 + lt*0.022, 0, 0); tl = _lap - (T[13] - 0.1); w0 = 0.9*lt
    def mid():
        npmap(ctx)
        # loop arrows
        ell(ctx, GX, GY, GRX, GRY); ctx.set_source_rgba(1, 1, 1, 0.45); ctx.set_line_width(30); ctx.stroke()
        # trail of the hero lap, starts at the bottom left and goes counterclockwise
        D = T[14] - 0.35 - _lap; q = clamp((lt - tl)/D); a0 = -2.4
        if q > 0:
            for k in range(0, int(72*q) + 1): ctx.line_to(*gyre(a0 + TAU*k/72))
            ctx.line_to(*gyre(a0 + TAU*q)); ctx.set_source_rgb(*hexc('#ffd23e')); ctx.set_line_width(18); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        its = []
        for k in range(11):
            a = a0 + w0*1.0 + k*TAU/11 if q <= 0 else a0 + w0 + k*TAU/11
            x, y = gyre(a); x += 20*math.sin(k*2.3); y += 16*math.cos(k*3.1); its.append((y, x, KINDS[k % 4], 0.36, -1 if math.sin(a) > 0 else 1, k))
        if lt < tl + 0.15:
            for y, x, kd, sc, d, k in sorted(its): toy(ctx, kd, x, y + 34, sc*(1 - clamp((lt - tl)/0.15)), d, rot=0.1*math.sin(t*5 + k))
        if lt > tl - 0.1:
            a = a0 + TAU*q; x, y = gyre(a); b = back((lt - tl + 0.1)/0.3); toy(ctx, 'duck', x, y + 58, 0.66*b, -1 if math.sin(a) > 0.1 else 1, rot=0.08*math.sin(t*7))
        for k in range(3):
            u = back((q - (k + 1)/3 + 0.03)/0.1) if q > (k + 1)/3 - 0.03 else 0
            if u > 0.02: calendar(ctx, 330 + k*210, 1420, 1.05*u, k)
        # wind: a puffing cloud pushing east
        px = 225 + 10*math.sin(t*3); py = 1150; pf = 1 + 0.06*math.sin(t*6)
        if lt < tl + 0.4:
            o = 1 - sstep((lt - tl)/0.35)
            ctx.save(); ctx.translate(px - 500*(1 - o), py); ctx.scale(pf, pf)
            L = ((-95, 10, 62), (-40, -45, 72), (35, -35, 70), (80, 20, 60), (10, 40, 66), (-55, 42, 58))
            for x, y, r in L: ell(ctx, x, y, r + 6, r + 6); ctx.set_source_rgb(*INK); ctx.fill()
            for x, y, r in L: ell(ctx, x, y, r, r); ctx.set_source_rgb(1, 1, 1); ctx.fill()
            for ex in (10, 66): ell(ctx, ex, -22, 9, 10); ctx.set_source_rgb(*INK); ctx.fill()
            ell(ctx, 92, 26, 17, 17); fill_ink(ctx, hexc('#5a1f2a'), 5); ell(ctx, 28, 22, 22, 14); ctx.set_source_rgba(0.95, 0.6, 0.6, 0.6); ctx.fill(); ctx.restore()
            ctx.set_source_rgba(1, 1, 1, 0.9*o); ctx.set_line_width(13); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            for k in range(4):
                v = (t*0.9 + k*0.27) % 1; x = px + 130 + 460*v; y = py - 50 + k*44; L2 = 120*math.sin(math.pi*v)
                ctx.move_to(x, y); ctx.curve_to(x + L2*0.3, y - 20, x + L2*0.6, y + 20, x + L2, y); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

_when = char_t(14, "when they"); _right = char_t(14, "It was right")
WASH14 = [('turtle', 180, 1800, .72, -1), ('frog', 925, 1830, .82, -1), ('beaver', 890, 1570, .78, 0.3), ('duck', 692, 1700, .9, 0.6)]
SEA14 = Sea(1000, 1230, 5, COLDSEA, amp=(3, 13), wl=(60, 150), sp=1.5)
def s_model(ctx, t, lt):
    tw = _when - (T[14] - 0.1)
    if lt < tw:
        cam = (1.0 + lt*0.03, 0, 0)
        layer(ctx, cam, 0.6, lambda: (wall(ctx, '#cfdcc9', '#c2d2bb'), ctx.rectangle(-300, 1010, 1700, 1000), fill_ink(ctx, hexc('#8a6242'), 5)))
        def mid():
            sci(ctx, 195, 1760, 700, 'smile', arms=(-0.2, 0.75 + 0.1*math.sin(t*9)), look=1, blink=(0.9 < lt < 1.0))
            # beige computer
            x0, y0 = 392, 640
            rrect(ctx, x0 + 170, y0 + 560, 290, 110, 10); fill_ink(ctx, hexc('#cfc4a8'), 6)
            rrect(ctx, x0, y0, 630, 575, 34); fill_ink(ctx, hexc('#e6dcc0'), 8); rrect(ctx, x0 + 590, y0 + 6, 38, 560, 20); ctx.set_source_rgba(0.3, 0.2, 0.4, 0.15); ctx.fill()
            ctx.save(); rrect(ctx, x0 + 50, y0 + 45, 530, 440, 40); ctx.clip(); ctx.translate(x0 + 38, y0 - 85); ctx.scale(0.51, 0.51); npmap(ctx, 7)
            q = clamp(lt/(tw - 0.2)); a0 = -2.4; pts = [gyre(a0 + (2.2)*k/30) for k in range(31)]; xw, yw = mp(234.5, 47)
            pts += [(lerp(pts[-1][0], xw, k/8), lerp(pts[-1][1], yw, k/8)) for k in range(1, 9)]
            n = int(q*(len(pts) - 1)) + 1
            for k in range(0, n, 2): ell(ctx, *pts[k], 13, 13); fill_ink(ctx, hexc('#ffd23e'), 4)
            for r in (26, 26 + 60*((t*1.6) % 1)): ell(ctx, xw, yw, r, r); ctx.set_source_rgba(0.85, 0.15, 0.15, 1 if r == 26 else 1 - (t*1.6) % 1); ctx.set_line_width(12); ctx.stroke()
            toy(ctx, 'duck', pts[n-1][0], pts[n-1][1] + 45, 0.6); ctx.restore()
            rrect(ctx, x0 + 50, y0 + 45, 530, 440, 40); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()
            ctx.save(); rrect(ctx, x0 + 50, y0 + 45, 530, 440, 40); ctx.clip(); ctx.set_source_rgba(0, 0.1, 0, 0.10)
            for k in range(0, 440, 12): ctx.rectangle(x0 + 50, y0 + 45 + k, 530, 5)
            ctx.fill(); poly(ctx, [(x0 + 90, y0 + 60), (x0 + 210, y0 + 60), (x0 + 110, y0 + 300), (x0 + 60, y0 + 300)]); ctx.set_source_rgba(1, 1, 1, 0.15); ctx.fill(); ctx.restore()
            for k in range(3): ell(ctx, x0 + 440 + k*48, y0 + 530, 13, 13); fill_ink(ctx, hexc(('#57b548', '#d9a441', '#b9b09a')[k]), 4)
            ctx.rectangle(-300, 1310, 1700, 60); fill_ink(ctx, hexc('#b07c4c'), 6); ctx.rectangle(-260, 1370, 1620, 900); fill_ink(ctx, hexc('#97663b'), 6)
            poly(ctx, [(430, 1330), (460, 1272), (970, 1272), (1000, 1330)]); fill_ink(ctx, hexc('#e6dcc0'), 6)
            for a in range(2):
                for b in range(11): rrect(ctx, 474 + b*44 - a*8, 1282 + a*23, 34, 16, 4); ctx.set_source_rgb(*hexc('#a89d80')); ctx.fill()
        layer(ctx, cam, 1.0, mid)
    else:
        e = lt - tw; cam = (1.02 + e*0.028, 0, 0); tr = _right - _when
        layer(ctx, cam, 0.15, lambda: grey(ctx, lt))
        layer(ctx, cam, 0.4, lambda: (mountains(ctx, 960, 300, '#8ba0a8', 22), forest(ctx, 985, 210, '#37614a', 9, 74)))
        def mid():
            SEA14.draw(ctx, t); beach(ctx, t, 1270, '#cdbf9f', '#a08e6c')
            bk = [q for q in WASH14 if q[2] < 1500]; fr = [q for q in WASH14 if q[2] >= 1500]
            wash(ctx, t, e, bk, SEA14, 0.45)
            shadow(ctx, 280, 1586, 120)
            def watch(c, ex, ey, hh):
                stroke(c, [(ex, ey), (ex, ey + 26)], 6, hexc('#d9a441')); ell(c, ex, ey + 74, 50, 50); fill_ink(c, hexc('#e9c25a'), 6); ell(c, ex, ey + 74, 37, 37); fill_ink(c, (1, 1, 1), 4)
                stroke(c, [(ex, ey + 74), (ex, ey + 47)], 6, INK); a = t*3.5; stroke(c, [(ex, ey + 74), (ex + 24*math.sin(a), ey + 74 - 24*math.cos(a))], 5, hexc('#d23b34'))
            ok = e > tr; sci(ctx, 280, 1580 - (45*abs(math.sin((e - tr)*9)) if ok else 0), 740, 'smile' if ok else 'neutral', arms=(-2.45 if ok else -0.1, 1.15), prop=watch, look=0.9, blink=(0.6 < e < 0.7))
            wash(ctx, t, e, fr, SEA14, 0.45)
        layer(ctx, cam, 1.0, mid)

_brit = char_t(15, "So Britain"); _pop = char_t(15, "pop out")
KICKS.append((_pop, 10))
SEA15 = Sea(980, 1660, 6, ('#6fb3c4', '#2c6f8c'), amp=(4, 26), sp=1.5)
SEA15B = Sea(820, 1000, 5, COLDSEA, amp=(2, 9), wl=(50, 120), sp=1.4)
def s_atlantic(ctx, t, lt):
    tb = _brit - (T[15] - 0.1)
    if lt < tb:
        cam = (1.02 + lt*0.022, 0, 0); tp = _pop - (T[15] - 0.1); e = lt - tp; m = sstep(lt/tp)
        layer(ctx, cam, 0.2, lambda: (day(ctx, lt), ell(ctx, 840, 520, 92, 92), fill_ink(ctx, hexc('#ffe9a0'), 5)))
        def mid():
            def item(i):
                if i == 1: 
                    for x, s in ((120, 0.16), (960, 0.2)):
                        poly(ctx, [(x - 400*s, SEA15.base(1) + 10), (x - 250*s, SEA15.base(1) - 330*s), (x + 40*s, SEA15.base(1) - 460*s), (x + 300*s, SEA15.base(1) - 200*s), (x + 420*s, SEA15.base(1) + 10)]); fill_ink(ctx, hexc('#e9f6fb'), 4)
                if i == 4:
                    y = SEA15.y(4, 540, t) + 70
                    if e < 0:
                        s = lerp(1.0, 0.88, m); ctx.save(); ctx.translate(540, y); ctx.rotate(SEA15.slope(4, 540, t)*0.4 + 0.012*math.sin(t*40)*(lt > tp - 0.5)); ice_block(ctx, 0, 0, s, t, 'bored' if lt < tp - 0.5 else 'shock', fade=0.5, blink=(0.7 < lt < 0.8)); 
                        for k in range(7):   # drips
                            q = (t*1.3 + k*0.37) % 1; x = -330 + k*110; ell(ctx, x*s, (-520 + 160*abs(k - 3)/3 + 560*q*q)*s, 9, 14); ctx.set_source_rgba(0.75, 0.92, 1, 1 - q*0.6); ctx.fill_preserve(); ctx.set_source_rgba(*INK, 0.5); ctx.set_line_width(2.5); ctx.stroke()
                        ctx.restore()
                    else:
                        S0 = {'duck': (350, -250), 'frog': (705, -330), 'beaver': (730, -55), 'turtle': (345, -45)}
                        for k, kd in enumerate(('duck', 'turtle', 'frog', 'beaver')):
                            j = clamp(e/0.62); xf = (165, 415, 665, 895)[k]; x0, y0 = S0[kd]; yf = SEA15.y(4, xf, t) + 190*0.95*0.2
                            x = lerp(x0, xf, j); yy = lerp(y + y0*0.88, yf, j) - 620*j*(1 - j)*1.6
                            b = 40*math.exp(-(e - 0.62)*4)*math.cos((e - 0.62)*11) if j >= 1 else 0
                            toy(ctx, kd, x, yy + b, 0.95, rot=(1 - j)*(0.3 if k % 2 else -0.3) + j*(SEA15.slope(4, xf, t)*0.7) + math.sin(math.pi*j)*0.9*(1 if k > 1 else -1), fade=0.55, face='smile')
                        r = random.Random(8)
                        for k in range(14):
                            vx, vy = r.uniform(-620, 620), r.uniform(-1150, -450); px, py = 540 + vx*e*1.1, y - 260 + vy*e + 1500*e*e; R = r.uniform(26, 62)
                            if py < y + 100: ctx.save(); ctx.translate(px, py); ctx.rotate(r.uniform(-6, 6)*e); poly(ctx, [(-R, R*0.5), (-R*0.5, -R*0.7), (R*0.6, -R*0.6), (R, R*0.3), (0, R*0.8)]); fill_ink(ctx, hexc('#cdebf5'), 4.5); ctx.restore()
            SEA15.draw(ctx, t, item)
            if e > 0.6:
                for k, xf in enumerate((165, 415, 665, 895)): splash(ctx, xf, SEA15.y(4, xf, t) + 14, (e - 0.62)/0.5, 0.8, 7, k)
        layer(ctx, cam, 1.0, mid)
    else:
        e = lt - tb; cam = (1.02 + e*0.03, 0, 0)
        layer(ctx, cam, 0.15, lambda: (sky(ctx, '#74839a', '#c3ccd6', -200, 1000), [cloud(ctx, -40 + k*240 + e*9, 250 + 80*(k % 2), 1.5, (0.62, 0.67, 0.75), 1) for k in range(5)]))
        def mid():
            SEA15B.draw(ctx, t)
            # cliff top, white face down to a strip of sea
            ctx.move_to(-700, 1330); ctx.line_to(1800, 1330); ctx.line_to(1800, 4000); ctx.line_to(-700, 4000); ctx.close_path(); fill_ink(ctx, hexc('#f1eee4'), 6)
            r = random.Random(4); ctx.set_source_rgba(0.45, 0.45, 0.55, 0.35); ctx.set_line_width(5)
            for k in range(26): x = r.uniform(-60, 1140); y = r.uniform(1480, 1850); ctx.move_to(x, y); ctx.line_to(x + r.uniform(-14, 14), y + r.uniform(50, 130)); ctx.stroke()
            ctx.move_to(-700, 1300)
            for x in range(-700, 1801, 40): ctx.line_to(x, 1300 + 6*math.sin(x/80))
            for x in range(1800, -701, -40): ctx.line_to(x, 1415 + 16*math.sin(x/50) + 9*math.sin(x/21))
            ctx.close_path(); fill_ink(ctx, hexc('#7fae55'), 5)
            def umb(col):
                def f(c, ex, ey, hh):
                    stroke(c, [(ex, ey + 20), (ex, ey - 140)], 9, hexc('#5b3a22'), 2)
                    c.move_to(ex - 165, ey - 115); c.curve_to(ex - 130, ey - 250, ex + 130, ey - 250, ex + 165, ey - 115)
                    for k in range(4): c.curve_to(ex + 165 - k*82.5 - 20, ey - 140, ex + 165 - k*82.5 - 62, ey - 140, ex + 165 - (k + 1)*82.5, ey - 115)
                    c.close_path(); fill_ink(c, hexc(col), 5.5)
                return f
            for x, ht, coat, hat, col, lk in ((210, 520, '#7a2f3a', None, '#d23b34', 0.2), (770, 540, '#41506b', 'bowler', '#33507a', -0.4)):
                shadow(ctx, x, 1344, 86); person(ctx, x, 1340, ht, coat, hat, 'bored' if e > 0.7 else 'neutral', arms=(-0.1, 2.6 + 0.03*math.sin(t*3 + x)), prop=umb(col), look=lk)
            # spaniel-free telescope on a tripod, pointing at the empty sea
            shadow(ctx, 485, 1372, 100)
            for d in (-85, 0, 85): stroke(ctx, [(485, 1130), (485 + d, 1368)], 13, hexc('#8a6242'), 4)
            ctx.save(); ctx.translate(485, 1115); ctx.rotate(-0.16 + 0.05*math.sin(e*3)); ctx.rectangle(-120, -24, 150, 48); fill_ink(ctx, hexc('#d9a441'), 5.5); ctx.rectangle(26, -34, 110, 68); fill_ink(ctx, hexc('#b5803a'), 5.5); ctx.rectangle(-142, -15, 26, 30); fill_ink(ctx, hexc('#33221e'), 4); ctx.restore()
        layer(ctx, cam, 1.0, mid); rain(ctx, t, 80, 0.4, 0.15)

_duck16 = char_t(16, "found a duck"); _news = char_t(16, "It made") - 0.05
_flash16 = [_duck16 + 0.35, _duck16 + 0.6, _duck16 + 0.85]
KICKS.append((_news + 0.3, 14))
def woman(ctx, x, gy, ht, face, duck=True, lift=1.0, blink=False, t=0):
    hh = ht/3.5; cy = gy - 2.98*hh; lw = hh*0.07
    ctx.move_to(x - hh*0.55, cy + hh*0.5); ctx.curve_to(x - hh*0.8, cy - hh*0.95, x + hh*0.8, cy - hh*0.95, x + hh*0.55, cy + hh*0.5); ctx.close_path(); fill_ink(ctx, hexc('#a5532c'), lw, PLUM)
    pr = (lambda c, ex, ey, h: toy(c, 'duck', ex, ey + 14, h/190*1.15)) if duck else None
    person(ctx, x, gy, ht, '#3f8f8f', None, face, arms=(-0.25, lerp(0.3, 2.0, lift)), prop=pr, look=0.4, blink=blink)
    ctx.move_to(x - hh*0.54, cy - hh*0.02); ctx.curve_to(x - hh*0.6, cy - hh*0.7, x + hh*0.6, cy - hh*0.7, x + hh*0.54, cy - hh*0.02); ctx.curve_to(x + hh*0.34, cy - hh*0.4, x - hh*0.02, cy - hh*0.42, x - hh*0.12, cy - hh*0.38); ctx.curve_to(x - hh*0.3, cy - hh*0.3, x - hh*0.45, cy - hh*0.2, x - hh*0.54, cy - hh*0.02); ctx.close_path(); fill_ink(ctx, hexc('#a5532c'), lw, PLUM)
def devon(ctx, cam, t, lt):
    layer(ctx, cam, 0.15, lambda: day(ctx, lt))
    def far():
        ctx.move_to(-900, 1300); ctx.line_to(-900, 620); ctx.line_to(60, 640); ctx.curve_to(200, 650, 240, 760, 290, 860); ctx.curve_to(330, 930, 380, 940, 420, 1010); ctx.line_to(420, 1300); ctx.close_path(); fill_ink(ctx, hexc('#b8593a'), 5)
        ctx.move_to(-900, 660); ctx.line_to(-900, 590); ctx.line_to(60, 600); ctx.curve_to(190, 610, 240, 690, 262, 790); ctx.curve_to(200, 680, 120, 680, 60, 676); ctx.close_path(); fill_ink(ctx, hexc('#7fae55'), 5)
        ctx.set_source_rgba(0.4, 0.15, 0.1, 0.35); ctx.set_line_width(6)
        for k in range(4): ctx.move_to(-900, 740 + k*66); ctx.line_to(170 + k*45, 750 + k*64)
        ctx.stroke()
    layer(ctx, cam, 0.45, far)
SEA16 = Sea(970, 1200, 5, DAYSEA, amp=(3, 13), wl=(60, 150), sp=1.5)
def s_woman(ctx, t, lt):
    cam = (1.02 + lt*0.024, 0, 0); td = _duck16 - (T[16] - 0.1); e = t - _news
    devon(ctx, cam, t, lt)
    def mid():
        SEA16.draw(ctx, t); beach(ctx, t, 1240, '#e0b48a', '#bd8a5c')
        # the duck lies on the sand first
        if lt < td: shadow(ctx, 745, 1587, 95); toy(ctx, 'duck', 745, 1590, 0.95, -1, blink=(1.0 < lt < 1.1))
        wx = lerp(250, 500, sstep(lt/(td - 0.15))); walking = lt < td - 0.2
        shadow(ctx, wx, 1566, 112)
        if walking:
            hh = 720/3.5; x = wx; woman_run = lt*7
            cy = 1560 - 2.98*hh; ctx.move_to(x - hh*0.55, cy + hh*0.5); ctx.curve_to(x - hh*0.8, cy - hh*0.95, x + hh*0.8, cy - hh*0.95, x + hh*0.55, cy + hh*0.5); ctx.close_path(); fill_ink(ctx, hexc('#a5532c'), hh*0.07, PLUM)
            person(ctx, x, 1560, 720, '#3f8f8f', None, 'neutral' if lt < td - 0.8 else 'shock', run=woman_run, arms=(-0.2 + 0.15*math.sin(woman_run), 0.2 + 0.15*math.sin(woman_run)), look=0.9)
            ctx.move_to(x - hh*0.54, cy - hh*0.02); ctx.curve_to(x - hh*0.6, cy - hh*0.7, x + hh*0.6, cy - hh*0.7, x + hh*0.54, cy - hh*0.02); ctx.curve_to(x + hh*0.34, cy - hh*0.4, x - hh*0.02, cy - hh*0.42, x - hh*0.12, cy - hh*0.38); ctx.curve_to(x - hh*0.3, cy - hh*0.3, x - hh*0.45, cy - hh*0.2, x - hh*0.54, cy - hh*0.02); ctx.close_path(); fill_ink(ctx, hexc('#a5532c'), hh*0.07, PLUM)
        else: woman(ctx, wx, 1560, 720, 'smile' if lt > td else 'shock', lt >= td, back((lt - td)/0.35, 1.2) if lt >= td else 0.1, t=t)
        def cam_(c, ex, ey, hh):
            rrect(c, ex - 62, ey - 66, 124, 84, 12); fill_ink(c, hexc('#33343c'), 5); ell(c, ex, ey - 24, 30, 30); fill_ink(c, hexc('#7fa6c0'), 5); c.rectangle(ex - 52, ey - 92, 44, 28); fill_ink(c, hexc('#f4efe2'), 4)
        for k, (x, ht, coat, hat) in enumerate(((172, 500, '#6b5b4a', 'cap'), (872, 500, '#41506b', 'bowler'))):
            u = back((lt - td - 0.12 - 0.1*k)/0.3, 1.2)
            if u > 0.02:
                gy = 1800; X = lerp(-260 if k == 0 else 1340, x, u); shadow(ctx, X, gy + 4, 86)
                ctx.save(); ctx.translate(X, 0); ctx.scale(1 if k == 0 else -1, 1)
                person(ctx, 0, gy, ht, coat, hat, 'smile', arms=(0.05, 1.3), prop=cam_, look=0.6)
                hh = ht/3.5; fx = 0.344*hh + math.sin(1.65)*hh*1.15 - 30; fy = gy - 2.5*hh + 0.18*hh + math.cos(1.65)*hh*1.15 - 80
                for j, f in enumerate(_flash16):
                    if j % 2 == k and 0 <= t - f < 0.16:
                        ctx.save(); ctx.translate(fx, fy)
                        for q in range(8): ctx.rotate(TAU/8); poly(ctx, [(-13, 0), (0, -150*(1 - (t - f)*3)), (13, 0)]); ctx.set_source_rgba(1, 1, 0.85, 0.95); ctx.fill()
                        ell(ctx, 0, 0, 46, 46); ctx.set_source_rgb(1, 1, 1); ctx.fill(); ctx.restore()
                ctx.restore()
    layer(ctx, cam, 1.0, mid)
    if e > 0:    # front page spins in
        u = clamp(e/0.3); ctx.set_source_rgba(0.08, 0.06, 0.14, 0.55*u); ctx.rectangle(-200, -200, 1500, 2400); ctx.fill()
        ctx.save(); ctx.translate(540, 930); q = u**1.5; ctx.scale(q*(1 + 0.03*max(0, e - 0.3)), q*(1 + 0.03*max(0, e - 0.3))); ctx.rotate(-0.07 + (1 - u)*9)
        ctx.rectangle(-400, -540, 800, 1080); fill_ink(ctx, hexc('#f3ecd9'), 7)
        ctx.rectangle(-360, -500, 720, 92); ctx.set_source_rgb(*INK); ctx.fill(); rr = random.Random(2); x = -335
        for w in (120, 70, 190, 90, 120): ctx.rectangle(x, -476, w, 44); ctx.set_source_rgb(*hexc('#f3ecd9')); ctx.fill(); x += w + 22
        ctx.save(); ctx.rectangle(-360, -380, 720, 560); ctx.clip_preserve(); ctx.set_source_rgb(*hexc('#bcd3dd')); ctx.fill(); ctx.rectangle(-360, 20, 720, 170); ctx.set_source_rgb(*hexc('#d9b48c')); ctx.fill()
        woman(ctx, -70, 290, 530, 'smile'); ctx.restore(); ctx.rectangle(-360, -380, 720, 560); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        ctx.set_source_rgba(0.1, 0.1, 0.15, 0.55)
        for c in range(3):
            for l in range(9): ctx.rectangle(-360 + c*248, 210 + l*34, 224 if l % 4 != 3 else 130, 13)
        ctx.fill(); ctx.restore()

_look = char_t(17, "closer look"); _other = char_t(17, "just some")
KICKS.append((_other + 0.08, 8))
def s_end(ctx, t, lt):
    cam = (1.0 + lt*0.022, 0, 0); tk = _look - (T[17] - 0.1); to = _other - (T[17] - 0.1); e = lt - to
    layer(ctx, cam, 0.6, lambda: (wall(ctx, '#d8cfe4', '#cdc2dc'), [(ctx.rectangle(-300, 520 + 0*k, 1700, 22), fill_ink(ctx, hexc('#a5784f'), 4)) for k in range(1)], [(rrect(ctx, 60 + k*130, 520 - h, 78, h, 10), fill_ink(ctx, hexc(c), 4.5)) for k, (h, c) in enumerate(((120, '#8fd1a8'), (90, '#e0b860'), (140, '#6fa6c4'), (80, '#c9665a'), (110, '#b9b3a6'), (130, '#8fd1a8'), (95, '#6fa6c4'), (120, '#e0b860')))]))
    def mid():
        ht = 900; gy = 1850; face = 'neutral' if lt < tk else ('stern' if e < 0 else 'bored')
        hh = ht/3.5; x = 410
        dn = sstep((lt - 0.3)/0.5)*(1 - sstep((e - 0.12)/0.4)); arm = lerp(1.95, 1.9, dn) + 0.45*(1 - dn)
        person(ctx, x, gy, ht, '#f3f1ea', 'glasses', face, arms=(0.1, arm), look=lerp(0, 0.9, dn) if e < 0.5 else 0.9, blink=(0.75 < e < 0.87))
        cy = gy - 2.98*hh; ctx.move_to(x - hh*0.46, cy - hh*0.22); ctx.curve_to(x - hh*0.5, cy - hh*0.74, x + hh*0.5, cy - hh*0.74, x + hh*0.46, cy - hh*0.22); ctx.curve_to(x + hh*0.2, cy - hh*0.46, x - hh*0.2, cy - hh*0.46, x - hh*0.46, cy - hh*0.22); ctx.close_path(); fill_ink(ctx, hexc('#4a3226'), hh*0.06, PLUM)
        ctx.rectangle(-300, 1400, 1700, 64); fill_ink(ctx, hexc('#b07c4c'), 6); ctx.rectangle(-260, 1464, 1620, 900); fill_ink(ctx, hexc('#97663b'), 6)
        shadow(ctx, 190, 1398, 120); toy(ctx, 'duck', 190, 1402, 1.05, 1, fade=0.85, face='bored' if e > 0.5 else 'smile', look=0.8)
        ctx.set_source_rgba(0.45, 0.35, 0.25, 0.7); ctx.set_line_width(4)
        for a in (((118, 1372), (138, 1356), (132, 1342)), ((214, 1282), (226, 1294), (220, 1306))): ctx.move_to(*a[0]); [ctx.line_to(*q) for q in a[1:]]
        ctx.stroke()
        shadow(ctx, 832, 1398, 150)
        lk = 0.9*math.sin(t*5) if lt < to else -0.9
        toy(ctx, 'duck', 832, 1402, 1.4, -1, face='smile' if e < 0.15 else 'shock', look=lk)
        # price tag swings out
        if e > 0:
            u = back(e/0.3, 2.0); sw = 0.5*math.exp(-e*2.2)*math.cos(e*9)
            ctx.save(); ctx.translate(932, 1290); ctx.rotate(-0.25 + sw); ctx.scale(u, u); stroke(ctx, [(0, 0), (0, 50)], 6, hexc('#8a6242'))
            poly(ctx, [(0, 40), (44, 76), (44, 176), (-44, 176), (-44, 76)]); fill_ink(ctx, hexc('#fff6dd'), 5.5); ell(ctx, 0, 72, 9, 9); fill_ink(ctx, hexc('#97663b'), 3)
            for l in range(2): ctx.rectangle(-28, 104 + l*24, 56 - 18*l, 10); ctx.set_source_rgb(*hexc('#d23b34')); ctx.fill()
            for b in range(6): ctx.rectangle(-28 + b*10, 148, 3 + 3*(b % 2), 18); ctx.set_source_rgb(*INK); ctx.fill()
            ctx.restore()
        # magnifying glass with handle to his hand
        ang = 0.35 + arm; hx = x + hh*0.344 + math.sin(ang)*hh*1.15; hy = gy - 2.5*hh + 0.18*hh + math.cos(ang)*hh*1.15
        la = lerp(math.pi - 0.55, 0.62, dn); R = 104; L = 178     # lens swings from up to down over the duck's face
        ex, ey = hx + L*math.sin(la), hy + L*math.cos(la); ux, uy = math.sin(la), math.cos(la)
        stroke(ctx, [(hx - ux*24, hy - uy*24), (ex - ux*R, ey - uy*R)], 24, hexc('#6b3f2a'), 5)
        ctx.save(); ell(ctx, ex, ey, R, R); ctx.set_source_rgba(0.85, 0.95, 1, 0.4); ctx.fill_preserve(); ctx.clip()
        if dn > 0.8:    # the enlarged face of the suspect
            ctx.rectangle(ex - 200, ey - 200, 400, 400); ctx.set_source_rgb(*hexc(TOYC['duck'])); ctx.fill()
            ell(ctx, ex + 18, ey - 8, 50, 50); fill_ink(ctx, (1, 1, 1), 7); ell(ctx, ex + 18 + 20*math.sin(t*5), ey - 4, 24, 26); ctx.set_source_rgb(*INK); ctx.fill(); ell(ctx, ex + 27 + 20*math.sin(t*5), ey - 15, 8, 8); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        ctx.new_path(); poly(ctx, [(ex - 60, ey - 90), (ex - 20, ey - 90), (ex - 70, ey + 90), (ex - 110, ey + 90)]); ctx.set_source_rgba(1, 1, 1, 0.35); ctx.fill(); ctx.restore()
        ell(ctx, ex, ey, R, R); ctx.set_source_rgb(*INK); ctx.set_line_width(24); ctx.stroke(); ell(ctx, ex, ey, R, R); ctx.set_source_rgb(*hexc('#d9a441')); ctx.set_line_width(13); ctx.stroke()
        ell(ctx, hx, hy, hh*0.1, hh*0.1); ctx.set_source_rgb(*PLUM); ctx.fill()
    layer(ctx, cam, 1.0, mid)

_FN = [s_hook, s_harbour, s_storm, s_snap, s_burst, s_soggy, s_float, s_alaska, s_office, s_bottles, s_comb, s_ice, s_bath, s_gyre, s_model, s_atlantic, s_woman, s_end]
SHOTS = [(0.0 if i == 0 else T[i] - 0.1, f) for i, f in enumerate(_FN)] + [(END + 9, None)]
