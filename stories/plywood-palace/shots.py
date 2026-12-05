# ---------------------------------------------------------------- story: The Plywood Palace (John Hancock Tower, Boston, 1973)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)

FLASH_AT = [T[1] - 0.05]
KICKS = []
RUMBLE = []

GLASS_TOP = hexc('#9cc7ea'); GLASS_BOT = hexc('#2f5f95')
PLY = hexc('#d9b77c'); PLY_D = hexc('#a9834b')
GREEN = '#c6dca4'

def sky_day(ctx, y0=-700, y1=1500):
    sky(ctx, '#3e7fd2', '#b8d0ec', y0, y1)

def daynight(ctx, ph, y0=-900, y1=1500):
    """ph: 0 = noon, 1 = midnight"""
    top = mixc(hexc('#3e7fd2'), hexc('#23264f'), ph); hor = mixc(hexc('#b8d0ec'), hexc('#7a5f86'), ph)
    g = cairo.LinearGradient(0, y0, 0, y1); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *hor)
    ctx.set_source(g); ctx.rectangle(-4000, -4000, 9000, 9000); ctx.fill()

def wind_lines(ctx, t, a=1.0, n=14, sp=1100, y0=100, y1=1600, d=1):
    if a <= 0: return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    rnd = random.Random(2)
    for k in range(n):
        y = y0 + rnd.random()*(y1 - y0); L = 140 + rnd.random()*200
        x = ((t*sp*(0.7 + rnd.random()*0.6) + rnd.random()*2000) % 2000) - 400
        if d < 0: x = 1080 - x
        ctx.set_source_rgba(1, 1, 1, 0.55*a); ctx.set_line_width(7)
        ctx.move_to(x, y); ctx.curve_to(x + d*L*0.4, y - 12, x + d*L*0.7, y + 12, x + d*L, y); ctx.stroke()

def ply_rect(ctx, x, y, w, h, lw=2.5):
    ctx.rectangle(x, y, w, h); fill_ink(ctx, PLY, lw)
    ctx.set_source_rgba(*PLY_D, 0.7); ctx.set_line_width(max(1.2, w*0.04))
    for k in range(1, 4):
        yy = y + h*k/4
        ctx.move_to(x + w*0.1, yy); ctx.curve_to(x + w*0.4, yy - h*0.04, x + w*0.6, yy + h*0.04, x + w*0.9, yy); ctx.stroke()

def tower(ctx, x, gy, w, h, missing=(), ply=(), sway=0.0, glint=0.0, cols=7, rows=24, flex=0.0, cracks=(), night=0.0):
    """slim rhomboid mirror-glass tower. pane keys are (row, col), row 0 at the bottom."""
    ctx.save(); ctx.translate(x, gy)
    ctx.transform(cairo.Matrix(1, 0, -sway/h, 1, 0, 0))
    fw = w*0.72; x0 = -w/2; x1 = x0 + fw; x2 = w/2
    ph = h/rows; pw = fw/cols
    # side face (darker, narrow, with the famous notch)
    ctx.move_to(x1, 0); ctx.line_to(x2, -14); ctx.line_to(x2, -h - 14); ctx.line_to(x1, -h); ctx.close_path()
    g = cairo.LinearGradient(0, -h, 0, 0)
    g.add_color_stop_rgb(0, *mixc(mixc(GLASS_TOP, (0.1, 0.1, 0.3), 0.35), (0.05, 0.05, 0.15), night*0.6))
    g.add_color_stop_rgb(1, *mixc(mixc(GLASS_BOT, (0.05, 0.05, 0.2), 0.4), (0.05, 0.05, 0.15), night*0.6))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgba(0, 0, 0, 0.35); ctx.set_line_width(2)
    for r in range(1, rows):
        ctx.move_to(x1, -r*ph); ctx.line_to(x2, -r*ph - 14); ctx.stroke()
    nx = (x1 + x2)/2
    ctx.set_source_rgba(0, 0, 0, 0.55); ctx.set_line_width(7); ctx.move_to(nx, -7); ctx.line_to(nx, -h - 7); ctx.stroke()
    # front face
    ctx.rectangle(x0, -h, fw, h)
    g = cairo.LinearGradient(0, -h, 0, 0)
    g.add_color_stop_rgb(0, *mixc(GLASS_TOP, (0.15, 0.15, 0.35), night*0.7))
    g.add_color_stop_rgb(1, *mixc(GLASS_BOT, (0.05, 0.05, 0.2), night*0.7))
    ctx.set_source(g); ctx.fill()
    ctx.save(); ctx.rectangle(x0, -h, fw, h); ctx.clip()
    # reflected clouds drifting
    for k in range(4):
        cy = -h*(0.2 + 0.22*k); cx = x0 + ((k*137 + glint*40) % (fw + 300)) - 150
        ctx.save(); ctx.translate(cx, cy); ctx.scale(1.0, 0.45)
        ctx.arc(0, 0, 70 + 20*(k % 2), 0, 6.3); ctx.restore()
        ctx.set_source_rgba(1, 1, 1, 0.28*(1 - night)); ctx.fill()
    # flex shimmer per pane
    if flex > 0:
        for r in range(rows):
            for c in range(cols):
                v = math.sin(flex + r*0.7 + c*1.3)
                ctx.rectangle(x0 + c*pw, -(r + 1)*ph, pw, ph)
                ctx.set_source_rgba(1, 1, 1, 0.12*max(0, v)); ctx.fill()
    # moving glint band
    gx = x0 - 300 + ((glint*120) % (fw + 900))
    ctx.move_to(gx, 0); ctx.line_to(gx + 90, 0); ctx.line_to(gx + 90 + h*0.5, -h); ctx.line_to(gx + h*0.5, -h); ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 0.22*(1 - night)); ctx.fill()
    ctx.restore()
    # special panes
    for (r, c) in missing:
        ctx.rectangle(x0 + c*pw, -(r + 1)*ph, pw, ph); ctx.set_source_rgb(*hexc('#20232c')); ctx.fill()
    for (r, c) in ply:
        ply_rect(ctx, x0 + c*pw + 1, -(r + 1)*ph + 1, pw - 2, ph - 2, 1.5)
    # cracks
    ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(2.2)
    for (r, c) in cracks:
        px = x0 + c*pw; py = -(r + 1)*ph; rnd = random.Random(r*31 + c)
        ctx.move_to(px + pw*rnd.uniform(0.3, 0.7), py + ph*0.5)
        for k in range(4): ctx.line_to(px + pw*rnd.uniform(0.05, 0.95), py + ph*rnd.uniform(0.05, 0.95))
        ctx.stroke()
    # mullions
    ctx.set_source_rgba(*INK, 0.55); ctx.set_line_width(2)
    for c in range(1, cols): ctx.move_to(x0 + c*pw, -h); ctx.line_to(x0 + c*pw, 0)
    for r in range(1, rows): ctx.move_to(x0, -r*ph); ctx.line_to(x1, -r*ph)
    ctx.stroke()
    ctx.rectangle(x0, -h, fw, h); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    # roof band
    ctx.move_to(x0, -h); ctx.line_to(x1, -h); ctx.line_to(x2, -h - 14); ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.stroke()
    ctx.restore()

def falling_pane(ctx, x, y, w, h, rot=0.0, ply=False):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    if ply:
        ply_rect(ctx, -w/2, -h/2, w, h, 3)
    else:
        ctx.rectangle(-w/2, -h/2, w, h)
        g = cairo.LinearGradient(-w/2, -h/2, w/2, h/2); g.add_color_stop_rgb(0, *GLASS_TOP); g.add_color_stop_rgb(1, *GLASS_BOT)
        ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(max(3, w*0.06)); ctx.stroke()
        ctx.move_to(-w*0.3, h*0.3); ctx.line_to(w*0.2, -h*0.35); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(max(2, w*0.08)); ctx.stroke()
    ctx.restore()

def shards(ctx, x, y, u, n=14, seed=1, s=1.0):
    """glass burst on the ground, u = seconds since impact"""
    if u < 0: return
    rnd = random.Random(seed)
    for k in range(n):
        vx = rnd.uniform(-520, 520)*s; vy = rnd.uniform(-650, -200)*s
        tt = min(u, 0.55)
        px = x + vx*tt; py = y + vy*tt + 2400*s*tt*tt
        py = min(py, y + rnd.uniform(-10, 30)*s)
        sz = (10 + rnd.random()*16)*s
        ctx.save(); ctx.translate(px, py); ctx.rotate(k + u*(4 if u < 0.55 else 0))
        ctx.move_to(-sz, sz*0.4); ctx.line_to(0, -sz); ctx.line_to(sz*0.7, sz*0.6); ctx.close_path()
        ctx.set_source_rgb(*mixc(GLASS_TOP, (1, 1, 1), 0.3)); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(2); ctx.stroke()
        ctx.restore()

def ground(ctx, gy, deep=900):
    ctx.rectangle(-3000, gy, 9000, 150); fill_ink(ctx, hexc('#b9b2a6'), 4)
    ctx.set_source_rgba(0, 0, 0, 0.12); ctx.set_line_width(3)
    for i in range(-30, 60): ctx.move_to(i*90, gy); ctx.line_to(i*90 - 40, gy + 150)
    ctx.stroke()
    ctx.rectangle(-3000, gy + 150, 9000, 26); fill_ink(ctx, hexc('#8d877c'), 4)
    ctx.rectangle(-3000, gy + 176, 9000, deep); fill_ink(ctx, hexc('#55555e'), 4)
    ctx.set_source_rgb(0.95, 0.85, 0.3)
    for i in range(-15, 30): ctx.rectangle(i*220, gy + 360, 110, 14); ctx.fill()

def church(ctx, x, gy, s=1.0):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    stone = hexc('#b8805a'); dark = hexc('#7d4f38'); roof = hexc('#9a3f2e')
    ctx.rectangle(-260, -260, 520, 260); fill_ink(ctx, stone, 5)
    ctx.move_to(-280, -260); ctx.line_to(0, -400); ctx.line_to(280, -260); ctx.close_path(); fill_ink(ctx, roof, 5)
    ctx.rectangle(-95, -560, 190, 300); fill_ink(ctx, mixc(stone, (1, 1, 1), 0.08), 5)
    ctx.move_to(-115, -560); ctx.line_to(0, -730); ctx.line_to(115, -560); ctx.close_path(); fill_ink(ctx, roof, 5)
    for k in (-1, 1):
        ctx.rectangle(k*95 - 18, -600, 36, 60); fill_ink(ctx, stone, 3)
        ctx.move_to(k*95 - 22, -600); ctx.line_to(k*95, -650); ctx.line_to(k*95 + 22, -600); ctx.close_path(); fill_ink(ctx, roof, 3)
    def arch(ax, ay, aw, ah):
        ctx.move_to(ax - aw/2, ay); ctx.line_to(ax - aw/2, ay - ah + aw/2); ctx.arc(ax, ay - ah + aw/2, aw/2, math.pi, 2*math.pi)
        ctx.line_to(ax + aw/2, ay); ctx.close_path(); fill_ink(ctx, dark, 3)
    for ax in (-190, -110, 110, 190): arch(ax, -60, 46, 130)
    arch(0, 0, 90, 170)
    for ax in (-40, 40): arch(ax, -330, 36, 110)
    ctx.arc(0, -470, 38, 0, 6.3); fill_ink(ctx, dark, 3)
    ctx.set_source_rgba(0, 0, 0, 0.15); ctx.rectangle(150, -260, 110, 260); ctx.fill()
    ctx.restore()

def barrier(ctx, x, gy, w=300):
    for d in (-w/2 + 30, w/2 - 30):
        ctx.move_to(x + d - 30, gy); ctx.line_to(x + d, gy - 150); ctx.line_to(x + d + 30, gy)
        ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    ctx.save(); rrect(ctx, x - w/2, gy - 190, w, 60, 8); ctx.clip_preserve()
    ctx.set_source_rgb(0.97, 0.97, 0.95); ctx.fill()
    ctx.set_source_rgb(*hexc('#d8452f'))
    for i in range(-3, 12):
        bx = x - w/2 + i*50; ctx.move_to(bx, gy - 130); ctx.line_to(bx + 25, gy - 130); ctx.line_to(bx + 50, gy - 190); ctx.line_to(bx + 25, gy - 190); ctx.close_path(); ctx.fill()
    ctx.restore()
    rrect(ctx, x - w/2, gy - 190, w, 60, 8); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()

def cop(ctx, x, gy, ht, face='stern', **kw):
    person(ctx, x, gy, ht, '#24305e', None, face, **kw)
    hh = ht/3.5
    lean = kw.get('lean', 0.0)
    hy = gy - 1.45*hh - 1.05*hh - 0.48*hh
    ctx.save(); ctx.translate(x, gy); ctx.rotate(lean); ctx.translate(-x, -gy)
    hw = hh*1.06
    rrect(ctx, x - hw*0.5, hy - hh*0.78, hw*1.0, hh*0.38, hh*0.08); fill_ink(ctx, hexc('#1d2547'), max(3, hh*0.06), PLUM)
    ctx.rectangle(x - hw*0.62, hy - hh*0.44, hw*1.24, hh*0.1); fill_ink(ctx, hexc('#151a33'), max(3, hh*0.05), PLUM)
    ctx.arc(x, hy - hh*0.6, hh*0.08, 0, 6.3); ctx.set_source_rgb(*hexc('#f2c230')); ctx.fill()
    ctx.restore()

def worker(ctx, x, gy, ht, face='neutral', **kw):
    person(ctx, x, gy, ht, '#e07a2e', None, face, **kw)
    hh = ht/3.5
    hy = gy - 1.45*hh - 1.05*hh - 0.48*hh
    ctx.save(); ctx.translate(x, gy); ctx.rotate(kw.get('lean', 0.0)); ctx.translate(-x, -gy)
    ctx.arc(x, hy - hh*0.18, hh*0.56, math.pi, 2*math.pi); ctx.close_path(); fill_ink(ctx, hexc('#f2c230'), max(3, hh*0.07), PLUM)
    ctx.rectangle(x - hh*0.7, hy - hh*0.2, hh*1.4, hh*0.1); fill_ink(ctx, hexc('#f2c230'), max(3, hh*0.05), PLUM)
    ctx.restore()

def anemometer(ctx, x, gy, t, spd=8.0):
    ctx.rectangle(x - 8, gy - 520, 16, 520); fill_ink(ctx, hexc('#8a8f98'), 4)
    for k in range(3):
        a = t*spd + k*2.094
        ex = x + math.cos(a)*90; ey = gy - 540 + math.sin(a)*18
        ctx.move_to(x, gy - 540); ctx.line_to(ex, ey); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        ctx.arc(ex, ey, 22, 0, 6.3); fill_ink(ctx, hexc('#d8452f'), 4)

def sun(ctx, x, y, r=90):
    ctx.arc(x, y, r, 0, 6.3); fill_ink(ctx, hexc('#ffd35a'), 5)

def pane_section(ctx, cx, cy, s=1.0, bend=0.0, crack=0.0, stress=0.0, t=0.0, split=0.0):
    """close-up cross-section of a double pane: inside left, outside right."""
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    H = 1000
    def edge(xb, sign_bend, off=0.0):
        pts = []
        for i in range(21):
            v = i/20; y = -H/2 + v*H
            pts.append((xb + bend*math.sin(math.pi*v) + off, y))
        return pts
    def slab(xa, xb, col, off=0.0, alpha=0.85):
        A = edge(xa, 1, off); B = edge(xb, 1, off)
        ctx.move_to(*A[0])
        for p in A[1:]: ctx.line_to(*p)
        for p in reversed(B): ctx.line_to(*p)
        ctx.close_path()
        ctx.set_source_rgba(*col, alpha); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    # inner glass
    slab(-190, -120, hexc('#cfe8f5'))
    # outer glass, may split away when broken
    so = split*260
    slab(120, 190, hexc('#cfe8f5'), so)
    # mirror coating on the inner face of the outer glass
    A = edge(124, 1, so); ctx.move_to(*A[0])
    for p in A[1:]: ctx.line_to(*p)
    ctx.set_source_rgb(*hexc('#e9eef2')); ctx.set_line_width(12); ctx.stroke()
    A = edge(132, 1, so); ctx.move_to(*A[0])
    for p in A[1:]: ctx.line_to(*p)
    ctx.set_source_rgb(*hexc('#8e9aa6')); ctx.set_line_width(4); ctx.stroke()
    # stiff bonds (top and bottom), glowing with stress
    for yb in (-H/2, H/2 - 70):
        col = mixc(hexc('#5b5f66'), hexc('#e0402a'), clamp(stress))
        rrect(ctx, -126 + (0 if split < 0.05 else 0), yb, 252 if split < 0.05 else 130, 70, 10); fill_ink(ctx, col, 5)
        if stress > 0.05:
            ctx.set_source_rgba(1, 0.35, 0.2, 0.35*stress)
            ctx.arc(0, yb + 35, 120*(1 + 0.15*math.sin(t*14)), 0, 6.3); ctx.fill()
    # cracks in the outer glass
    if crack > 0:
        ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(5)
        rnd = random.Random(8)
        for k in range(7):
            y0 = -H*0.35 + k*H*0.11; L = H*0.35*clamp(crack*1.4 - k*0.08)
            if L <= 0: continue
            x = 155 + bend + so; y = y0
            ctx.move_to(x, y)
            for j in range(5):
                x = 125 + so + bend*0.9 + rnd.uniform(0, 60); y += L/5*(1 if k % 2 else -1)
                ctx.line_to(x, y)
            ctx.stroke()
    ctx.restore()

def fist(ctx, x, y, rot, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -70, -60, 140, 120, 40); fill_ink(ctx, hexc('#f3e3cf'), 5, PLUM)
    ctx.set_source_rgb(*PLUM); ctx.set_line_width(4)
    for k in range(3): ctx.move_to(-30 + k*30, -60); ctx.line_to(-30 + k*30, -20); ctx.stroke()
    ctx.restore()

def wallpaper(ctx, col='#e8d7b4', stripe='#d8c49a'):
    ctx.set_source_rgb(*hexc(col)); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
    ctx.set_source_rgba(*hexc(stripe), 0.7)
    for i in range(-10, 30): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()

def weight_box(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -170, -230, 340, 230, 14)
    g = cairo.LinearGradient(0, -230, 0, 0); g.add_color_stop_rgb(0, *hexc('#8f97a3')); g.add_color_stop_rgb(1, *hexc('#4f5661'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.set_source_rgb(*INK)
    for i in range(6):
        for j in (-210, -20): ctx.arc(-140 + i*56, j, 6, 0, 6.3); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.25); ctx.set_line_width(6); ctx.move_to(-140, -190); ctx.line_to(80, -190); ctx.stroke()
    for wx in (-110, 110):
        ctx.arc(wx, 10, 22, 0, 6.3); fill_ink(ctx, hexc('#3a3a42'), 4)
    ctx.restore()

def spring(ctx, xa, xb, y, n=9):
    ctx.move_to(xa, y)
    for k in range(1, n*2):
        ctx.line_to(xa + (xb - xa)*k/(n*2), y + (28 if k % 2 else -28))
    ctx.line_to(xb, y); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()

# ---------------------------------------------------------------- tower placement shared by street shots
TW_X, TW_GY, TW_W, TW_H = 560, 1500, 430, 1300
def pane_pos(r, c, x=TW_X, gy=TW_GY, w=TW_W, h=TW_H, rows=24, cols=7):
    fw = w*0.72; pw = fw/cols; ph = h/rows
    return x - w/2 + (c + 0.5)*pw, gy - (r + 0.5)*ph, pw, ph

def city_back(ctx, gy):
    for i, (x, w, h, col) in enumerate([(-260, 230, 520, '#9c8f86'), (-20, 200, 420, '#a98d72'), (850, 220, 480, '#8f8f9a'), (1060, 260, 560, '#a3978a')]):
        ctx.rectangle(x, gy - h, w, h); fill_ink(ctx, hexc(col), 4)
        ctx.set_source_rgba(0.2, 0.2, 0.3, 0.35)
        for r in range(int(h//60) - 1):
            for c in range(int(w//50)):
                ctx.rectangle(x + 14 + c*50, gy - h + 24 + r*60, 24, 30); ctx.fill()

# ---------------------------------------------------------------- shots
def s_hook(ctx, t, lt):
    cam = (1.0 + lt*0.03, 0, 0)
    td = 0.9; tl = td + 0.95
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 60, 300, 1.3), cloud(ctx, 800, 200, 1.0)))
    def mid():
        city_back(ctx, TW_GY)
        miss = {(14, 4)} if lt > td else set()
        tower(ctx, TW_X, TW_GY, TW_W, TW_H, missing=miss, glint=t)
        ground(ctx, TW_GY + 20)
        px, py, pw, ph = pane_pos(14, 4)
        if td < lt < tl:
            u = lt - td
            y = py + 1100*u*u*1.75
            falling_pane(ctx, px + 140*u, min(y, 1600), pw*(1 + 1.3*u), ph*(1 + 1.3*u), u*2.4)
        shards(ctx, px + 140*(tl - td), 1610, lt - tl, 16, 3, 1.2)
        person(ctx, 220, 1690, 380, '#5c7fa3', 'cap', 'shock' if lt > td + 0.2 else 'neutral', look=1, arms=(-0.3, -2.6) if lt > td + 0.3 else None)
        person(ctx, 840, 1700, 390, '#c9665a', 'bonnet', 'shock' if lt > td + 0.2 else 'smile', look=-1, arms=(2.6, 0.3) if lt > td + 0.3 else None)
    layer(ctx, cam, 1.0, mid)

def s_setting(ctx, t, lt):
    k = sstep(lt/4.2)
    cam = (lerp(1.45, 1.0, k), 0, lerp(-330, 0, k))
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 100, 250, 1.2), cloud(ctx, 780, 330, 1.0)))
    def mid():
        tower(ctx, 600, 1450, 470, 1320, glint=t*1.5)
        church(ctx, 300, 1520, 0.95)
        house(ctx, 760, 1520, 300, 300, '#a3553f', seed=2)
        house(ctx, -120, 1520, 220, 280, '#8e4a3a', seed=5)
        ground(ctx, 1520)
        person(ctx, 850, 1780, 400, '#41506b', 'glasses', 'smile', look=-1, arms=(-0.3, -2.7))
        person(ctx, 640, 1790, 380, '#7a4a6b', 'bonnet', 'smile', look=-1)
    layer(ctx, cam, 1.0, mid)

def s_size(ctx, t, lt):
    cam = (1.06 + lt*0.035, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 700, 260, 1.1)))
    def mid():
        tower(ctx, 260, 1500, 700, 2200, glint=t, rows=36, cols=6)
        ground(ctx, 1500)
        # one huge pane on a hoist, guided by two workers
        up = 60*sstep(lt/3.5)
        px, py = 700, 1090 - up
        ctx.move_to(px, -300); ctx.line_to(px, py - 330); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
        ctx.move_to(px, py - 330); ctx.line_to(px - 110, py - 280); ctx.move_to(px, py - 330); ctx.line_to(px + 110, py - 280); ctx.stroke()
        ctx.arc(px, py - 340, 22, 0, 6.3); fill_ink(ctx, hexc('#9aa3ad'), 4)
        sw = 0.03*math.sin(lt*1.8)
        falling_pane(ctx, px, py, 230, 560, sw)
        worker(ctx, 470, 1640, 380, 'strain', arms=(-0.2, -1.7), look=1)
        worker(ctx, 880, 1640, 380, 'strain', arms=(1.7, 0.2), look=-1)
    layer(ctx, cam, 1.0, mid)

def s_flex(ctx, t, lt):
    ph = 0.5 - 0.5*math.cos(lt*2*math.pi/2.4)
    cam = (1.0 + lt*0.03, 0, 0)
    def bg():
        daynight(ctx, ph)
        a = lt*2*math.pi/2.4
        sa = clamp((0.55 - ph)/0.25); ma = clamp((ph - 0.45)/0.25)
        if sa > 0:
            ctx.push_group(); sun(ctx, 540 + 520*math.sin(a), 420 - 260*math.cos(a)); ctx.pop_group_to_source(); ctx.paint_with_alpha(sa)
        if ma > 0:
            ctx.push_group(); ctx.arc(540 - 520*math.sin(a), 420 + 260*math.cos(a), 70, 0, 6.3); fill_ink(ctx, hexc('#f4f0dc'), 5); ctx.pop_group_to_source(); ctx.paint_with_alpha(ma)
    layer(ctx, cam, 0.2, bg)
    def mid():
        tower(ctx, 540, 2250, 560, 2000, glint=t*2, rows=30, cols=7, flex=t*9, sway=40*math.sin(t*3.0), night=ph)
        wind_lines(ctx, t, 1 - ph*0.5, 12)
    layer(ctx, cam, 1.0, mid)

def s_bond(ctx, t, lt):
    cam = (1.02 + lt*0.025, 0, 0)
    def mid():
        ctx.rectangle(-2000, -2000, 2540, 6000); ctx.set_source_rgb(*hexc('#e8d7b4')); ctx.fill()
        ctx.set_source_rgba(*hexc('#d8c49a'), 0.7)
        for i in range(-10, 6): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()
        g = cairo.LinearGradient(0, -200, 0, 2000); g.add_color_stop_rgb(0, *hexc('#3e7fd2')); g.add_color_stop_rgb(1, *hexc('#b8d0ec'))
        ctx.rectangle(540, -2000, 3000, 6000); ctx.set_source(g); ctx.fill()
        cloud(ctx, 760, 360, 1.0); cloud(ctx, 840, 1500, 0.8)
        gust = max(0, math.sin(lt*3.2))
        bend = -70*gust
        wind_lines(ctx, t, 0.4 + 0.6*gust, 8, 900, 300, 1600, -1)
        stress = clamp(gust*1.2)
        pane_section(ctx, 540, 960, 1.0, bend, clamp((lt - 4.3)/2.0)*0.5, stress, t)
    layer(ctx, cam, 1.0, mid)

def s_snap(ctx, t, lt):
    cam = (1.08 + lt*0.05, 0, 0)
    tc = 0.45
    def mid():
        ctx.rectangle(-2000, -2000, 2540, 6000); ctx.set_source_rgb(*hexc('#e8d7b4')); ctx.fill()
        ctx.set_source_rgba(*hexc('#d8c49a'), 0.7)
        for i in range(-10, 6): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()
        g = cairo.LinearGradient(0, -200, 0, 2000); g.add_color_stop_rgb(0, *hexc('#3e7fd2')); g.add_color_stop_rgb(1, *hexc('#b8d0ec'))
        ctx.rectangle(540, -2000, 3000, 6000); ctx.set_source(g); ctx.fill()
        u = lt - tc
        pane_section(ctx, 540, 960, 1.0, -60 if u < 0 else -20, 0.5 + clamp(u*3)*0.5, 1.0 if u < 0.4 else 0.4, t, split=sstep(u/0.8) if u > 0 else 0)
        if u > 0:
            shards(ctx, 760 + 100*u, 960, u*0.6, 14, 4, 1.4)
    layer(ctx, cam, 1.0, mid)

def s_crash(ctx, t, lt):
    cam = (1.04 + lt*0.03, 0, 0)
    falls = [(0.0, (16, 2)), (0.5, (11, 5)), (1.0, (19, 3))]
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#6f8fb5', '#c9d5e2', -700, 1500), cloud(ctx, 80, 260, 1.3, (0.9, 0.92, 0.95))))
    def mid():
        miss = {(14, 4)} | {k for (t0, k) in falls if lt > t0}
        city_back(ctx, TW_GY)
        tower(ctx, TW_X, TW_GY, TW_W, TW_H, missing=miss, glint=t)
        ground(ctx, TW_GY + 20)
        for j, (t0, (r, c)) in enumerate(falls):
            px, py, pw, ph = pane_pos(r, c)
            u = lt - t0
            land_y = 1600 + j*25
            dur = math.sqrt(max(1, land_y - py)/1925)
            if 0 < u < dur:
                falling_pane(ctx, px + 90*u*(1 if j % 2 else -1), py + 1925*u*u, pw*(1 + u), ph*(1 + u), u*3*(1 if j % 2 else -1))
            shards(ctx, px + 90*dur*(1 if j % 2 else -1), land_y, u - dur, 14, 10 + j, 1.1)
            # earlier broken glass stays on the ground
        shards(ctx, 640, 1610, 2.0, 16, 3, 1.2)
    layer(ctx, cam, 1.0, mid)

def s_police(ctx, t, lt):
    cam = (1.08 + lt*0.035, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#6f8fb5', '#c9d5e2', -700, 1500), cloud(ctx, 120 + lt*60, 240, 1.2, (0.9, 0.92, 0.95))))
    def mid():
        tower(ctx, 380, 1300, 640, 1900, missing={(3, 2), (6, 5), (8, 1), (10, 3)}, glint=t, rows=30, cols=7)
        ground(ctx, 1300)
        anemometer(ctx, 880, 1450, t, 14)
        barrier(ctx, 520, 1640, 420)
        cop(ctx, 260, 1760, 460, 'stern', arms=(-0.2, -2.0), look=1)
        cop(ctx, 790, 1760, 460, 'stern', arms=(2.0, 0.2), look=-1)
        wind_lines(ctx, t, 1.0, 16, 1500)
    layer(ctx, cam, 1.0, mid)

def s_plywood(ctx, t, lt):
    k = sstep((lt - 1.3)/2.2)
    cam = (lerp(1.9, 1.0, k), lerp(-40, 0, k), lerp(-260, 0, k))
    rows, cols = 24, 7
    rnd = random.Random(12)
    allp = [(r, c) for r in range(rows) for c in range(cols)]
    rnd.shuffle(allp)
    n = int(14 + 55*clamp(lt/3.6))
    ply = set(allp[:n]) | {(13, 3)}
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 90, 300, 1.2), cloud(ctx, 820, 160, 1.0)))
    def mid():
        city_back(ctx, TW_GY)
        tower(ctx, TW_X, TW_GY, TW_W, TW_H, ply=ply, glint=t)
        ground(ctx, TW_GY + 20)
        # swing stage at row 13 with a worker nailing a sheet
        px, py, pw, ph = pane_pos(13, 3)
        sy = py + ph*0.5 + 22
        ctx.move_to(px - 70, TW_GY - TW_H); ctx.line_to(px - 70, sy); ctx.move_to(px + 70, TW_GY - TW_H); ctx.line_to(px + 70, sy)
        ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
        rrect(ctx, px - 90, sy, 180, 14, 4); fill_ink(ctx, hexc('#8a8f98'), 3)
        def hammer(ctx2, ex, ey, hh):
            ctx2.move_to(ex, ey); ctx2.line_to(ex - hh*0.1, ey - hh*0.7); ctx2.set_source_rgb(*hexc('#7a4a2c')); ctx2.set_line_width(hh*0.09); ctx2.stroke()
            rrect(ctx2, ex - hh*0.35, ey - hh*0.85, hh*0.5, hh*0.2, hh*0.04); fill_ink(ctx2, hexc('#5a5a66'), max(1.5, hh*0.04))
        worker(ctx, px + 48, sy, 85, 'strain', arms=(0.2, -2.3 + 0.5*math.sin(lt*14)), prop=hammer, look=-1)
    layer(ctx, cam, 1.0, mid)

def s_lucky(ctx, t, lt):
    cam = (1.12 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 200, 260, 1.1)))
    def mid():
        tower(ctx, 540, 1350, 900, 2600, ply={(0, 1), (1, 4), (2, 2), (3, 5), (4, 0), (5, 3)}, glint=t, rows=36, cols=6)
        ground(ctx, 1350)
        # covered walkway
        ctx.rectangle(-200, 1040, 1500, 60); fill_ink(ctx, hexc('#b48a55'), 5)
        for x in (40, 360, 700, 1020): ctx.rectangle(x - 14, 1100, 28, 530); fill_ink(ctx, hexc('#7a4a2c'), 4)
        shards(ctx, 520, 1040, 2.0, 12, 7, 0.9)
        for i, (x, col, hat) in enumerate([(170, '#5c7fa3', 'cap'), (470, '#c9665a', 'bonnet'), (770, '#3d6b52', 'bowler')]):
            xx = x + lt*90 - 60
            person(ctx, xx, 1600, 400, col, hat, 'smile', run=lt*7 + i*1.7, lean=0.04)
    layer(ctx, cam, 1.0, mid)

def s_seasick(ctx, t, lt):
    cam = (1.04 + lt*0.03, 0, 0)
    sw = 0.05*math.sin(lt*2.4)
    def mid():
        ctx.save(); ctx.translate(540, 960); ctx.rotate(sw); ctx.translate(-540, -960)
        wallpaper(ctx, '#dfe3d6', '#cfd5c4')
        # big window to the sky
        ctx.rectangle(140, 220, 800, 620); ctx.set_source_rgb(*INK); ctx.fill()
        ctx.save(); ctx.rectangle(150, 230, 780, 600); ctx.clip()
        sky(ctx, '#3e7fd2', '#b8d0ec', 100, 900)
        cloud(ctx, 260, 450 + 120*math.sin(lt*2.4), 1.2); cloud(ctx, 700, 650 + 120*math.sin(lt*2.4), 0.9)
        ctx.restore()
        ctx.rectangle(150, 225, 780, 610); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
        ctx.move_to(540, 230); ctx.line_to(540, 830); ctx.set_line_width(8); ctx.stroke()
        ctx.rectangle(-500, 1450, 2100, 1000); fill_ink(ctx, hexc('#7f6a5a'), 5)
        # desk
        ctx.rectangle(260, 1180, 560, 50); fill_ink(ctx, hexc('#a0703e'), 5)
        for x in (290, 760): ctx.rectangle(x, 1230, 30, 230); fill_ink(ctx, hexc('#7a4a2c'), 4)
        mx = 540 + 160*math.sin(lt*2.4 - 0.6)
        rrect(ctx, mx - 30, 1110, 60, 70, 8); fill_ink(ctx, hexc('#f4f1ea'), 4)
        ctx.arc(mx + 38, 1145, 18, -1.4, 1.4); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        ctx.restore()
        # lamp hangs straight down while the room tilts
        ax = 540
        ctx.move_to(ax, -100); ctx.line_to(ax, 330); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        ctx.move_to(ax - 70, 400); ctx.line_to(ax - 30, 330); ctx.line_to(ax + 30, 330); ctx.line_to(ax + 70, 400); ctx.close_path(); fill_ink(ctx, hexc('#3f8f8a'), 4)
        person(ctx, 250, 1640, 560, '#41506b', 'glasses', 'strain', skin=GREEN, lean=-sw*2, arms=(-0.2, -2.2))
        person(ctx, 820, 1640, 560, '#7a4a6b', 'bonnet', 'strain', skin=GREEN, lean=-sw*2, look=-1, arms=(2.2, 0.2))
    layer(ctx, cam, 1.0, mid)

def s_clip(ctx, t, lt):
    t_snap = char_t(11, "snaps") - T[11] - 0.1
    t_fast = char_t(11, "back and") - T[11]
    cam = (1.08 + lt*0.035, 0, 0)
    def mid():
        wallpaper(ctx)
        ctx.rectangle(-1000, 1300, 3000, 1200); fill_ink(ctx, hexc('#8a5a36'))
        # bend angle
        if lt < t_fast:
            th = 0.6*sstep(clamp((lt - 0.6)/0.6)) - 0.6*sstep(clamp((lt - 1.6)/0.6))
        else:
            th = 0.7*math.sin((lt - t_fast)*16)
        u = lt - t_snap
        heat = clamp((lt - t_fast)/(t_snap - t_fast)) if lt > t_fast else 0
        cx, cy = 540, 900
        for side in (-1, 1):
            ctx.save(); ctx.translate(cx, cy)
            if u > 0: ctx.translate(side*(60 + 500*u), 260*u*u*4 - 80*u)
            ctx.rotate((side*0.0) + (th/2 if side == 1 else -th/2) + (side*u*2 if u > 0 else 0))
            ctx.scale(side, 1)
            L = 360
            ctx.move_to(0, 0); ctx.line_to(L, 0); ctx.arc_negative(L, -42, 42, math.pi/2, -math.pi/2)
            ctx.line_to(L*0.3, -84)
            ctx.set_source_rgb(*INK); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke_preserve()
            ctx.set_source_rgb(*hexc('#c8ccd2')); ctx.set_line_width(14); ctx.stroke()
            fist(ctx, L*0.72, 30, 0, 1.25)
            ctx.restore()
        if heat > 0 and u < 0.3:
            ctx.arc(cx, cy, 40 + 20*heat, 0, 6.3); ctx.set_source_rgba(1, 0.35*(1 - heat) + 0.2, 0.1, 0.6*heat); ctx.fill()
        if 0 < u < 0.35:
            ctx.set_source_rgb(1, 0.85, 0.3); ctx.set_line_width(8)
            for k in range(8):
                a = k*0.785; r0 = 40 + u*300; r1 = r0 + 60
                ctx.move_to(cx + math.cos(a)*r0, cy + math.sin(a)*r0); ctx.line_to(cx + math.cos(a)*r1, cy + math.sin(a)*r1); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_fatigue(ctx, t, lt):
    ph = 0.5 - 0.5*math.cos(lt*2*math.pi/1.6)
    cam = (1.04 + lt*0.04, 0, 0)
    def bg():
        daynight(ctx, ph)
    layer(ctx, cam, 0.2, bg)
    rnd = random.Random(5)
    allp = [(r, c) for r in range(26) for c in range(7)]
    rnd.shuffle(allp)
    cr = set(allp[:int(4 + 60*clamp(lt/3.6))])
    def mid():
        tower(ctx, 540, 2250, 560, 2000, glint=t*2, rows=26, cols=7, flex=t*14, cracks=cr, night=ph, sway=30*math.sin(t*4))
        wind_lines(ctx, t, 0.8 - ph*0.4, 10)
    layer(ctx, cam, 1.0, mid)

def s_fix(ctx, t, lt):
    tw = char_t(13, "Two three") - T[13] - 0.1
    if lt < tw:
        cam = (1.0 + lt*0.03, 0, 0)
        layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 90, 300, 1.2), cloud(ctx, 820, 160, 1.0)))
        wave = lt/max(0.5, tw - 0.3)*24
        rnd = random.Random(12)
        ply = {(r, c) for r in range(24) for c in range(7) if r > wave and rnd.random() < 0.55}
        def mid():
            city_back(ctx, TW_GY)
            tower(ctx, TW_X, TW_GY, TW_W, TW_H, ply=ply, glint=t*2)
            ground(ctx, TW_GY + 20)
            r = min(23, int(wave)); px, py, pw, ph = pane_pos(r, 3)
            sy = py + ph*0.5 + 22
            ctx.move_to(px - 90, TW_GY - TW_H); ctx.line_to(px - 90, sy); ctx.move_to(px + 90, TW_GY - TW_H); ctx.line_to(px + 90, sy)
            ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
            rrect(ctx, px - 110, sy, 220, 14, 4); fill_ink(ctx, hexc('#8a8f98'), 3)
            worker(ctx, px - 40, sy, 85, 'smile', look=1); worker(ctx, px + 40, sy, 85, 'smile', look=-1)
        layer(ctx, cam, 1.0, mid)
    else:
        u = lt - tw
        cam = (1.02 + u*0.03, 0, 0)
        sw = math.sin(u*2.2)
        def mid():
            ctx.set_source_rgb(*hexc('#c9cdd4')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
            # steel frame
            for x in (-40, 1120):
                ctx.rectangle(x - 40, -200, 80, 2400); fill_ink(ctx, hexc('#7f8794'), 5)
            for y in (420, 1480):
                ctx.rectangle(-200, y - 30, 1500, 60); fill_ink(ctx, hexc('#7f8794'), 5)
            # diagonal braces
            ctx.set_source_rgba(0.3, 0.33, 0.4, 0.5); ctx.set_line_width(26)
            ctx.move_to(0, 450); ctx.line_to(1080, 1450); ctx.move_to(1080, 450); ctx.line_to(0, 1450); ctx.stroke()
            ctx.rectangle(-200, 1510, 1500, 800); fill_ink(ctx, hexc('#6a6e76'), 5)
            # rails
            for x0, x1 in ((40, 480), (600, 1040)):
                ctx.rectangle(x0, 1480, x1 - x0, 18); fill_ink(ctx, hexc('#3a3a42'), 3)
            for side, xc in ((-1, 260), (1, 820)):
                bx = (250 if side < 0 else 830) - 40*sw
                weight_box(ctx, bx, 1448, 0.85)
                spring(ctx, 20 if side < 0 else 1060, bx - 145 if side < 0 else bx + 145, 1350)
            worker(ctx, 540, 1510, 230, 'neutral', look=0)
        layer(ctx, cam, 1.0, mid)

def s_open(ctx, t, lt):
    tc = 1.2
    cam = (1.1 + lt*0.035, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 160, 260, 1.1), cloud(ctx, 860, 380, 0.9)))
    def mid():
        tower(ctx, 540, 1350, 900, 2400, glint=t*2, rows=34, cols=6)
        ground(ctx, 1350)
        # entrance doors
        ctx.rectangle(300, 1080, 300, 270); fill_ink(ctx, hexc('#2a3340'), 5)
        ctx.move_to(450, 1080); ctx.line_to(450, 1350); ctx.set_source_rgb(*hexc('#8a9099')); ctx.set_line_width(6); ctx.stroke()
        u = lt - tc
        # ribbon
        ctx.set_source_rgb(*hexc('#d8452f')); ctx.set_line_width(16)
        if u < 0:
            ctx.move_to(60, 1420); ctx.curve_to(400, 1450, 700, 1450, 1040, 1420); ctx.stroke()
        else:
            d = min(1, u*2)*80
            ctx.move_to(60, 1420); ctx.curve_to(250, 1440, 420, 1450 + d, 520, 1460 + d*2); ctx.stroke()
            ctx.move_to(1040, 1420); ctx.curve_to(850, 1440, 660, 1450 + d, 560, 1460 + d*2); ctx.stroke()
        for x in (60, 1040): ctx.rectangle(x - 12, 1400, 24, 260); fill_ink(ctx, hexc('#c9a64a'), 4)
        # calendar on an easel, flipping pages
        ex, ey = 820, 1150
        ctx.set_source_rgb(*INK); ctx.set_line_width(10)
        ctx.move_to(ex, ey); ctx.line_to(ex - 90, ey + 420); ctx.move_to(ex, ey); ctx.line_to(ex + 90, ey + 420); ctx.stroke()
        rrect(ctx, ex - 110, ey - 80, 220, 230, 10); fill_ink(ctx, (1, 1, 1), 5)
        ctx.rectangle(ex - 110, ey - 80, 220, 50); fill_ink(ctx, hexc('#d8452f'), 4)
        ctx.set_source_rgba(0, 0, 0, 0.3)
        for r in range(4):
            for c in range(5): ctx.rectangle(ex - 90 + c*38, ey - 15 + r*38, 26, 26); ctx.fill()
        fl = (lt*1.6) % 1
        if lt < 2.1:
            ctx.save(); ctx.translate(ex, ey - 80); ctx.scale(1, 1 - 2*fl if fl < 0.5 else -(1 - 2*fl)); ctx.rectangle(-110, 0, 220, 230)
            ctx.restore(); fill_ink(ctx, (0.96, 0.96, 0.96), 4)
        def scissors(ctx2, x, y, hh):
            o = 0.35 if u < 0 else 0.35*max(0, 1 - u*6)
            for s_ in (-1, 1):
                ctx2.save(); ctx2.translate(x, y); ctx2.rotate(-0.9 + s_*o)
                ctx2.move_to(0, 0); ctx2.line_to(hh*0.9, 0); ctx2.set_source_rgb(*hexc('#c8ccd2')); ctx2.set_line_width(hh*0.08); ctx2.stroke()
                ctx2.arc(-hh*0.12, 0, hh*0.1, 0, 6.3); ctx2.set_source_rgb(*INK); ctx2.set_line_width(hh*0.05); ctx2.stroke()
                ctx2.restore()
        person(ctx, 400, 1700, 420, '#41506b', 'top', 'smile', arms=(-0.2, -1.2), prop=scissors)
        person(ctx, 180, 1720, 400, '#7a4a6b', 'bonnet', 'smile', look=1)
        person(ctx, 700, 1720, 400, '#3d6b52', 'bowler', 'smile', look=-1)
        if u > 0:
            rnd = random.Random(2)
            for k in range(30):
                x = rnd.random()*1080; y = -50 + u*(400 + rnd.random()*400) + rnd.random()*300
                ctx.save(); ctx.translate(x, y); ctx.rotate(u*6 + k)
                ctx.rectangle(-10, -5, 20, 10); ctx.set_source_rgb(*hexc(['#d8452f', '#f2c230', '#3e7fd2', '#3d6b52'][k % 4])); ctx.fill()
                ctx.restore()
    layer(ctx, cam, 1.0, mid)

def s_store(ctx, t, lt):
    cam = (1.06 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 120, 220, 1.1)))
    layer(ctx, cam, 0.45, lambda: (tower(ctx, 760, 1000, 260, 900, glint=t*2, rows=22, cols=6), house(ctx, 960, 1000, 260, 340, '#8e4a3a', seed=4), house(ctx, 200, 1000, 300, 300, '#b5694a', seed=6)))
    def mid():
        # store front (brick, no signs or text)
        ctx.rectangle(-100, 700, 1300, 700); fill_ink(ctx, hexc('#a3553f'), 5)
        ctx.set_source_rgba(0, 0, 0, 0.12)
        for r in range(17):
            for c in range(30): ctx.rectangle(-100 + c*46 + (r % 2)*23, 712 + r*40, 40, 32); ctx.fill()
        ctx.rectangle(80, 950, 600, 380); fill_ink(ctx, hexc('#ffd27a'), 6)
        ctx.rectangle(760, 980, 200, 350); fill_ink(ctx, hexc('#4a3226'), 5)
        # striped awning
        ctx.save(); ctx.move_to(40, 860); ctx.line_to(720, 860); ctx.line_to(760, 950); ctx.line_to(0, 950); ctx.close_path(); ctx.clip_preserve()
        ctx.set_source_rgb(0.97, 0.97, 0.95); ctx.fill()
        ctx.set_source_rgb(*hexc('#3d6b52'))
        for i in range(0, 12): ctx.rectangle(i*70, 850, 35, 120); ctx.fill()
        ctx.restore()
        ctx.move_to(40, 860); ctx.line_to(720, 860); ctx.line_to(760, 950); ctx.line_to(0, 950); ctx.close_path(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ground(ctx, 1400)
        # stack of old mirror panes leaning on the wall, with blank tags
        for k in range(5):
            falling_pane(ctx, 160 + k*42, 1160, 150, 470, -0.12)
            rrect(ctx, 180 + k*42, 980 - k*6, 42, 26, 5); fill_ink(ctx, (1, 1, 1), 3)
        # customer walking away with a pane, another with a plywood sheet
        x2 = 150 + lt*40
        person(ctx, x2, 1640, 380, '#c9665a', 'bonnet', 'smile', run=lt*6 + 1.5, arms=(-2.6, 2.6))
        falling_pane(ctx, x2, 1640 - 380 - 50, 300, 100, 0.0, ply=True)
        x = 480 + lt*40
        person(ctx, x, 1700, 420, '#5c7fa3', 'cap', 'smile', run=lt*6, arms=(-2.6, 2.6))
        falling_pane(ctx, x, 1700 - 420 - 55, 320, 120, 0.0)
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_setting), (T[2]-0.1, s_size), (T[3]-0.1, s_flex), (T[4]-0.1, s_bond),
         (T[5]-0.1, s_snap), (T[6]-0.1, s_crash), (T[7]-0.1, s_police), (T[8]-0.1, s_plywood),
         (T[9]-0.1, s_lucky), (T[10]-0.1, s_seasick), (T[11]-0.1, s_clip), (T[12]-0.1, s_fatigue),
         (T[13]-0.1, s_fix), (T[14]-0.1, s_open), (T[15]-0.1, s_store), (END, None)]

_hook_land = 0.0 + 0.9 + 0.95
_snap = T[5] - 0.1 + 0.45
_cr0 = T[6] - 0.1
_crash_lands = []
for _j, (_t0, (_r, _c)) in enumerate([(0.0, (16, 2)), (0.5, (11, 5)), (1.0, (19, 3))]):
    _py = TW_GY - (_r + 0.5)*TW_H/24
    _crash_lands.append(_cr0 + _t0 + math.sqrt(max(1, 1600 + _j*25 - _py)/1925))
_clip_snap = char_t(11, "snaps") - 0.2
KICKS += [(_hook_land, 18), (_snap, 22)] + [(x, 14) for x in _crash_lands] + [(_clip_snap, 12), (T[14] - 0.1 + 1.2, 6)]
RUMBLE = [(_cr0, _cr0 + 2.2, 4)]
