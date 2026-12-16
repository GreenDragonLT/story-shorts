# ---------------------------------------------------------------- story: The Beaver Drop (Idaho, 1948)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word); assert k >= 0, word
    return d["start"] + (d["end"]-d["start"])*k/len(txt)
def lt_of(i, word): return char_t(i, word) - (T[i] - 0.1)

FLASH_AT = [T[1] - 0.05]
KICKS = []; RUMBLE = []
TAU = 2*math.pi
FUR = '#94602f'; FUR2 = '#7d4e2b'; FUR3 = '#a8713f'; FURG = '#8d7a69'
KHAKI = '#7d7a4a'; WOOD = '#c08a4e'; GRASS = '#7fae55'; GRASS2 = '#6a9a4a'

# ---- helpers
def ell(ctx, x, y, rx, ry, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(rx, ry); ctx.new_sub_path(); ctx.arc(0, 0, 1, 0, TAU); ctx.restore()

def stroke(ctx, pts, w, col, outline=0):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for ww, c in (((w + outline*2, INK), (w, col)) if outline else ((w, col),)):
        ctx.move_to(*pts[0])
        for p in pts[1:]: ctx.line_to(*p)
        ctx.set_source_rgb(*c); ctx.set_line_width(ww); ctx.stroke()

def back(u, o=1.6):  # ease-out with a little overshoot
    u = clamp(u); return 1 + (o+1)*(u-1)**3 + o*(u-1)**2

def hand(x, gy, ht, side, aa, lean=0.0):
    hh = ht/3.5; tw = hh*0.82; neck = -2.5*hh
    ang = side*0.35 + aa
    px = side*tw*0.42 + math.sin(ang)*hh*1.15; py = neck + hh*0.18 + math.cos(ang)*hh*1.15
    return x + px*math.cos(lean) - py*math.sin(lean), gy + px*math.sin(lean) + py*math.cos(lean)

def ranger(ctx, x, gy, ht, face='neutral', coat=KHAKI, **kw):
    """Fish and Game officer: khaki coat + campaign hat"""
    shadow(ctx, x, gy + 6, ht*0.16)
    person(ctx, x, gy, ht, coat, None, face, **kw)
    hh = ht/3.5; hw = hh*1.06; lw = max(3, hh*0.07)
    ctx.save(); ctx.translate(x, gy); ctx.rotate(kw.get('lean', 0.0)); ctx.translate(0, -2.98*hh)
    ell(ctx, 0, -hh*0.34, hw*0.86, hh*0.13); fill_ink(ctx, hexc('#a98a55'), lw, PLUM)
    ctx.move_to(-hw*0.44, -hh*0.36); ctx.curve_to(-hw*0.42, -hh*0.8, -hw*0.24, -hh*0.98, 0, -hh*0.84)
    ctx.curve_to(hw*0.24, -hh*0.98, hw*0.42, -hh*0.8, hw*0.44, -hh*0.36); ctx.close_path(); fill_ink(ctx, hexc('#b8965c'), lw, PLUM)
    ctx.move_to(-hw*0.44, -hh*0.46); ctx.line_to(hw*0.44, -hh*0.46); ctx.set_source_rgb(*hexc('#5b3a22')); ctx.set_line_width(hh*0.1); ctx.stroke()
    ctx.restore()

def bhead(ctx, x, y, s=1.0, face='neutral', col=FUR, look=0.0, blink=False, kind=None, rot=0.0):
    """front view beaver head, about 170 wide at s=1"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    c = hexc(FURG if kind == 'g' else col); dk = mixc(c, (0.12, 0.06, 0.06), 0.35); lt_ = mixc(c, (1, 0.9, 0.75), 0.45)
    for d in (-1, 1):
        ell(ctx, d*62, -62, 22, 22); fill_ink(ctx, c, 5)
        ell(ctx, d*62, -60, 11, 11); ctx.set_source_rgb(*dk); ctx.fill()
    ctx.move_to(0, -88); ctx.curve_to(70, -88, 92, -30, 88, 14); ctx.curve_to(84, 66, 40, 80, 0, 80)
    ctx.curve_to(-40, 80, -84, 66, -88, 14); ctx.curve_to(-92, -30, -70, -88, 0, -88); ctx.close_path(); fill_ink(ctx, c, 6)
    lx = look*9
    # teeth, then muzzle over them
    op = 12 if face in ('shock', 'scared') else 0
    if op:
        ell(ctx, lx, 50, 24, 20); fill_ink(ctx, hexc('#5a1f2a'), 4)
    rrect(ctx, lx - 17, 38, 17, 30, 4); fill_ink(ctx, hexc('#fff3d2'), 3.5)
    rrect(ctx, lx, 38, 17, 30, 4); fill_ink(ctx, hexc('#fff3d2'), 3.5)
    for d in (-1, 1): ell(ctx, lx + d*24, 22, 30, 24); ctx.set_source_rgb(*lt_); ctx.fill()
    ctx.set_source_rgb(*INK); ctx.set_line_width(4.5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    if face == 'smile':
        for d in (-1, 1): ctx.move_to(lx, 34); ctx.curve_to(lx + d*14, 50, lx + d*40, 46, lx + d*50, 26); ctx.stroke()
    elif not op:
        for d in (-1, 1): ctx.move_to(lx, 38); ctx.line_to(lx + d*38, 42 if face in ('bored', 'stern', 'sad') else 38); ctx.stroke()
    ell(ctx, lx, 4, 22, 15); fill_ink(ctx, hexc('#33221e'), 3)
    ell(ctx, lx - 7, -1, 6, 4); ctx.set_source_rgba(1, 1, 1, 0.55); ctx.fill()
    for d in (-1, 1):
        ex, ey = lx + d*36, -24
        if blink:
            ctx.move_to(ex - 13, ey); ctx.line_to(ex + 13, ey); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke(); continue
        r = 15 if face in ('shock', 'scared') else 12
        if face in ('shock', 'scared'): ell(ctx, ex, ey, 21, 21); fill_ink(ctx, (1, 1, 1), 4); r = 9
        ell(ctx, ex, ey, r, r); ctx.set_source_rgb(*INK); ctx.fill()
        ell(ctx, ex + 4, ey - 4, 4, 4); ctx.set_source_rgb(1, 1, 1); ctx.fill()
        if face == 'bored':
            ctx.rectangle(ex - 18, ey - 18, 36, 17); ctx.set_source_rgb(*c); ctx.fill()
            ctx.move_to(ex - 16, ey - 1); ctx.line_to(ex + 16, ey - 1); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        if kind == 'f':
            ctx.set_source_rgb(*INK); ctx.set_line_width(4)
            for k in range(3): ctx.move_to(ex + d*9, ey - 7); ctx.line_to(ex + d*(14 + k*5), ey - 22 + k*7)
            ctx.stroke()
        if kind == 'g':
            stroke(ctx, [(ex - d*14, ey - 24), (ex + d*16, ey - 28 + (6 if face == 'bored' else 0))], 12, hexc('#f1ece2'))
    if kind == 'f':
        for k in range(5): ell(ctx, 48 + 13*math.cos(k*TAU/5), -78 + 13*math.sin(k*TAU/5), 10, 10); fill_ink(ctx, hexc('#f08aa8'), 3)
        ell(ctx, 48, -78, 8, 8); fill_ink(ctx, hexc('#ffd65a'), 2.5)
    ctx.restore()

def btail(ctx, x, y, rot, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    ctx.move_to(0, -18); ctx.curve_to(50, -52, 150, -50, 168, 0); ctx.curve_to(150, 50, 50, 52, 0, 18); ctx.close_path()
    fill_ink(ctx, hexc('#5a4640'), 5.5)
    ctx.save()
    ell(ctx, 95, 0, 62, 34); ctx.clip(); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.set_line_width(3)
    for k in range(-6, 14): ctx.move_to(k*20 - 40, -50); ctx.line_to(k*20 + 60, 50); ctx.move_to(k*20 + 60, -50); ctx.line_to(k*20 - 40, 50)
    ctx.stroke(); ctx.restore(); ctx.restore()

def beaver(ctx, x, gy, s=1.0, face='neutral', col=FUR, look=0.0, blink=False, kind=None, tail=1, paws=0.0, stick=False, sh=True):
    """front view, sitting up, about 330 tall at s=1; tail = side the tail shows on (0 = none)"""
    if sh: shadow(ctx, x, gy + 2, 120*s)
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    c = hexc(FURG if kind == 'g' else col); belly = mixc(c, (1, 0.9, 0.75), 0.5)
    if tail: btail(ctx, tail*55, -24, -0.12 if tail > 0 else math.pi + 0.12, 0.85)
    ctx.move_to(-50, -190); ctx.curve_to(-120, -130, -125, 0, -70, 0); ctx.line_to(70, 0); ctx.curve_to(125, 0, 120, -130, 50, -190); ctx.close_path(); fill_ink(ctx, c, 6)
    ell(ctx, 0, -74, 62, 66); ctx.set_source_rgb(*belly); ctx.fill()
    for d in (-1, 1): ell(ctx, d*58, -6, 36, 15); fill_ink(ctx, hexc('#4a3630'), 5)
    if kind == 'g':   # red bandana
        ctx.move_to(-66, -172); ctx.curve_to(-30, -140, 30, -140, 66, -172); ctx.line_to(0, -96); ctx.close_path(); fill_ink(ctx, hexc('#d23b34'), 5)
    if stick: stroke(ctx, [(-95, -118), (95, -126)], 15, hexc('#b98650'), 4)
    for d in (-1, 1):
        hx, hy = d*(38 + 45*paws), -112 - 70*paws
        stroke(ctx, [(d*72, -138), (d*(80 + 10*paws), -112 - 20*paws), (hx, hy)], 22, mixc(c, (0.1, 0.05, 0.05), 0.12), 4)
        ell(ctx, hx, hy, 13, 13); fill_ink(ctx, hexc('#4a3630'), 4)
    bhead(ctx, 0, -235, 1.0, face, col, look, blink, kind)
    ctx.restore()

def beaver_side(ctx, x, gy, s=1.0, ph=None, col=FUR, kind=None, d=1, face='bored', swim=False, rot=0.0):
    """side view facing d, about 330 long at s=1"""
    ctx.save(); ctx.translate(x, gy); ctx.rotate(rot); ctx.scale(s*d, s)
    c = hexc(FURG if kind == 'g' else col); dk = mixc(c, (0.1, 0.05, 0.05), 0.25)
    if not swim:
        btail(ctx, -120, -42, math.pi - 0.1, 0.9)
        for k, fx in enumerate((-85, 60, -60, 85)):
            dx = 22*math.sin((ph or 0) + k*math.pi/2*1.0 + (0 if k < 2 else math.pi)); up = max(0, 10*math.cos((ph or 0) + k*math.pi/2 + (0 if k < 2 else math.pi))) if ph is not None else 0
            stroke(ctx, [(fx, -50), (fx + dx, -8 - up)], 26, dk, 4)
            ell(ctx, fx + dx + 8, -7 - up, 24, 10); fill_ink(ctx, hexc('#4a3630'), 4)
    ctx.move_to(-135, -40); ctx.curve_to(-140, -150, -20, -190, 70, -150); ctx.curve_to(120, -130, 125, -60, 100, -30); ctx.curve_to(40, -14, -80, -14, -135, -40); ctx.close_path(); fill_ink(ctx, c, 6)
    if kind == 'g':
        ctx.move_to(62, -160); ctx.line_to(112, -62); ctx.line_to(60, -70); ctx.close_path(); fill_ink(ctx, hexc('#d23b34'), 5)
    # head
    ell(ctx, 92, -186, 16, 16); fill_ink(ctx, c, 5)
    ctx.move_to(55, -130); ctx.curve_to(60, -200, 140, -200, 165, -160); ctx.curve_to(200, -150, 205, -110, 175, -100); ctx.curve_to(130, -85, 70, -80, 55, -130); ctx.close_path(); fill_ink(ctx, c, 6)
    ctx.rectangle(168, -104, 15, 24); fill_ink(ctx, hexc('#fff3d2'), 3.5)
    ell(ctx, 168, -118, 26, 19); ctx.set_source_rgb(*mixc(c, (1, 0.9, 0.75), 0.45)); ctx.fill()
    ell(ctx, 190, -140, 13, 11); fill_ink(ctx, hexc('#33221e'), 3)
    ell(ctx, 135, -152, 9, 9); ctx.set_source_rgb(*INK); ctx.fill()
    if face == 'bored': ctx.rectangle(120, -168, 30, 15); ctx.set_source_rgb(*c); ctx.fill(); stroke(ctx, [(122, -153), (148, -153)], 5, INK)
    if kind == 'g': stroke(ctx, [(124, -172), (148, -170)], 11, hexc('#f1ece2'))
    ctx.restore()

BW, TH, LH = 300, 74, 118    # box width, tray height, lid height
def lidshape(ctx, holes):
    """lid rectangle with breathing holes, bottom edge at y = 0"""
    ctx.save()
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    ctx.rectangle(-BW/2, -LH, BW, LH)
    for hx in holes: ctx.new_sub_path(); ctx.arc(hx, -LH*0.5, 43, 0, TAU)
    ctx.set_source_rgb(*hexc(WOOD)); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5.5); ctx.stroke()
    ctx.restore()
    ctx.set_source_rgba(0.25, 0.12, 0.02, 0.35); ctx.set_line_width(3)
    ctx.move_to(-BW/2 + 4, -LH + 12); ctx.line_to(BW/2 - 4, -LH + 12); ctx.move_to(-BW/2 + 4, -10); ctx.line_to(BW/2 - 4, -10); ctx.stroke()
    for d in (-1, 1): ctx.rectangle(d*(BW/2 - 12) - 9, -LH, 18, LH); fill_ink(ctx, hexc('#96652f'), 3.5)

def box(ctx, x, y, s=1.0, op=0.0, occ=((FUR, None), (FUR2, None)), face='neutral', flip=1, look=0.0, blink=False, rot=0.0):
    """hero prop: the spring-open crate. (x, y) = bottom centre. op 0 closed .. 1 sprung open. occ: (col, kind) or None per place"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    n = len(occ); xs = [0] if n == 1 else [-66, 66]
    def lid():
        ctx.save(); ctx.translate(-flip*BW/2, -TH); ctx.rotate(-flip*op*math.radians(102)); ctx.translate(flip*BW/2, 0); lidshape(ctx, xs); ctx.restore()
    def heads():
        for hx, o in zip(xs, occ):
            if o is None: continue
            if op > 0.4:
                ctx.move_to(hx - 46, -TH + 20); ctx.curve_to(hx - 52, -TH - 50, hx + 52, -TH - 50, hx + 46, -TH + 20); ctx.close_path(); fill_ink(ctx, hexc(FURG if o[1] == 'g' else o[0]), 4.5)
            bhead(ctx, hx, -TH - LH*0.5 + 2 - 12*op, 0.62, face, o[0], look, blink, o[1])
    if op < 0.02:
        ctx.rectangle(-BW/2 + 3, -TH - LH + 3, BW - 6, LH); ctx.set_source_rgb(*hexc('#3a2416')); ctx.fill()
        ctx.save(); ctx.rectangle(-BW/2 + 3, -TH - LH + 3, BW - 6, LH + 4); ctx.clip(); heads(); ctx.restore(); lid()
    else:
        if op > 0.4: lid()
        ctx.rectangle(-BW/2 + 4, -TH - 16, BW - 8, 30); fill_ink(ctx, hexc('#3a2416'), 4.5)
        heads()
        if op <= 0.4: lid()
    ctx.rectangle(-BW/2, -TH, BW, TH); fill_ink(ctx, hexc('#b07c43'), 5.5)
    ctx.set_source_rgba(0.25, 0.12, 0.02, 0.35); ctx.set_line_width(3); ctx.move_to(-BW/2 + 4, -TH/2); ctx.line_to(BW/2 - 4, -TH/2); ctx.stroke()
    for d in (-1, 1): ctx.rectangle(d*(BW/2 - 12) - 9, -TH, 18, TH); fill_ink(ctx, hexc('#96652f'), 3.5)
    ctx.restore()

def canopy(ctx, w, h, a0='#f6efdc', a1='#e58a4a'):
    """parachute dome, bottom edge at y = 0, centred on x = 0"""
    n = 7; xs = [-w/2*math.cos(math.pi*k/n) for k in range(n+1)]
    ell(ctx, 0, 0, w/2, h*0.13); fill_ink(ctx, hexc('#9c8a72'), 5)
    for k in range(n):
        xa, xb = xs[k], xs[k+1]
        ctx.move_to(0, -h)
        for j in range(1, 13): a = j/12*math.pi/2; ctx.line_to(xa*math.sin(a), -h*math.cos(a))
        sc = h*0.10
        ctx.curve_to(lerp(xa, xb, 0.3), -sc + h*0.06, lerp(xa, xb, 0.7), -sc + h*0.06, xb, 0)
        for j in range(12, -1, -1): a = j/12*math.pi/2; ctx.line_to(xb*math.sin(a), -h*math.cos(a))
        ctx.close_path(); c = hexc(a0 if k % 2 == 0 else a1)
        fill_ink(ctx, mixc(c, (0.25, 0.15, 0.4), 0.05*k), 4.5)
    return xs

def chute_box(ctx, x, y, s=1.0, sway=0.0, op=1.0, boxop=0.0, cw=620, L=330, **kw):
    """box hanging under its parachute; (x, y) = box bottom centre; op 0 = streaming bundle .. 1 = full canopy"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    top = -TH - LH
    ctx.translate(0, top - L); ctx.rotate(sway); ctx.translate(0, -(top - L))
    w = lerp(70, cw, op); h = lerp(230, cw*0.52, op)
    n = 7
    ctx.set_source_rgb(*hexc('#4a4038')); ctx.set_line_width(3.5)
    for k in range(n+1):
        cx = -w/2*math.cos(math.pi*k/n)
        ctx.move_to(cx, top - L); ctx.line_to((-BW/2 + 14) if k < n/2 else (BW/2 - 14), top + 4)
    ctx.stroke()
    ctx.save(); ctx.translate(0, top - L); canopy(ctx, w, h); ctx.restore()
    box(ctx, 0, 0, 1.0, boxop, **kw)
    ctx.restore()

def rag(ctx, x, y, s=1.0):
    """collapsed parachute on the ground"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-190, 0); ctx.curve_to(-180, -60, -120, -50, -95, -78); ctx.curve_to(-60, -110, -20, -60, 20, -84); ctx.curve_to(70, -110, 110, -50, 150, -44); ctx.curve_to(190, -36, 200, -10, 190, 0)
    ctx.close_path(); fill_ink(ctx, hexc('#f1e8d2'), 5)
    for a, b in ((-120, -60), (-30, 10), (60, 100)):
        ctx.move_to(a, 0); ctx.curve_to(a, -40, b, -40, b, -62); ctx.curve_to(b + 20, -30, a + 50, -20, a + 44, 0); ctx.close_path(); ctx.set_source_rgb(*hexc('#e58a4a')); ctx.fill()
    ctx.restore()

def pine(ctx, x, gy, h, col='#3f6b4a', lw=3.5):
    ctx.rectangle(x - h*0.035, gy - h*0.14, h*0.07, h*0.15); fill_ink(ctx, hexc('#6b4a33'), lw)
    for k in range(3):
        w = h*(0.27 - 0.065*k); yb = gy - h*(0.12 + 0.25*k)
        ctx.move_to(x, yb - h*0.40); ctx.line_to(x + w, yb); ctx.curve_to(x + w*0.4, yb + h*0.03, x - w*0.4, yb + h*0.03, x - w, yb); ctx.close_path()
        fill_ink(ctx, mixc(hexc(col), (1, 1, 1), 0.05*k), lw)

def mountains(ctx, gy, hgt, col, seed=1, snow=True, step=330):
    rnd = random.Random(seed); x = -1400
    pts = []
    while x < 2600: pts.append((x, rnd.uniform(0.6, 1.0)*hgt)); x += step*rnd.uniform(0.8, 1.2)
    ctx.move_to(-1800, gy + 3000)
    ctx.line_to(-1800, gy)
    for i, (px, h) in enumerate(pts):
        ctx.line_to(px, gy - h)
        if i + 1 < len(pts): ctx.line_to((px + pts[i+1][0])/2 + 20, gy - min(h, pts[i+1][1])*0.42)
    ctx.line_to(3000, gy); ctx.line_to(3000, gy + 3000); ctx.close_path(); fill_ink(ctx, hexc(col), 4.5)
    if snow:
        for i, (px, h) in enumerate(pts):
            if 0 < i < len(pts) - 1:
                lx = (px + pts[i-1][0])/2 + 20; ly = min(h, pts[i-1][1])*0.42; rx = (px + pts[i+1][0])/2 + 20; ry = min(h, pts[i+1][1])*0.42
                u = 0.34
                a = (lerp(px, lx, u), gy - lerp(h, ly, u)); b = (lerp(px, rx, u), gy - lerp(h, ry, u))
                ctx.move_to(px, gy - h); ctx.line_to(*a); ctx.line_to(lerp(a[0], b[0], 0.3), a[1] - 14); ctx.line_to(lerp(a[0], b[0], 0.5), max(a[1], b[1]) + 12); ctx.line_to(lerp(a[0], b[0], 0.72), b[1] - 10); ctx.line_to(*b); ctx.close_path(); fill_ink(ctx, (0.97, 0.98, 1), 3.5)

def forest(ctx, gy, h=170, col='#3f6b4a', seed=2, step=80, base=None):
    rnd = random.Random(seed)
    ctx.rectangle(-1800, gy - 20, 5200, 3000); fill_ink(ctx, hexc(base or col), 3.5)
    for i in range(int(4000/step)):
        pine(ctx, -1400 + i*step + rnd.uniform(-18, 18), gy + rnd.uniform(-12, 22), h*rnd.uniform(0.75, 1.2), col, 3)

def ground(ctx, gy, c0=GRASS, c1=GRASS2, tufts=True, seed=4):
    ctx.rectangle(-2500, gy, 7000, 3200)
    g = cairo.LinearGradient(0, gy, 0, gy + 800); g.add_color_stop_rgb(0, *hexc(c0)); g.add_color_stop_rgb(1, *hexc(c1))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    if tufts:
        rnd = random.Random(seed); ctx.set_source_rgba(0.12, 0.25, 0.1, 0.45); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(46):
            x, y = rnd.uniform(-200, 1280), gy + 40 + rnd.random()**1.2*900
            for d in (-10, 0, 10): ctx.move_to(x, y); ctx.line_to(x + d, y - 20 + abs(d)*0.5)
        ctx.stroke()

def water_lines(ctx, t, x0, x1, y0, y1, n=14, seed=1, sp=30):
    rnd = random.Random(seed); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(n):
        L = rnd.uniform(40, 100); u = (rnd.random()*(x1-x0) + t*sp) % (x1 - x0 - L); y = rnd.uniform(y0, y1)
        ctx.move_to(x0 + u, y); ctx.line_to(x0 + u + L, y)
    ctx.stroke()

def cabin(ctx, x, gy, w, h, col='#a5713f', up=1.0):
    if up <= 0: return
    ctx.save(); ctx.translate(x, gy); ctx.scale(1, up)
    ctx.rectangle(-w/2, -h, w, h); fill_ink(ctx, hexc(col), 5)
    ctx.set_source_rgba(0.2, 0.1, 0.02, 0.4); ctx.set_line_width(4)
    for k in range(1, 6): ctx.move_to(-w/2, -h*k/6); ctx.line_to(w/2, -h*k/6)
    ctx.stroke()
    ctx.rectangle(w*0.2, -h - w*0.36, w*0.12, w*0.3); fill_ink(ctx, hexc('#8a8378'), 4.5)
    ctx.move_to(-w*0.62, -h + 6); ctx.line_to(0, -h - w*0.36); ctx.line_to(w*0.62, -h + 6); ctx.close_path(); fill_ink(ctx, hexc('#8a3f34'), 5)
    ctx.rectangle(-w*0.36, -h*0.72, w*0.26, h*0.72); fill_ink(ctx, hexc('#5b3a22'), 4.5)
    ctx.rectangle(w*0.06, -h*0.72, w*0.3, h*0.36); fill_ink(ctx, hexc('#ffe2a1'), 4.5)
    ctx.move_to(w*0.21, -h*0.72); ctx.line_to(w*0.21, -h*0.36); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

def lodge(ctx, x, gy, s=1.0, seed=3):
    """beaver lodge: a dome of sticks"""
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    ctx.move_to(-230, 0); ctx.curve_to(-170, -130, -70, -190, 0, -190); ctx.curve_to(70, -190, 170, -130, 230, 0); ctx.close_path(); fill_ink(ctx, hexc('#6f4c30'), 5.5)
    rnd = random.Random(seed)
    for k in range(30):
        u = rnd.uniform(-0.8, 0.8); top = -190*(1 - abs(u)**1.7); y = rnd.uniform(top*0.82, -14); a = rnd.uniform(-0.5, 0.5) + u*0.8; L = rnd.uniform(30, 58)
        stroke(ctx, [(u*200 - L*math.cos(a), y - L*math.sin(a)), (u*200 + L*math.cos(a), min(y + L*math.sin(a), -4))], 11, hexc(['#a77a4c', '#8a6038', '#bd9262'][k % 3]), 3)
    ctx.restore()

def dam(ctx, x0, x1, y, h=90, seed=5):
    ctx.move_to(x0, y); ctx.curve_to(x0 + 40, y - h*1.1, x1 - 40, y - h*1.1, x1, y); ctx.close_path(); fill_ink(ctx, hexc('#6f4c30'), 5)
    rnd = random.Random(seed)
    for k in range(int((x1 - x0)/17)):
        x = rnd.uniform(x0 + 40, x1 - 40); yy = y - rnd.uniform(0.08, 0.8)*h; a = rnd.uniform(-0.4, 0.4); L = rnd.uniform(34, 62)
        stroke(ctx, [(x - L*math.cos(a), yy - L*math.sin(a)), (x + L*math.cos(a), yy + L*math.sin(a))], 12, hexc(['#a77a4c', '#8a6038', '#bd9262'][k % 3]), 3)

def plane(ctx, x, y, s, t, door=None):
    """silver twin-engine transport, side view facing right, about 900 long at s=1"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    sil = hexc('#cdd5dd'); dk = hexc('#97a3b0')
    ctx.move_to(-390, -20); ctx.line_to(-470, -150); ctx.curve_to(-440, -175, -390, -170, -370, -150); ctx.line_to(-300, -30); ctx.close_path(); fill_ink(ctx, hexc('#d9653b'), 6)
    ctx.move_to(-440, -10); ctx.curve_to(-300, -90, -100, -108, 120, -108); ctx.curve_to(190, -108, 210, -100, 250, -70); ctx.curve_to(380, -62, 450, -30, 450, 4)
    ctx.curve_to(450, 50, 330, 78, 180, 80); ctx.curve_to(-60, 84, -300, 50, -440, 10); ctx.close_path()
    g = cairo.LinearGradient(0, -110, 0, 84); g.add_color_stop_rgb(0, *mixc(sil, (1, 1, 1), 0.5)); g.add_color_stop_rgb(1, *dk); ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(168, -62); ctx.line_to(176, -98); ctx.curve_to(206, -96, 222, -84, 240, -62); ctx.close_path(); fill_ink(ctx, hexc('#6f93b0'), 5)
    for k in range(3): rrect(ctx, -40 + k*64, -66, 40, 34, 10); fill_ink(ctx, hexc('#6f93b0'), 4.5)
    # open door at the back
    rrect(ctx, -235, -62, 130, 118, 12); ctx.set_source_rgb(*hexc('#2b2f3a')); ctx.fill()
    if door:
        ctx.save(); rrect(ctx, -235, -62, 130, 118, 12); ctx.clip(); door(ctx); ctx.restore()
    rrect(ctx, -235, -62, 130, 118, 12); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    # wing + engine
    ctx.move_to(-30, 36); ctx.line_to(170, 36); ctx.curve_to(180, 60, 150, 74, 120, 74); ctx.line_to(-60, 66); ctx.close_path(); fill_ink(ctx, dk, 5.5)
    rrect(ctx, 60, 22, 190, 76, 34); fill_ink(ctx, mixc(sil, (1, 1, 1), 0.2), 6)
    rrect(ctx, 226, 26, 34, 68, 12); fill_ink(ctx, hexc('#4a525c'), 5)
    ell(ctx, 272, 60, 12, 104); ctx.set_source_rgba(0.2, 0.2, 0.25, 0.20); ctx.fill()
    L = 100*math.sin(t*41); stroke(ctx, [(272, 60 - L), (272, 60 + L)], 9, hexc('#3a3a42'))
    ell(ctx, 274, 60, 15, 15); fill_ink(ctx, hexc('#d9653b'), 4)
    ctx.move_to(-440, 0); ctx.line_to(-300, -8); ctx.line_to(-300, 12); ctx.line_to(-450, 16); ctx.close_path(); fill_ink(ctx, dk, 5)
    ctx.restore()

def horse(ctx, x, gy, s, rear, t, load):
    """packhorse facing right; rear 0..1 lifts the front; (x, gy) = hind foot"""
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    c = hexc('#a8693c'); dk = hexc('#7d4a28'); mane = hexc('#3d2519')
    def leg(x0, y0, pts, col):
        stroke(ctx, [(x0, y0)] + pts, 34, col, 5)
        ex, ey = pts[-1]; rrect(ctx, ex - 24, ey - 14, 50, 30, 8); fill_ink(ctx, hexc('#2c2226'), 4)
    a = -0.5*rear
    # far legs
    leg(36, -200, [(50, -110), (30, -14)], dk)
    ctx.save(); ctx.translate(0, -230); ctx.rotate(a); ctx.translate(0, 230)
    k = 30*rear*math.sin(t*16)
    leg(330, -210, [(lerp(340, 400, rear), lerp(-110, -170, rear) + k), (lerp(335, 390, rear), lerp(-14, -80, rear) + k)], dk)
    # tail
    ctx.move_to(-28, -300); ctx.curve_to(-90, -300, -110, -200, -90 + 14*math.sin(t*6), -110); ctx.curve_to(-60, -170, -60, -220, -20, -250); ctx.close_path(); fill_ink(ctx, mane, 5)
    # body, neck, head in one outline
    ctx.move_to(-30, -260); ctx.curve_to(-30, -330, 40, -330, 120, -316); ctx.curve_to(190, -306, 240, -312, 280, -330)
    ctx.line_to(370, -500); ctx.line_to(374, -540); ctx.line_to(404, -512)
    ctx.curve_to(450, -500, 500, -430, 530, -400); ctx.curve_to(540, -370, 510, -352, 484, -360); ctx.curve_to(450, -374, 430, -380, 420, -376)
    ctx.curve_to(420, -330, 400, -260, 380, -220); ctx.curve_to(340, -160, 240, -170, 170, -164); ctx.curve_to(90, -160, 20, -170, -10, -200); ctx.close_path(); fill_ink(ctx, c, 6.5)
    ctx.move_to(374, -530); ctx.curve_to(330, -500, 300, -420, 262, -330); ctx.curve_to(310, -350, 350, -400, 386, -500); ctx.close_path(); fill_ink(ctx, mane, 5)
    # eye, nostril, mouth, bridle
    if rear > 0.3:
        ell(ctx, 424, -458, 18, 18); fill_ink(ctx, (1, 1, 1), 4); ell(ctx, 427, -456, 8, 8); ctx.set_source_rgb(*INK); ctx.fill()
        ell(ctx, 496, -364, 16, 9, 0.5); fill_ink(ctx, hexc('#5a1f2a'), 3.5)
    else:
        ell(ctx, 424, -458, 9, 9); ctx.set_source_rgb(*INK); ctx.fill()
        stroke(ctx, [(484, -372), (512, -376)], 4, INK)
    ell(ctx, 516, -394, 6, 5); ctx.set_source_rgb(*INK); ctx.fill()
    stroke(ctx, [(450, -484), (440, -384)], 9, hexc('#c23b34')); stroke(ctx, [(478, -452), (444, -420)], 9, hexc('#c23b34'))
    # near legs
    leg(300, -200, [(lerp(300, 390, rear), lerp(-110, -210, rear) - k), (lerp(296, 420, rear), lerp(-14, -120, rear) - k)], c)
    # blanket + girth + load
    ctx.move_to(50, -326); ctx.line_to(222, -316); ctx.line_to(230, -230); ctx.line_to(46, -236); ctx.close_path(); fill_ink(ctx, hexc('#3f6f94'), 5)
    stroke(ctx, [(136, -240), (138, -166)], 14, hexc('#5b3a22'), 4)
    load(ctx)
    ctx.restore()
    leg(10, -200, [(16, -110), (0, -14)], c)
    ctx.restore()
    # nose ring position for the rope (bridle), in caller coordinates
    bx, by = 446, -400; ry = by + 230
    px = bx*math.cos(a) - ry*math.sin(a); py = bx*math.sin(a) + ry*math.cos(a) - 230
    return x + px*s, gy + py*s

def day(ctx, t=0, c=True):
    sky(ctx, '#3e7fd2', '#b8d0ec', -400, 1300)
    if c: cloud(ctx, 120 + t*6, 330, 1.1); cloud(ctx, 760 + t*6, 220, 0.9)

def dust(ctx, x, y, u, s=1.0):
    if not 0 < u < 1: return
    for d in (-1, 1):
        for k in range(4):
            ell(ctx, x + d*(120 + 60*k*0.6 + 130*u)*s, y - (10 + 14*k*u)*s, (34 - 4*k)*s*(0.6 + u), (24 - 3*k)*s*(0.6 + u)); ctx.set_source_rgba(0.93, 0.88, 0.76, 0.8*(1 - u)); ctx.fill()

# ---------------------------------------------------------------- shots
def s_hook(ctx, t, lt):
    cam = (1.0 + lt*0.022, 0, 0)
    layer(ctx, cam, 0.15, lambda: (sky(ctx, '#2f6fc4', '#bcd6ee', -200, 1500), cloud(ctx, 60 - lt*8, 620, 1.0), cloud(ctx, 780 - lt*8, 760, 1.2)))
    layer(ctx, cam, 0.35, lambda: (mountains(ctx, 1640, 360, '#8f9fc0', 3), mountains(ctx, 1740, 260, '#6f8f8a', 5, False), forest(ctx, 1800, 130, '#3f6b4a', 2, 70)))
    def far():
        for k in range(4):
            u = lt + 2.2 - k*2.1
            if u > 0:
                px = 400 + (lt - u)*58 - 85
                yy = 372 + 175*(1 - math.exp(-u*1.6)) + 10*u
                if u < 0.4: box(ctx, px - 6*u, yy, 0.17, face='shock')
                else: chute_box(ctx, px - 6*u, yy, 0.17, 0.12*math.sin(t*2 + k), back((u - 0.4)/0.4, 1.0), face='shock')
        plane(ctx, 400 + lt*58, 330, 0.5, t)
        for k, (x, y, q) in enumerate(((165, 1330, 0.26), (905, 1400, 0.28))):
            chute_box(ctx, x, y + lt*26, q, 0.09*math.sin(t*1.8 + k*2), face='scared', occ=((FUR2, None), (FUR, None)))
    layer(ctx, cam, 0.7, far)
    def mid():
        y = 1600 + 24*math.sin(lt*1.1) + lt*5
        chute_box(ctx, 545, y, 1.06, 0.075*math.sin(lt*1.7 + 0.4), 1.0, cw=600, L=300, occ=((FUR, None), (FUR3, None)), face='shock' if lt > 1.0 else 'scared', look=math.sin(lt*2.2), blink=(2.3 < lt < 2.42))
    layer(ctx, cam, 1.0, mid)

def s_lake(ctx, t, lt):
    gy = 1330
    cam = (1.02 + lt*0.016, 0, 0)
    layer(ctx, cam, 0.15, lambda: day(ctx, t))
    layer(ctx, cam, 0.35, lambda: (mountains(ctx, 1010, 380, '#8fa3bf', 7), forest(ctx, 1030, 120, '#4a7a55', 4, 66)))
    def mid():
        ctx.rectangle(-2500, 1060, 7000, 1800); g = cairo.LinearGradient(0, 1060, 0, 1900); g.add_color_stop_rgb(0, *hexc('#5f9fc4')); g.add_color_stop_rgb(1, *hexc('#2f6f94')); ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        water_lines(ctx, t, -150, 1250, 1290, 1860, 18)
        # far shore with the new cabins
        ctx.move_to(-2500, 1250); ctx.line_to(-2500, 1090); ctx.line_to(3500, 1090); ctx.line_to(3500, 1250)
        for i in range(0, 61): ctx.line_to(3500 - i*100, 1250 + 12*math.sin(i*1.3))
        ctx.close_path(); fill_ink(ctx, hexc(GRASS), 5)
        for k, (x, w) in enumerate(((178, 150), (655, 220))): cabin(ctx, x, 1215, w, 150, ['#b07c43', '#a5713f'][k], back((lt - 0.15 - k*0.3)/0.35))
        def hammer(c2, ex, ey, hh):
            stroke(c2, [(ex, ey), (ex - hh*0.1, ey - hh*0.7)], hh*0.1, hexc('#b98650'), 3); rrect(c2, ex - hh*0.38, ey - hh*0.95, hh*0.55, hh*0.28, 5); fill_ink(c2, hexc('#6b727c'), 4)
        shadow(ctx, 372, 1226, 60)
        person(ctx, 372, 1224, 320, '#5c7fa3', 'cap', 'smile', arms=(-0.2, 1.5 + 0.5*math.sin(lt*11)), prop=hammer, look=1)
        shadow(ctx, 890, 1232, 60)
        person(ctx, 890, 1230, 310, '#c9665a', 'bonnet', 'smile', look=-1, blink=(1.5 < lt < 1.6))
        # the real owners
        tb = lt_of(1, "right where")
        u = back((lt - tb + 0.1)/0.4, 1.2)
        lodge(ctx, 755, 1610, 0.85)
        ctx.save(); ctx.rectangle(-500, 0, 2200, 1650); ctx.clip()
        beaver(ctx, 330, 1650 + 300*(1 - u) + 130 + 5*math.sin(t*2.5), 1.15, 'bored' if lt < tb + 1.3 else 'stern', look=0.8, tail=0, sh=False, blink=(tb + 1.0 < lt < tb + 1.12))
        ctx.restore()
        if u > 0.02:
            for r in (150, 190 + 8*math.sin(t*3)): ell(ctx, 330, 1652, r, r*0.14); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(5); ctx.stroke()
        for k in (0, 1): ell(ctx, 755, 1612, 215 + k*26, 20 + k*6); ctx.set_source_rgba(1, 1, 1, 0.3); ctx.set_line_width(5); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_damage(ctx, t, lt):
    td = lt_of(2, "damming") - 0.15; tf = lt_of(2, "trees") - 0.05
    if lt < td:
        gy = 1380
        cam = (1.05 + lt*0.04, 0, 0)
        layer(ctx, cam, 0.15, lambda: day(ctx, t))
        layer(ctx, cam, 0.35, lambda: (mountains(ctx, 1230, 330, '#8fa3bf', 9), forest(ctx, 1270, 130, '#4a7a55', 6, 70)))
        def mid():
            ground(ctx, gy)
            cabin(ctx, 235, gy + 30, 250, 180)
            ang = -math.radians(86)*clamp((lt - tf + 0.45)/0.6)**2.2
            bx, by = 690, gy + 190
            ctx.move_to(bx - 42, by + 12); ctx.line_to(bx - 34, by - 60); ctx.line_to(bx, by - 96); ctx.line_to(bx + 34, by - 60); ctx.line_to(bx + 42, by + 12); ctx.close_path(); fill_ink(ctx, hexc('#e3bd85'), 5)
            ctx.save(); ctx.translate(bx, by - 70); ctx.rotate(ang)
            ctx.move_to(-34, -20); ctx.line_to(0, 10); ctx.line_to(34, -20); ctx.line_to(24, -340); ctx.line_to(-24, -340); ctx.close_path(); fill_ink(ctx, hexc('#8a5a36'), 5)
            for dx, dy, r in ((-70, -340, 88), (70, -340, 88), (0, -440, 110)): ell(ctx, dx, dy, r, r); fill_ink(ctx, hexc('#5f9440'), 5.5)
            for dx, dy, r in ((-50, -360, 74), (50, -360, 74), (0, -430, 92)): ell(ctx, dx, dy, r, r); ctx.set_source_rgb(*hexc('#6aa148')); ctx.fill()
            ctx.restore()
            dust(ctx, 400, by + 20, (lt - tf - 0.15)/0.7, 1.4)
            beaver(ctx, 885, gy + 250, 0.95, 'smile' if lt > tf + 0.2 else 'neutral', look=-1, tail=0)
            if lt < tf - 0.3:
                rnd = random.Random(int(t*12))
                for k in range(6): ell(ctx, 760 + rnd.uniform(-40, 30), gy + 80 + rnd.uniform(-50, 60), 7, 5); ctx.set_source_rgb(*hexc('#e3bd85')); ctx.fill()
        layer(ctx, cam, 1.0, mid)
    else:
        u = lt - td; gy = 1180
        cam = (1.05 + u*0.035, 0, 0)
        layer(ctx, cam, 0.15, lambda: day(ctx, t))
        layer(ctx, cam, 0.35, lambda: (mountains(ctx, 1040, 330, '#8fa3bf', 11), forest(ctx, 1080, 120, '#4a7a55', 8, 70)))
        def mid():
            ground(ctx, gy)
            # crop rows
            for k in range(14):
                x = -60 + k*92
                for dx in (-12, 0, 12): stroke(ctx, [(x, gy + 74), (x + dx, gy + 40)], 6, hexc('#4f7f3a'))
            shadow(ctx, 850, gy + 186, 80)
            person(ctx, 850, gy + 184, 500, '#5c7fa3', 'cap', 'shock', arms=(-2.3, 2.3), look=-1)
            # the ditch, cut open toward the viewer
            ctx.rectangle(-2500, gy + 230, 7000, 260); fill_ink(ctx, hexc('#8a6a48'), 5)
            lev = 210*sstep(u/1.3)
            ctx.rectangle(-2500, gy + 490 - 40 - lev, 2500 + 470, 40 + lev); fill_ink(ctx, hexc('#4f8fb8'), 4.5)
            water_lines(ctx, t, -150, 400, gy + 480 - lev, gy + 480, 9, 3, 50)
            ctx.rectangle(-2500, gy + 490, 7000, 2600); fill_ink(ctx, hexc('#7a5a3c'), 5)
            rnd = random.Random(8)
            for k in range(26): ell(ctx, rnd.uniform(-100, 1180), gy + 540 + rnd.random()*420, 16, 10); ctx.set_source_rgba(0, 0, 0, 0.13); ctx.fill()
            dam(ctx, 330, 660, gy + 494, 290)
            beaver(ctx, 480, gy + 262, 0.95, 'smile', look=0.3, tail=0, stick=True, sh=False)
        layer(ctx, cam, 1.0, mid)

def truck(ctx, x, gy, s=1.0):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    box(ctx, -115, -118, 0.72, face='neutral', look=0.6)
    col = hexc('#4f7f5a')
    ctx.rectangle(-250, -140, 270, 78); fill_ink(ctx, col, 6)
    ctx.move_to(20, -62); ctx.line_to(20, -250); ctx.curve_to(20, -268, 40, -270, 60, -270); ctx.line_to(120, -270); ctx.curve_to(142, -268, 150, -200, 160, -170); ctx.line_to(240, -160); ctx.curve_to(262, -150, 264, -100, 262, -62); ctx.close_path(); fill_ink(ctx, col, 6)
    ctx.move_to(46, -178); ctx.line_to(46, -244); ctx.line_to(112, -244); ctx.line_to(134, -178); ctx.close_path(); fill_ink(ctx, hexc('#bcd8ea'), 4.5)
    ell(ctx, 250, -124, 13, 18); fill_ink(ctx, hexc('#ffe9a8'), 4)
    ctx.rectangle(-262, -64, 530, 18); fill_ink(ctx, hexc('#3a3a42'), 4)
    for wx in (-160, 172): ell(ctx, wx, -44, 50, 50); fill_ink(ctx, hexc('#2a2a33'), 6); ell(ctx, wx, -44, 21, 21); fill_ink(ctx, hexc('#c8ccd2'), 4)
    ctx.restore()

def s_mountains(ctx, t, lt):
    k = sstep(lt/4.2)
    cam = (1.12 - 0.05*k + lt*0.012, 0, lerp(120, -40, k))
    layer(ctx, cam, 0.12, lambda: day(ctx, t))
    layer(ctx, cam, 0.25, lambda: mountains(ctx, 1010, 640, '#9db0cf', 13, True, 420))
    layer(ctx, cam, 0.4, lambda: mountains(ctx, 1130, 440, '#7f96a8', 17, True, 360))
    layer(ctx, cam, 0.55, lambda: (forest(ctx, 1180, 170, '#4a7a55', 9, 76), forest(ctx, 1260, 200, '#3f6b4a', 10, 92)))
    def mid():
        gy = 1400
        ground(ctx, gy)
        # the road ends here
        ctx.move_to(-2500, gy + 130); ctx.line_to(700, gy + 130); ctx.curve_to(790, gy + 140, 790, gy + 300, 700, gy + 310); ctx.line_to(-2500, gy + 310); ctx.close_path(); fill_ink(ctx, hexc('#c9a878'), 5)
        shadow(ctx, 348, gy + 252, 235)
        truck(ctx, 348, gy + 250, 0.92)
        ranger(ctx, 815, gy + 330, 480, 'smile' if lt > 1.6 else 'neutral', arms=(-0.2, 2.2 + 0.06*math.sin(lt*3)), look=0.6)
    layer(ctx, cam, 1.0, mid)

def s_horse(ctx, t, lt):
    tp = lt_of(4, "and the horses") + 0.1
    gy = 1420
    rear = back((lt - tp)/0.35, 0.8) if lt > tp else 0.0
    cam = (1.04 + lt*0.03, 0, 0)
    def bg():
        sky(ctx, '#f2a65a', '#fbe3b0', -300, 1300)
        for r, a in ((260, 0.25), (190, 0.35)): ell(ctx, 830, 420, r + 10*math.sin(t*4), r + 10*math.sin(t*4)); ctx.set_source_rgba(1, 0.95, 0.7, a); ctx.fill()
        ell(ctx, 830, 420, 125, 125); fill_ink(ctx, hexc('#ffe27a'), 5)
    layer(ctx, cam, 0.12, bg)
    layer(ctx, cam, 0.35, lambda: (mountains(ctx, 1230, 420, '#c99a7a', 19, False), mountains(ctx, 1290, 240, '#b08a5a', 21, False)))
    def mid():
        ground(ctx, gy, '#c9b06a', '#a8904e')
        ctx.move_to(-2500, gy + 180); ctx.line_to(3500, gy + 180); ctx.line_to(3500, gy + 330); ctx.line_to(-2500, gy + 330); ctx.close_path(); ctx.set_source_rgb(*hexc('#dcc48c')); ctx.fill()
        hot = lt > lt_of(4, "The beavers")
        def load(c2):
            jig = 8*math.sin(t*25)*rear
            box(c2, 138, -322 + jig*0.4, 0.86, face='shock' if rear > 0.2 else ('bored' if hot else 'neutral'), look=0.2)
            if hot:
                for k in range(4):
                    ph = (t*1.1 + k*0.25) % 1; dx = [-110, -20, 70, 130][k]
                    c2.save(); c2.translate(138 + dx, -500 - 60*math.sin(ph*math.pi) + 20*ph); ell(c2, 0, 0, 8, 12); fill_ink(c2, hexc('#8fd0f0'), 3); c2.restore()
        shadow(ctx, 350, gy + 262, 210)
        px = 215
        nx, ny = horse(ctx, px, gy + 255, 0.88, rear, t, load)
        aa = lerp(-0.6, -2.2, clamp(rear))
        hx, hy = hand(890, gy + 300, 400, -1, aa, -0.07*rear)
        ctx.move_to(nx, ny); ctx.curve_to(lerp(nx, hx, 0.3), max(ny, hy) + 70*(1 - rear) + 10, lerp(nx, hx, 0.7), hy + 60*(1 - rear) + 6, hx, hy); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
        ranger(ctx, 890, gy + 300, 400, 'shock' if rear > 0.1 else 'neutral', arms=(aa, 0.2 + 2.1*rear), lean=-0.07*rear, look=-1)
    layer(ctx, cam, 1.0, mid)

def pack(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -62, -84, 124, 84, 18); fill_ink(ctx, hexc('#7d7a4a'), 5)
    for d in (-28, 28): ctx.rectangle(d - 7, -84, 14, 84); fill_ink(ctx, hexc('#c9b98a'), 3)
    rrect(ctx, -14, -56, 28, 24, 5); fill_ink(ctx, hexc('#9aa3ad'), 3)
    ctx.restore()

def s_heter(ctx, t, lt):
    to = lt_of(5, "parachutes") - 0.1
    u = lt - to
    cam = (1.05 + lt*0.03, 0, 0)
    def wall():
        ctx.rectangle(-2000, -2000, 5000, 6000); ctx.set_source_rgb(*hexc('#b9a27c')); ctx.fill()
        ctx.set_source_rgba(0.3, 0.2, 0.1, 0.22); ctx.set_line_width(5)
        for k in range(-12, 24): ctx.move_to(k*130, -2000); ctx.line_to(k*130, 4000)
        ctx.stroke()
        for j, y in enumerate((480, 760, 1040)):
            for i in range(-2, 9): pack(ctx, 20 + i*175 + (j % 2)*40, y, 1.05)
            ctx.rectangle(-1500, y, 4200, 28); fill_ink(ctx, hexc('#7a4a2c'), 5)
    layer(ctx, cam, 0.5, wall)
    def mid():
        gy = 1480
        ctx.rectangle(-2000, gy, 5000, 2500); fill_ink(ctx, hexc('#8d8478'), 5)
        ctx.set_source_rgba(0, 0, 0, 0.1); ctx.set_line_width(5)
        for k in range(-6, 14): ctx.move_to(540 + (k*200 - 700)*1.0, gy); ctx.line_to(540 + (k*200 - 700)*1.9, gy + 900)
        ctx.stroke()
        # table
        for x in (165, 560): ctx.rectangle(x, gy - 60, 34, 330); fill_ink(ctx, hexc('#7a4a2c'), 5)
        rrect(ctx, 130, gy - 100, 510, 50, 10); fill_ink(ctx, hexc('#a0703e'), 6)
        if u > 0:
            op = back(u/0.45, 1.3); jb = 8*math.sin(lt*5)*math.exp(-u)
            w = 460*op; h = 265*op; yb = gy - 180 - 330*clamp(op) + jb
            ctx.set_source_rgb(*hexc('#4a4038')); ctx.set_line_width(4)
            for k in range(8): ctx.move_to(360 - w/2*math.cos(math.pi*k/7), yb); ctx.line_to(360, gy - 176)
            ctx.stroke()
            ctx.save(); ctx.translate(360, yb); canopy(ctx, w, max(20, h)); ctx.restore()
        pack(ctx, 360, gy - 100, 1.3)
        idea = lt > lt_of(5, "had an idea")
        aa = lerp(0.2, 2.0, sstep((lt - lt_of(5, "had an idea"))/0.25)*1.08)
        if idea:
            s = back((lt - lt_of(5, "had an idea"))/0.3)
            bx, by = 800, gy - 530
            ctx.save(); ctx.translate(bx, by); ctx.scale(s, s)
            for k in range(8): a = k*TAU/8 + 0.2; stroke(ctx, [(95*math.cos(a), 95*math.sin(a)), (125*math.cos(a), 125*math.sin(a))], 9, hexc('#ffe27a'), 3)
            rrect(ctx, -24, 44, 48, 42, 8); fill_ink(ctx, hexc('#9aa3ad'), 4.5)
            ell(ctx, 0, 0, 62, 62); fill_ink(ctx, hexc('#ffe27a'), 5.5)
            ctx.restore()
        ranger(ctx, 785, gy + 240, 550, 'smile' if idea else 'neutral', arms=(-0.1, aa), look=-1, blink=(0.8 < lt < 0.92))
    layer(ctx, cam, 1.0, mid)

def field(ctx, cam, t, gy, sock=True):
    layer(ctx, cam, 0.15, lambda: day(ctx, t))
    layer(ctx, cam, 0.35, lambda: (mountains(ctx, gy - 130, 330, '#8fa3bf', 23), forest(ctx, gy - 90, 110, '#4a7a55', 12, 66)))
    def g():
        ground(ctx, gy)
        if sock:
            ctx.rectangle(84, gy - 230, 14, 250); fill_ink(ctx, hexc('#d9d9d9'), 4)
            f = 12*math.sin(t*6)
            ctx.move_to(98, gy - 230); ctx.curve_to(150, gy - 236, 190, gy - 220 + f, 250, gy - 206 + f); ctx.line_to(250, gy - 176 + f); ctx.curve_to(190, gy - 176 + f, 150, gy - 162, 98, gy - 162); ctx.close_path(); fill_ink(ctx, hexc('#e8743a'), 5)
    layer(ctx, cam, 1.0, g)

def s_box(ctx, t, lt):
    tc = lt_of(6, "that would"); tl = lt_of(6, "spring open") - 0.05
    if lt < tc:
        cam = (1.05 + lt*0.04, 0, 0)
        def wall():
            ctx.rectangle(-2000, -2000, 5000, 6000); ctx.set_source_rgb(*hexc('#d9b98a')); ctx.fill()
            ctx.set_source_rgba(0.35, 0.2, 0.08, 0.25); ctx.set_line_width(5)
            for k in range(-10, 30): ctx.move_to(-1500, k*110); ctx.line_to(2600, k*110)
            ctx.stroke()
            rrect(ctx, 620, 470, 300, 330, 10); fill_ink(ctx, hexc('#9cc4e4'), 8)
            stroke(ctx, [(770, 470), (770, 800)], 10, hexc('#7a4a2c')); stroke(ctx, [(620, 635), (920, 635)], 10, hexc('#7a4a2c'))
            for k, x in enumerate((150, 250, 350, 450)):   # tools on the wall
                stroke(ctx, [(x, 560), (x, 720)], 18, hexc('#8a5a36'), 4); rrect(ctx, x - (34 if k % 2 else 14), 520, 68 if k % 2 else 28, 56, 8); fill_ink(ctx, hexc('#8c96a0'), 4.5)
        layer(ctx, cam, 0.5, wall)
        aa = 1.25 + 0.5*abs(math.sin(lt*9))
        def mid():
            def hammer(c2, ex, ey, hh):
                q = -0.9*(aa - 1.25)
                c2.save(); c2.translate(ex, ey); c2.rotate(q); stroke(c2, [(0, 0), (hh*0.6, 0)], hh*0.1, hexc('#b98650'), 3); c2.translate(hh*0.6, 0); rrect(c2, -hh*0.12, -hh*0.27, hh*0.26, hh*0.54, 5); fill_ink(c2, hexc('#6b727c'), 4); c2.restore()
            ranger(ctx, 270, 1565, 700, 'strain', arms=(-0.1, aa), prop=hammer, look=1)
            ctx.rectangle(-2000, 1400, 5000, 70); fill_ink(ctx, hexc('#a0703e'), 6)
            ctx.rectangle(-2000, 1470, 5000, 2500); fill_ink(ctx, hexc('#7a4a2c'), 6)
            ctx.set_source_rgba(0, 0, 0, 0.15); ctx.set_line_width(5)
            for k in range(-6, 14): ctx.move_to(k*170, 1470); ctx.line_to(k*170, 3000)
            ctx.stroke()
            box(ctx, 750, 1400, 1.35, occ=(None, None))
        layer(ctx, cam, 1.0, mid)
    else:
        gy = 1330; cam = (1.06 + (lt - tc)*0.035, 0, 0)
        field(ctx, cam, t, gy, False)
        def mid():
            u = lt - tl; land = gy + 250
            y = land - 1900*(tl - lt)**2*2.2 - 900*(tl - lt) if u < 0 else land
            op = back(u/0.22, 1.2) if u > 0 else 0
            s = 1.35
            shadow(ctx, 600, land + 4, 220 if u > -0.2 else 120)
            box(ctx, 600, y, s, op, face='shock' if u < 0.75 else 'smile', look=0)
            dust(ctx, 600, land, u/0.7, 1.5)
        layer(ctx, cam, 1.0, mid)

def s_test(ctx, t, lt):
    ag = []; txt = TIM[7]["text"]; k = -1
    for _ in range(3):
        k = txt.find("gain", k + 1); ag.append(TIM[7]["start"] + (TIM[7]["end"] - TIM[7]["start"])*(k - 1)/len(txt) - (T[7] - 0.1) - 0.12)
    n = sum(lt >= a for a in ag)
    gy = 1300; land = gy + 280
    st = 0.0 if n == 0 else ag[n-1]
    tl = lt_of(7, "Geronimo") - 0.15 if n == 0 else st + 0.30
    x = (430, 400, 460, 420)[n]
    cam = ((1.03, 1.07, 1.10, 1.13)[n] + (lt - st)*0.025, 0, (0, 60, 110, 150)[n])
    field(ctx, cam, t, gy)
    def mid():
        u = lt - tl
        hf = ('neutral', 'smile', 'neutral', 'bored')[n]
        ranger(ctx, 860, gy + 300, 440, hf, arms=(-0.25, 0.2) if u < 0 else (-1.2, 0.2), look=-1)
        if u < 0: y = land - (330 if n == 0 else 1500)*(tl - lt)
        else: y = land
        op = back(u/0.2, 1.1) if u > 0 else 0
        face = 'shock' if u < 0.15 and n == 0 else ('scared' if n == 0 else 'bored')
        if u > 0: rag(ctx, x + 165, land - 50, 0.68)
        shadow(ctx, x, land + 4, 145)
        occ = ((FURG, 'g'),)
        if u < 0: chute_box(ctx, x, y, 0.85, 0.05*math.sin(lt*3)*clamp(-u), 1.0, cw=560, L=280, occ=occ, face=face)
        else: box(ctx, x, y, 0.85, op, occ=occ, face=face, look=0.5)
        dust(ctx, x, land, u/0.55, 1.1)
    layer(ctx, cam, 1.0, mid)

def s_climb(ctx, t, lt):
    gy = 1300; land = gy + 290
    tj = lt_of(8, "climbed") + 0.15; tc = lt_of(8, "by himself") - 0.1
    cam = (1.03 + lt*0.016, 0, 170)
    field(ctx, cam, t, gy, False)
    bx = 520; s = 0.86
    def mid():
        ranger(ctx, 918, gy + 250, 365, 'shock' if tj < lt < tc + 0.3 else 'neutral', arms=(-0.25, 0.2), look=-1)
        shadow(ctx, bx, land + 4, 165)
        occ = ((FURG, 'g'),)
        op = 1 - sstep((lt - tc)/0.28)
        jumped = lt >= tj + 0.42
        # lid is hinged on the far (right) side so he can climb in from the left
        box(ctx, bx, land, s, op if op > 0.01 else 0.0, occ=occ if jumped else (None,), face='bored', flip=-1, look=0.0, blink=(tc + 0.45 < lt < tc + 0.57))
        if not jumped:
            w = clamp(lt/tj); x = lerp(205, 262, w); y = land; rot = 0
            if lt > tj: v = (lt - tj)/0.42; x = lerp(262, bx - 20, v); y = land - 130*math.sin(v*math.pi*0.72) - 10*v; rot = -0.35*math.cos(v*math.pi*0.8)
            if lt <= tj: shadow(ctx, x - 20, land + 4, 100)
            beaver_side(ctx, x, y, 0.6, lt*9 if lt <= tj else 1.0, kind='g', rot=rot)
    layer(ctx, cam, 1.0, mid)

def s_flight(ctx, t, lt):
    cam = (1.01 + lt*0.012, 0, 0)
    layer(ctx, cam, 0.15, lambda: (sky(ctx, '#2f6fc4', '#c4daf0', -200, 1600),))
    def cl():
        for k, (x, y, s) in enumerate(((300, 300, 1.0), (900, 780, 1.3), (1500, 420, 1.1), (80, 1080, 1.2))):
            cloud(ctx, (x - lt*150 + 300) % 1800 - 400, y, s)
    layer(ctx, cam, 0.3, cl)
    layer(ctx, cam, 0.35, lambda: (mountains(ctx, 1640, 330, '#8f9fc0', 3), mountains(ctx, 1730, 230, '#6f8f8a', 5, False), forest(ctx, 1800, 130, '#3f6b4a', 2, 70)))
    def mid():
        py = 600 + 8*math.sin(lt*2.4); px = 562
        s = 0.98
        for k in range(8):
            u = lt - 0.35 - k*0.44
            if u <= 0: continue
            x = px - 170*s - 115*u; y = py + 60 + 560*u
            sw = 0.30*math.exp(-u)*math.sin(u*6) + 0.06*math.sin(u*3 + k); oc = ((FUR, None), ((FUR2, FUR3)[k % 2], None))
            if y > 2300: continue
            if u < 0.35: box(ctx, x, y, 0.32, face='shock', occ=oc, rot=0.5*u)
            else: chute_box(ctx, x, y, 0.32, sw, back((u - 0.35)/0.3, 1.0), cw=560, L=220, face='shock' if u < 1.2 else 'neutral', occ=oc)
        def door(c2):
            person(c2, -150, 190, 250, KHAKI, None, 'neutral', arms=(-0.9 - 0.5*math.sin(lt*15), 0.1), look=-1)
            hh = 250/3.5; ell(c2, -150, 190 - 2.98*hh - hh*0.34, hh*0.9, hh*0.13); fill_ink(c2, hexc('#a98a55'), 4)
        plane(ctx, px, py, s, t, door)
    layer(ctx, cam, 1.0, mid)

def stream(ctx, gy, t, x=560, w=90, col='#4f9cc4'):
    ctx.move_to(x - 30, gy); ctx.curve_to(x + 160, gy + 80, x - 260, gy + 130, x - 180, gy + 240); ctx.curve_to(x - 100, gy + 360, x + 420, gy + 340, x + 900, gy + 420)
    ctx.line_to(x + 900, gy + 420 + w*1.5); ctx.curve_to(x + 300, gy + 470, x - 320, gy + 480, x - 330, gy + 250); ctx.curve_to(x - 330, gy + 110, x + 60, gy + 70, x - 70, gy); ctx.close_path(); fill_ink(ctx, hexc(col), 5)

def s_lucky(ctx, t, lt):
    gy = 1060
    cam = (1.02 + lt*0.016, 0, 0)
    layer(ctx, cam, 0.15, lambda: day(ctx, t))
    layer(ctx, cam, 0.35, lambda: (mountains(ctx, gy - 60, 470, '#8fa3bf', 27), forest(ctx, gy - 20, 150, '#4a7a55', 14, 72)))
    def mid():
        ground(ctx, gy)
        for k, (x, y) in enumerate(((850, 560), (250, 440))):
            yy = y + lt*70; chute_box(ctx, x + 10*math.sin(t + k), yy, 0.42, 0.08*math.sin(t*1.8 + k), face='smile', occ=((FUR, None), (FUR3, None)))
        rag(ctx, 490, gy + 190, 0.42); shadow(ctx, 330, gy + 234, 120); box(ctx, 330, gy + 230, 0.75, 1.0, occ=((FUR3, None), (FUR2, None)), face='smile', look=0.4)
        rag(ctx, 915, gy + 290, 0.5); shadow(ctx, 760, gy + 344, 120); box(ctx, 760, gy + 340, 0.75, 1.0, occ=((FUR, None), (FUR3, None)), face='smile', look=-0.4)
        tl = 0.75; land = gy + 660; u = lt - tl
        shadow(ctx, 480, land + 4, 170)
        if u < 0: chute_box(ctx, 480, land - 330*(tl - lt), 1.0, 0.03*math.sin(lt*4), 1.0, cw=560, L=230, face='scared')
        else:
            rag(ctx, 715, land - 40, 0.8)
            box(ctx, 480, land, 1.0, back(u/0.22, 1.2), face='shock' if u < 0.35 else 'smile')
        dust(ctx, 480, land, u/0.6, 1.1)
    layer(ctx, cam, 1.0, mid)

def s_sad(ctx, t, lt):
    cam = (1.10 - lt*0.016, 0, 0)
    layer(ctx, cam, 0.15, lambda: (sky(ctx, '#3a3f6b', '#f0b58a', -100, 1500), cloud(ctx, 100 + lt*6, 520, 1.1, (0.85, 0.7, 0.72), 0.6), cloud(ctx, 740 + lt*6, 900, 1.3, (0.95, 0.78, 0.7), 0.6)))
    layer(ctx, cam, 0.35, lambda: (mountains(ctx, 1560, 360, '#7a6a90', 31, False), mountains(ctx, 1680, 250, '#5a5478', 33, False), forest(ctx, 1770, 150, '#3a3f5c', 16, 72)))
    layer(ctx, cam, 1.0, lambda: chute_box(ctx, 545, 1180 + lt*34, 0.85, 0.05*math.sin(lt*1.2), 1.0, boxop=0.0, cw=600, L=300, occ=((FUR, None), None), face='sad', look=0.9, blink=(1.6 < lt < 1.8)))

def s_sheet(ctx, t, lt):
    gy = 1380
    tg = lt_of(12, "It catches")
    g = sstep((lt - 0.5)/0.6)*(0.72 + 0.28*sstep((lt - tg)/0.5))
    cam = (1.04 + lt*0.022, 0, 0)
    layer(ctx, cam, 0.15, lambda: day(ctx, t*6))
    layer(ctx, cam, 0.4, lambda: (mountains(ctx, gy - 70, 260, '#8fb08a', 35, False), forest(ctx, gy - 60, 100, '#5a8a5a', 18, 80)))
    def mid():
        ground(ctx, gy)
        for k in range(8):
            x = -30 + k*165; ctx.rectangle(x, gy - 90, 34, 130); fill_ink(ctx, hexc('#f1ece2'), 4)
        for y in (-64, -14): ctx.rectangle(-400, gy + y, 2000, 20); fill_ink(ctx, hexc('#f1ece2'), 4)
        x = 350 + 60*sstep((lt - tg)/2.6) + 8*math.sin(lt*23)*g; y = gy + 330; ht = 640
        lean = 0.06 + 0.12*g + 0.03*math.sin(lt*7)
        a1, a2 = -2.45, 2.25
        (lx, ly), (rx, ry) = hand(x, y, ht, -1, a1, lean), hand(x, y, ht, 1, a2, lean)
        # wind
        ctx.set_source_rgba(1, 1, 1, 0.75*g); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        rnd = random.Random(6)
        for k in range(9):
            yy = rnd.uniform(520, 1600); xx = (rnd.random()*1900 + lt*1300) % 1900 - 400
            ctx.move_to(xx, yy); ctx.curve_to(xx + 60, yy - 14, xx + 110, yy + 14, xx + 180, yy)
        ctx.stroke()
        for k in range(5):
            xx = (rnd.random()*1700 + lt*800) % 1700 - 300; yy = rnd.uniform(700, 1500) + 40*math.sin(lt*5 + k)
            ell(ctx, xx, yy, 15, 8, lt*5 + k); fill_ink(ctx, hexc('#6aa148'), 3)
        # sheet: ballooning dome held by its two lower corners, pulling up and to the right
        ctx.save()
        mx, my = (lx + rx)/2, (ly + ry)/2; ang = math.atan2(ry - ly, rx - lx); hw = math.hypot(rx - lx, ry - ly)/2
        ctx.translate(mx, my); ctx.rotate(ang + 0.12*g); fl = 14*math.sin(lt*13)*g
        H_ = lerp(70, 520, g) + fl; B = lerp(0, 190, g)
        ca, sa = math.cos(0.12*g), math.sin(0.12*g)
        ctx.move_to(-hw*ca, hw*sa); ctx.curve_to(-hw - B*1.1, -H_*0.45, -hw - B*0.5, -H_, 30*g, -H_); ctx.curve_to(hw + B*0.6 + 50*g, -H_, hw + B*1.2, -H_*0.45, hw*ca, -hw*sa)
        ctx.curve_to(hw*0.4, -60*g - 10 + fl, -hw*0.4, -60*g - 10 - fl, -hw*ca, hw*sa); ctx.close_path()
        gr = cairo.LinearGradient(-200, 0, 260, 0); gr.add_color_stop_rgb(0, 1, 1, 1); gr.add_color_stop_rgb(1, *hexc('#b9cbe6')); ctx.set_source(gr); ctx.fill_preserve()
        ctx.save(); ctx.clip_preserve(); ctx.new_path(); ctx.set_source_rgba(*hexc('#5c8fd6'), 0.45); ctx.set_line_width(24)
        for k in range(-2, 3): ctx.move_to(k*hw*0.45, 10); ctx.curve_to(k*(hw*0.5 + B*0.42), -H_*0.4, k*(hw*0.4 + B*0.35), -H_*0.85, 30*g + k*22, -H_ - 10)
        ctx.stroke(); ctx.restore()
        ctx.move_to(-hw*ca, hw*sa); ctx.curve_to(-hw - B*1.1, -H_*0.45, -hw - B*0.5, -H_, 30*g, -H_); ctx.curve_to(hw + B*0.6 + 50*g, -H_, hw + B*1.2, -H_*0.45, hw*ca, -hw*sa)
        ctx.curve_to(hw*0.4, -60*g - 10 + fl, -hw*0.4, -60*g - 10 - fl, -hw*ca, hw*sa); ctx.close_path(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        ctx.restore()
        shadow(ctx, x, y + 6, 100)
        person(ctx, x, y, ht, '#c9665a', None, 'smile' if lt < 1.0 else ('strain' if lt < tg + 0.6 else 'shock'), arms=(a1, a2), lean=lean)
    layer(ctx, cam, 1.0, mid)

def up_arrow(ctx, x, y, s, a):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, -90); ctx.line_to(48, -30); ctx.line_to(20, -30); ctx.line_to(20, 60); ctx.line_to(-20, 60); ctx.line_to(-20, -30); ctx.line_to(-48, -30); ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 0.92*a); ctx.fill_preserve(); ctx.set_source_rgba(*INK, a); ctx.set_line_width(5); ctx.stroke(); ctx.restore()

def s_drag(ctx, t, lt):
    to = lt_of(13, "The air") - 0.05; u = lt - to
    # distance fallen (fast, then a slow float)
    v0, v1 = 1500, 170
    dist = v0*lt if u < 0 else v0*to + v1*u + (v0 - v1)*0.22*(1 - math.exp(-u/0.22))
    cam = (1.04 + lt*0.02, 0, 0)
    layer(ctx, cam, 0.15, lambda: sky(ctx, '#2f6fc4', '#bcd6ee', -200, 1500))
    def cl():
        for k, (x, y, s) in enumerate(((60, 0, 1.1), (760, 500, 1.3), (250, 1050, 0.9), (820, 1500, 1.0))):
            cloud(ctx, x, (y - dist*0.35) % 2300 - 250, s)
    layer(ctx, cam, 0.4, cl)
    rise = dist*0.07
    layer(ctx, cam, 0.35, lambda: (mountains(ctx, 1860 - rise, 300, '#8f9fc0', 3), forest(ctx, 1950 - rise, 120, '#3f6b4a', 2, 70)))
    def mid():
        # air streaks rushing up
        rnd = random.Random(5); fast = 1 if u < 0 else math.exp(-u/0.25)
        ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(22):
            x = rnd.uniform(40, 1040); y = (rnd.random()*2300 - dist*1.6) % 2300 - 200; L = 50 + 200*fast
            ctx.set_source_rgba(1, 1, 1, 0.35 + 0.35*fast); ctx.move_to(x, y); ctx.line_to(x, y + L); ctx.stroke()
        op = back(u/0.4, 1.3) if u > 0 else 0.03 + 0.03*math.sin(t*30)
        y = 1480 - (0 if u < 0 else 70*math.sin(clamp(u/0.5)*math.pi)) + (0 if u < 0 else 20*math.sin(u*1.6))
        sw = 0.02*math.sin(t*35) if u < 0 else 0.07*math.sin(u*1.8)
        sc = 1.12
        chute_box(ctx, 540, y, sc, sw, op, cw=680, L=330, face='shock' if u < 0.4 else 'smile', blink=(u > 1.5 and u < 1.62))
        if u > 0.35:
            a = clamp((u - 0.35)/0.3)
            for k, x in enumerate((-245, -85, 85, 245)):
                ph = (u*0.9 + k*0.13) % 1
                yb = y - (TH + LH + 330)*sc
                up_arrow(ctx, 540 + x, yb + 190 - 90*ph + abs(x)*0.1, 0.85, a*math.sin(ph*math.pi))
    layer(ctx, cam, 1.0, mid)

def s_year(ctx, t, lt):
    gy = 960
    cam = (1.03 + lt*0.018, 0, 0)
    layer(ctx, cam, 0.15, lambda: day(ctx, t))
    layer(ctx, cam, 0.35, lambda: (mountains(ctx, gy - 70, 450, '#8fa3bf', 37), forest(ctx, gy - 30, 170, '#4a7a55', 20, 74)))
    td, th, tf = lt_of(14, "dams") - 0.1, lt_of(14, "homes") - 0.1, lt_of(14, "and families") - 0.1
    def mid():
        ground(ctx, gy)
        ell(ctx, 560, gy + 250, 640, 190); fill_ink(ctx, hexc('#4f9cc4'), 6)
        water_lines(ctx, t, 60, 1060, gy + 130, gy + 380, 13, 4, 20)
        hop = lambda a: 0 if lt < a else -26*math.sin(clamp((lt - a)/0.3)*math.pi)
        lodge(ctx, 510, gy + 235, 0.9)
        ell(ctx, 510, gy + 237, 225, 18); ctx.set_source_rgba(1, 1, 1, 0.4); ctx.set_line_width(5); ctx.stroke()
        sx = 960 - lt*26
        ell(ctx, sx + 60, gy + 190, 150, 12); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
        ctx.save(); ctx.rectangle(-500, 0, 2500, gy + 190); ctx.clip(); beaver_side(ctx, sx, gy + 235, 0.62, d=-1, swim=True, face='smile', col=FUR2); ctx.restore()
        dam(ctx, 330, 1120, gy + 470, 130)
        ranger(ctx, 235, gy + 720, 480, 'smile', arms=(-0.1, lerp(0.2, 2.2, sstep((lt - td)/0.25))), look=1)
        # the family, popping up one by one
        for k, (x, y, s, c, kd) in enumerate(((505, 700, 0.78, FUR, None), (890, 700, 0.74, FUR3, 'f'), (645, 755, 0.42, FUR2, None), (752, 755, 0.42, FUR3, None))):
            a = tf + k*0.13 - 0.1
            if k < 2 or lt > a:
                beaver(ctx, x, gy + y + hop(a), s*(1 if k < 2 else back((lt - a)/0.25)), 'smile', c, look=(0.6, -0.6, 0, 0)[k], kind=kd, tail=0, paws=0.0)
    layer(ctx, cam, 1.0, mid)

def s_today(ctx, t, lt):
    k = sstep(lt/3.8)
    cam = (lerp(1.42, 1.06, k), 0, lerp(190, 0, k))
    layer(ctx, cam, 0.15, lambda: (sky(ctx, '#f09a5a', '#fbe0b0', -200, 1200), ell(ctx, 720, 560, 90, 90), ctx.set_source_rgb(*hexc('#fff0b8')), ctx.fill(), cloud(ctx, 120 + t*5, 420, 1.1, (1, 0.9, 0.8), 0.75)))
    layer(ctx, cam, 0.3, lambda: mountains(ctx, 960, 420, '#b08aa0', 41, False))
    layer(ctx, cam, 0.42, lambda: mountains(ctx, 1010, 260, '#8a7a90', 43, False))
    def hills():
        forest(ctx, 1060, 130, '#5f7f58', 22, 58)
        forest(ctx, 1120, 150, '#4f7350', 23, 66)
        forest(ctx, 1200, 180, '#42664a', 24, 78, '#5a7f4a')
    layer(ctx, cam, 0.6, hills)
    def mid():
        ground(ctx, 1260, '#8fae55', '#6a8f45')
        ell(ctx, 560, 1420, 700, 130); fill_ink(ctx, hexc('#e0a878'), 6)
        ell(ctx, 590, 1415, 500, 84); ctx.set_source_rgba(1, 0.9, 0.7, 0.5); ctx.fill()
        water_lines(ctx, t, 60, 1040, 1340, 1500, 11, 9, 18)
        lodge(ctx, 800, 1420, 0.8)
        ctx.save(); ctx.rectangle(-500, 0, 2500, 1412); ctx.clip(); beaver_side(ctx, 262 + lt*11, 1452, 0.5, d=1, swim=True, face='smile', col=FUR2); ctx.restore()
        dam(ctx, -260, 1340, 1570, 130)
        beaver(ctx, 480, 1700, 0.95, 'smile', FUR, stick=True, tail=1, blink=(1.4 < lt < 1.52), look=0.2*math.sin(lt*2))
    layer(ctx, cam, 1.0, mid)

def s_end(ctx, t, lt):
    tc = lt_of(16, "with three") - 0.1
    if lt < tc:
        cam = (1.06 + lt*0.04, 0, 0)
        def cabin_in():
            ctx.rectangle(-2000, -2000, 5000, 6000); ctx.set_source_rgb(*hexc('#8f9c8a')); ctx.fill()
            for x in (250, 830):
                for r, c in ((170, '#6d7a6c'), (138, None)):
                    ell(ctx, x, 720, r, r)
                    if c: fill_ink(ctx, hexc(c), 6)
                ctx.save(); ctx.clip(); sky(ctx, '#3e7fd2', '#c4daf0', 560, 880)
                for k in range(3): cloud(ctx, (k*330 - lt*420 + x) % 1000 + x - 560, 740 + k*30, 0.55)
                ctx.restore(); ell(ctx, x, 720, 138, 138); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
            for x in (-30, 540, 1110):
                ctx.rectangle(x - 26, -2000, 52, 6000); fill_ink(ctx, hexc('#75826f'), 5)
                for j in range(24): ell(ctx, x, 100 + j*70, 6, 6); ctx.set_source_rgba(0, 0, 0, 0.4); ctx.fill()
        layer(ctx, cam, 0.8, cabin_in)
        def mid():
            j = 4*math.sin(t*28)
            ctx.rectangle(-2000, 1500, 5000, 70); fill_ink(ctx, hexc('#5f6b5c'), 6); ctx.rectangle(-2000, 1570, 5000, 2500); fill_ink(ctx, hexc('#4c564a'), 6)
            shadow(ctx, 540, 1506, 320)
            box(ctx, 540, 1500 + j*0.5, 2.1, occ=((FURG, 'g'),), face='bored' if lt < 1.3 else 'smile', look=math.sin(lt*1.6)*0.8, blink=(0.75 < lt < 0.87))
        layer(ctx, cam, 1.0, mid)
        return
    u = lt - tc; gy = 1080
    cam = (1.04 + u*0.03, 0, 0)
    layer(ctx, cam, 0.15, lambda: (sky(ctx, '#f09a5a', '#fbe0b0', -200, 1200), cloud(ctx, 120 + t*5, 420, 1.1, (1, 0.9, 0.8), 0.75), cloud(ctx, 760 + t*5, 300, 0.9, (1, 0.9, 0.8), 0.75)))
    layer(ctx, cam, 0.35, lambda: (mountains(ctx, gy - 60, 450, '#b08aa0', 45, False), forest(ctx, gy - 20, 160, '#5f7f58', 26, 72)))
    def mid():
        ground(ctx, gy, '#8fae55', '#6a8f45')
        rag(ctx, 620, gy + 130, 1.15)
        shadow(ctx, 540, gy + 274, 220); 
        p = [back((u - 0.12 - k*0.22)/0.25) if u > 0.12 + k*0.22 else 0 for k in range(3)]
        def lady(x, y, s, c, q, lk):
            if q > 0: beaver(ctx, x, y, s*q, 'smile', c, look=lk, kind='f', tail=0, blink=(1.1 < u < 1.2))
        box(ctx, 540, gy + 270, 1.2, 1.0, occ=((FUR3, 'f'),) if p[1] > 0.5 else (None,), face='smile')
        lady(215, gy + 490, 1.0, FUR3, p[0], 0.8); lady(865, gy + 490, 1.0, FUR2, p[2], -0.8)
        beaver(ctx, 540, gy + 620, 1.22, 'shock' if u < 0.75 else 'smile', kind='g', tail=0, look=0, blink=(1.45 < u < 1.57), paws=0.5*sstep((u - 0.8)/0.3))
    layer(ctx, cam, 1.0, mid)

FN = [s_hook, s_lake, s_damage, s_mountains, s_horse, s_heter, s_box, s_test, s_climb, s_flight, s_lucky, s_sad, s_sheet, s_drag, s_year, s_today, s_end]
SHOTS = [(0.0 if i == 0 else T[i] - (0.05 if i == 1 else 0.1), f) for i, f in enumerate(FN)] + [(END, None)]

def at(i, lt): return T[i] - 0.1 + lt
_tree = at(2, lt_of(2, "trees") + 0.1); _ditch = at(2, lt_of(2, "damming") - 0.15)
_rear = at(4, lt_of(4, "and the horses") + 0.1)
_idea = at(5, lt_of(5, "had an idea")); _chute = at(5, lt_of(5, "parachutes") - 0.1)
_boxland = at(6, lt_of(6, "spring open") - 0.05)
_g = []; _txt = TIM[7]["text"]; _k = -1
for _ in range(3):
    _k = _txt.find("gain", _k + 1); _g.append(TIM[7]["start"] + (TIM[7]["end"] - TIM[7]["start"])*(_k - 1)/len(_txt) - 0.12 + 0.30)
_g = [at(7, lt_of(7, "Geronimo") - 0.15)] + _g
_jump = at(8, lt_of(8, "climbed") + 0.15); _close = at(8, lt_of(8, "by himself") - 0.1)
_lucky = at(10, 0.75); _open = at(13, lt_of(13, "The air") - 0.05)
_ladies = at(16, lt_of(16, "with three") - 0.1)
KICKS += [(_tree, 18), (_rear, 12), (_chute, 12), (_boxland, 20), (_g[0], 13)] + [(g, 15) for g in _g[1:]] + [(_close + 0.28, 9), (_lucky, 12), (_open, 18)]
RUMBLE = [(at(13, 0), _open, 5)]
