# ---------------------------------------------------------------- story: The Tunguska Event (Siberia, 1908)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)

FLASH_AT = [T[1] - 0.05]
KICKS = []
RUMBLE = []
MOSS = '#6f8f4a'; MOSS2 = '#5a7a3c'; BOG = '#5f7f6a'; TRUNK = '#7a5236'; NEEDLE = '#2f6b3f'

def sky_day(ctx): sky(ctx, '#3e7fd2', '#b8d0ec', -900, 1500)
def sky_gold(ctx): sky(ctx, '#ffb86b', '#f6d9a8', -900, 1500)
def sky_space(ctx): sky(ctx, '#05060f', '#1b1f45', -900, 2000)

def stars(ctx, n=90, seed=1, tw=0.0):
    rnd = random.Random(seed)
    for k in range(n):
        x = rnd.uniform(-700, 1800); y = rnd.uniform(-900, 2200); r = rnd.uniform(2, 5)
        a = 0.5 + 0.5*math.sin(tw*3 + k)
        ctx.arc(x, y, r, 0, 6.3); ctx.set_source_rgba(1, 1, 0.95, 0.45 + 0.5*a); ctx.fill()

# ---------------------------------------------------------------- hero element: a pine that can be scorched, stripped and knocked flat
def pine(ctx, x, gy, h, fall=0.0, bare=0.0, char=0.0, sway=0.0):
    ctx.save(); ctx.translate(x, gy); ctx.rotate(fall + sway)
    lw = max(2.5, h*0.012)
    tw = h*0.075
    ctx.move_to(-tw/2, 0); ctx.line_to(-tw*0.22, -h); ctx.line_to(tw*0.22, -h); ctx.line_to(tw/2, 0); ctx.close_path()
    fill_ink(ctx, mixc(hexc(TRUNK), hexc('#3a2a22'), char), lw)
    if bare < 1:
        k = 1 - bare
        col = mixc(hexc(NEEDLE), hexc('#6b5a3a'), char)
        for j in range(4):
            y0 = -h*(0.3 + j*0.19); w = h*(0.36 - j*0.07)*k
            ctx.move_to(-w, y0 + h*0.06); ctx.line_to(0, y0 - h*0.27); ctx.line_to(w, y0 + h*0.06); ctx.close_path()
            fill_ink(ctx, mixc(col, (0.1, 0.1, 0.25), 0.12*j/3), lw)
            ctx.set_source_rgba(1, 1, 1, 0.12)
            ctx.move_to(-w*0.5, y0 + h*0.03); ctx.line_to(0, y0 - h*0.2); ctx.line_to(-w*0.1, y0 + h*0.03); ctx.close_path(); ctx.fill()
    else:
        # snapped-off branch stubs
        ctx.set_source_rgb(*INK); ctx.set_line_width(lw*1.6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for j in range(5):
            yy = -h*(0.35 + j*0.12); s = 1 if j % 2 == 0 else -1
            ctx.move_to(s*tw*0.2, yy); ctx.line_to(s*(tw*0.2 + h*0.045), yy - h*0.03); ctx.stroke()
    ctx.restore()

def ground(ctx, gy, col=MOSS, col2=MOSS2):
    ctx.rectangle(-3000, gy, 9000, 4000)
    g = cairo.LinearGradient(0, gy, 0, gy + 900); g.add_color_stop_rgb(0, *hexc(col)); g.add_color_stop_rgb(1, *hexc(col2))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgba(0.15, 0.2, 0.08, 0.2)
    for k in range(40): ctx.arc((k*173) % 1800 - 350, gy + 50 + (k*97 % 900), 7, 0, 6.3); ctx.fill()

def hills(ctx, gy, col='#5b7d58', seed=0, trees=True, fallen=0.0):
    ctx.move_to(-3000, gy)
    pts = []
    for i in range(0, 61):
        x = -3000 + i*150; y = gy - 120 - 90*abs(math.sin(i*0.33 + seed)) - 40*abs(math.sin(i*1.1 + seed))
        pts.append((x, y)); ctx.line_to(x, y)
    ctx.line_to(6000, gy + 1600); ctx.line_to(-3000, gy + 1600); ctx.close_path(); fill_ink(ctx, hexc(col), 4)
    if trees:
        for (x, y) in pts[12:44]:
            for d in (-50, 0, 50):
                yy = y + 14 + abs(d)*0.2
                if fallen > 0:
                    ctx.move_to(x + d - 30, yy); ctx.line_to(x + d + 30, yy - 6)
                    ctx.set_source_rgba(*hexc('#4a3a2c'), 0.9); ctx.set_line_width(5); ctx.stroke()
                else:
                    ctx.move_to(x + d, yy - 70); ctx.line_to(x + d + 22, yy); ctx.line_to(x + d - 22, yy); ctx.close_path()
                    fill_ink(ctx, hexc('#2f5a3a'), 2.5)

def rock(ctx, x, y, r, rot=0.0, cracks=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.move_to(r, 0)
    for k in range(1, 10):
        a = k*2*math.pi/9; rr = r*(0.8 + 0.2*math.sin(k*2.7))
        ctx.line_to(rr*math.cos(a), rr*math.sin(a))
    ctx.close_path()
    g = cairo.RadialGradient(-r*0.3, -r*0.3, r*0.1, 0, 0, r*1.1)
    g.add_color_stop_rgb(0, *hexc('#8d7f72')); g.add_color_stop_rgb(1, *hexc('#4b4038'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(max(3, r*0.06)); ctx.stroke()
    ctx.set_source_rgba(0, 0, 0, 0.3)
    for (cx, cy, cr) in ((0.3, 0.2, 0.18), (-0.35, 0.25, 0.12), (0.05, -0.4, 0.14)):
        ctx.arc(cx*r, cy*r, cr*r, 0, 6.3); ctx.fill()
    if cracks > 0:
        ctx.set_source_rgb(1, 0.85, 0.4); ctx.set_line_width(max(3, r*0.06))
        for k in range(5):
            a = k*1.3 + 0.4; L = r*cracks
            ctx.move_to(0, 0); ctx.line_to(math.cos(a)*L*0.5 + r*0.1, math.sin(a)*L*0.5); ctx.line_to(math.cos(a + 0.3)*L, math.sin(a + 0.3)*L); ctx.stroke()
    ctx.restore()

def fireball(ctx, x, y, r, ang, heat=0.5, tail=1.0, t=0.0, cracks=0.0):
    dx, dy = math.cos(ang), math.sin(ang)
    # tail behind
    if tail > 0:
        L = r*7*tail; px, py = -dy, dx
        for k, (wf, col, a) in enumerate(((1.3, (1, 0.55, 0.15), 0.55), (0.8, (1, 0.85, 0.4), 0.8), (0.35, (1, 1, 0.9), 0.9))):
            g = cairo.LinearGradient(x, y, x - dx*L, y - dy*L)
            g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
            w = r*wf*(1 + 0.06*math.sin(t*30 + k))
            ctx.move_to(x + px*w, y + py*w); ctx.line_to(x - dx*L, y - dy*L); ctx.line_to(x - px*w, y - py*w); ctx.close_path()
            ctx.set_source(g); ctx.fill()
    # glowing squeezed air in front
    c = mixc((1, 0.45, 0.1), (1, 1, 0.92), heat)
    for k, (s, a) in enumerate(((1.75, 0.25), (1.45, 0.5), (1.22, 0.85))):
        ctx.arc(x + dx*r*0.25, y + dy*r*0.25, r*s*(1 + 0.03*math.sin(t*25 + k)), 0, 6.3)
        ctx.set_source_rgba(*c, a*(0.5 + 0.5*heat)); ctx.fill()
    rock(ctx, x, y, r, t*1.5, cracks)
    ctx.arc(x + dx*r*0.75, y + dy*r*0.75, r*0.55, ang - 1.4, ang + 1.4); ctx.set_source_rgba(*c, 0.9*heat); ctx.set_line_width(r*0.18); ctx.stroke()

def burst(ctx, x, y, u, big=1.0):
    if u <= 0: return
    r = (60 + 900*sstep(u*1.4))*big
    a = clamp(1.4 - u*0.7)
    ctx.set_source_rgba(1, 0.95, 0.75, 0.5*a)
    for k in range(16):
        ang = k*math.pi/8 + 0.2
        ctx.move_to(x, y); ctx.line_to(x + math.cos(ang - 0.06)*r*1.8, y + math.sin(ang - 0.06)*r*1.8)
        ctx.line_to(x + math.cos(ang + 0.06)*r*1.8, y + math.sin(ang + 0.06)*r*1.8); ctx.close_path(); ctx.fill()
    for s, col, aa in ((1.0, (1, 0.6, 0.2), 0.55), (0.72, (1, 0.85, 0.45), 0.8), (0.45, (1, 1, 0.95), 1.0)):
        ctx.arc(x, y, r*s, 0, 6.3); ctx.set_source_rgba(*col, aa*a); ctx.fill()

def chum(ctx, x, gy, s=1.0):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    ctx.set_source_rgb(*INK); ctx.set_line_width(8)
    for d in (-40, -10, 25): ctx.move_to(d*0.3, -460); ctx.line_to(d, -380); ctx.stroke()
    ctx.move_to(-220, 0); ctx.line_to(0, -400); ctx.line_to(220, 0); ctx.close_path(); fill_ink(ctx, hexc('#b49a76'), 6)
    ctx.set_source_rgba(0, 0, 0, 0.15); ctx.move_to(0, -400); ctx.line_to(220, 0); ctx.line_to(90, 0); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(0.3, 0.2, 0.1, 0.35); ctx.set_line_width(5)
    for k in range(1, 4): ctx.move_to(-220 + k*55, -k*100 + 0); ctx.line_to(220 - k*55, -k*100); ctx.stroke()
    ctx.move_to(-60, 0); ctx.line_to(0, -150); ctx.line_to(60, 0); ctx.close_path(); fill_ink(ctx, hexc('#4a3226'), 4)
    ctx.restore()

def reindeer(ctx, x, gy, s=1.0, flip=False, graze=0.0, t=0.0):
    ctx.save(); ctx.translate(x, gy); ctx.scale(-s if flip else s, s)
    col = hexc('#8a6a4c')
    ctx.set_source_rgb(*PLUM); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for lx in (-80, -50, 60, 90): ctx.move_to(lx, -110); ctx.line_to(lx + 4, 0); ctx.stroke()
    ctx.save(); ctx.translate(0, -150); ctx.scale(1, 0.55); ctx.arc(0, 0, 120, 0, 6.3); ctx.restore(); fill_ink(ctx, col, 5)
    hy = -230 + 120*graze; hx = 150
    ctx.move_to(80, -170); ctx.line_to(hx, hy + 10); ctx.set_source_rgb(*INK); ctx.set_line_width(42); ctx.stroke()
    ctx.move_to(80, -170); ctx.line_to(hx, hy + 10); ctx.set_source_rgb(*col); ctx.set_line_width(32); ctx.stroke()
    ctx.save(); ctx.translate(hx + 20, hy + 15); ctx.rotate(0.3 + graze*0.6); ctx.scale(1, 0.6); ctx.arc(0, 0, 42, 0, 6.3); ctx.restore(); fill_ink(ctx, col, 4)
    ctx.set_source_rgb(*PLUM); ctx.arc(hx + 24, hy, 6, 0, 6.3); ctx.fill()
    # antlers
    ctx.set_source_rgb(*hexc('#e8dcc4')); ctx.set_line_width(9)
    for sd in (-1, 1):
        ax = hx + 5*sd; ay = hy - 20
        ctx.move_to(ax, ay); ctx.curve_to(ax - 30, ay - 60, ax - 10 + sd*20, ay - 110, ax + 20 + sd*10, ay - 130); ctx.stroke()
        ctx.move_to(ax - 18, ay - 55); ctx.line_to(ax + 15, ay - 70); ctx.stroke()
        ctx.move_to(ax - 10, ay - 95); ctx.line_to(ax + 25, ay - 100); ctx.stroke()
    ctx.restore()

def cabin(ctx, x, gy, w=760, h=520):
    ctx.rectangle(x, gy - h, w, h); fill_ink(ctx, hexc('#8a5c3a'), 6)
    ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(4)
    for k in range(1, 9): yy = gy - h + k*h/9; ctx.move_to(x, yy); ctx.line_to(x + w, yy); ctx.stroke()
    for k in range(9):
        yy = gy - h + (k + 0.5)*h/9
        for xx in (x, x + w): ctx.arc(xx, yy, h/20, 0, 6.3); fill_ink(ctx, hexc('#c99a6a'), 3)
    ctx.move_to(x - 70, gy - h); ctx.line_to(x + w/2, gy - h - 260); ctx.line_to(x + w + 70, gy - h); ctx.close_path(); fill_ink(ctx, hexc('#4a3a32'), 6)
    ctx.rectangle(x + w*0.55, gy - h*0.75, 150, 140); fill_ink(ctx, hexc('#ffe2a1'), 5)
    ctx.set_source_rgb(*INK); ctx.set_line_width(4)
    ctx.move_to(x + w*0.55 + 75, gy - h*0.75); ctx.line_to(x + w*0.55 + 75, gy - h*0.75 + 140); ctx.stroke()

def chair(ctx, x, gy, tip=0.0):
    ctx.save(); ctx.translate(x - 140, gy); ctx.rotate(-tip)
    ctx.rectangle(-10, -420, 22, 420); fill_ink(ctx, hexc('#6b4a33'), 4)
    ctx.rectangle(-10, -200, 150, 20); fill_ink(ctx, hexc('#6b4a33'), 4)
    ctx.rectangle(118, -190, 20, 190); fill_ink(ctx, hexc('#6b4a33'), 4)
    ctx.restore()

def table_chair(ctx, x, gy, chair_tip=0.0, cup=True):
    # chair behind the sitter (left)
    ctx.save(); ctx.translate(x - 140, gy); ctx.rotate(-chair_tip)
    ctx.rectangle(-10, -420, 22, 420); fill_ink(ctx, hexc('#6b4a33'), 4)
    ctx.rectangle(-10, -200, 150, 20); fill_ink(ctx, hexc('#6b4a33'), 4)
    ctx.rectangle(118, -190, 20, 190); fill_ink(ctx, hexc('#6b4a33'), 4)
    ctx.restore()
    # table in front (right)
    ctx.rectangle(x + 60, gy - 250, 420, 30); fill_ink(ctx, hexc('#a0703e'), 5)
    for lx in (x + 90, x + 430): ctx.rectangle(lx, gy - 220, 24, 220); fill_ink(ctx, hexc('#7a4a2c'), 4)
    ctx.save(); ctx.translate(x + 300, gy - 262); ctx.scale(1, 0.3); ctx.arc(0, 0, 70, 0, 6.3); ctx.restore(); fill_ink(ctx, (0.95, 0.95, 0.92), 4)
    ctx.rectangle(x + 270, gy - 290, 60, 26); fill_ink(ctx, hexc('#d9a860'), 3)
    if cup:
        rrect(ctx, x + 390, gy - 320, 44, 58, 6); fill_ink(ctx, hexc('#c9665a'), 4)

def heat_lines(ctx, a, t):
    if a <= 0: return
    ctx.set_source_rgba(1, 0.6, 0.2, 0.35*a); ctx.rectangle(-3000, -3000, 9000, 9000); ctx.fill()
    ctx.set_source_rgba(1, 0.95, 0.7, 0.8*a); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(9):
        yy = 200 + k*200 + 40*math.sin(t*6 + k); xx = ((t*1400 + k*260) % 1800) - 400
        ctx.move_to(xx, yy); ctx.curve_to(xx + 80, yy - 30, xx + 160, yy + 30, xx + 260, yy); ctx.stroke()

def kulik(ctx, x, gy, ht, face='neutral', **kw):
    person(ctx, x, gy, ht, '#6b5a3c', 'glasses', face, **kw)
    hh = ht/3.5; hy = gy - 1.45*hh - 1.05*hh - 0.48*hh
    ctx.save(); ctx.translate(x, gy); ctx.rotate(kw.get('lean', 0.0)); ctx.translate(-x, -gy)
    # wide-brim field hat
    ctx.save(); ctx.translate(x, hy - hh*0.4); ctx.scale(1, 0.22); ctx.arc(0, 0, hh*0.75, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#8a7a52'), max(3, hh*0.06), PLUM)
    ctx.arc(x, hy - hh*0.42, hh*0.42, math.pi, 2*math.pi); ctx.close_path(); fill_ink(ctx, hexc('#8a7a52'), max(3, hh*0.06), PLUM)
    ctx.restore()

def fallen_field(ctx, gy, seed=3, cx=None, rows=5, char=0.5, bare=0.6, spread=1.0, base_scale=0.55):
    """rows of knocked-down trunks lying flat, pointing away from cx (or all to the right)"""
    rnd = random.Random(seed)
    for r in range(rows):
        y = gy + 40 + r*90; s = base_scale + r*0.15
        for k in range(9):
            x = -300 + k*190 + rnd.uniform(-50, 50) + (r % 2)*90
            d = 1 if (cx is None or x > cx) else -1
            pine(ctx, x, y, 300*s*spread, fall=d*(1.47 + rnd.uniform(-0.05, 0.03)), bare=bare, char=char)

# ---------------------------------------------------------------- shots
def s_hook(ctx, t, lt):
    gy = 1250
    cam = (1.08 + lt*0.03, 0, 150)
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#6f8fb5', '#d8d6cf', -700, 1400), cloud(ctx, 120, 300, 1.2, (0.9, 0.9, 0.9)), cloud(ctx, 720, 180, 1.0, (0.9, 0.9, 0.9))))
    layer(ctx, cam, 0.45, lambda: hills(ctx, gy - 60, '#7a7a5a', 0.5, True, fallen=1.0))
    def mid():
        ground(ctx, gy, '#8a8a5a', '#6a6a44')
        # flat marsh where a crater "should" be
        ctx.save(); ctx.translate(520, gy + 170); ctx.scale(1, 0.22); ctx.arc(0, 0, 330, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc(BOG), 5)
        ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(5)
        ctx.move_to(380, gy + 160); ctx.line_to(470, gy + 160); ctx.move_to(560, gy + 185); ctx.line_to(660, gy + 185); ctx.stroke()
        fallen_field(ctx, gy + 260, 3, cx=520, rows=2, char=0.6, bare=0.5)
        kulik(ctx, 820, gy + 520, 480, 'shock', arms=(-0.1, 1.4), look=-1)
        fallen_field(ctx, gy + 540, 4, cx=520, rows=2, char=0.6, bare=0.5, base_scale=0.85)
    layer(ctx, cam, 1.0, mid)

def s_setting(ctx, t, lt):
    gy = 1250
    k = sstep(lt/4.8)
    cam = (lerp(1.25, 1.05, k), lerp(-120, 0, k), lerp(100, 0, k))
    layer(ctx, cam, 0.15, lambda: (sky_gold(ctx), cloud(ctx, 80, 380, 1.1, (1, 0.95, 0.88)), cloud(ctx, 700, 250, 0.9, (1, 0.95, 0.88))))
    layer(ctx, cam, 0.45, lambda: hills(ctx, gy - 120, '#6f8a62', 1.3))
    def mid():
        ground(ctx, gy)
        # river band
        ctx.move_to(-3000, gy + 60); ctx.curve_to(0, gy + 40, 600, gy + 120, 3000, gy + 80)
        ctx.line_to(3000, gy + 170); ctx.curve_to(600, gy + 210, 0, gy + 130, -3000, gy + 150); ctx.close_path(); fill_ink(ctx, hexc('#5f95b8'), 5)
        ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(5)
        for j in range(6):
            xx = ((j*230 + t*40) % 1500) - 200
            ctx.move_to(xx, gy + 115 + (j % 3)*12); ctx.line_to(xx + 70, gy + 115 + (j % 3)*12); ctx.stroke()
        for j, x in enumerate((-60, 90, 980, 1110)):
            pine(ctx, x, gy + 20, 620 + (j % 2)*90, sway=0.015*math.sin(t*1.5 + j))
        chum(ctx, 230, gy + 420, 0.9)
        reindeer(ctx, 590, gy + 380, 1.0, True, 0.5 + 0.5*math.sin(t*1.4), t)
        reindeer(ctx, 820, gy + 460, 0.8, False, 0.5 + 0.5*math.sin(t*1.1 + 1), t)
        for j, x in enumerate((-60,)):
            pine(ctx, x, gy + 700, 900, sway=0.01*math.sin(t*1.3 + j))
    layer(ctx, cam, 1.0, mid)

def s_herders(ctx, t, lt):
    gy = 1350
    cam = (1.05 + lt*0.04, 0, 0)
    u = lt/3.4
    def skyl():
        sky_day(ctx)
        fx = lerp(-150, 1250, u); fy = lerp(150, 650, u)
        fireball(ctx, fx, fy, 34, math.atan2(500, 1400), 0.9, 2.2, t)
    layer(ctx, cam, 0.2, skyl)
    layer(ctx, cam, 0.45, lambda: hills(ctx, gy - 60, '#6f8a62', 2.1))
    def mid():
        ground(ctx, gy)
        chum(ctx, 860, gy + 260, 0.9)
        pine(ctx, -40, gy + 100, 760); pine(ctx, 1120, gy + 130, 720)
        glow = 0.25*clamp(math.sin(u*math.pi)*1.5)
        person(ctx, 300, gy + 360, 560, '#a65b3c', 'cap', 'shock', arms=(-0.1, 2.2), look=1)
        person(ctx, 620, gy + 380, 520, '#4f6b8a', 'bonnet', 'scared', arms=(-2.4, 2.4), look=1)
        ctx.set_source_rgba(1, 0.95, 0.75, glow); ctx.rectangle(-3000, -3000, 9000, 9000); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def earth(ctx, y_top):
    R = 2600; cx = 540; cy = y_top + R
    ctx.arc(cx, cy, R + 60, 0, 6.3); ctx.set_source_rgba(0.45, 0.7, 1.0, 0.35); ctx.fill()
    ctx.arc(cx, cy, R, 0, 6.3)
    g = cairo.LinearGradient(0, y_top, 0, y_top + 700); g.add_color_stop_rgb(0, *hexc('#3f7fc8')); g.add_color_stop_rgb(1, *hexc('#1f4f8a'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.save(); ctx.arc(cx, cy, R, 0, 6.3); ctx.clip()
    for (x, y, rx, ry) in ((200, 120, 260, 70), (760, 90, 300, 60), (520, 300, 400, 120), (-100, 380, 260, 90)):
        ctx.save(); ctx.translate(x, y_top + y); ctx.scale(1, ry/rx); ctx.arc(0, 0, rx, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#5f8f4a'), 4)
    ctx.restore()

def s_space(ctx, t, lt):
    cam = (1.05 + lt*0.04, 0, 0)
    u = lt/3.2
    layer(ctx, cam, 0.2, lambda: (sky_space(ctx), stars(ctx, 110, 2, t)))
    def mid():
        earth(ctx, 1450)
        fireball(ctx, lerp(300, 640, u), lerp(480, 1000, u), 120, math.atan2(600, 420), 0.25 + 0.3*u, 1.0*u + 0.2, t)
    layer(ctx, cam, 1.0, mid)

def s_squeeze(ctx, t, lt):
    cam = (1.0 + lt*0.04, 0, 0)
    heat = clamp(lt/4.0)
    def bg():
        sky(ctx, '#1b2a5a', '#5f86c0', -700, 2200)
        # air streaks rushing past (camera follows the rock)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        rnd = random.Random(4)
        for k in range(26):
            sp = rnd.uniform(1500, 2600)
            x0 = rnd.uniform(-400, 1500); y0 = ((rnd.random()*3000 - lt*sp) % 3000) - 600
            ctx.move_to(x0, y0); ctx.line_to(x0 - 120, y0 - 260)
            ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(6); ctx.stroke()
    layer(ctx, cam, 0.3, bg)
    def mid():
        x = 540 + 10*math.sin(t*20); y = 1000
        # compressed air: stacked arcs bunching up in front of the rock
        ang = math.atan2(1, 0.45)
        for k in range(6):
            d = 300 - k*28*(0.6 + heat)
            ctx.arc(x + math.cos(ang)*(d - 140), y + math.sin(ang)*(d - 140), 260 - k*8, ang - 1.0, ang + 1.0)
            ctx.set_source_rgba(*mixc((0.75, 0.85, 1.0), (1, 0.7, 0.3), heat), 0.5 + 0.08*k); ctx.set_line_width(10); ctx.stroke()
        fireball(ctx, x, y, 230, ang, heat, 0.9, t)
    layer(ctx, cam, 1.0, mid)

def s_breakfast(ctx, t, lt):
    gy = 1500
    cam = (1.1 + lt*0.035, 0, 150)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 160, 360, 1.0), cloud(ctx, 800, 240, 0.8)))
    layer(ctx, cam, 0.45, lambda: hills(ctx, gy - 380, '#6f8a62', 3.0))
    def mid():
        ground(ctx, gy - 300)
        cabin(ctx, 120, gy - 120)
        # porch floor
        ctx.rectangle(-3000, gy - 130, 9000, 3000); fill_ink(ctx, hexc('#a77a50'), 5)
        ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(4)
        for k in range(8): ctx.move_to(-3000, gy - 60 + k*90); ctx.line_to(6000, gy - 60 + k*90); ctx.stroke()
        def spoon(ctx2, ex, ey, hh):
            ctx2.move_to(ex, ey); ctx2.line_to(ex + 50, ey - 70); ctx2.set_source_rgb(*INK); ctx2.set_line_width(8); ctx2.stroke()
        chair(ctx, 480, gy + 200)
        person(ctx, 480, gy + 120, 640, '#4f6b8a', 'bowlerm', 'smile', arms=(-0.15, 0.6 + 0.25*math.sin(lt*6)), prop=spoon, look=1)
        # table top again in front of the body (hides the legs: he is seated)
        ctx.rectangle(380, gy - 50, 480, 30); fill_ink(ctx, hexc('#a0703e'), 5)
        ctx.rectangle(380, gy - 20, 480, 220); ctx.set_source_rgb(*hexc('#8a5c36')); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ctx.save(); ctx.translate(650, gy - 62); ctx.scale(1, 0.3); ctx.arc(0, 0, 80, 0, 6.3); ctx.restore(); fill_ink(ctx, (0.95, 0.95, 0.92), 4)
        ctx.rectangle(615, gy - 92, 70, 28); fill_ink(ctx, hexc('#d9a860'), 3)
        rrect(ctx, 760, gy - 120, 50, 66, 6); fill_ink(ctx, hexc('#c9665a'), 4)
        ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(5)
        for k in range(2):
            ctx.move_to(775 + k*20, gy - 130); ctx.curve_to(765 + k*20, gy - 170, 795 + k*20, gy - 190, 780 + k*20, gy - 230 - 10*math.sin(t*3)); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_burst(ctx, t, lt):
    gy = 1500
    tb = 0.75
    u = lt - tb
    cam = (1.0 + lt*0.03, 0, 0)
    def skyl():
        sky_day(ctx)
        if u < 0:
            k = lt/tb
            fireball(ctx, lerp(260, 540, k), lerp(200, 620, k), 60, math.atan2(720, 420), 1.0, 2.5, t)
        else:
            ctx.set_source_rgba(1, 1, 0.9, 0.4*clamp(1.5 - u)); ctx.rectangle(-3000, -3000, 9000, 9000); ctx.fill()
            burst(ctx, 540, 620, u/1.4, 1.0)
    layer(ctx, cam, 0.2, skyl)
    layer(ctx, cam, 0.45, lambda: hills(ctx, gy - 100, '#6f8a62', 4.0))
    def mid():
        ground(ctx, gy)
        for j in range(8):
            x = -120 + j*190; sw = 0.0
            if u > 0.3: sw = 0.25*math.sin((u - 0.3)*10)*math.exp(-(u - 0.3)*1.5)*(1 if x > 540 else -1)
            pine(ctx, x, gy + 220 + (j % 2)*60, 560, sway=sw)
        for j in range(5):
            x = -80 + j*300
            pine(ctx, x, gy + 520, 760)
    layer(ctx, cam, 1.0, mid)

def s_thrown(ctx, t, lt):
    gy = 1500
    tb = 0.35
    u = lt - tb
    k = sstep(u/0.75) if u > 0 else 0.0
    cam = (1.08 + lt*0.035, 0, 150)
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#ffd08a', '#fff2cc', -900, 1500)))
    layer(ctx, cam, 0.45, lambda: hills(ctx, gy - 380, '#7f8a5a', 3.0))
    def mid():
        ground(ctx, gy - 300)
        cabin(ctx, 120, gy - 120)
        ctx.rectangle(-3000, gy - 130, 9000, 3000); fill_ink(ctx, hexc('#a77a50'), 5)
        ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(4)
        for j in range(8): ctx.move_to(-3000, gy - 60 + j*90); ctx.line_to(6000, gy - 60 + j*90); ctx.stroke()
        # chair tips over backwards
        chair(ctx, 480, gy + 200, tip=1.35*k)
        # the farmer is thrown back to the left and lands on the porch
        px = 480; py = gy + 120 + (-280*math.sin(math.pi*k) if u > 0 else 0) + 90*k
        lean = -0.18*math.sin(math.pi*k)
        smoke = clamp(u*2) if u > 0 else 0
        person(ctx, px, py, 640, '#4f6b8a', 'bowlerm', 'shock' if u > 0 else 'smile', arms=(-2.4, 2.4) if u > 0 else (-0.15, 0.6), lean=lean, look=1)
        if u > 0:
            for j in range(4):
                sx = px + 60 + j*30 - 300*math.sin(lean)*0.5; sy = py - 300 - ((lt*200 + j*60) % 260)
                ctx.arc(sx, sy, 22 + j*4, 0, 6.3); ctx.set_source_rgba(0.95, 0.95, 0.95, 0.5*smoke); ctx.fill()
        # table stays put (front)
        ctx.rectangle(380, gy - 50, 480, 30); fill_ink(ctx, hexc('#a0703e'), 5)
        ctx.rectangle(380, gy - 20, 480, 220); ctx.set_source_rgb(*hexc('#8a5c36')); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ctx.save(); ctx.translate(650, gy - 62); ctx.scale(1, 0.3); ctx.arc(0, 0, 80, 0, 6.3); ctx.restore(); fill_ink(ctx, (0.95, 0.95, 0.92), 4)
        # cup flies off the table and lands on the porch
        if u > 0:
            cx = lerp(785, 980, clamp(u/0.9)); cy = lerp(gy - 90, gy + 260, clamp(u/0.9)) - 250*math.sin(math.pi*clamp(u/0.9))
            ctx.save(); ctx.translate(cx, cy); ctx.rotate(clamp(u/0.9)*4)
            rrect(ctx, -25, -33, 50, 66, 6); fill_ink(ctx, hexc('#c9665a'), 4); ctx.restore()
        else:
            rrect(ctx, 760, gy - 120, 50, 66, 6); fill_ink(ctx, hexc('#c9665a'), 4)
        heat_lines(ctx, clamp(u*3)*clamp(3.2 - u) if u > 0 else 0, t)
    layer(ctx, cam, 1.0, mid)

def s_fall(ctx, t, lt):
    gy = 1150
    front_x = lambda: lerp(-300, 1500, clamp(lt/3.2))
    cam = (1.06 + lt*0.035, 0, 120)
    fx = front_x()
    def skyl():
        sky(ctx, '#c98a5a', '#f2d2a0', -900, 1500)
    layer(ctx, cam, 0.2, skyl)
    layer(ctx, cam, 0.45, lambda: hills(ctx, gy - 60, '#7a7a52', 5.0, True, fallen=clamp(lt/2)))
    def mid():
        ground(ctx, gy, '#7f8a52', '#5f6a3c')
        rnd = random.Random(8)
        for r in range(3):
            y = gy + 150 + r*260; h = 380 + r*140
            for j in range(6):
                x = -250 + j*270 + (r % 2)*135 + rnd.uniform(-30, 30)
                d = (fx - x)/260
                f = sstep(d) if d > 0 else 0.0
                pine(ctx, x, y, h, fall=1.45*f + (0.04*math.sin(t*20 + j) if 0 < d < 1 else 0), bare=0.4*f, char=0.5*f)
            # dust where the front passes this row
            for j in range(5):
                dx = fx - 80 - j*70
                ctx.arc(dx, y - 30 - j*25, 70 + j*16, 0, 6.3); ctx.set_source_rgba(0.75, 0.68, 0.55, 0.45 - j*0.07); ctx.fill()
        # the blast front: a bright translucent wall

    layer(ctx, cam, 1.0, mid)

def wasteland(ctx, gy, t, snow=0.0, sprouts=0.0):
    ground(ctx, gy, '#8a8a5a', '#6a6a44')
    if snow > 0:
        ctx.rectangle(-3000, gy, 9000, 4000); ctx.set_source_rgba(0.95, 0.97, 1.0, 0.85*snow); ctx.fill()
    rnd = random.Random(12)
    for r in range(4):
        y = gy + 120 + r*220; s = 0.6 + r*0.22
        for k in range(8):
            x = -280 + k*200 + (r % 2)*100 + rnd.uniform(-40, 40)
            pine(ctx, x, y, 380*s, fall=1.47 + rnd.uniform(-0.05, 0.03), bare=0.7, char=0.6)
            if sprouts > 0 and k % 2 == 0:
                pine(ctx, x + 80, y + 30, 150*s*sprouts)
    if snow > 0:
        ctx.set_source_rgba(1, 1, 1, 0.7*snow)
        for k in range(50):
            x = (k*137 + t*30) % 1400 - 150; y = (k*211 + t*260) % 2300 - 200
            ctx.arc(x, y, 6, 0, 6.3); ctx.fill()

def s_lucky(ctx, t, lt):
    gy = 1150
    cam = (1.1 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#7f9fbf', '#d3dde6', -900, 1500), cloud(ctx, 160, 300, 1.0, (0.92, 0.94, 0.97))))
    layer(ctx, cam, 0.45, lambda: hills(ctx, gy - 60, '#7a7a5a', 5.5, True, fallen=1.0))
    def mid():
        wasteland(ctx, gy, t)
        reindeer(ctx, 700, gy + 500, 0.9, True, 0.5 + 0.5*math.sin(t*1.2), t)
    layer(ctx, cam, 1.0, mid)

def s_unlucky(ctx, t, lt):
    gy = 1150
    cam = (1.1 + lt*0.03, 0, 0)
    ph = lt/3.0
    snow = clamp(0.5 + 0.7*math.sin(ph*math.pi*2.2))
    def skyl():
        sky(ctx, '#7f9fbf', '#d3dde6', -900, 1500)
        # the sun racing across the sky: years go by
        a = (lt*3) % (2*math.pi)
        sx = 540 - 700*math.cos(a/2 % math.pi); sy = 500 - 300*math.sin(a/2 % math.pi)
        ctx.arc(sx, sy, 70, 0, 6.3); ctx.set_source_rgba(1, 0.92, 0.5, 0.95); ctx.fill()
    layer(ctx, cam, 0.2, skyl)
    layer(ctx, cam, 0.45, lambda: hills(ctx, gy - 60, '#7a7a5a', 5.5, True, fallen=1.0))
    def mid():
        wasteland(ctx, gy, t, snow, clamp(ph*1.2))
    layer(ctx, cam, 1.0, mid)

def s_bellyflop(ctx, t, lt):
    wy = 1250
    ti = char_t(11, "Hit") - T[11] + 0.55
    u = lt - ti
    cam = (1.08 + lt*0.035, 0, 0)
    def mid():
        # tiled pool hall
        ctx.set_source_rgb(*hexc('#e8eef2')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        ctx.set_source_rgba(*hexc('#b8c8d4'), 0.8); ctx.set_line_width(3)
        for i in range(-10, 30): ctx.move_to(i*90, -2000); ctx.line_to(i*90, 3000)
        for j in range(-10, 40): ctx.move_to(-2000, j*90); ctx.line_to(3000, j*90)
        ctx.stroke()
        # diving board
        ctx.rectangle(-300, wy - 420, 520, 34); fill_ink(ctx, hexc('#f2c230'), 5)
        ctx.rectangle(-40, wy - 386, 60, 400); fill_ink(ctx, hexc('#9aa3ad'), 5)
        # water
        ctx.move_to(-2000, wy)
        for i in range(0, 81): ctx.line_to(-2000 + i*60, wy + 12*math.sin(i*0.5 + t*3))
        ctx.line_to(3000, 3000); ctx.line_to(-2000, 3000); ctx.close_path()
        g = cairo.LinearGradient(0, wy, 0, wy + 900); g.add_color_stop_rgb(0, *hexc('#5fb3e0')); g.add_color_stop_rgb(1, *hexc('#2f6f9f'))
        ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        if u < 0:
            # flat body falling from the board
            k = clamp((lt)/max(ti, 0.1))
            bx = lerp(300, 560, k); by = lerp(wy - 520, wy - 40, k*k)
            ctx.save(); ctx.translate(bx, by); ctx.rotate(-math.pi/2)
            person(ctx, 0, 230, 460, '#c9362c', None, 'scared', arms=(-2.5, 2.5), look=0)
            ctx.restore()
        else:
            rnd = random.Random(6)
            for j in range(30):
                ang = -math.pi/2 + rnd.uniform(-1.2, 1.2); sp = rnd.uniform(600, 1500)
                x = 560 + math.cos(ang)*sp*u; y = wy + math.sin(ang)*sp*u + 2200*u*u
                if y < wy + 20: ctx.arc(x, y, 10 + rnd.random()*14, 0, 6.3); fill_ink(ctx, hexc('#9fd3f0'), 3)
            # head bobs up, red-faced
            hy = wy + 30 - 60*sstep(u/0.6)
            ctx.save(); ctx.rectangle(-2000, -2000, 5000, wy + 2000 + 10); ctx.clip()
            person(ctx, 560, hy + 420, 520, '#c9362c', None, 'strain', legs_hidden=1, skin='#f2b8a8')
            ctx.restore()
            ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(6)
            for j in range(3):
                r = 120 + j*90 + u*200
                ctx.save(); ctx.translate(560, wy + 20); ctx.scale(1, 0.18); ctx.arc(0, 0, r, 0, 6.3); ctx.restore(); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_airwall(ctx, t, lt):
    tb = 2.6
    u = lt - tb
    cam = (1.0 + lt*0.03, 0, 0)
    def bg():
        sky(ctx, '#2a4f8f', '#b8d0ec', -900, 2000)
        # dense layers of air drawn as bands of streaks
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for row in range(10):
            y = 200 + row*170
            for k in range(7):
                x = ((k*230 + row*90 - t*120*(1 + row % 3)) % 1700) - 300
                ctx.move_to(x, y); ctx.line_to(x + 140, y)
                ctx.set_source_rgba(1, 1, 1, 0.18 + row*0.03); ctx.set_line_width(8); ctx.stroke()
    layer(ctx, cam, 0.3, bg)
    layer(ctx, cam, 0.45, lambda: hills(ctx, 1720, '#5b7d58', 6.0))
    def mid():
        ang = math.atan2(1, 0.5)
        if u < 0:
            k = lt/tb
            x = lerp(280, 520, k); y = lerp(280, 780, k)
            fireball(ctx, x, y, 150, ang, 0.5 + 0.5*k, 1.4, t, cracks=clamp((k - 0.55)*2.5))
        else:
            # it blows apart into glowing fragments that burn away
            burst(ctx, 520, 780, u/1.2, 0.55)
            rnd = random.Random(10)
            for j in range(16):
                a = rnd.uniform(0, 2*math.pi); sp = rnd.uniform(300, 900)
                x = 520 + math.cos(a)*sp*u; y = 780 + math.sin(a)*sp*u + 200*u*u
                r = (20 + rnd.random()*30)*clamp(1 - u/2.2)
                if r > 1:
                    ctx.arc(x, y, r*1.8, 0, 6.3); ctx.set_source_rgba(1, 0.6, 0.2, 0.4); ctx.fill()
                    rock(ctx, x, y, r, u*4 + j)
            sa = 0.45*clamp(u*2)*clamp(2.6 - u)
            for j in range(14):
                a = j*0.45 + 0.2*math.sin(j*3.1); d = 120 + 240*sstep(u/2) + 30*math.sin(j*1.7)
                px_, py_ = 520 + math.cos(a)*d, 780 + math.sin(a)*d*0.8
                rr = 90 + 70*sstep(u/2) + 20*math.sin(j*2.3)
                g = cairo.RadialGradient(px_, py_, 0, px_, py_, rr)
                g.add_color_stop_rgba(0, 0.62, 0.6, 0.58, sa); g.add_color_stop_rgba(1, 0.62, 0.6, 0.58, 0)
                ctx.set_source(g); ctx.arc(px_, py_, rr, 0, 6.3); ctx.fill()
        # the forest far below, untouched yet
        for j in range(9):
            pine(ctx, -150 + j*170, 1900 + (j % 2)*40, 420)
    layer(ctx, cam, 1.0, mid)

def s_glow(ctx, t, lt):
    gy = 1350
    cam = (1.08 + lt*0.02, 0, 150)
    def skyl():
        sky(ctx, '#3a3f7a', '#e8c8d8', -900, 1500)
        g = cairo.RadialGradient(540, 900, 50, 540, 900, 1100)
        g.add_color_stop_rgba(0, 1, 0.97, 0.9, 0.55 + 0.05*math.sin(t*2)); g.add_color_stop_rgba(1, 1, 0.9, 0.9, 0)
        ctx.set_source(g); ctx.rectangle(-3000, -3000, 9000, 9000); ctx.fill()
        stars(ctx, 30, 5, t)
    layer(ctx, cam, 0.2, skyl)
    def far():
        for i, (x, w, h, c) in enumerate(((-500, 300, 640, '#6a5a6e'), (-180, 280, 760, '#5e5a74'), (120, 300, 620, '#6e6070'),
                                          (440, 280, 820, '#5a5670'), (740, 320, 660, '#665a6a'), (1080, 300, 740, '#5e5670'), (1400, 300, 620, '#6a5a6e'))):
            house(ctx, x, gy - 40, w, h, c, lit=True, seed=i)
    layer(ctx, cam, 0.6, far)
    def mid():
        street(ctx, gy + 120, '#5f5a66')
        for i, (x, coat, hat, face) in enumerate(((240, '#41506b', 'bowler', 'shock'), (540, '#7a4a6b', 'bonnet', 'smile'), (840, '#3d6b52', 'topm', 'shock'))):
            person(ctx, x, gy + 420 + (i % 2)*40, 480, coat, hat, face, look=0.5*math.sin(t*0.7 + i))
            shadow(ctx, x, gy + 420 + (i % 2)*40, 90)
    layer(ctx, cam, 1.0, mid)

def observatory(ctx, x, gy, t):
    ctx.rectangle(x - 200, gy - 260, 400, 260); fill_ink(ctx, hexc('#e8e2d6'), 5)
    ctx.arc(x, gy - 260, 210, math.pi, 2*math.pi); ctx.close_path(); fill_ink(ctx, hexc('#cfd6de'), 5)
    ctx.save(); ctx.translate(x, gy - 300); ctx.rotate(-0.6)
    ctx.rectangle(-30, -320, 90, 320); fill_ink(ctx, hexc('#4a4f5a'), 5)
    ctx.rectangle(-40, -340, 110, 40); fill_ink(ctx, hexc('#2c2f38'), 4)
    ctx.restore()

def probe(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for d in (-1, 1):
        ctx.rectangle(d*60 - (90 if d < 0 else 0), -30, 90, 60); fill_ink(ctx, hexc('#2f4f8f'), 4)
        ctx.set_source_rgba(1, 1, 1, 0.3); ctx.set_line_width(2)
        for k in range(1, 3): ctx.move_to(d*60 - (90 if d < 0 else 0) + k*30, -30); ctx.line_to(d*60 - (90 if d < 0 else 0) + k*30, 30)
        ctx.stroke()
    rrect(ctx, -60, -45, 120, 90, 10); fill_ink(ctx, hexc('#d9b84a'), 5)
    ctx.restore()

def s_track(ctx, t, lt):
    tn = char_t(14, "NASA") - T[14] - 0.15
    if lt < tn:
        gy = 1400
        cam = (1.08 + lt*0.04, 0, 100)
        layer(ctx, cam, 0.2, lambda: (sky(ctx, '#0f1433', '#3a3f7a', -900, 1600), stars(ctx, 120, 7, t)))
        layer(ctx, cam, 0.45, lambda: hills(ctx, gy - 40, '#2f3a4a', 7.0, False))
        def mid():
            ground(ctx, gy, '#3a4a46', '#26302e')
            observatory(ctx, 640, gy + 200, t)
            # a faint moving dot in the sky being followed
            ctx.arc(200 + lt*60, 300 + lt*20, 9, 0, 6.3); ctx.set_source_rgb(1, 0.85, 0.5); ctx.fill()
            person(ctx, 230, gy + 380, 520, '#41506b', 'glasses', 'smile', arms=(-0.1, 2.2), look=1)
        layer(ctx, cam, 1.0, mid)
    else:
        u = lt - tn
        th = 2.0
        cam = (1.05 + u*0.04, 0, 0)
        layer(ctx, cam, 0.2, lambda: (sky_space(ctx), stars(ctx, 120, 9, t)))
        def mid():
            # big asteroid and its little moon
            rock(ctx, 360, 1150, 230, 0.2)
            a = 0.2 + u*0.25 - (0.12*sstep((u - th)/0.8) if u > th else 0)
            ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(4); ctx.set_dash([14, 14])
            ctx.save(); ctx.translate(360, 1150); ctx.scale(1, 0.45); ctx.arc(0, 0, 520, 0, 6.3); ctx.restore(); ctx.stroke(); ctx.set_dash([])
            mx = 360 + 520*math.cos(a); my = 1150 + 520*0.45*math.sin(a)
            if u < th:
                k = u/th
                px = lerp(900, mx + 60, k); py = lerp(460, my - 60, k)
                probe(ctx, px, py, 0.9)
                ctx.set_source_rgba(0.6, 0.85, 1, 0.6); ctx.set_line_width(14)
                ctx.move_to(px + 60, py - 60); ctx.line_to(px + 160, py - 160); ctx.stroke()
                rock(ctx, mx, my, 70, 1.0)
            else:
                rock(ctx, mx, my, 70, 1.0 + (u - th)*0.6)
                burst(ctx, mx + 30, my - 30, (u - th)/0.9, 0.25)
                rnd = random.Random(14)
                for j in range(14):
                    aa = rnd.uniform(-2.4, 0.2); sp = rnd.uniform(150, 500)
                    ctx.arc(mx + 30 + math.cos(aa)*sp*(u - th), my - 30 + math.sin(aa)*sp*(u - th), 6 + rnd.random()*6, 0, 6.3)
                    ctx.set_source_rgba(0.85, 0.8, 0.75, clamp(1.5 - (u - th)*0.5)); ctx.fill()
        layer(ctx, cam, 1.0, mid)

def s_center(ctx, t, lt):
    gy = 1200
    cam = (1.08 + lt*0.035, 0, 120)
    layer(ctx, cam, 0.2, lambda: (sky_gold(ctx), cloud(ctx, 120, 320, 1.0, (1, 0.95, 0.88)), cloud(ctx, 780, 220, 0.9, (1, 0.95, 0.88))))
    layer(ctx, cam, 0.45, lambda: hills(ctx, gy - 60, '#8a8060', 8.0, True, fallen=1.0))
    def mid():
        ground(ctx, gy, '#8a8a5a', '#6a6a44')
        ctx.save(); ctx.translate(540, gy + 220); ctx.scale(1, 0.2); ctx.arc(0, 0, 480, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc(BOG), 5)
        # standing, stripped trunks at the very centre (the blast came from straight above)
        for j, (x, h) in enumerate(((280, 640), (420, 740), (560, 680), (700, 760), (840, 650))):
            pine(ctx, x, gy + 180 + (j % 2)*30, h, bare=1.0, char=0.7)
        # fallen trunks further out, pointing away from the centre on both sides
        rnd = random.Random(15)
        for r in range(3):
            y = gy + 420 + r*170
            for k in range(6):
                x = -200 + k*290 + (r % 2)*140 + rnd.uniform(-30, 30)
                d = 1 if x > 560 else -1
                pine(ctx, x, y, 300 + r*80, fall=d*1.47, bare=0.7, char=0.6)
        kulik(ctx, 600, gy + 560, 500, 'shock' if lt < 2.5 else 'smile', arms=(-0.1, 2.0) if lt > 1.2 else None, look=-0.5)
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_setting), (T[2]-0.1, s_herders), (T[3]-0.1, s_space), (T[4]-0.1, s_squeeze),
         (T[5]-0.1, s_breakfast), (T[6]-0.1, s_burst), (T[7]-0.1, s_thrown), (T[8]-0.1, s_fall),
         (T[9]-0.1, s_lucky), (T[10]-0.1, s_unlucky), (T[11]-0.1, s_bellyflop), (T[12]-0.1, s_airwall),
         (T[13]-0.1, s_glow), (T[14]-0.1, s_track), (T[15]-0.1, s_center), (END, None)]

_tb = T[6] - 0.1 + 0.75
_tt = T[7] - 0.1 + 0.35
_ti = char_t(11, "Hit") + 0.45
_ta = T[12] - 0.1 + 2.6
_tn = char_t(14, "NASA") - 0.25 + 2.0
KICKS += [(_tb, 26), (_tb + 0.2, 14), (_tt, 20), (T[8] - 0.1 + 0.5, 12), (_ti, 14), (_ta, 18), (_tn, 12)]
RUMBLE = [(_tb, _tb + 1.8, 6), (T[8] - 0.1, T[8] + 3.4, 5)]
