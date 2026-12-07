# ---------------------------------------------------------------- story: The Carrington Event (1859)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)

FLASH_AT = [T[1] - 0.05]
KICKS = []
RUMBLE = []
AUR_G = hexc('#5dff9e'); AUR_R = hexc('#ff5f8f'); AUR_P = hexc('#9a6bff')

# ---------------------------------------------------------------- hero elements
def night_sky(ctx, y0=-600, y1=1500, seed=1, n=70):
    sky(ctx, '#0d1030', '#33406b', y0, y1)
    rnd = random.Random(seed)
    for k in range(n):
        x = rnd.uniform(-500, 1600); y = rnd.uniform(y0, y0 + (y1 - y0)*0.7)
        ctx.arc(x, y, rnd.uniform(2, 4.5), 0, 6.3); ctx.set_source_rgba(1, 1, 0.9, rnd.uniform(0.4, 0.9)); ctx.fill()

def aurora(ctx, x0, x1, yb, hgt, t, a=1.0, red=0.4):
    """curtains of light; yb = bottom edge, hgt = height, a = intensity 0..1"""
    if a <= 0: return
    for band in range(3):
        off = band*1.7; hb = hgt*(1 - band*0.18)
        def ybot(x): return yb - band*90 + 45*math.sin(x*0.005 + t*0.9 + off) + 20*math.sin(x*0.013 - t*1.3 + off)
        ctx.move_to(x0, ybot(x0))
        for x in range(int(x0), int(x1) + 1, 30): ctx.line_to(x, ybot(x))
        for x in range(int(x1), int(x0) - 1, -30): ctx.line_to(x, ybot(x) - hb*(0.75 + 0.25*math.sin(x*0.004 + t*0.6 + off)))
        ctx.close_path()
        g = cairo.LinearGradient(0, yb - band*90, 0, yb - band*90 - hb)
        g.add_color_stop_rgba(0, *AUR_G, 0.75*a)
        g.add_color_stop_rgba(0.45, *mixc(AUR_G, AUR_P, 0.5), 0.45*a)
        g.add_color_stop_rgba(1, *mixc(AUR_P, AUR_R, red), 0.0)
        ctx.set_source(g); ctx.fill()
    # rays
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(int((x1 - x0)/45)):
        x = x0 + k*45 + 15*math.sin(k*1.7 + t)
        al = (0.5 + 0.5*math.sin(k*2.3 + t*2.2))*0.35*a
        y = yb + 40*math.sin(x*0.005 + t*0.9)
        ctx.move_to(x, y); ctx.line_to(x + 8, y - hgt*0.8)
        ctx.set_source_rgba(*mixc(AUR_G, (1, 1, 1), 0.4), al); ctx.set_line_width(10); ctx.stroke()

def sun(ctx, x, y, r, t, flare=0.0, spots=True):
    # glow
    g = cairo.RadialGradient(x, y, r*0.9, x, y, r*1.8)
    g.add_color_stop_rgba(0, 1, 0.75, 0.3, 0.55); g.add_color_stop_rgba(1, 1, 0.6, 0.2, 0)
    ctx.set_source(g); ctx.arc(x, y, r*1.8, 0, 6.3); ctx.fill()
    ctx.arc(x, y, r, 0, 6.3)
    g = cairo.RadialGradient(x - r*0.3, y - r*0.3, r*0.1, x, y, r)
    g.add_color_stop_rgb(0, *hexc('#fff3b0')); g.add_color_stop_rgb(0.6, *hexc('#ffc23d')); g.add_color_stop_rgb(1, *hexc('#f07a1a'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    # granulation wobble
    ctx.set_source_rgba(1, 0.55, 0.1, 0.25)
    for k in range(12):
        a = k*0.52 + t*0.2; rr = r*(0.3 + 0.5*((k*37) % 10)/10)
        ctx.arc(x + rr*math.cos(a), y + rr*math.sin(a), r*0.08, 0, 6.3); ctx.fill()
    if spots:
        for dx, dy, s in [(0.18, -0.12, 0.11), (0.32, -0.02, 0.07), (0.1, 0.02, 0.06), (0.26, -0.2, 0.05)]:
            ctx.arc(x + dx*r, y + dy*r, s*r*1.5, 0, 6.3); ctx.set_source_rgba(0.55, 0.25, 0.05, 0.6); ctx.fill()
            ctx.arc(x + dx*r, y + dy*r, s*r, 0, 6.3); ctx.set_source_rgb(*hexc('#3a1a0a')); ctx.fill()
    if flare > 0:
        for dx, dy in [(0.2, -0.06), (0.3, -0.15)]:
            cx, cy = x + dx*r, y + dy*r
            g = cairo.RadialGradient(cx, cy, 0, cx, cy, r*0.35*flare)
            g.add_color_stop_rgba(0, 1, 1, 1, 1); g.add_color_stop_rgba(0.35, 1, 1, 0.9, 0.9); g.add_color_stop_rgba(1, 1, 1, 0.7, 0)
            ctx.set_source(g); ctx.arc(cx, cy, r*0.35*flare, 0, 6.3); ctx.fill()

def screen_sun(ctx, x, y, r, t, flare=0.0):
    """the sun's image projected onto paper: warm disc, cross-wires, spots, white flare patches"""
    ctx.arc(x, y, r, 0, 6.3)
    g = cairo.RadialGradient(x, y, r*0.2, x, y, r)
    g.add_color_stop_rgb(0, *hexc('#ffe48a')); g.add_color_stop_rgb(1, *hexc('#f5b544'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*hexc('#b8742a')); ctx.set_line_width(4); ctx.stroke()
    ctx.set_source_rgba(0.3, 0.2, 0.1, 0.5); ctx.set_line_width(3)
    ctx.move_to(x - r, y); ctx.line_to(x + r, y); ctx.move_to(x, y - r); ctx.line_to(x, y + r); ctx.stroke()
    for dx, dy, s in [(0.22, -0.18, 0.12), (0.38, -0.06, 0.08), (0.12, -0.04, 0.07), (0.3, -0.3, 0.06)]:
        ctx.arc(x + dx*r, y + dy*r, s*r*1.5, 0, 6.3); ctx.set_source_rgba(0.5, 0.3, 0.1, 0.5); ctx.fill()
        ctx.arc(x + dx*r, y + dy*r, s*r, 0, 6.3); ctx.set_source_rgb(*hexc('#3a220f')); ctx.fill()
    if flare > 0:
        for k, (dx, dy) in enumerate([(0.24, -0.08), (0.34, -0.2)]):
            cx, cy = x + dx*r, y + dy*r
            rr = r*0.28*flare*(1 + 0.06*math.sin(t*20 + k))
            g = cairo.RadialGradient(cx, cy, 0, cx, cy, rr)
            g.add_color_stop_rgba(0, 1, 1, 1, 1); g.add_color_stop_rgba(0.45, 1, 1, 1, 0.95); g.add_color_stop_rgba(1, 1, 1, 0.8, 0)
            ctx.set_source(g); ctx.arc(cx, cy, rr, 0, 6.3); ctx.fill()

def earth(ctx, x, y, r, t, field=0.0, glow=0.0):
    if field > 0:
        ctx.set_line_width(5)
        for k in range(1, 5):
            L = r*(1.2 + k*0.55)
            wob = 1 + 0.12*field*math.sin(t*9 + k)
            for s in (-1, 1):
                ctx.save(); ctx.translate(x + s*L*0.55*wob, y); ctx.scale(L*0.62*wob, L*0.5)
                ctx.arc(0, 0, 1, 0, 6.3); ctx.restore()
                ctx.set_source_rgba(0.55, 0.8, 1, 0.35*field); ctx.stroke()
    if glow > 0:
        g = cairo.RadialGradient(x, y, r, x, y, r*1.5)
        g.add_color_stop_rgba(0, *AUR_G, 0.7*glow); g.add_color_stop_rgba(1, *AUR_G, 0)
        ctx.set_source(g); ctx.arc(x, y, r*1.5, 0, 6.3); ctx.fill()
    ctx.arc(x, y, r, 0, 6.3)
    g = cairo.RadialGradient(x - r*0.3, y - r*0.3, r*0.1, x, y, r)
    g.add_color_stop_rgb(0, *hexc('#6fb6f0')); g.add_color_stop_rgb(1, *hexc('#1f4f9a'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.save(); ctx.arc(x, y, r - 3, 0, 6.3); ctx.clip()
    ctx.set_source_rgb(*hexc('#5f9e4a'))
    for dx, dy, s in [(-0.3, -0.25, 0.38), (-0.05, 0.3, 0.3), (0.45, -0.1, 0.28), (0.15, -0.5, 0.2)]:
        ctx.save(); ctx.translate(x + (dx + (t*0.02 % 2) - 0.0)*r, y + dy*r); ctx.scale(1.3, 1)
        ctx.arc(0, 0, s*r, 0, 6.3); ctx.restore(); ctx.fill()
    ctx.restore()

def cme(ctx, x, y, r, t, a=1.0, ang=0.6):
    """expanding cloud of charged gas heading in direction ang"""
    if a <= 0: return
    rnd = random.Random(4)
    for k in range(26):
        da = rnd.uniform(-0.6, 0.6); d = r*rnd.uniform(0.55, 1.0)
        cx = x + math.cos(ang + da)*d; cy = y + math.sin(ang + da)*d
        rr = r*rnd.uniform(0.15, 0.3)*(1 + 0.08*math.sin(t*4 + k))
        col = mixc(hexc('#ff9a4a'), hexc('#ff5fa0'), rnd.random())
        g = cairo.RadialGradient(cx, cy, 0, cx, cy, rr)
        g.add_color_stop_rgba(0, *col, 0.6*a); g.add_color_stop_rgba(0.6, *col, 0.35*a); g.add_color_stop_rgba(1, *col, 0)
        ctx.set_source(g); ctx.arc(cx, cy, rr, 0, 6.3); ctx.fill()
    ctx.set_line_width(5); ctx.set_source_rgba(1, 0.9, 0.7, 0.6*a)
    ctx.arc(x, y, r, ang - 0.65, ang + 0.65); ctx.stroke()

def stars(ctx, seed=2, n=90, x0=-400, x1=1500, y0=-400, y1=2300):
    rnd = random.Random(seed)
    for k in range(n):
        ctx.arc(rnd.uniform(x0, x1), rnd.uniform(y0, y1), rnd.uniform(1.5, 4), 0, 6.3)
        ctx.set_source_rgba(1, 1, 1, rnd.uniform(0.3, 0.9)); ctx.fill()

def spark(ctx, x, y, t, s=1.0, seed=0):
    rnd = random.Random(seed*1000 + int(t*15))
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for k in range(5):
        a = rnd.uniform(0, 6.28); L = rnd.uniform(40, 110)*s
        pts = [(x, y)]
        for j in range(1, 4):
            pts.append((x + math.cos(a)*L*j/3 + rnd.uniform(-14, 14)*s, y + math.sin(a)*L*j/3 + rnd.uniform(-14, 14)*s))
        for lw, col in ((11*s, INK), (5*s, hexc('#fff27a'))):
            ctx.move_to(*pts[0])
            for p in pts[1:]: ctx.line_to(*p)
            ctx.set_source_rgb(*col); ctx.set_line_width(lw); ctx.stroke()
    g = cairo.RadialGradient(x, y, 0, x, y, 60*s)
    g.add_color_stop_rgba(0, 1, 1, 0.8, 0.9); g.add_color_stop_rgba(1, 1, 0.9, 0.4, 0)
    ctx.set_source(g); ctx.arc(x, y, 60*s, 0, 6.3); ctx.fill()

def flame(ctx, x, y, s, t, seed=0):
    for k, (col, sc) in enumerate([('#e8541e', 1.0), ('#ffb52e', 0.66), ('#fff1a0', 0.33)]):
        h = 120*s*sc*(1 + 0.15*math.sin(t*13 + seed + k)); w = 46*s*sc
        sway = 12*s*math.sin(t*9 + seed)
        ctx.move_to(x - w, y)
        ctx.curve_to(x - w, y - h*0.5, x + sway - w*0.2, y - h*0.8, x + sway, y - h)
        ctx.curve_to(x + sway + w*0.2, y - h*0.8, x + w, y - h*0.5, x + w, y)
        ctx.curve_to(x + w*0.5, y + w*0.5, x - w*0.5, y + w*0.5, x - w, y); ctx.close_path()
        if k == 0: fill_ink(ctx, hexc(col), 4)
        else: ctx.set_source_rgb(*hexc(col)); ctx.fill()

def room(ctx, wall='#d9c7a0', stripe='#c2ad84', floor_y=1500, floor='#7a5235'):
    ctx.set_source_rgb(*hexc(wall)); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
    ctx.set_source_rgba(*hexc(stripe), 0.6)
    for i in range(-10, 30): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()
    ctx.rectangle(-2000, floor_y, 5000, 2000); fill_ink(ctx, hexc(floor))
    ctx.set_source_rgba(0, 0, 0, 0.15); ctx.set_line_width(3)
    for i in range(1, 8): ctx.move_to(-2000, floor_y + i*70); ctx.line_to(3000, floor_y + i*70); ctx.stroke()
    ctx.rectangle(-2000, floor_y - 30, 5000, 30); fill_ink(ctx, hexc('#5a3a24'), 3)

def window(ctx, x, y, w, h, inner):
    ctx.rectangle(x - 16, y - 16, w + 32, h + 32); fill_ink(ctx, hexc('#6b4630'), 4)
    ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip(); inner(); ctx.restore()
    ctx.rectangle(x, y, w, h); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(x + w/2, y); ctx.line_to(x + w/2, y + h); ctx.move_to(x, y + h/2); ctx.line_to(x + w, y + h/2)
    ctx.set_source_rgb(*hexc('#6b4630')); ctx.set_line_width(14); ctx.stroke()

def desk(ctx, x, y, w):
    ctx.rectangle(x, y, w, 36); fill_ink(ctx, hexc('#8a5a36'), 5)
    for lx in (x + 20, x + w - 50): ctx.rectangle(lx, y + 36, 30, 260); fill_ink(ctx, hexc('#6b4429'), 4)

def tel_key(ctx, x, y, press=0.0):
    rrect(ctx, x - 70, y - 26, 140, 26, 6); fill_ink(ctx, hexc('#5a3a24'), 4)
    ctx.save(); ctx.translate(x - 50, y - 36); ctx.rotate(0.12*press)
    ctx.rectangle(0, -8, 110, 14); fill_ink(ctx, hexc('#b8963c'), 3)
    ctx.arc(110, -4, 18, 0, 6.3); fill_ink(ctx, hexc('#1e1a1a'), 3)
    ctx.restore()

def sounder(ctx, x, y, t, hot=0.0):
    rrect(ctx, x - 80, y - 24, 160, 24, 6); fill_ink(ctx, hexc('#5a3a24'), 4)
    for dx in (-40, 20):
        rrect(ctx, x + dx, y - 100, 34, 76, 8); fill_ink(ctx, mixc(hexc('#a8452e'), hexc('#ffcf5a'), hot), 4)
    ctx.rectangle(x - 60, y - 120 - 6*hot*abs(math.sin(t*30)), 130, 16); fill_ink(ctx, hexc('#b8963c'), 3)

def tape_reg(ctx, x, y, t, burn=0.0):
    """paper-tape register: box, reel, strip of paper running off the desk edge"""
    rrect(ctx, x - 90, y - 110, 180, 110, 10); fill_ink(ctx, hexc('#3e4a5a'), 4)
    ctx.arc(x, y - 150, 50, 0, 6.3); fill_ink(ctx, hexc('#e9dfc7'), 4)
    ctx.arc(x, y - 150, 12, 0, 6.3); fill_ink(ctx, hexc('#8a7a5a'), 3)
    # tape strip hanging down
    ctx.move_to(x + 90, y - 60); ctx.line_to(x + 160, y - 50); ctx.curve_to(x + 200, y, x + 170, y + 120, x + 190, y + 220)
    ctx.line_to(x + 160, y + 220); ctx.curve_to(x + 140, y + 120, x + 170, y + 10, x + 140, y - 35); ctx.line_to(x + 90, y - 35); ctx.close_path()
    fill_ink(ctx, mixc(hexc('#efe6cf'), hexc('#3a2a1a'), burn*0.6), 3)
    ctx.set_source_rgb(*INK)
    for k in range(5): ctx.rectangle(x + 165 + 6*math.sin(k), y + 30 + k*36, 10 if k % 2 else 22, 6); ctx.fill()
    if burn > 0:
        flame(ctx, x + 175, y + 225, 0.55 + 0.35*burn, t, 3)
        flame(ctx, x + 160, y + 90, 0.35*burn, t, 7)

def battery(ctx, x, gy, plugged=True, t=0.0):
    """row of three glass battery jars on the floor; wire up to the desk or unplugged"""
    for k in range(3):
        bx = x + k*90
        rrect(ctx, bx - 35, gy - 110, 70, 110, 10); fill_ink(ctx, hexc('#a9d3de'), 4)
        ctx.rectangle(bx - 28, gy - 75, 56, 70); ctx.set_source_rgba(*hexc('#3d7fb0'), 0.75); ctx.fill()
        ctx.rectangle(bx - 16, gy - 135, 10, 90); fill_ink(ctx, hexc('#9a6a3a'), 2.5)
        ctx.rectangle(bx + 6, gy - 135, 10, 90); fill_ink(ctx, hexc('#8a8f98'), 2.5)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgb(*hexc('#c8452e')); ctx.set_line_width(9)
    if plugged:
        ctx.move_to(x + 191, gy - 130); ctx.curve_to(x + 260, gy - 220, x + 280, gy - 360, x + 300, gy - 450); ctx.stroke()
    else:
        ctx.move_to(x + 191, gy - 130); ctx.curve_to(x + 250, gy - 100, x + 270, gy - 40, x + 320, gy - 20); ctx.stroke()
        ctx.arc(x + 330, gy - 18, 13, 0, 6.3); fill_ink(ctx, hexc('#b8963c'), 3)

def pole_line(ctx, x0, x1, gy, ht, gap, t, pulse=0.0, sparks=0.0, seed=0):
    xs = list(range(int(x0), int(x1) + 1, gap))
    for px in xs:
        ctx.rectangle(px - 10, gy - ht, 20, ht); fill_ink(ctx, hexc('#6b4630'), 3.5)
        ctx.rectangle(px - 70, gy - ht + 30, 140, 16); fill_ink(ctx, hexc('#6b4630'), 3)
    for wv, dx in enumerate((-55, 55)):
        ctx.set_source_rgb(*INK); ctx.set_line_width(4)
        for a, b in zip(xs[:-1], xs[1:]):
            y = gy - ht + 30
            ctx.move_to(a + dx, y); ctx.curve_to(a + dx + gap*0.33, y + 40, a + dx + gap*0.66, y + 40, b + dx, y); ctx.stroke()
        if pulse > 0:
            for k in range(8):
                u = ((t*0.8 + k/8 + wv*0.06) % 1)
                px = x0 + u*(x1 - x0) + dx; seg = (px - x0 - dx) % gap / gap
                py = gy - ht + 30 + 40*4*seg*(1 - seg)*0.75
                g = cairo.RadialGradient(px, py, 0, px, py, 26)
                g.add_color_stop_rgba(0, 1, 1, 0.7, pulse); g.add_color_stop_rgba(1, 1, 0.9, 0.3, 0)
                ctx.set_source(g); ctx.arc(px, py, 26, 0, 6.3); ctx.fill()
    if sparks > 0:
        for j, px in enumerate(xs):
            if (int(t*6) + j + seed) % 3 == 0: spark(ctx, px - 55, gy - ht + 30, t, 0.6*sparks, j + seed)

def mountains(ctx, gy, col='#4a4f7a', snow=True, seed=0):
    rnd = random.Random(seed)
    pts = [(-800, gy)]
    x = -800
    while x < 2000:
        x += rnd.uniform(220, 380); pts.append((x, gy - rnd.uniform(380, 720))); x += rnd.uniform(180, 300); pts.append((x, gy - rnd.uniform(80, 200)))
    ctx.move_to(-800, gy + 10)
    for p in pts: ctx.line_to(*p)
    ctx.line_to(2200, gy + 10); ctx.close_path(); fill_ink(ctx, hexc(col), 4.5)
    if snow:
        for i in range(1, len(pts) - 1):
            px, py = pts[i]
            if py < gy - 300:
                ctx.move_to(px, py); ctx.line_to(px + 60, py + 90); ctx.line_to(px + 20, py + 70); ctx.line_to(px - 10, py + 100); ctx.line_to(px - 60, py + 90); ctx.close_path()
                ctx.set_source_rgba(0.92, 0.95, 1, 0.85); ctx.fill()

def magnet(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-90, -120); ctx.line_to(-90, 20); ctx.arc_negative(0, 20, 90, math.pi, 0); ctx.line_to(90, -120); ctx.line_to(40, -120); ctx.line_to(40, 20)
    ctx.arc(0, 20, 40, 0, math.pi); ctx.line_to(-40, -120); ctx.close_path(); fill_ink(ctx, hexc('#d23b30'), 6)
    ctx.rectangle(-90, -150, 50, 32); fill_ink(ctx, hexc('#d9dde3'), 4)
    ctx.rectangle(40, -150, 50, 32); fill_ink(ctx, hexc('#d9dde3'), 4)
    ctx.restore()

def sketch_page(ctx, x, y, w, h, prog=1.0):
    rrect(ctx, x, y, w, h, 8); fill_ink(ctx, hexc('#f4ecd8'), 5)
    cx, cy, r = x + w/2, y + h/2, min(w, h)*0.36
    ctx.set_source_rgba(0.25, 0.2, 0.15, 0.8); ctx.set_line_width(4)
    ctx.arc(cx, cy, r, 0, 6.3*clamp(prog*1.5)); ctx.stroke()
    if prog > 0.5:
        for dx, dy, s in [(0.22, -0.18, 0.12), (0.38, -0.06, 0.08), (0.12, -0.04, 0.07), (0.3, -0.3, 0.06)]:
            ctx.arc(cx + dx*r, cy + dy*r, s*r, 0, 6.3); ctx.set_source_rgba(0.25, 0.2, 0.15, 0.75); ctx.fill()
    if prog > 0.8:
        ctx.set_line_width(3.5)
        for dx, dy in [(0.24, -0.08), (0.34, -0.2)]:
            ctx.arc(cx + dx*r, cy + dy*r, r*0.09, 0, 6.3); ctx.set_source_rgba(0.25, 0.2, 0.15, 0.9); ctx.stroke()

def pencil(ctx2, ex, ey, hh):
    ctx2.move_to(ex, ey); ctx2.line_to(ex + 30, ey - 50); ctx2.set_source_rgb(*hexc('#e0b030')); ctx2.set_line_width(10); ctx2.stroke()

def carrington(ctx, x, gy, ht, face='neutral', **kw):
    person(ctx, x, gy, ht, '#3a4566', 'top', face, **kw)

# ---------------------------------------------------------------- shots
def s_hook(ctx, t, lt):
    # night telegraph office: aurora in the window, sparks, then the battery wire comes out and the key keeps going
    cam = (1.08 + lt*0.03, 0, 60)
    tu = 3.2
    def mid():
        room(ctx, '#c9b48d', '#b39e78', 1500)
        def outside():
            night_sky(ctx, 200, 900, 3, 30)
            aurora(ctx, 100, 1000, 820, 520, t, 1.0)
            house(ctx, 140, 1000, 260, 180, '#5a4a5a', lit=True, seed=2)
            house(ctx, 520, 1000, 320, 230, '#4a4a63', lit=True, seed=3)
        window(ctx, 300, 300, 480, 520, outside)
        ctx.set_source_rgba(*AUR_G, 0.12); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        desk(ctx, 100, 1120, 880)
        sounder(ctx, 330, 1120, t, 1.0 if lt < tu else 0.3)
        tel_key(ctx, 700, 1120, 1.0 if (int(lt*5) % 2 == 0 and lt > tu) else 0.0)
        if lt < tu:
            spark(ctx, 330, 1010, t, 1.0, 1)
        battery(ctx, 110, 1500, plugged=lt < tu)
        person(ctx, 840, 1520, 560, '#5a6b4a', 'cap', 'shock' if lt < tu else 'smile', arms=(-0.2, -1.2), look=-1)
    layer(ctx, cam, 1.0, mid)

def s_observatory(ctx, t, lt):
    k = sstep(lt/5.5)
    cam = (lerp(1.22, 1.03, k), lerp(-40, 0, k), lerp(60, 40, k))
    def mid():
        room(ctx, '#b9c3cf', '#a6b1bf', 1500, '#6a5a4a')
        # dome slit with daylight and the sun
        ctx.rectangle(560, 140, 360, 440); fill_ink(ctx, hexc('#3e7fd2'), 5)
        ctx.save(); ctx.rectangle(560, 140, 360, 440); ctx.clip(); sky(ctx, '#3e7fd2', '#b8d0ec', 140, 580); sun(ctx, 800, 270, 70, t, 0, False); ctx.restore()
        ctx.rectangle(560, 140, 360, 440); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        # light beam from the eyepiece down to the screen
        ctx.move_to(330, 960); ctx.line_to(300, 760); ctx.line_to(300, 1080); ctx.close_path()
        ctx.set_source_rgba(1, 0.95, 0.6, 0.3); ctx.fill()
        # telescope on tripod, pointing up at the slit
        ctx.set_source_rgb(*INK); ctx.set_line_width(12)
        for d in (-95, 0, 95): ctx.move_to(420, 880); ctx.line_to(420 + d, 1500); ctx.stroke()
        ctx.save(); ctx.translate(420, 880); ctx.rotate(-0.72)
        rrect(ctx, -120, -38, 560, 76, 20); fill_ink(ctx, hexc('#b8963c'), 6)
        rrect(ctx, 400, -52, 70, 104, 14); fill_ink(ctx, hexc('#8a6a2a'), 5)
        rrect(ctx, -150, -22, 40, 44, 8); fill_ink(ctx, hexc('#4a3a2a'), 4)
        ctx.restore()
        # white screen on an easel with the projected sun
        for lx in (90, 290): ctx.move_to(190, 640); ctx.line_to(lx, 1500)
        ctx.set_source_rgb(*hexc('#6b4630')); ctx.set_line_width(14); ctx.stroke()
        ctx.rectangle(70, 680, 240, 420); fill_ink(ctx, hexc('#f7f3ea'), 5)
        screen_sun(ctx, 190, 890, 95, t)
        # Carrington sketching at a small table on the right
        ctx.rectangle(740, 1250, 260, 28); fill_ink(ctx, hexc('#8a5a36'), 4)
        ctx.rectangle(760, 1278, 22, 220); fill_ink(ctx, hexc('#6b4429'), 3)
        ctx.rectangle(960, 1278, 22, 220); fill_ink(ctx, hexc('#6b4429'), 3)
        sketch_page(ctx, 790, 1190, 170, 60, clamp(lt/4))
        carrington(ctx, 680, 1520, 600, 'neutral', arms=(-0.2, 1.0 + 0.08*math.sin(lt*7)), prop=pencil, look=1)
    layer(ctx, cam, 1.0, mid)

def s_flare(ctx, t, lt):
    tf = 0.6
    cam = (1.0 + lt*0.05, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#4a4038')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        ctx.rectangle(140, 380, 800, 1100); fill_ink(ctx, hexc('#f7f3ea'), 6)
        ctx.set_source_rgba(0, 0, 0, 0.08); ctx.rectangle(140, 1380, 800, 100); ctx.fill()
        fl = sstep((lt - tf)/0.5)
        screen_sun(ctx, 540, 930, 360, t, fl)
        if fl > 0.2:
            g = cairo.RadialGradient(620, 860, 0, 620, 860, 500)
            g.add_color_stop_rgba(0, 1, 1, 1, 0.35*fl); g.add_color_stop_rgba(1, 1, 1, 1, 0)
            ctx.set_source(g); ctx.arc(620, 860, 500, 0, 6.3); ctx.fill()
        # Carrington's hand with pencil frozen at the edge
        ctx.move_to(980, 1600); ctx.line_to(860, 1440); ctx.set_source_rgb(*PLUM); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
        ctx.arc(855, 1430, 26, 0, 6.3); ctx.fill()
        ctx.move_to(855, 1430); ctx.line_to(820, 1370); ctx.set_source_rgb(*hexc('#e0b030')); ctx.set_line_width(14); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_witness(ctx, t, lt):
    tb = 1.5
    cam = (1.05 + lt*0.03, 0, 60)
    def mid():
        room(ctx, '#b9c3cf', '#a6b1bf', 1500, '#6a5a4a')
        # door at left
        ctx.rectangle(60, 860, 230, 640); fill_ink(ctx, hexc('#5a3a26'), 5)
        ctx.arc(250, 1200, 12, 0, 6.3); fill_ink(ctx, hexc('#d9b84a'), 3)
        for lx in (770, 990): ctx.move_to(880, 620); ctx.line_to(lx, 1500)
        ctx.set_source_rgb(*hexc('#6b4630')); ctx.set_line_width(14); ctx.stroke()
        ctx.rectangle(740, 640, 280, 460); fill_ink(ctx, hexc('#f7f3ea'), 5)
        fade = 1.0 if lt < tb else clamp(1 - (lt - tb)/1.0)*0.6 + 0.05
        screen_sun(ctx, 880, 870, 115, t, fade)
        if lt < tb:
            x = lerp(620, 180, sstep(lt/tb))
            carrington(ctx, x, 1530, 600, 'shock', run=lt*12, lean=-0.1, arms=(-2.4, 2.4))
        else:
            u = sstep((lt - tb)/0.8); u2 = sstep((lt - tb - 0.25)/0.8)
            carrington(ctx, lerp(380, 640, u), 1530, 600, 'neutral', arms=(0.1, -1.6), look=1)
            if u2 > 0: person(ctx, lerp(60, 300, u2), 1530, 580, '#6b4a3a', 'bowler', 'bored', look=1)
    layer(ctx, cam, 1.0, mid)

def s_cme(ctx, t, lt):
    cam = (1.0 + lt*0.03, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#07081a')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        stars(ctx, 5)
        u = clamp(lt/4.6)
        sun(ctx, 260, 560, 300, t, 0.6)
        ang = math.atan2(1500 - 560, 820 - 260)
        d = lerp(330, 1000, sstep(u))
        cme(ctx, 260, 560, d, t, 1.0, ang)
        earth(ctx, 820, 1500, 95, t)
    layer(ctx, cam, 1.0, mid)

def s_arrive(ctx, t, lt):
    th = 0.7
    cam = (1.05 + lt*0.04, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#07081a')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        stars(ctx, 6)
        u = lt - th
        earth(ctx, 560, 1000, 230, t, field=clamp(u*2) if u > 0 else 0.25, glow=clamp(u*2.5) if u > 0 else 0)
        x = lerp(-500, 230, sstep(lt/th)) if u < 0 else 230 - u*60
        cme(ctx, x - 300, 700, 520, t, 1.0 if u < 0 else clamp(1 - u), 0.6)
    layer(ctx, cam, 1.0, mid)

def s_caribbean(ctx, t, lt):
    gy = 1350
    cam = (1.08 + lt*0.04, 0, 0)
    layer(ctx, cam, 0.2, lambda: (night_sky(ctx, -600, 1400, 7), aurora(ctx, -400, 1500, 900, 800, t, 1.0, 0.8)))
    def mid():
        ctx.rectangle(-2000, gy - 160, 6000, 200); ctx.set_source_rgb(*hexc('#1c2a52')); ctx.fill()
        ctx.set_source_rgba(*AUR_G, 0.3); ctx.set_line_width(6)
        for k in range(8): ctx.move_to(100 + k*120, gy - 120 + (k % 3)*30); ctx.line_to(170 + k*120, gy - 120 + (k % 3)*30); ctx.stroke()
        ctx.rectangle(-2000, gy, 6000, 2000); fill_ink(ctx, hexc('#b9a77a'), 5)
        for px, s in ((150, 1.0), (850, 0.85)):
            ctx.move_to(px, gy); ctx.curve_to(px + 20*s, gy - 300*s, px + 50*s, gy - 500*s, px + 80*s, gy - 640*s)
            ctx.set_source_rgb(*INK); ctx.set_line_width(36*s); ctx.stroke()
            ctx.move_to(px, gy); ctx.curve_to(px + 20*s, gy - 300*s, px + 50*s, gy - 500*s, px + 80*s, gy - 640*s)
            ctx.set_source_rgb(*hexc('#6b4a33')); ctx.set_line_width(26*s); ctx.stroke()
            for a in range(6):
                ang = -math.pi/2 + (a - 2.5)*0.55 + 0.04*math.sin(t*2 + a)
                ex = px + 80*s + math.cos(ang)*230*s; ey = gy - 640*s + math.sin(ang)*120*s + 70*s
                ctx.move_to(px + 80*s, gy - 640*s); ctx.curve_to(px + 80*s + math.cos(ang)*120*s, gy - 700*s, ex, ey - 40*s, ex, ey)
                ctx.set_source_rgb(*INK); ctx.set_line_width(26*s); ctx.stroke()
                ctx.move_to(px + 80*s, gy - 640*s); ctx.curve_to(px + 80*s + math.cos(ang)*120*s, gy - 700*s, ex, ey - 40*s, ex, ey)
                ctx.set_source_rgb(*hexc('#2f6b3a')); ctx.set_line_width(16*s); ctx.stroke()
        cols = ['#d9a24a', '#c9665a', '#4a7fa3']
        for i, x in enumerate((340, 560, 780)):
            person(ctx, x, gy + 300 + (i % 2)*40, 440, cols[i], [None, 'bonnet', 'cap'][i], 'shock' if i != 1 else 'scared',
                   arms=(-0.2, -2.7) if i != 1 else (-2.5, 2.5), look=0)
    layer(ctx, cam, 1.0, mid)

def s_miners(ctx, t, lt):
    gy = 1350
    cam = (1.06 + lt*0.035, 0, 60)
    layer(ctx, cam, 0.2, lambda: (night_sky(ctx, -600, 1400, 8), aurora(ctx, -400, 1500, 950, 700, t, 1.0, 0.3)))
    layer(ctx, cam, 0.45, lambda: mountains(ctx, gy - 60, '#3d4370', True, 3))
    def mid():
        ctx.rectangle(-2000, gy, 6000, 2000); fill_ink(ctx, hexc('#5a5f4a'), 5)
        # tent
        ctx.move_to(130, gy + 230); ctx.line_to(310, gy - 100); ctx.line_to(490, gy + 230); ctx.close_path(); fill_ink(ctx, hexc('#d9c9a0'), 5)
        ctx.move_to(310, gy - 100); ctx.line_to(270, gy + 230); ctx.line_to(350, gy + 230); ctx.close_path(); fill_ink(ctx, hexc('#3a3022'), 4)
        # campfire with pan
        fx, fy = 640, gy + 380
        for d in (-1, 1):
            ctx.move_to(fx - 70*d, fy + 10); ctx.line_to(fx + 60*d, fy - 20); ctx.set_source_rgb(*INK); ctx.set_line_width(22); ctx.stroke()
            ctx.move_to(fx - 70*d, fy + 10); ctx.line_to(fx + 60*d, fy - 20); ctx.set_source_rgb(*hexc('#6b4630')); ctx.set_line_width(14); ctx.stroke()
        flame(ctx, fx, fy - 10, 0.9, t, 1)
        # rising smoke wisps
        for k in range(4):
            ph = (t*0.5 + k/4) % 1
            sx_, sy_, sr_ = fx + 30*math.sin(ph*6 + k), fy - 200 - ph*400, 30 + ph*60
            g = cairo.RadialGradient(sx_, sy_, 0, sx_, sy_, sr_); g.add_color_stop_rgba(0, 0.75, 0.75, 0.8, 0.35*(1 - ph)); g.add_color_stop_rgba(1, 0.75, 0.75, 0.8, 0)
            ctx.set_source(g); ctx.arc(sx_, sy_, sr_, 0, 6.3); ctx.fill()
        def pan(ctx2, ex, ey, hh):
            ctx2.move_to(ex, ey); ctx2.line_to(ex - 110, ey + 10); ctx2.set_source_rgb(*INK); ctx2.set_line_width(12); ctx2.stroke()
            ctx2.save(); ctx2.translate(ex - 190, ey + 14); ctx2.scale(1, 0.35); ctx2.arc(0, 0, 85, 0, 6.3); ctx2.restore(); fill_ink(ctx2, hexc('#2c2a2e'), 4)
            for dx in (-30, 25):
                ctx2.save(); ctx2.translate(ex - 190 + dx, ey + 6); ctx2.scale(1, 0.5); ctx2.arc(0, 0, 26, 0, 6.3); ctx2.restore(); fill_ink(ctx2, (1, 1, 1), 3)
                ctx2.arc(ex - 190 + dx, ey + 6, 10, 0, 6.3); ctx2.set_source_rgb(*hexc('#ffc21a')); ctx2.fill()
        person(ctx, 880, gy + 420, 460, '#8a4b3a', 'cap', 'smile', arms=(-0.2, -1.25), prop=pan, look=-1)
        # second miner stretching, just woke up, coming out of the tent
        person(ctx, 400, gy + 440, 440, '#4a5a7a', None, 'bored', arms=(-2.3 + 0.15*math.sin(lt*3), 2.3 - 0.15*math.sin(lt*3)))
    layer(ctx, cam, 1.0, mid)

def s_wild(ctx, t, lt):
    cam = (1.06 + lt*0.035, 0, 40)
    def mid():
        room(ctx, '#c9b48d', '#b39e78', 1500)
        def outside():
            night_sky(ctx, 150, 700, 9, 20); aurora(ctx, 600, 1100, 640, 400, t, 1.0, 0.6)
        window(ctx, 640, 260, 340, 420, outside)
        ctx.set_source_rgba(*AUR_G, 0.1); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        desk(ctx, 60, 1100, 900)
        sounder(ctx, 190, 1100, t, 1.0)
        tape_reg(ctx, 720, 1100, t, clamp((lt - 1.6)/1.2))
        tel_key(ctx, 330, 1100)
        spark(ctx, 190, 990, t, 1.3, 2)
        if int(lt*4) % 2 == 0: spark(ctx, 330, 1060, t, 0.6, 5)
        # operator jolted back from the key
        jolt = 0.08*math.sin(lt*40) if lt < 1.5 else 0
        person(ctx, 500, 1560, 560, '#5a6b4a', 'cap', 'shock', arms=(-2.6, 2.6), lean=-0.1 + jolt)
    layer(ctx, cam, 1.0, mid)

def s_lucky(ctx, t, lt):
    gy = 1400
    cam = (1.08 + lt*0.04, 0, 0)
    layer(ctx, cam, 0.2, lambda: (night_sky(ctx, -600, 1450, 10), aurora(ctx, -400, 1500, 950, 650, t, 0.8, 0.3)))
    layer(ctx, cam, 0.45, lambda: mountains(ctx, gy - 40, '#3a5a4a', False, 5))
    def mid():
        ctx.rectangle(-2000, gy, 6000, 2000); fill_ink(ctx, hexc('#4f6a3a'), 5)
        # farmhouse with candle-lit windows, no wires anywhere
        ctx.rectangle(160, gy - 340, 460, 340); fill_ink(ctx, hexc('#b8865a'), 5)
        ctx.move_to(120, gy - 340); ctx.line_to(390, gy - 560); ctx.line_to(660, gy - 340); ctx.close_path(); fill_ink(ctx, hexc('#7a3a2a'), 5)
        for wx in (220, 480):
            ctx.rectangle(wx, gy - 260, 80, 90); fill_ink(ctx, hexc('#ffd27a'), 4)
        rrect(ctx, 350, gy - 150, 80, 150, 6); fill_ink(ctx, hexc('#4a3226'), 4)
        person(ctx, 820, gy + 300, 480, '#7a5a3a', 'cap', 'smile', look=-1, arms=(-0.2, -2.7))
    layer(ctx, cam, 1.0, mid)

def s_unlucky(ctx, t, lt):
    gy = 1400
    cam = (1.08 + lt*0.04, 0, 0)
    layer(ctx, cam, 0.2, lambda: (night_sky(ctx, -600, 1450, 11), aurora(ctx, -400, 1500, 950, 650, t, 1.0, 0.5)))
    def mid():
        ctx.rectangle(-2000, gy, 6000, 2000); fill_ink(ctx, hexc('#4f6a3a'), 5)
        pole_line(ctx, -300, 1500, gy + 200, 760, 360, t, 0.8, 1.0, 1)
        # far pole lines to the horizon
        ctx.save(); ctx.translate(540, gy); ctx.scale(0.4, 0.4); ctx.translate(-540, -gy)
        pole_line(ctx, -800, 2000, gy, 700, 360, t, 0.6, 0.6, 4)
        ctx.restore()
        person(ctx, 200, gy + 260, 380, '#41506b', 'bowler', 'scared', arms=(-2.5, 2.5))
        person(ctx, 880, gy + 260, 380, '#7a4a6b', 'bonnet', 'shock', arms=(-2.5, 2.5))
    layer(ctx, cam, 1.0, mid)

def s_magnet(ctx, t, lt):
    cam = (1.08 + lt*0.035, 0, 0)
    def mid():
        room(ctx, '#e8d7b4', '#c7b28a', 1300)
        ctx.rectangle(-1000, 1280, 3000, 1200); fill_ink(ctx, hexc('#8a5a36'))
        # coil of copper wire
        cx, cy = 540, 1100
        ctx.rectangle(cx - 200, cy - 80, 400, 160); fill_ink(ctx, hexc('#d9cdb4'), 4)
        mx = cx + 190*math.sin(lt*2.6)
        speed = abs(math.cos(lt*2.6))
        # back half of the windings
        ctx.set_line_width(14); ctx.set_source_rgb(*hexc('#a8542e'))
        for k in range(9):
            x = cx - 180 + k*45
            ctx.save(); ctx.translate(x, cy); ctx.scale(0.25, 1); ctx.arc(0, 0, 120, math.pi/2, 3*math.pi/2); ctx.restore(); ctx.stroke()
        # magnet bar sliding through (drawn as a bar magnet)
        ctx.save(); ctx.translate(mx, cy)
        rrect(ctx, -170, -36, 170, 72, 8); fill_ink(ctx, hexc('#d23b30'), 5)
        rrect(ctx, 0, -36, 170, 72, 8); fill_ink(ctx, hexc('#3f6fc9'), 5)
        ctx.restore()
        ctx.set_source_rgb(*hexc('#d07a3a'))
        for k in range(9):
            x = cx - 180 + k*45
            ctx.save(); ctx.translate(x, cy); ctx.scale(0.25, 1); ctx.arc(0, 0, 120, -math.pi/2, math.pi/2); ctx.restore()
            ctx.set_source_rgb(*INK); ctx.set_line_width(20); ctx.stroke_preserve(); ctx.set_source_rgb(*hexc('#d07a3a')); ctx.set_line_width(12); ctx.stroke()
        # wires to a little lamp
        ctx.set_source_rgb(*INK); ctx.set_line_width(8)
        ctx.move_to(cx - 180, cy + 120); ctx.curve_to(cx - 220, cy + 300, cx - 100, cy - 500, cx - 20, cy - 480); ctx.stroke()
        ctx.move_to(cx + 180, cy + 120); ctx.curve_to(cx + 220, cy + 300, cx + 100, cy - 500, cx + 20, cy - 480); ctx.stroke()
        by = cy - 560
        glow = speed
        g = cairo.RadialGradient(cx, by, 0, cx, by, 260)
        g.add_color_stop_rgba(0, 1, 0.95, 0.5, 0.8*glow); g.add_color_stop_rgba(1, 1, 0.9, 0.4, 0)
        ctx.set_source(g); ctx.arc(cx, by, 260, 0, 6.3); ctx.fill()
        ctx.arc(cx, by, 80, 0, 6.3); fill_ink(ctx, mixc(hexc('#e8eef2'), hexc('#fff27a'), glow), 5)
        ctx.rectangle(cx - 40, by + 70, 80, 60); fill_ink(ctx, hexc('#9aa3ad'), 4)
    layer(ctx, cam, 1.0, mid)

def s_field(ctx, t, lt):
    gy = 1500
    cam = (1.05 + lt*0.035, 0, 0)
    def back():
        night_sky(ctx, -600, 1500, 12)
        # giant wobbling magnetic field loops
        ctx.set_line_width(7)
        for k in range(4):
            L = 500 + k*260; wob = 1 + 0.1*math.sin(t*7 + k)
            ctx.save(); ctx.translate(540, gy + 400); ctx.scale(L*wob, L*0.8)
            ctx.arc(0, 0, 1, math.pi, 2*math.pi); ctx.restore()
            ctx.set_source_rgba(0.55, 0.8, 1, 0.45); ctx.stroke()
        aurora(ctx, -400, 1500, 700, 500, t, 0.7, 0.4)
    layer(ctx, cam, 0.2, back)
    def mid():
        ctx.rectangle(-2000, gy, 6000, 2000); fill_ink(ctx, hexc('#3f5a3a'), 5)
        pole_line(ctx, -400, 1500, gy + 250, 820, 380, t*2.5, 1.0, 0.6, 2)
    layer(ctx, cam, 1.0, mid)

def s_boston(ctx, t, lt):
    cam = (1.04 + lt*0.03, 0, 0)
    def office(oy, face_dir, seed, coat, hat):
        ctx.save(); ctx.rectangle(0, oy, 1080, 940); ctx.clip()
        ctx.translate(0, oy - 560)
        room(ctx, '#c9b48d', '#b39e78', 1300)
        def outside():
            night_sky(ctx, 600, 1100, seed, 20); aurora(ctx, 0, 1080, 1060, 380, t, 0.9, 0.4)
        wx = 640 if face_dir < 0 else 120
        window(ctx, wx, 640, 320, 360, outside)
        desk(ctx, 80, 1060, 920)
        kx = 360 if face_dir < 0 else 700
        press = 1.0 if (int(t*6 + seed) % 3 != 0) else 0.0
        tel_key(ctx, kx, 1060, press)
        sounder(ctx, 900 if face_dir < 0 else 200, 1060, t, 0.0)
        battery(ctx, 480 if face_dir < 0 else 420, 1300, plugged=False)
        def tap(ctx2, ex, ey, hh): pass
        person(ctx, 220 if face_dir < 0 else 880, 1340, 520, coat, hat, 'smile', look=-face_dir, arms=(-0.2, 1.0) if face_dir < 0 else (-1.0, 0.2))
        ctx.restore()
    def mid():
        office(0, -1, 13, '#5a6b4a', 'cap')
        office(980, 1, 14, '#6b4a5a', 'bowler')
        ctx.rectangle(-100, 940, 1300, 40); fill_ink(ctx, hexc('#2a2026'), 4)
        # pulses running along the divider wire between the two offices
        for k in range(6):
            u = (t*0.9 + k/6) % 1
            px = u*1080
            g = cairo.RadialGradient(px, 960, 0, px, 960, 30)
            g.add_color_stop_rgba(0, 1, 1, 0.7, 1); g.add_color_stop_rgba(1, 0.4, 1, 0.6, 0)
            ctx.set_source(g); ctx.arc(px, 960, 30, 0, 6.3); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_today(ctx, t, lt):
    cam = (1.06 + lt*0.035, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#1d2433')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        # wall of screens
        for i, (sx, sy, sw, sh) in enumerate([(80, 300, 440, 340), (560, 300, 440, 340), (80, 690, 440, 340), (560, 690, 440, 340)]):
            rrect(ctx, sx, sy, sw, sh, 12); fill_ink(ctx, hexc('#0a0d18'), 6)
            ctx.save(); rrect(ctx, sx + 12, sy + 12, sw - 24, sh - 24, 8); ctx.clip()
            ctx.set_source_rgb(*hexc('#0a0d18')); ctx.paint()
            if i == 0: sun(ctx, sx + sw/2, sy + sh/2, 120, t, 0.5 + 0.5*math.sin(t*2)**2)
            elif i == 1:
                sun(ctx, sx + 120, sy + sh/2, 70, t, 0.3); cme(ctx, sx + 120, sy + sh/2, 140 + 60*((t*0.5) % 1), t, 0.9, 0.0); earth(ctx, sx + sw - 80, sy + sh/2, 40, t)
            elif i == 2:
                ctx.set_source_rgb(*hexc('#5dff9e')); ctx.set_line_width(6)
                ctx.move_to(sx, sy + sh*0.7)
                for k in range(40):
                    x = sx + k*sw/39; ctx.line_to(x, sy + sh*0.7 - 40*math.sin(k*0.5 + t*3) - (120 if 25 < k < 30 else 0))
                ctx.stroke()
            else:
                earth(ctx, sx + sw/2, sy + sh/2, 110, t, 0.8, 0.5)
            ctx.restore()
        # desk and two forecasters with headsets
        ctx.rectangle(-200, 1260, 1500, 60); fill_ink(ctx, hexc('#4a5466'), 5)
        ctx.rectangle(-200, 1320, 1500, 900); ctx.set_source_rgb(*hexc('#2a3040')); ctx.fill()
        person(ctx, 300, 1700, 560, '#3f6fc9', 'glasses', 'neutral', look=1)
        person(ctx, 800, 1700, 560, '#c9665a', None, 'smile', look=-1)
        if int(t*2) % 2 == 0:
            ctx.arc(1010, 330, 14, 0, 6.3); ctx.set_source_rgb(1, 0.3, 0.2); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_end(ctx, t, lt):
    cam = (1.08 + lt*0.03, 0, 0)
    def mid():
        room(ctx, '#e8d7b4', '#d4bf96', 1500)
        # framed sketch on the wall
        ctx.rectangle(270, 230, 540, 540); fill_ink(ctx, hexc('#8a5a36'), 6)
        sketch_page(ctx, 305, 265, 470, 470, 1.0)
        # warm window light
        g = cairo.LinearGradient(0, 0, 1080, 0); g.add_color_stop_rgba(0, 1, 0.8, 0.5, 0.18); g.add_color_stop_rgba(1, 1, 0.8, 0.5, 0)
        ctx.set_source(g); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        carrington(ctx, 400, 1560, 600, 'smile', arms=(-0.2, 2.05), prop=pencil, look=1)
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_observatory), (T[2]-0.1, s_flare), (T[3]-0.1, s_witness), (T[4]-0.1, s_cme),
         (T[5]-0.1, s_arrive), (T[6]-0.1, s_caribbean), (T[7]-0.1, s_miners), (T[8]-0.1, s_wild),
         (T[9]-0.1, s_lucky), (T[10]-0.1, s_unlucky), (T[11]-0.1, s_magnet), (T[12]-0.1, s_field),
         (T[13]-0.1, s_boston), (T[14]-0.1, s_today), (T[15]-0.1, s_end), (END, None)]

KICKS += [(T[2] - 0.1 + 0.6, 16), (T[5] - 0.1 + 0.7, 22), (T[8] - 0.1 + 0.05, 14), (T[8] + 1.2, 10), (T[10] - 0.05, 10)]
RUMBLE = [(T[5] - 0.1 + 0.7, T[5] + 1.4, 5), (T[8] - 0.1, T[8] + 1.5, 4)]
