# ---------------------------------------------------------------- story: Tuffi, the elephant who jumped out of the Wuppertal Schwebebahn (1950)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word); assert k >= 0, word
    return d["start"] + (d["end"]-d["start"])*k/len(txt)
def lt_of(i, word, s0=None):
    return char_t(i, word) - ((T[i] - 0.1) if s0 is None else s0)

FLASH_AT = [T[1] - 0.05]
KICKS = []; RUMBLE = []
TAU = 2*math.pi
GREY = hexc('#9aa3b2'); GREYD = hexc('#7d8597'); GREYL = hexc('#c3c9d4')
STEEL = hexc('#4f7f86'); STEELD = hexc('#365c63')
CARC = hexc('#d8613f'); CREAM = hexc('#f1e4c4')
WATER = ('#6aa7bf', '#2f6a86')
DAYSKY = ('#3e7fd2', '#b8d0ec')

def ell(ctx, x, y, rx, ry, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(rx, ry); ctx.new_sub_path(); ctx.arc(0, 0, 1, 0, TAU); ctx.restore()
def stroke(ctx, pts, w, col, outline=0):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    for ww, c in (((w + outline*2, INK), (w, col)) if outline else ((w, col),)):
        ctx.move_to(*pts[0])
        for p in pts[1:]: ctx.line_to(*p)
        ctx.set_source_rgb(*c); ctx.set_line_width(ww); ctx.stroke()
def poly(ctx, pts):
    ctx.move_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    ctx.close_path()
def back(u, o=1.6):
    u = clamp(u); return 1 + (o+1)*(u-1)**3 + o*(u-1)**2

# ---------------------------------------------------------------- hero: Tuffi
def elephant(ctx, x, gy, s=1.0, d=1, face='smile', trunk=0.0, walk=None, ear=0.0, rot=0.0, sy=1.0, plaster=False, wet=0.0, look=0.0):
    """baby elephant, side view, about 360 wide x 300 tall at s=1. (x, gy) = feet centre. trunk 0 = hanging, 1 = raised"""
    ctx.save(); ctx.translate(x, gy); ctx.rotate(rot); ctx.scale(s*d, s*sy)
    lw = 6
    def leg(lx, ph, col):
        a = 0.0 if walk is None else 0.35*math.sin(walk + ph)
        ctx.save(); ctx.translate(lx, -100); ctx.rotate(a)
        rrect(ctx, -24, 0, 48, 104, 18); fill_ink(ctx, col, lw)
        ctx.move_to(-20, 96); ctx.line_to(20, 96); ctx.set_source_rgba(*GREYL, 0.9); ctx.set_line_width(5); ctx.stroke()
        ctx.restore()
    leg(-95, 1.6, GREYD); leg(55, 0.0, GREYD)
    # tail
    stroke(ctx, [(-150, -170), (-182, -140), (-190, -100)], 10, GREYD, 3)
    ell(ctx, -191, -92, 9, 13); ctx.set_source_rgb(*INK); ctx.fill()
    # body
    ell(ctx, -25, -165, 150, 102); fill_ink(ctx, GREY, lw)
    ell(ctx, -30, -120, 105, 40); ctx.set_source_rgba(*GREYL, 0.45); ctx.fill()
    leg(-125, 0.0, GREY); leg(25, 1.6, GREY)
    # trunk (drawn behind head)
    tr = clamp(trunk)
    p0 = (175, -175)
    c1 = (lerp(215, 245, tr), lerp(-120, -220, tr)); c2 = (lerp(222, 275, tr), lerp(-70, -285, tr)); p3 = (lerp(205, 245, tr), lerp(-40, -330, tr))
    for w_, col in ((44, INK), (32, GREY)):
        ctx.move_to(*p0); ctx.curve_to(*c1, *c2, *p3); ctx.set_source_rgb(*col); ctx.set_line_width(w_); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.set_source_rgba(*GREYD, 0.7); ctx.set_line_width(3)
    for k in range(1, 5):
        u = 0.25 + k*0.15; q = (1-u)**3; a1 = 3*(1-u)**2*u; a2 = 3*(1-u)*u*u; b = u**3
        px = q*p0[0] + a1*c1[0] + a2*c2[0] + b*p3[0]; py = q*p0[1] + a1*c1[1] + a2*c2[1] + b*p3[1]
        ctx.move_to(px - 12, py - 4); ctx.line_to(px + 12, py + 4); ctx.stroke()
    # head
    ell(ctx, 120, -200, 82, 78); fill_ink(ctx, GREY, lw)
    # mouth
    ctx.arc(162, -150, 16, 0.2, 2.2); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    # ear
    ex_ = 1 + 0.25*ear
    ctx.save(); ctx.translate(80, -205); ctx.scale(ex_, 1)
    ctx.move_to(0, -70); ctx.curve_to(-75, -80, -85, 40, -30, 70); ctx.curve_to(0, 80, 20, 40, 18, 0); ctx.close_path(); fill_ink(ctx, GREYD, lw)
    ctx.move_to(-5, -50); ctx.curve_to(-55, -50, -60, 30, -25, 50); ctx.set_source_rgba(*hexc('#e7a6b0'), 0.7); ctx.set_line_width(10); ctx.stroke()
    ctx.restore()
    # eye
    exx, eyy = 150 + look*4, -215
    if face in ('scared', 'shock'):
        ell(ctx, exx, eyy, 17, 19); fill_ink(ctx, (1, 1, 1), 4); ell(ctx, exx + 3, eyy, 8, 9); ctx.set_source_rgb(*INK); ctx.fill()
        stroke(ctx, [(exx - 18, eyy - 26), (exx + 16, eyy - 36)], 5, INK)
    elif face == 'happy':
        ctx.arc(exx, eyy + 4, 11, math.pi*1.1, math.pi*1.9); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    elif face == 'angry':
        ell(ctx, exx, eyy, 9, 10); ctx.set_source_rgb(*INK); ctx.fill()
        stroke(ctx, [(exx - 18, eyy - 30), (exx + 16, eyy - 18)], 6, INK)
    else:
        ell(ctx, exx, eyy, 9, 11); ctx.set_source_rgb(*INK); ctx.fill()
        ell(ctx, exx + 3, eyy - 4, 3, 3); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    # cheek
    ell(ctx, 168, -178, 14, 9); ctx.set_source_rgba(*hexc('#e7a6b0'), 0.6); ctx.fill()
    if plaster:
        ctx.save(); ctx.translate(55, -235); ctx.rotate(0.5)
        rrect(ctx, -28, -10, 56, 20, 8); fill_ink(ctx, hexc('#f0c79a'), 3)
        ctx.restore()
    if wet > 0:
        ctx.set_source_rgba(*hexc('#8fd0ea'), wet)
        for k in range(6): ell(ctx, -140 + k*55, -80 + (k % 2)*20, 6, 10); ctx.fill()
    ctx.restore()

def trumpet_lines(ctx, x, y, u, d=1):
    if u <= 0 or u >= 1: return
    a = math.sin(math.pi*u)
    for k in range(3):
        ang = -0.6 + k*0.45
        r0 = 40 + 60*u; r1 = r0 + 70
        stroke(ctx, [(x + d*math.cos(ang)*r0, y + math.sin(ang)*r0), (x + d*math.cos(ang)*r1, y + math.sin(ang)*r1)], 9, mixc((1, 1, 1), INK, 1 - a))

# ---------------------------------------------------------------- hero: the hanging train
def truss(ctx, x0, x1, y):
    """overhead rail girder; the car hangs from y (rail line)"""
    top, bot = y - 120, y - 20
    ctx.rectangle(x0, top, x1 - x0, bot - top); ctx.set_source_rgba(*STEELD, 0.35); ctx.fill()
    for a, b in ((top - 6, top + 12), (bot - 12, bot + 6)):
        ctx.rectangle(x0, a, x1 - x0, b - a); fill_ink(ctx, STEEL, 4)
    k = 0; xx = x0 - ((x0) % 90)
    while xx < x1:
        stroke(ctx, [(xx, top + 12), (xx + 45, bot - 12)], 9, STEEL, 2); stroke(ctx, [(xx + 45, bot - 12), (xx + 90, top + 12)], 9, STEEL, 2)
        xx += 90
    ctx.rectangle(x0, bot + 6, x1 - x0, 16); fill_ink(ctx, hexc('#3a3f45'), 3)   # running rail

def support(ctx, x, y, gy):
    """A-frame leg from the girder (y) down to the ground/river bed (gy)"""
    for dx in (-1, 1):
        stroke(ctx, [(x + dx*40, y - 20), (x + dx*170, gy)], 22, STEEL, 4)
    for k in (0.4, 0.75):
        yy = lerp(y - 20, gy, k); w = lerp(40, 170, k)
        stroke(ctx, [(x - w, yy), (x + w, yy)], 12, STEEL, 3)
    ctx.rectangle(x - 200, gy - 10, 60, 30); fill_ink(ctx, hexc('#8d8478'), 3)
    ctx.rectangle(x + 140, gy - 10, 60, 30); fill_ink(ctx, hexc('#8d8478'), 3)

CAR_W, CAR_H, HANG = 640, 250, 100
def car_side(ctx, x, y, swing=0.0, s=1.0, heads=None, elephant_win=None, hole=0.0, cut=False, inside=None):
    """car hanging from the rail point (x, y). swing rotates about the hanger. heads: list of (window, coat, hat, face)"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    # bogie on the rail
    rrect(ctx, -110, -18, 220, 40, 10); fill_ink(ctx, hexc('#3a3f45'), 4)
    for wx in (-70, 70): ell(ctx, wx, -16, 22, 22); fill_ink(ctx, hexc('#5a6068'), 4)
    ctx.rotate(swing)
    # hanger arm
    poly(ctx, [(-22, 10), (22, 10), (30, HANG + 4), (-30, HANG + 4)]); fill_ink(ctx, STEELD, 4)
    x0, y0 = -CAR_W/2, HANG
    # roof
    rrect(ctx, x0 + 10, y0 - 22, CAR_W - 20, 40, 18); fill_ink(ctx, hexc('#8a3b28'), 5)
    rrect(ctx, x0, y0, CAR_W, CAR_H, 34); fill_ink(ctx, CARC, 6)
    ctx.rectangle(x0 + 10, y0 + 160, CAR_W - 20, 14); ctx.set_source_rgb(*CREAM); ctx.fill()
    ctx.set_source_rgba(0.15, 0.12, 0.3, 0.18); rrect(ctx, x0, y0 + CAR_H - 50, CAR_W, 50, 20); ctx.fill()
    if cut:   # cutaway: whole side open, interior visible
        rrect(ctx, x0 + 26, y0 + 26, CAR_W - 52, CAR_H - 52, 22); ctx.set_source_rgb(*hexc('#efe2c6')); ctx.fill()
        ctx.save(); rrect(ctx, x0 + 26, y0 + 26, CAR_W - 52, CAR_H - 52, 22); ctx.clip()
        ctx.rectangle(x0, y0 + CAR_H - 60, CAR_W, 60); ctx.set_source_rgb(*hexc('#8a5a36')); ctx.fill()
        if inside: inside(ctx, x0, y0)
        ctx.restore()
        rrect(ctx, x0 + 26, y0 + 26, CAR_W - 52, CAR_H - 52, 22); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    else:
        nw = 5; ww = 92; wh = 96
        for i in range(nw):
            wx = x0 + 44 + i*(CAR_W - 88 - ww)/(nw - 1); wy = y0 + 40
            rrect(ctx, wx, wy, ww, wh, 12); fill_ink(ctx, hexc('#bfe0f0'), 5)
            ctx.save(); rrect(ctx, wx, wy, ww, wh, 12); ctx.clip()
            if heads:
                for (wi, coat, hat, face) in heads:
                    if wi == i: person(ctx, wx + ww/2, wy + wh + 190, 330, coat, hat, face)
            if elephant_win is not None and elephant_win[0] == i:
                elephant(ctx, wx + ww/2 - 120, wy + wh + 120, 0.62, 1, elephant_win[1], elephant_win[2])
            ctx.restore()
            ctx.set_source_rgba(1, 1, 1, 0.45); ctx.set_line_width(5); ctx.move_to(wx + 14, wy + 60); ctx.line_to(wx + 40, wy + 18); ctx.stroke()
            rrect(ctx, wx, wy, ww, wh, 12); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        # door
        rrect(ctx, x0 + CAR_W/2 - 34, y0 + 140, 68, 96, 8); ctx.set_source_rgba(0, 0, 0, 0.15); ctx.fill()
    if hole > 0:   # jagged hole through the side, middle of the car
        hx, hy = 0, y0 + 140
        r = 150*clamp(hole)
        pts = [(hx + r*math.cos(a)*(0.75 + 0.25*math.sin(a*7)), hy + r*0.8*math.sin(a)*(0.75 + 0.25*math.cos(a*5))) for a in [k*TAU/16 for k in range(16)]]
        poly(ctx, pts); ctx.set_source_rgb(*hexc('#3b2a26')); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.restore()

def debris(ctx, x, y, u, n=12, seed=3, spread=1.0):
    if u <= 0: return
    r = random.Random(seed)
    for k in range(n):
        vx = r.uniform(-500, 700)*spread; vy = r.uniform(-700, -100)
        px = x + vx*u; py = y + vy*u + 1500*u*u
        ctx.save(); ctx.translate(px, py); ctx.rotate(u*r.uniform(-8, 8))
        if k % 3 == 0: poly(ctx, [(-22, -14), (24, -8), (10, 18)]); fill_ink(ctx, hexc('#bfe0f0'), 3)
        else: rrect(ctx, -34, -9, 68, 18, 4); fill_ink(ctx, CARC if k % 2 else CREAM, 3)
        ctx.restore()

def river(ctx, y, t, y1=4000, x0=-2000, x1=4000):
    ctx.rectangle(x0, y, x1 - x0, y1 - y)
    g = cairo.LinearGradient(0, y, 0, y + 700); g.add_color_stop_rgb(0, *hexc(WATER[0])); g.add_color_stop_rgb(1, *hexc(WATER[1]))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.45); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(16):
        xx = ((k*233 + t*40) % 1700) - 300; yy = y + 30 + (k*53 % 420)
        ctx.move_to(xx, yy); ctx.line_to(xx + 70 + (k % 3)*20, yy); ctx.stroke()

def bank_wall(ctx, y, h=120, x0=-2000, x1=4000):
    ctx.rectangle(x0, y - h, x1 - x0, h + 3000); fill_ink(ctx, hexc('#9b8e7c'), 5)
    ctx.set_source_rgba(0, 0, 0, 0.15); ctx.set_line_width(3)
    for r in range(3):
        yy = y - h + r*40
        ctx.move_to(x0, yy); ctx.line_to(x1, yy); ctx.stroke()
        for xx in range(int(x0) + (r % 2)*40, int(x1), 80): ctx.move_to(xx, yy); ctx.line_to(xx, yy + 40); ctx.stroke()

def town(ctx, gy):
    cols = ['#c98a5a', '#e2c79a', '#b86b4b', '#d9b48a', '#a85a48', '#e0d0b0', '#c4785a']
    ctx.rectangle(-2500, gy, 7000, 3000); ctx.set_source_rgb(*hexc('#8d8478')); ctx.fill()
    for i in range(16):
        house(ctx, -900 + i*240, gy, 228, 360 + (i*73 % 180), cols[i % 7], seed=i)

def hills(ctx, gy):
    ctx.move_to(-2500, gy)
    for i in range(0, 50): ctx.line_to(-2500 + i*150, gy - 220 - 140*math.sin(i*0.5)**2)
    ctx.line_to(5000, gy); ctx.line_to(5000, gy + 3000); ctx.line_to(-2500, gy + 3000); ctx.close_path(); fill_ink(ctx, hexc('#6f9a6a'), 4)

def splash(ctx, x, y, u, s=1.0):
    if not 0 < u < 1: return
    r = random.Random(5)
    a = clamp(1.4 - u*1.4)
    for k in range(22):
        ang = -math.pi/2 + r.uniform(-1.2, 1.2); sp = r.uniform(500, 1300)*s
        px = x + math.cos(ang)*sp*u; py = y + math.sin(ang)*sp*u + 1800*u*u*s
        if py > y + 20: continue
        ell(ctx, px, py, 16*s, 22*s); ctx.set_source_rgba(*hexc('#d8f0fa'), a); ctx.fill_preserve(); ctx.set_source_rgba(*INK, a); ctx.set_line_width(3); ctx.stroke()
    # crown
    h = 260*s*math.sin(math.pi*clamp(u*1.3))
    if h > 2:
        ctx.move_to(x - 200*s, y)
        for k in range(9):
            xx = x - 200*s + k*50*s; ctx.line_to(xx + 25*s, y - h*(0.6 + 0.4*math.sin(k*1.9)))
            ctx.line_to(xx + 50*s, y - h*0.25)
        ctx.line_to(x + 250*s, y); ctx.close_path(); ctx.set_source_rgba(*hexc('#d8f0fa'), 0.95*a); ctx.fill_preserve(); ctx.set_source_rgba(*INK, a); ctx.set_line_width(4); ctx.stroke()

def rings(ctx, x, y, t, n=3, s=1.0):
    for k in range(n):
        ph = (t*0.6 + k/n) % 1
        ell(ctx, x, y, (80 + 300*ph)*s, (20 + 60*ph)*s); ctx.set_source_rgba(1, 1, 1, 0.6*(1 - ph)); ctx.set_line_width(5); ctx.stroke()

def camera_prop(flash_t=None):
    def f(ctx, ex, ey, hh):
        rrect(ctx, ex - hh*0.35, ey - hh*0.45, hh*0.6, hh*0.38, 6); fill_ink(ctx, hexc('#2c2a2e'), 3)
        ell(ctx, ex - hh*0.05, ey - hh*0.26, hh*0.12, hh*0.12); fill_ink(ctx, hexc('#7fa6c0'), 3)
        stroke(ctx, [(ex + hh*0.2, ey - hh*0.45), (ex + hh*0.2, ey - hh*0.7)], 6, INK)
        ell(ctx, ex + hh*0.2, ey - hh*0.8, hh*0.14, hh*0.14); fill_ink(ctx, hexc('#e6e9ee'), 3)
        if flash_t is not None and 0 <= flash_t < 0.35:
            a = 1 - flash_t/0.35; r = hh*(0.4 + 1.2*flash_t/0.35)
            ctx.set_source_rgba(1, 1, 0.85, a); ell(ctx, ex + hh*0.2, ey - hh*0.8, r, r); ctx.fill()
            for k in range(8):
                an = k*TAU/8; stroke(ctx, [(ex + hh*0.2 + math.cos(an)*r, ey - hh*0.8 + math.sin(an)*r), (ex + hh*0.2 + math.cos(an)*r*1.5, ey - hh*0.8 + math.sin(an)*r*1.5)], 5, (1, 0.95, 0.6))
    return f

def ticket_prop(sc):
    def f(ctx, ex, ey, hh):
        if sc <= 0: return
        ctx.save(); ctx.translate(ex, ey - 10); ctx.rotate(-0.25); ctx.scale(sc, sc)
        rrect(ctx, -10, -70, 110, 64, 6); fill_ink(ctx, hexc('#f4d35e'), 4)
        ctx.set_source_rgba(0, 0, 0, 0.5); ctx.set_line_width(3)
        for k in range(3): ctx.move_to(10, -55 + k*16); ctx.line_to(80 - k*12, -55 + k*16)
        ctx.stroke(); ctx.restore()
    return f

def star(ctx, x, y, r, rot=0.0, col='#ffd23e'):
    poly(ctx, [(x + (r if k % 2 == 0 else r*0.45)*math.cos(rot + k*math.pi/5 - math.pi/2), y + (r if k % 2 == 0 else r*0.45)*math.sin(rot + k*math.pi/5 - math.pi/2)) for k in range(10)])
    fill_ink(ctx, hexc(col), 3)

def daysky(ctx): sky(ctx, DAYSKY[0], DAYSKY[1], -600, 1400)

# ---------------------------------------------------------------- interior of the car (cutaway)
def interior(ctx, t, sway=0.0, scroll=0.0):
    """wall, windows with the town scrolling past, floor. drawn in a rotated frame (sway)"""
    ctx.translate(540, -300); ctx.rotate(sway); ctx.translate(-540, 300)
    ctx.rectangle(-600, -600, 2300, 3200); ctx.set_source_rgb(*hexc('#efe2c6')); ctx.fill()
    ctx.rectangle(-600, 1100, 2300, 40); fill_ink(ctx, hexc('#c9a36b'), 4)
    for i in range(4):
        wx = -80 + i*330; wy = 520
        rrect(ctx, wx, wy, 250, 300, 20); ctx.set_source_rgb(*hexc('#b8d0ec')); ctx.fill()
        ctx.save(); rrect(ctx, wx, wy, 250, 300, 20); ctx.clip()
        off = (scroll + i*330) % 480
        for j in range(4):
            hx = wx - off + j*240 - 120
            ctx.rectangle(hx, wy + 170 - (j*37 % 60), 200, 300); fill_ink(ctx, hexc(['#c98a5a', '#e2c79a', '#b86b4b', '#d9b48a'][j % 4]), 3)
            for q in range(2): ctx.rectangle(hx + 30 + q*90, wy + 200 - (j*37 % 60), 40, 50); fill_ink(ctx, hexc('#3b4a63'), 2.5)
        ctx.restore()
        rrect(ctx, wx, wy, 250, 300, 20); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    # ceiling and straps
    ctx.rectangle(-600, -600, 2300, 950); fill_ink(ctx, hexc('#d9c9a6'), 5)
    for i in range(7):
        sx = -40 + i*190; sw = 10*math.sin(t*2.5 + i)
        stroke(ctx, [(sx, 350), (sx + sw*0.5, 430)], 6, hexc('#6b4a33'))
        ell(ctx, sx + sw*0.6, 452, 20, 22); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    # floor
    ctx.rectangle(-600, 1500, 2300, 1500); fill_ink(ctx, hexc('#8a5a36'), 5)
    ctx.set_source_rgba(0, 0, 0, 0.15); ctx.set_line_width(4)
    for i in range(-10, 30): ctx.move_to(i*90, 1500); ctx.line_to(i*90 - 200, 2200); ctx.stroke()

def bench(ctx, x, y, w=260):
    rrect(ctx, x - w/2, y - 150, w, 150, 14); fill_ink(ctx, hexc('#7a4a2c'), 5)
    rrect(ctx, x - w/2 - 10, y - 170, w + 20, 34, 10); fill_ink(ctx, hexc('#8f5c36'), 4)

BOSS = dict(coat='#9e2b2b', hat='topm')
REP = [('#5b6b7a', 'bowler'), ('#6b5a3e', 'cap'), ('#41506b', 'bowler')]

# ---------------------------------------------------------------- shots
def s_hook(ctx, t, lt):
    tj = lt_of(0, "jumped", 0.0) - 0.15
    cam = (1.04 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: (daysky(ctx), cloud(ctx, 120, 260, 1.1), cloud(ctx, 760, 180, 0.9)))
    layer(ctx, cam, 0.35, lambda: hills(ctx, 1000))
    layer(ctx, cam, 0.6, lambda: town(ctx, 1240))
    def mid():
        bank_wall(ctx, 1340, 90)
        river(ctx, 1340, t)
        support(ctx, 0, 520, 1700); support(ctx, 1100, 520, 1700)
        truss(ctx, -800, 1900, 520)
        cx = lerp(820, 540, sstep(lt/tj)) if tj > 0 else 540
        u = lt - tj
        sw = 0.05*math.sin(lt*5) + (0.10*math.exp(-u*2)*math.sin(u*9) if u > 0 else 0)
        car_side(ctx, cx, 520, sw, 0.95, heads=[(0, '#5b6b7a', 'bowler', 'scared' if u > 0 else 'neutral'), (4, REP[1][0], 'cap', 'scared' if u > 0 else 'smile')],
                 elephant_win=(2, 'scared' if lt > tj - 0.8 else 'smile', 0.0) if u < 0 else None, hole=1.0 if u > 0 else 0.0)
        if u > 0:
            fall = clamp(u/0.7)
            ey = lerp(860, 1420, fall**2); ex = cx + 150*fall
            elephant(ctx, ex, ey, 0.55, 1, 'scared', 1.0, rot=0.5*fall) if u < 0.7 else None
            debris(ctx, cx, 760, u, 10, 4, 0.7)
            splash(ctx, cx + 150, 1420, (u - 0.7)/1.0, 0.8)
            if u >= 0.7: rings(ctx, cx + 150, 1440, t, 3, 0.7)
    layer(ctx, cam, 1.0, mid)

def s_setting(ctx, t, lt):
    k = sstep(lt/5.0)
    cam = (lerp(1.28, 1.02, k), lerp(160, 0, k), lerp(-150, 0, k))
    layer(ctx, cam, 0.2, lambda: (daysky(ctx), cloud(ctx, 60, 320, 1.2), cloud(ctx, 700, 200, 1.0)))
    layer(ctx, cam, 0.35, lambda: hills(ctx, 1050))
    layer(ctx, cam, 0.6, lambda: town(ctx, 1280))
    def mid():
        bank_wall(ctx, 1380, 90)
        river(ctx, 1380, t)
        for sx in (-300, 540, 1380): support(ctx, sx, 560, 1760)
        truss(ctx, -900, 2000, 560)
        car_side(ctx, lerp(380, 720, lt/5.5), 560, 0.03*math.sin(lt*2.2), 0.8,
                 heads=[(1, '#7a4a6b', 'bonnet', 'smile'), (3, '#3d6b52', 'cap', 'neutral')])
        # front bank with a lamp post
        ctx.rectangle(-2000, 1760, 6000, 2000); fill_ink(ctx, hexc('#b3ab9d'), 5)
        ctx.rectangle(-2000, 1760, 6000, 26); fill_ink(ctx, hexc('#7c7468'), 3)
    layer(ctx, cam, 1.0, mid)

def s_circus(ctx, t, lt):
    tt = lt_of(2, "ticket")
    gy = 1500
    cam = (1.06 + lt*0.03, 0, 80)
    layer(ctx, cam, 0.2, lambda: (daysky(ctx), cloud(ctx, 700, 250, 1.0)))
    def tent():
        hills(ctx, 1200)
        tx, ty = 560, 1260
        for k in range(8):
            x0 = tx - 360 + k*90
            poly(ctx, [(tx, ty - 520), (x0, ty - 200), (x0 + 90, ty - 200)]); fill_ink(ctx, hexc('#d63c3c' if k % 2 == 0 else '#f6efe2'), 4)
            ctx.rectangle(x0, ty - 200, 90, 200); fill_ink(ctx, hexc('#d63c3c' if k % 2 else '#f6efe2'), 4)
        stroke(ctx, [(tx, ty - 520), (tx, ty - 600)], 8, INK)
        poly(ctx, [(tx, ty - 600), (tx + 70, ty - 580), (tx, ty - 560)]); fill_ink(ctx, hexc('#f4d35e'), 4)
        ctx.rectangle(-2000, ty, 6000, 3000); ctx.set_source_rgb(*hexc('#8d8478')); ctx.fill()
    layer(ctx, cam, 0.5, tent)
    def mid():
        street(ctx, gy - 120)
        sc = back((lt - tt)/0.35) if lt > tt else 0
        person(ctx, 250, gy + 230, 600, BOSS['coat'], BOSS['hat'], 'smile', arms=(0.1, -2.3 if lt > tt else -0.3), prop=ticket_prop(sc), look=1)
        elephant(ctx, 700, gy + 240, 1.05, -1, 'smile', 0.5 + 0.4*math.sin(lt*3), ear=0.5*math.sin(lt*4))
    layer(ctx, cam, 1.0, mid)

def interior_people(ctx, t, lt, tface='neutral', flashes=(), squeeze=0.0):
    person(ctx, 170, 1600, 500, BOSS['coat'], BOSS['hat'], 'smile', arms=(0.1, -0.3), look=1)
    elephant(ctx, 470, 1610, 0.95, 1, tface, 0.15 + 0.1*math.sin(lt*2), sy=1 - 0.04*squeeze*math.sin(lt*9), ear=0.3*math.sin(lt*3))
    for i, (x, (coat, hat)) in enumerate(zip((745, 905), REP[:2])):
        ft = None
        for fa, who in flashes:
            if who == i and lt >= fa: ft = lt - fa
        person(ctx, x, 1600, 400, coat, hat, 'smile' if ft is None else 'neutral', arms=(0.1, -2.0), prop=camera_prop(ft), look=-1)

def s_board(ctx, t, lt):
    cam = (1.0 + lt*0.012, 0, 0)
    def mid():
        interior(ctx, t, 0.0, 0.0)
        interior_people(ctx, t, lt, 'smile', squeeze=1.0)
    layer(ctx, cam, 1.0, mid)

def s_sway(ctx, t, lt):
    f1 = lt_of(4, "flashbulbs"); f2 = lt_of(4, "popped"); ts_ = lt_of(4, "sway")
    sw = 0.05*math.sin((lt - ts_ + 0.6)*3.2)*clamp((lt - ts_ + 0.6)/0.8) if lt > ts_ - 0.6 else 0
    cam = (1.0 + lt*0.015, 0, 0)
    def mid():
        ctx.save()
        interior(ctx, t, sw, max(0, lt - ts_ + 0.6)*220)
        ctx.restore()
        ctx.save(); ctx.translate(540, -300); ctx.rotate(sw); ctx.translate(-540, 300)
        interior_people(ctx, t, lt, 'scared' if lt > f1 else 'neutral', flashes=((f1, 0), (f2, 1), (f2 + 0.5, 0)))
        ctx.restore()
    layer(ctx, cam, 1.0, mid)

def s_charge(ctx, t, lt):
    tr = lt_of(5, "trumpeted"); tc = lt_of(5, "charged")
    cam = (1.02 + lt*0.02, 0, 0)
    def mid():
        sw = 0.04*math.sin(lt*3.5)
        ctx.save(); interior(ctx, t, sw, lt*200); ctx.restore()
        ctx.save(); ctx.translate(540, -300); ctx.rotate(sw); ctx.translate(-540, 300)
        u = clamp((lt - tc)/1.2)
        x = lerp(420, 650, sstep(u))
        trunk = clamp((lt - tr + 0.2)/0.3)
        elephant(ctx, x, 1610, 1.0, 1, 'angry', trunk, walk=lt*12 if u > 0 else None, ear=0.8*math.sin(lt*10) if lt > tr else 0)
        trumpet_lines(ctx, x + 245, 1610 - 330, (lt - tr)/0.9)
        ctx.restore()
    layer(ctx, cam, 1.0, mid)

def s_duck(ctx, t, lt):
    cam = (1.0 + lt*0.02, 0, 0)
    def mid():
        sw = 0.04*math.sin(lt*4)
        ctx.save(); interior(ctx, t, sw, lt*200); ctx.restore()
        ctx.save(); ctx.translate(540, -300); ctx.rotate(sw); ctx.translate(-540, 300)
        coats = [('#7a4a6b', 'bonnet'), ('#3d6b52', 'cap'), ('#5c7fa3', 'bowler')]
        for i, (x, (coat, hat)) in enumerate(zip((250, 540, 830), coats)):
            dv = sstep((lt - 0.15 - i*0.12)/0.4)
            person(ctx, x, 1600 + 230*dv, 480, coat, hat, 'scared', arms=(-2.5, 2.5), lean=(0.12, 0.0, -0.12)[i]*dv)
            bench(ctx, x, 1660, 270)
        ctx.restore()
    layer(ctx, cam, 1.0, mid)

def s_burst(ctx, t, lt):
    tb = lt_of(7, "through") - 0.1
    u = lt - tb
    cam = (1.12 + lt*0.04, 0, 0)
    layer(ctx, cam, 0.2, lambda: (daysky(ctx), cloud(ctx, 100, 1100, 1.2), cloud(ctx, 800, 1300, 0.9)))
    layer(ctx, cam, 0.6, lambda: town(ctx, 1600))
    def mid():
        truss(ctx, -800, 1900, 560)
        sw = 0.035*math.sin(lt*6) if u < 0 else 0.14*math.exp(-u*1.5)*math.sin(u*7 + 0.6)
        bulge = clamp(-u/0.5) if u < 0 else 0
        car_side(ctx, 540, 560, sw, 1.0, heads=[(0, '#5b6b7a', 'bowler', 'shock' if u > 0 else 'scared'), (4, '#6b5a3e', 'cap', 'shock' if u > 0 else 'scared')],
                 hole=clamp(u/0.12) if u > 0 else 0.0)
        if u < 0:   # wall bulging: shake marks
            for k in range(4):
                stroke(ctx, [(380 + k*110, 820 + 10*math.sin(lt*30 + k)), (400 + k*110, 840)], 7, INK)
        else:
            fu = clamp(u/1.1)
            ex = 540 + 220*fu; ey = 840 + 1200*fu*fu - 200*fu
            elephant(ctx, ex, ey, 0.85, 1, 'shock', 1.0, rot=0.5*fu)
            debris(ctx, 560, 820, u, 14, 7, 1.0)
    layer(ctx, cam, 1.0, mid)

def s_fall(ctx, t, lt):
    tw = lt_of(8, "Wupper") + 0.1
    k = sstep(lt/tw)
    cam = (1.04 + lt*0.02, 0, lerp(-800, 250, k))
    layer(ctx, cam, 0.2, lambda: (sky(ctx, DAYSKY[0], DAYSKY[1], -1400, 1500), cloud(ctx, 100, -300, 1.1), cloud(ctx, 780, 200, 0.9)))
    layer(ctx, cam, 0.6, lambda: town(ctx, 1500))
    def mid():
        truss(ctx, -800, 1900, -560)
        car_side(ctx, 470, -560, 0.08*math.sin(lt*5), 1.0, hole=1.0)
        bank_wall(ctx, 1620, 90)
        river(ctx, 1620, t)
        u = lt/tw
        if u < 1:
            ey = lerp(-180, 1650, u**1.6); elephant(ctx, 600 + 60*u, ey, 0.85, 1, 'shock', 1.0, rot=0.5 + 0.6*u, ear=math.sin(lt*14))
            for j in range(4):
                stroke(ctx, [(480 + j*80, ey - 380 - 40*j), (480 + j*80, ey - 560 - 40*j)], 7, (1, 1, 1))
        else:
            splash(ctx, 640, 1640, (lt - tw)/1.3, 1.3)
            rings(ctx, 640, 1680, t, 3, 1.0)
    layer(ctx, cam, 1.0, mid)

def s_photo(ctx, t, lt):
    f0 = 0.4; f1 = lt_of(9, "Just")
    cam = (1.06 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: (daysky(ctx), cloud(ctx, 760, 300, 1.0)))
    layer(ctx, cam, 0.6, lambda: town(ctx, 1240))
    def mid():
        bank_wall(ctx, 1340, 90)
        river(ctx, 1340, t)
        truss(ctx, -800, 1900, 300)
        ctx.save(); ctx.translate(540, 300)
        car_side(ctx, 0, 0, 0.0, 1.05, hole=1.0, heads=[(0, REP[0][0], 'bowler', 'smile' if lt < f1 else 'shock'), (1, REP[1][0], 'cap', 'smile' if lt < f1 else 'shock'), (3, REP[2][0], 'bowler', 'smile' if lt < f1 else 'shock'), (4, '#7a4a6b', 'cap', 'smile' if lt < f1 else 'shock')])
        ctx.restore()
        # flashes from the reporters at the windows
        for i in (0, 1, 3, 4):
            wx = 540 + 1.05*(-230 + 115*i); wy = 300 + 1.05*(HANG + 40 + 96)
            ft = (lt - f0 - i*0.27) % 1.3 if lt > f0 else None
            rrect(ctx, wx - 30, wy - 10, 60, 40, 6); fill_ink(ctx, hexc('#2c2a2e'), 3)
            ell(ctx, wx, wy + 10, 12, 12); fill_ink(ctx, hexc('#7fa6c0'), 3)
            if ft is not None and ft < 0.35:
                a = 1 - ft/0.35; r = 30 + 80*ft/0.35
                ctx.set_source_rgba(1, 1, 0.85, a); ell(ctx, wx, wy + 40, r, r); ctx.fill()
        # Tuffi below, in the river
        elephant(ctx, 560, 1520, 0.9, -1, 'scared' if lt < f1 else 'neutral', 0.9, wet=0.8, look=1)
        ctx.rectangle(-2000, 1440, 6000, 400); ctx.set_source_rgba(*hexc(WATER[1]), 0.85); ctx.fill()
        rings(ctx, 560, 1450, t, 3, 0.9)
    layer(ctx, cam, 1.0, mid)

def s_lucky(ctx, t, lt):
    cam = (1.1 + lt*0.035, 0, 60)
    layer(ctx, cam, 0.2, lambda: (daysky(ctx), cloud(ctx, 160, 280, 1.1), cloud(ctx, 760, 200, 0.9)))
    layer(ctx, cam, 0.6, lambda: town(ctx, 1150))
    def mid():
        bank_wall(ctx, 1250, 90)
        river(ctx, 1250, t)
        trk = 0.9 + 0.1*math.sin(lt*2)
        elephant(ctx, 540, 1640, 1.25, 1, 'happy', trk, plaster=True, wet=0.9, ear=0.4*math.sin(lt*3))
        ctx.rectangle(-2000, 1540, 6000, 600); ctx.set_source_rgba(*hexc(WATER[1]), 0.8); ctx.fill()
        rings(ctx, 540, 1550, t, 3, 1.1)
        # water spout from the trunk
        tx, ty = 540 + lerp(205, 245, trk)*1.25, 1640 + lerp(-40, -330, trk)*1.25
        for k in range(10):
            ph = (lt*1.2 + k/10) % 1
            ell(ctx, tx - ph*380, ty - 40 - 260*math.sin(ph*math.pi) + 120*ph, 10, 14); ctx.set_source_rgba(*hexc('#bfe8f6'), 0.9); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_unlucky(ctx, t, lt):
    cam = (1.0 + lt*0.02, 0, 0)
    def mid():
        ctx.save(); interior(ctx, t, 0.05, 0); ctx.restore()
        ctx.save(); ctx.translate(540, -300); ctx.rotate(0.05); ctx.translate(-540, 300)
        coats = [('#7a4a6b', 'bonnet'), ('#3d6b52', 'cap'), ('#5c7fa3', 'bowler')]
        for i, (x, (coat, hat)) in enumerate(zip((265, 540, 815), coats)):
            bench(ctx, x, 1660, 250)
            person(ctx, x, 1640, 480, coat, hat, 'strain', arms=(-0.1, 0.1), lean=0.06*math.sin(lt*2 + i))
            hh = 480/3.5; hy = 1640 - 1.45*hh - 1.05*hh - 0.48*hh
            for k in range(3):
                a = lt*4 + k*TAU/3 + i
                star(ctx, x + math.cos(a)*hh*0.75, hy - hh*0.75 + math.sin(a)*hh*0.18, 22, lt*3)
            if i == 1:
                ctx.save(); ctx.translate(x + hh*0.25, hy + hh*0.05); ctx.rotate(-0.6)
                rrect(ctx, -26, -9, 52, 18, 7); fill_ink(ctx, hexc('#f0c79a'), 3); ctx.restore()
        ctx.restore()
    layer(ctx, cam, 1.0, mid)

def lamp(ctx, x, y, L, ang):
    ex = x + math.sin(ang)*L; ey = y + math.cos(ang)*L
    n = 12
    for k in range(n):
        px = lerp(x, ex, (k + 0.5)/n); py = lerp(y, ey, (k + 0.5)/n)
        ell(ctx, px, py, 9, 15, -ang); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.save(); ctx.translate(ex, ey); ctx.rotate(-ang)
    poly(ctx, [(-40, 0), (40, 0), (130, 140), (-130, 140)]); fill_ink(ctx, hexc('#2f8f6f'), 6)
    ell(ctx, 0, 150, 40, 30); fill_ink(ctx, hexc('#fff1b0'), 4)
    ctx.restore()

def s_lamp(ctx, t, lt):
    tp = lt_of(12, "Push") + 0.3
    cam = (1.04 + lt*0.01, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#e8d7b4')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        ctx.set_source_rgba(*hexc('#c7b28a'), 0.6)
        for i in range(-10, 30): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()
        ctx.rectangle(-1000, -1000, 3000, 1250); fill_ink(ctx, hexc('#f6f0e2'), 5)
        ctx.rectangle(-1000, 1400, 3000, 1400); fill_ink(ctx, hexc('#8a5a36'))
        u = lt - tp
        ang = 0.0 if u < 0 else -0.3*math.exp(-u*0.35)*math.sin(u*2.6)
        lamp(ctx, 450, 120, 620, ang)
        reach = clamp((lt - tp + 0.5)/0.5) * (1 - clamp((u - 0.15)/0.4))
        person(ctx, 860, 1420, 700, '#41506b', 'cap', 'smile', arms=(-0.2 - 1.25*reach, -0.1), look=-1)
    layer(ctx, cam, 1.0, mid)

def s_stomp(ctx, t, lt):
    cam = (1.05 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: (daysky(ctx), cloud(ctx, 120, 1300, 1.0), cloud(ctx, 760, 1500, 0.9)))
    layer(ctx, cam, 0.6, lambda: town(ctx, 1700))
    def mid():
        truss(ctx, -800, 1900, 640)
        ph = lt*1.9
        ex = 175*math.sin(ph)           # elephant position along the car
        sw = 0.16*math.sin(ph - 0.7)    # car swings after her
        dirn = 1 if math.cos(ph) > 0 else -1
        def inside(c, x0, y0):
            elephant(c, ex, y0 + CAR_H - 30, 0.5, dirn, 'scared', 0.3, walk=lt*12)
        car_side(ctx, 540, 640, sw, 1.2, cut=True, inside=inside)
        # swing arc guide
        ctx.set_source_rgba(1, 1, 1, 0.55); ctx.set_line_width(8); ctx.set_dash([18, 18])
        ctx.arc(540, 640, 600, math.pi/2 - 0.3, math.pi/2 + 0.3); ctx.stroke(); ctx.set_dash([])
    layer(ctx, cam, 1.0, mid)

def s_rescue(ctx, t, lt):
    cam = (1.03 + lt*0.01, 0, 0)
    layer(ctx, cam, 0.2, lambda: (daysky(ctx), cloud(ctx, 700, 260, 1.0)))
    layer(ctx, cam, 0.6, lambda: town(ctx, 1000))
    def mid():
        # sloping bank on the left, river on the right
        ctx.rectangle(-2000, 1100, 6000, 3000); fill_ink(ctx, hexc('#9b8e7c'), 5)
        river(ctx, 1300, t, x0=380)
        poly(ctx, [(-2000, 1300), (380, 1300), (520, 1900), (520, 4000), (-2000, 4000)]); fill_ink(ctx, hexc('#7fae55'), 5)
        u = sstep(lt/2.8)
        ex = lerp(820, 690, u); gy = lerp(1720, 1640, u)
        elephant(ctx, ex, gy, 1.0, -1, 'smile', 0.3, walk=lt*7, wet=0.8)
        ctx.rectangle(380 + 140*(lerp(1720, 1640, u) - 1300)/600 + 60, 1600, 2000, 600); ctx.set_source_rgba(*hexc(WATER[1]), 0.75); ctx.fill()
        bx, by = 270, 1500
        person(ctx, bx, by, 560, BOSS['coat'], BOSS['hat'], 'smile', arms=(0.1, -1.35), look=1, lean=-0.08)
        hh = 560/3.5
        hand = (bx + 175, by - 1.45*hh - 1.05*hh + 0.18*hh - 20)
        tip = (ex - 245, gy - 120)
        ctx.move_to(*hand); ctx.curve_to(hand[0] + 80, hand[1] + 120, tip[0] - 80, tip[1] + 80, *tip)
        ctx.set_source_rgb(*hexc('#a0703e')); ctx.set_line_width(9); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_fine(ctx, t, lt):
    tf = lt_of(15, "fined"); to = lt_of(15, "official")
    cam = (1.0 + lt*0.012, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#d9e2d0')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        ctx.set_source_rgba(*hexc('#b9c6ad'), 0.7)
        for i in range(-10, 30): ctx.rectangle(i*110, -2000, 50, 6000); ctx.fill()
        ctx.rectangle(-1000, 1500, 3000, 1200); fill_ink(ctx, hexc('#8a5a36'))
        # judge behind the desk
        def gavel(c, ex, ey, hh):
            up = 0.0
            for k in (tf, to):
                if 0 <= lt - k < 0.3: up = 1 - (lt - k)/0.3
            c.save(); c.translate(ex, ey); c.rotate(-0.5 - 1.0*(1 - up) + 1.0)
            stroke(c, [(0, 0), (0, -110)], 10, hexc('#6b4a33'), 2)
            rrect(c, -40, -150, 80, 44, 8); fill_ink(c, hexc('#8a5a36'), 4)
            c.restore()
        person(ctx, 540, 1500, 640, '#2c2a2e', 'glasses', 'stern', arms=(0.1, -1.0), prop=gavel)
        rrect(ctx, 240, 1250, 600, 420, 12); fill_ink(ctx, hexc('#7a4a2c'), 6)
        rrect(ctx, 220, 1230, 640, 50, 10); fill_ink(ctx, hexc('#8f5c36'), 5)
        # coins dropped on the desk
        nc = int(clamp((lt - tf)/0.8)*6) if lt > tf else 0
        for k in range(nc): ell(ctx, 330 + k*26, 1218 - (k % 2)*8, 22, 10); fill_ink(ctx, hexc('#f2c230'), 3)
        person(ctx, 190, 1800, 560, BOSS['coat'], BOSS['hat'], 'strain' if lt > tf else 'neutral', look=1)
        if lt > to - 0.3:
            k = back((lt - to + 0.3)/0.5)
            person(ctx, lerp(1250, 860, k), 1800, 540, '#2f4f7a', 'cap', 'strain', look=-1)
    layer(ctx, cam, 1.0, mid)

def bottle(ctx, x, y, s=1.0, carton=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if carton:
        poly(ctx, [(-90, 0), (90, 0), (90, -300), (0, -360), (-90, -300)]); fill_ink(ctx, hexc('#f7f4ec'), 6)
        poly(ctx, [(-90, -300), (0, -360), (90, -300)]); fill_ink(ctx, hexc('#3f86d6'), 5)
        rrect(ctx, -70, -250, 140, 170, 16); fill_ink(ctx, hexc('#cfe6f7'), 4)
        elephant(ctx, -8, -105, 0.33, 1, 'happy', 0.8)
        ctx.rectangle(-90, -60, 180, 30); ctx.set_source_rgb(*hexc('#3f86d6')); ctx.fill()
    else:
        ctx.move_to(-55, 0); ctx.line_to(-55, -170); ctx.curve_to(-55, -220, -28, -230, -28, -260); ctx.line_to(-28, -300)
        ctx.line_to(28, -300); ctx.line_to(28, -260); ctx.curve_to(28, -230, 55, -220, 55, -170); ctx.line_to(55, 0); ctx.close_path()
        fill_ink(ctx, hexc('#fbfbf7'), 5)
        ctx.rectangle(-30, -315, 60, 20); fill_ink(ctx, hexc('#c9362c'), 3)
        ell(ctx, 0, -100, 46, 46); fill_ink(ctx, hexc('#f4d35e'), 3)
        elephant(ctx, -6, -72, 0.16, 1, 'happy', 0.8)
    ctx.restore()

def s_star(ctx, t, lt):
    td = lt_of(16, "dairy") - 0.1
    cam = (1.02 + lt*0.015, 0, 0)
    if lt < td:
        layer(ctx, cam, 0.2, lambda: (daysky(ctx), cloud(ctx, 120, 300, 1.0)))
        layer(ctx, cam, 0.6, lambda: town(ctx, 1250))
        def mid():
            street(ctx, 1380)
            elephant(ctx, 520, 1700, 1.0, 1, 'happy', 0.7 + 0.3*math.sin(lt*3), ear=0.5*math.sin(lt*4))
            for i, (x, coat, hat) in enumerate(((190, '#5c7fa3', 'cap'), (890, '#c9665a', 'bonnet'))):
                person(ctx, x, 1800, 440, coat, hat, 'smile', arms=(-2.4 + 0.3*math.sin(lt*10 + i), 2.4 - 0.3*math.sin(lt*10 + i)))
            for k in range(5):
                star(ctx, 300 + k*120, 1020 + 60*math.sin(lt*3 + k), 22 + 6*math.sin(lt*5 + k), lt*2 + k)
        layer(ctx, cam, 1.0, mid)
    else:
        u = lt - td
        def mid():
            ctx.set_source_rgb(*hexc('#e8d7b4')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
            ctx.set_source_rgba(*hexc('#c7b28a'), 0.6)
            for i in range(-10, 30): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()
            ctx.rectangle(-1000, 1350, 3000, 1200); fill_ink(ctx, hexc('#8a5a36'), 5)
            for k in range(5):
                bb = back((u - k*0.12)/0.4)
                if bb > 0: bottle(ctx, 180 + k*180, 1350, 1.2*bb)
        layer(ctx, (1.04 + u*0.03, 0, 0), 1.0, mid)

def s_today(ctx, t, lt):
    tj = lt_of(17, "jumbo") - 0.35
    cam = (1.03 + lt*0.02, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#e9eef2')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        # shop fridge shelves
        for sy_ in (900, 1500):
            ctx.rectangle(-1000, sy_, 3000, 30); fill_ink(ctx, hexc('#b8c2cc'), 4)
        for k in range(5):
            bottle(ctx, 150 + k*195, 900, 0.62, True)
        u = lt - tj
        gs = 0.0
        if u > 0:
            gs = back(u/0.3)*(1 - sstep((u - 0.6)/0.3))
        for k in range(5):
            if k == 2 and gs > 0.05: continue
            bottle(ctx, 150 + k*195, 1500, 0.62, True)
        if gs > 0.05:
            bottle(ctx, 540, 1500, lerp(0.62, 1.6, gs), True)
        if u > 1.1:
            pass
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_setting), (T[2]-0.1, s_circus), (T[3]-0.1, s_board), (T[4]-0.1, s_sway),
         (T[5]-0.1, s_charge), (T[6]-0.1, s_duck), (T[7]-0.1, s_burst), (T[8]-0.1, s_fall), (T[9]-0.1, s_photo),
         (T[10]-0.1, s_lucky), (T[11]-0.1, s_unlucky), (T[12]-0.1, s_lamp), (T[13]-0.1, s_stomp),
         (T[14]-0.1, s_rescue), (T[15]-0.1, s_fine), (T[16]-0.1, s_star), (T[17]-0.1, s_today), (END, None)]

T_HOOK_SPLASH = lt_of(0, "jumped", 0.0) - 0.15 + 0.7
T_BURST = T[7] - 0.1 + lt_of(7, "through") - 0.1
T_SPLASH = T[8] - 0.1 + lt_of(8, "Wupper") + 0.1
KICKS += [(T_HOOK_SPLASH, 18), (T_BURST, 24), (T_SPLASH, 26), (char_t(15, "fined"), 10), (char_t(15, "official"), 8),
          (T[17] - 0.1 + lt_of(17, "jumbo") - 0.35 + 0.25, 10)]
RUMBLE = [(T_BURST, T_BURST + 0.8, 6)]
