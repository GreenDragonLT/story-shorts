# ---------------------------------------------------------------- story: The steamboat Arabia (Missouri River 1856, dug up 1988)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)
def lt_of(i, word): return char_t(i, word) - (T[i] - 0.1)

FLASH_AT = [T[1] - 0.05]
CREAM = '#efe6cf'; RED = '#a8473a'; DARK = '#2c2a2e'; WOOD = '#8a5a32'; WOOD2 = '#6d4527'
RIVER = '#8a7a52'; RIVER2 = '#5e5236'; MUD = '#7a5a3a'; MUD2 = '#5c4129'; SOIL = '#8b6440'
GRASS = '#7f9a4a'; CORN = '#6f9a3a'; CORN2 = '#c9b04a'; LEAF = '#5e8a3a'

def sky_day(ctx): sky(ctx, '#3e7fd2', '#b8d0ec', -900, 1500)
def sky_gold(ctx): sky(ctx, '#ffb86b', '#f6d9a8', -900, 1500)
def sky_dawn(ctx): sky(ctx, '#7a8fc8', '#f6c9a0', -900, 1400)

# ---------------------------------------------------------------- the hero: side-wheel steamboat
def paddle_box(ctx, cx, cy, R, spin=0.0):
    ctx.arc(cx, cy, R, math.pi, 2*math.pi); ctx.close_path(); fill_ink(ctx, hexc(CREAM), 5)
    ctx.set_source_rgba(*hexc(RED), 0.85); ctx.set_line_width(5)
    for k in range(9):
        a = math.pi + (k + 0.5)*math.pi/9
        ctx.move_to(cx + math.cos(a)*R*0.3, cy + math.sin(a)*R*0.3); ctx.line_to(cx + math.cos(a)*R*0.9, cy + math.sin(a)*R*0.9); ctx.stroke()
    ctx.arc(cx, cy, R*0.3, math.pi, 2*math.pi); ctx.close_path(); fill_ink(ctx, hexc(RED), 4)
    # paddles poking out below the box
    ctx.set_source_rgb(*INK); ctx.set_line_width(10)
    for k in range(6):
        a = spin + k*math.pi/3
        if False:
            ctx.move_to(cx + math.cos(a)*R*0.55, cy + math.sin(a)*R*0.55); ctx.line_to(cx + math.cos(a)*R*0.95, cy + math.sin(a)*R*0.95); ctx.stroke()

def stack(ctx, x, top, bot, w=34):
    ctx.rectangle(x - w/2, top, w, bot - top); fill_ink(ctx, hexc(DARK), 4.5)
    # crown
    ctx.move_to(x - w*0.9, top)
    for k in range(7): ctx.line_to(x - w*0.9 + k*w*1.8/6, top - (18 if k % 2 == 0 else 6))
    ctx.line_to(x + w*0.9, top); ctx.close_path(); fill_ink(ctx, hexc(DARK), 3.5)

def smoke(ctx, x, y, t, a=1.0, drift=-1, seed=0):
    rnd = random.Random(seed)
    for k in range(7):
        ph = (t*0.45 + k/7) % 1
        px = x + drift*ph*260 + 20*math.sin(k*2.1 + t); py = y - ph*300
        rr = 22 + ph*60
        g = cairo.RadialGradient(px, py, 0, px, py, rr)
        g.add_color_stop_rgba(0, 0.42, 0.4, 0.42, 0.55*a*(1 - ph)); g.add_color_stop_rgba(1, 0.42, 0.4, 0.42, 0)
        ctx.set_source(g); ctx.arc(px, py, rr, 0, 6.3); ctx.fill()

def steamboat(ctx, x, wl, s=1.0, tilt=0.0, t=0.0, spin=0.0, smoke_a=1.0, hole=0.0, faces=True):
    """Side view, bow to the right, origin at mid-ship on the waterline. About 800*s long."""
    ctx.save(); ctx.translate(x, wl); ctx.rotate(tilt); ctx.scale(s, s)
    # stacks behind everything
    for sx in (150, 205):
        stack(ctx, sx, -500, -150)
    # hull
    ctx.move_to(-390, -30); ctx.line_to(330, -30); ctx.curve_to(380, -32, 410, -45, 425, -70)
    ctx.curve_to(415, 0, 380, 40, 320, 45); ctx.line_to(-360, 45); ctx.curve_to(-390, 40, -395, 10, -390, -30); ctx.close_path()
    fill_ink(ctx, hexc(CREAM), 5)
    ctx.rectangle(-388, -18, 790, 12); ctx.set_source_rgb(*hexc(RED)); ctx.fill()
    ctx.set_source_rgba(0.15, 0.12, 0.3, 0.2); ctx.rectangle(-388, 15, 790, 30); ctx.fill()
    if hole > 0:
        ctx.save(); ctx.translate(260, 30)
        ctx.move_to(-40*hole, 15); ctx.line_to(-25*hole, -18*hole); ctx.line_to(-5*hole, -6*hole); ctx.line_to(12*hole, -24*hole)
        ctx.line_to(35*hole, -4*hole); ctx.line_to(42*hole, 15); ctx.close_path(); fill_ink(ctx, hexc('#1c1612'), 3.5)
        ctx.restore()
    # main deck: posts and cargo
    ctx.rectangle(-380, -140, 760, 10); fill_ink(ctx, hexc(CREAM), 4)
    rnd = random.Random(5)
    for k in range(9):
        cx_ = -350 + k*80
        if -150 < cx_ < 130: continue
        h = rnd.choice((40, 55, 70))
        ctx.rectangle(cx_ - 4, -30 - h, 58, h); fill_ink(ctx, hexc(rnd.choice(('#b98a52', '#a3764a', '#c9a066'))), 3)
    ctx.set_source_rgb(*INK); ctx.set_line_width(6)
    for k in range(11):
        px = -370 + k*74; ctx.move_to(px, -30); ctx.line_to(px, -132); ctx.stroke()
    # boiler deck cabin
    ctx.rectangle(-350, -230, 640, 90); fill_ink(ctx, hexc(CREAM), 5)
    for k in range(12):
        wx = -330 + k*50
        if -150 < wx < 120: continue
        ctx.rectangle(wx, -212, 26, 40); fill_ink(ctx, hexc('#3b4a63'), 3)
    ctx.rectangle(-360, -240, 670, 12); fill_ink(ctx, hexc(CREAM), 3.5)
    ctx.set_source_rgb(*INK); ctx.set_line_width(3)
    for k in range(34): ctx.move_to(-355 + k*20, -240); ctx.line_to(-355 + k*20, -262); ctx.stroke()
    ctx.move_to(-360, -262); ctx.line_to(310, -262); ctx.stroke()
    # texas deck + pilot house
    ctx.rectangle(-170, -300, 260, 60); fill_ink(ctx, hexc(CREAM), 4.5)
    for k in range(4): ctx.rectangle(-150 + k*60, -288, 24, 30); fill_ink(ctx, hexc('#3b4a63'), 3)
    ctx.rectangle(-60, -380, 110, 80); fill_ink(ctx, hexc(CREAM), 4.5)
    ctx.rectangle(-48, -366, 86, 36); fill_ink(ctx, hexc('#3b4a63'), 3)
    ctx.move_to(-78, -380); ctx.line_to(-5, -410); ctx.line_to(68, -380); ctx.close_path(); fill_ink(ctx, hexc(RED), 4)
    # paddle box (side-wheeler)
    paddle_box(ctx, -20, -20, 190, spin)
    # flagstaff at the bow
    ctx.move_to(400, -60); ctx.line_to(400, -230); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(400, -230); ctx.line_to(470, -212 + 8*math.sin(t*6)); ctx.line_to(400, -195); ctx.close_path(); fill_ink(ctx, hexc(RED), 3)
    ctx.restore()
    if smoke_a > 0:
        # smoke from the stack tops in world space
        for k, sx in enumerate((150, 205)):
            c, sn = math.cos(tilt), math.sin(tilt)
            px = x + (sx*c - (-520)*sn)*s; py = wl + (sx*sn + (-520)*c)*s
            smoke(ctx, px, py, t + k*0.3, smoke_a, -1, k)

def river(ctx, wl, t, a=1.0, x0=-3000, x1=6000, bottom=4000):
    ctx.rectangle(x0, wl, x1 - x0, bottom)
    g = cairo.LinearGradient(0, wl, 0, wl + 900); g.add_color_stop_rgba(0, *hexc(RIVER), a); g.add_color_stop_rgba(1, *hexc(RIVER2), a)
    ctx.set_source(g); ctx.fill()
    ctx.move_to(x0, wl); ctx.line_to(x1, wl); ctx.set_source_rgba(*INK, a); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgba(1, 1, 0.9, 0.35*a); ctx.set_line_width(5); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(14):
        xx = ((k*197 - t*40) % 1700) - 300; yy = wl + 30 + (k*53 % 260)
        if x0 < xx < x1: ctx.move_to(xx, yy); ctx.line_to(xx + 70, yy); ctx.stroke()

def tree(ctx, x, gy, s=1.0, col='#4f7a3a'):
    ctx.rectangle(x - 10*s, gy - 90*s, 20*s, 90*s); fill_ink(ctx, hexc('#5a3a26'), 3)
    for dx, dy, r in ((-40, -110, 55), (35, -120, 60), (0, -170, 62)):
        ctx.arc(x + dx*s, gy + dy*s, r*s, 0, 6.3); fill_ink(ctx, hexc(col), 3.5)

def far_bank(ctx, wl, seed=2):
    ctx.rectangle(-3000, wl - 60, 9000, 70); fill_ink(ctx, hexc('#8fa35a'), 4)
    rnd = random.Random(seed)
    for k in range(22):
        tree(ctx, -500 + k*110 + rnd.uniform(-20, 20), wl - 40, rnd.uniform(0.6, 0.9), rnd.choice(('#4f7a3a', '#5f8a42', '#46703a')))

def snag(ctx, bx, by, tx, ty, w=34, branches=True):
    """dead tree stuck in the riverbed, from base (bx,by) to tip (tx,ty)"""
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for lw_, col in ((w + 10, INK), (w, hexc('#6b5a48'))):
        ctx.set_source_rgb(*col); ctx.set_line_width(lw_)
        ctx.move_to(bx, by); ctx.curve_to(lerp(bx, tx, 0.3) - 30, lerp(by, ty, 0.35), lerp(bx, tx, 0.7) + 20, lerp(by, ty, 0.7), tx, ty); ctx.stroke()
        if branches:
            for u, dx, dy in ((0.45, -90, -60), (0.62, 80, -70), (0.8, -60, -50)):
                px, py = lerp(bx, tx, u), lerp(by, ty, u)
                ctx.set_line_width(lw_*0.45); ctx.move_to(px, py); ctx.line_to(px + dx, py + dy); ctx.stroke()
    # roots
    ctx.set_source_rgb(*INK); ctx.set_line_width(10)
    for d in (-60, -25, 30, 65): ctx.move_to(bx, by); ctx.line_to(bx + d, by + 30); ctx.stroke()

def bubbles(ctx, x, y, t, n=10, spread=80, rise=400, seed=1, a=0.7):
    rnd = random.Random(seed)
    for k in range(n):
        ph = (t*0.9 + rnd.random()) % 1
        px = x + rnd.uniform(-spread, spread) + 10*math.sin(t*4 + k); py = y - ph*rise
        ctx.arc(px, py, 6 + rnd.random()*10, 0, 6.3); ctx.set_source_rgba(0.9, 0.95, 1, a*(1 - ph)); ctx.fill_preserve()
        ctx.set_source_rgba(*INK, 0.5*a*(1 - ph)); ctx.set_line_width(2); ctx.stroke()

# ---------------------------------------------------------------- cornfield
def corn(ctx, x, gy, h, sway=0.0, ear=True, col=CORN):
    tx = x + sway*h*0.08
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x, gy); ctx.curve_to(x, gy - h*0.5, tx, gy - h*0.7, tx, gy - h)
    ctx.set_source_rgb(*INK); ctx.set_line_width(h*0.05 + 4); ctx.stroke_preserve()
    ctx.set_source_rgb(*hexc(col)); ctx.set_line_width(h*0.05); ctx.stroke()
    for k, (u, sd) in enumerate(((0.3, -1), (0.45, 1), (0.6, -1), (0.75, 1))):
        px = lerp(x, tx, u); py = gy - h*u
        ctx.move_to(px, py); ctx.curve_to(px + sd*h*0.18, py - h*0.16, px + sd*h*0.3, py - h*0.06, px + sd*h*0.36 + sway*8, py + h*0.04)
        ctx.curve_to(px + sd*h*0.26, py - h*0.02, px + sd*h*0.14, py - h*0.07, px, py + h*0.03); ctx.close_path()
        fill_ink(ctx, hexc(LEAF if k % 2 else col), 3)
    # tassel
    ctx.set_source_rgb(*hexc(CORN2)); ctx.set_line_width(5)
    for d in (-0.5, 0, 0.5): ctx.move_to(tx, gy - h); ctx.line_to(tx + d*h*0.1, gy - h*1.1); ctx.stroke()
    if ear:
        px = lerp(x, tx, 0.5); py = gy - h*0.5
        ctx.save(); ctx.translate(px + 10, py); ctx.rotate(0.35); ctx.scale(1, 2.2)
        ctx.arc(0, 0, h*0.035, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#e6c55a'), 3)

def corn_row(ctx, gy, h, t, x0=-300, x1=1400, step=90, seed=3, skip=None):
    rnd = random.Random(seed)
    x = x0
    while x < x1:
        xx = x + rnd.uniform(-15, 15)
        if skip is None or not (skip[0] < xx < skip[1]):
            corn(ctx, xx, gy, h*rnd.uniform(0.9, 1.1), math.sin(t*1.3 + xx*0.01))
        x += step

def field(ctx, gy, col=SOIL):
    ctx.rectangle(-3000, gy, 9000, 4000)
    g = cairo.LinearGradient(0, gy, 0, gy + 900); g.add_color_stop_rgb(0, *hexc(col)); g.add_color_stop_rgb(1, *mixc(hexc(col), (0.1, 0.1, 0.25), 0.35))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()

def soil_layers(ctx, y0, y1, n=7, a=1.0):
    for k in range(n):
        ya = lerp(y0, y1, k/n); yb = lerp(y0, y1, (k + 1)/n)
        ctx.rectangle(-3000, ya, 9000, yb - ya + 1)
        ctx.set_source_rgba(*mixc(hexc(SOIL), hexc(MUD2), (k % 2)*0.5 + k/n*0.4), a); ctx.fill()
        ctx.move_to(-3000, yb)
        for i in range(0, 9001, 80): ctx.line_to(-3000 + i, yb + 8*math.sin(i*0.013 + k))
        ctx.set_source_rgba(0, 0, 0, 0.18*a); ctx.set_line_width(3); ctx.stroke()

# ---------------------------------------------------------------- props
def shovel(ctx, ex, ey, hh):
    ctx.move_to(ex - hh*0.1, ey - hh*0.9); ctx.line_to(ex + hh*0.1, ey + hh*0.7)
    ctx.set_source_rgb(*hexc(WOOD)); ctx.set_line_width(hh*0.08); ctx.stroke()
    ctx.save(); ctx.translate(ex + hh*0.12, ey + hh*0.85); ctx.rotate(-0.12)
    rrect(ctx, -hh*0.14, -hh*0.12, hh*0.28, hh*0.34, hh*0.08); fill_ink(ctx, hexc('#8c9098'), 3); ctx.restore()

def detector(ctx, ex, ey, hh):
    gx, gy_ = ex + hh*1.1, ey + hh*1.05
    ctx.move_to(ex, ey); ctx.line_to(gx, gy_); ctx.set_source_rgb(*INK); ctx.set_line_width(hh*0.07); ctx.stroke()
    ctx.save(); ctx.translate(gx, gy_); ctx.scale(1, 0.35); ctx.arc(0, 0, hh*0.3, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#d9a441'), 3)
    rrect(ctx, ex + hh*0.2, ey + hh*0.08, hh*0.3, hh*0.2, 5); fill_ink(ctx, hexc('#5c6068'), 2.5)

def brush(ctx, ex, ey, hh):
    ctx.save(); ctx.translate(ex, ey); ctx.rotate(-0.6)
    ctx.rectangle(-hh*0.05, -hh*0.35, hh*0.1, hh*0.35); fill_ink(ctx, hexc(WOOD), 2.5)
    ctx.rectangle(-hh*0.1, -hh*0.5, hh*0.2, hh*0.16); fill_ink(ctx, hexc('#e8d6a0'), 2.5)
    ctx.restore()

def pickle_prop(ctx, ex, ey, hh):
    ctx.save(); ctx.translate(ex, ey - hh*0.2); ctx.rotate(0.3); ctx.scale(1, 2.4)
    ctx.arc(0, 0, hh*0.09, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#6f9a3a'), 3)

def boot(ctx, x, y, s=1.0, col='#4a3226'):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-30, -120); ctx.line_to(25, -120); ctx.line_to(28, -30); ctx.line_to(80, -20); ctx.curve_to(95, -10, 95, 0, 85, 0)
    ctx.line_to(-35, 0); ctx.close_path(); fill_ink(ctx, hexc(col), 4)
    ctx.rectangle(-35, -8, 122, 10); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()

def dishes(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k in range(5):
        ctx.save(); ctx.translate(0, -k*16); ctx.scale(1, 0.28); ctx.arc(0, 0, 80, 0, 6.3); ctx.restore()
        fill_ink(ctx, hexc('#f4f4f0'), 3)
        ctx.save(); ctx.translate(0, -k*16); ctx.scale(1, 0.28); ctx.arc(0, 0, 60, 0, 6.3); ctx.restore()
        ctx.set_source_rgba(*hexc('#3d6bb0'), 0.6); ctx.set_line_width(3); ctx.stroke()
    ctx.restore()

def axe(ctx, x, y, s=1.0, ang=-0.3):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    rrect(ctx, -8, -150, 16, 180, 6); fill_ink(ctx, hexc(WOOD), 3.5)
    ctx.move_to(-10, -150); ctx.line_to(60, -175); ctx.curve_to(75, -140, 75, -110, 60, -90); ctx.line_to(-10, -110); ctx.close_path()
    fill_ink(ctx, hexc('#8c9098'), 4)
    ctx.restore()

def beads(ctx, x, y, s=1.0):
    cols = ['#c94f5f', '#3d6bb0', '#e6c55a', '#f4f4f0', '#3d8a5a']
    for k in range(18):
        a = k/18*2*math.pi
        ctx.arc(x + math.cos(a)*70*s, y + math.sin(a)*40*s, 12*s, 0, 6.3); fill_ink(ctx, hexc(cols[k % 5]), 2.5)

def jar(ctx, x, y, s=1.0, lid=0.0, pickles=True):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if pickles:
        rnd = random.Random(2)
        ctx.save(); rrect(ctx, -70, -190, 140, 190, 22); ctx.clip()
        ctx.rectangle(-70, -170, 140, 170); ctx.set_source_rgb(*hexc('#c9c27a')); ctx.fill()
        for k in range(7):
            ctx.save(); ctx.translate(-40 + (k % 3)*40 + rnd.uniform(-8, 8), -30 - (k//3)*55); ctx.rotate(rnd.uniform(-0.4, 0.4)); ctx.scale(1, 2.2)
            ctx.arc(0, 0, 17, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#6f9a3a'), 3)
        ctx.restore()
    rrect(ctx, -70, -190, 140, 190, 22)
    ctx.set_source_rgba(0.85, 0.95, 1, 0.22); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.55); ctx.set_line_width(8); ctx.move_to(-48, -160); ctx.line_to(-48, -40); ctx.stroke()
    ctx.save(); ctx.translate(95*lid, -120*math.sin(math.pi*lid) + 184*lid); ctx.rotate(0.8*math.sin(math.pi*lid))
    rrect(ctx, -60, -214, 120, 30, 6); fill_ink(ctx, hexc('#8c9098'), 4)
    ctx.restore()
    ctx.restore()

def crate(ctx, x, y, w=150, h=120, col='#b98a52'):
    ctx.rectangle(x - w/2, y - h, w, h); fill_ink(ctx, hexc(col), 4)
    ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(4)
    ctx.move_to(x - w/2, y - h); ctx.line_to(x + w/2, y); ctx.move_to(x - w/2, y - h/2); ctx.line_to(x + w/2, y - h/2); ctx.stroke()

def planks(ctx, col='#7a5230', dark=0.0):
    ctx.rectangle(-3000, -3000, 9000, 9000); ctx.set_source_rgb(*mixc(hexc(col), (0.05, 0.05, 0.15), dark)); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(4)
    for k in range(-20, 60): ctx.move_to(-3000, k*70); ctx.line_to(6000, k*70); ctx.stroke()
    for k in range(-10, 40):
        for j in range(-20, 60, 2):
            xx = k*260 + (130 if j % 4 == 0 else 0); ctx.move_to(xx, j*70); ctx.line_to(xx, j*70 + 140); ctx.stroke()

def mule(ctx, x, gy, s=1.0, ear=0.0, t=0.0):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    body = hexc('#8a7666')
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for lx in (-120, -80, 90, 130):
        ctx.move_to(lx, -170); ctx.line_to(lx, -8); ctx.set_source_rgb(*INK); ctx.set_line_width(30); ctx.stroke()
        ctx.move_to(lx, -170); ctx.line_to(lx, -8); ctx.set_source_rgb(*body); ctx.set_line_width(20); ctx.stroke()
        ctx.arc(lx, -6, 13, 0, 6.3); ctx.set_source_rgb(*INK); ctx.fill()
    # tail
    ctx.move_to(-170, -260); ctx.curve_to(-210, -230, -205, -180, -195, -140 + 4*math.sin(t*2)); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    # body
    ctx.save(); ctx.translate(0, -230); ctx.scale(1, 0.5); ctx.arc(0, 0, 185, 0, 6.3); ctx.restore(); fill_ink(ctx, body, 5)
    ctx.save(); ctx.translate(0, -200); ctx.scale(1, 0.25); ctx.arc(0, 0, 140, 0, 6.3); ctx.restore()
    ctx.set_source_rgba(1, 1, 1, 0.18); ctx.fill()
    # neck + head (head lowered, sad)
    ctx.move_to(120, -280); ctx.line_to(205, -370); ctx.line_to(250, -340); ctx.line_to(175, -220); ctx.close_path(); fill_ink(ctx, body, 5)
    ctx.save(); ctx.translate(255, -320); ctx.rotate(0.9 + 0.03*math.sin(t*1.5))
    rrect(ctx, -40, -30, 140, 70, 34); fill_ink(ctx, body, 5)
    ctx.arc(85, 10, 22, 0, 6.3); ctx.set_source_rgb(*hexc('#5e4c40')); ctx.fill()
    ctx.arc(10, -5, 7, 0, 6.3); ctx.set_source_rgb(*PLUM); ctx.fill()
    ctx.move_to(0, -18); ctx.line_to(22, -14); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()
    # long ears, drooping
    for k, d in enumerate((-14, 12)):
        ctx.save(); ctx.translate(228 + d, -362); ctx.rotate(-0.2 - 0.6*ear + k*0.25)
        ctx.save(); ctx.scale(0.35, 1); ctx.arc(0, -55, 55, 0, 6.3); ctx.restore(); fill_ink(ctx, body, 4)
        ctx.restore()
    ctx.restore()

def sawmill(ctx, x, gy, s=1.0, spin=0.0):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    ctx.rectangle(-180, -200, 360, 30); fill_ink(ctx, hexc(WOOD), 4)
    for lx in (-160, 140): ctx.rectangle(lx, -170, 22, 170); fill_ink(ctx, hexc(WOOD2), 4)
    ctx.arc(0, -260, 110, 0, 6.3); fill_ink(ctx, hexc('#a9aeb6'), 5)
    ctx.set_source_rgb(*INK)
    for k in range(24):
        a = spin + k*2*math.pi/24
        ctx.move_to(math.cos(a)*110, -260 + math.sin(a)*110); ctx.line_to(math.cos(a + 0.12)*128, -260 + math.sin(a + 0.12)*128)
        ctx.line_to(math.cos(a + 0.2)*110, -260 + math.sin(a + 0.2)*110); ctx.fill()
    ctx.arc(0, -260, 22, 0, 6.3); fill_ink(ctx, hexc(DARK), 3)
    ctx.restore()

# ---------------------------------------------------------------- 0: hook, steamboat in a cornfield pit
def s_hook(ctx, t, lt):
    cam = (1.0 + lt*0.02, 0, 60)
    layer(ctx, cam, 0.2, lambda: sky_gold(ctx))
    def far():
        ctx.rectangle(-3000, 820, 9000, 3000); fill_ink(ctx, hexc('#b6a35a'), 4)
        corn_row(ctx, 840, 120, t, -900, 2000, 45, 9)
    layer(ctx, cam, 0.45, far)
    def mid():
        field(ctx, 960)
        # the pit
        ctx.move_to(60, 960); ctx.line_to(180, 1480); ctx.line_to(900, 1480); ctx.line_to(1020, 960); ctx.close_path()
        g = cairo.LinearGradient(0, 960, 0, 1480); g.add_color_stop_rgb(0, *hexc(MUD)); g.add_color_stop_rgb(1, *hexc(MUD2))
        ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ctx.save(); ctx.move_to(60, 960); ctx.line_to(180, 1480); ctx.line_to(900, 1480); ctx.line_to(1020, 960); ctx.close_path(); ctx.clip()
        rise = sstep(lt/2.6)
        steamboat(ctx, 560, 1560 - rise*140, 0.82, -0.04, t, 0.4, smoke_a=0)
        # caked mud over the lower hull
        ctx.rectangle(-500, 1450, 3000, 300); ctx.set_source_rgb(*hexc(MUD2)); ctx.fill()
        ctx.restore()
        # flying dirt
        rnd = random.Random(4)
        for k in range(8):
            ph = (lt*0.8 + k/8) % 1
            ctx.arc(300 + k*70 + ph*120, 1200 - math.sin(ph*math.pi)*260, 12 + rnd.random()*8, 0, 6.3)
            ctx.set_source_rgba(*hexc(MUD2), 1 - ph); ctx.fill()
        # family on the near rim
        fc = 'shock' if lt < 1.6 else 'smile'
        for x, coat, hat in ((230, '#41506b', 'cap'), (830, '#7a4a3a', 'cap')):
            person(ctx, x, 1760, 470, coat, hat, fc, look=(1 if x < 540 else -1), prop=shovel if x > 540 else None)
            shadow(ctx, x, 1760, 85)
        # corn in front corners
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- 1: setting, steaming upriver
def river_scene(ctx, cam, t, sky_fn=sky_day, wl=1150):
    layer(ctx, cam, 0.2, lambda: (sky_fn(ctx), cloud(ctx, 120, 300, 1.0), cloud(ctx, 760, 200, 0.8)))
    layer(ctx, cam, 0.5, lambda: far_bank(ctx, wl - 10))

def s_setting(ctx, t, lt):
    cam = (1.0 + lt*0.025, 0, 0)
    river_scene(ctx, cam, t)
    def mid():
        river(ctx, 1150, t)
        steamboat(ctx, 520 + lt*14, 1170, 0.92, 0.01*math.sin(t*1.5), t, t*2.5)
        # wake
        ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(6)
        for k in range(5):
            xx = 520 + lt*14 - 420 - k*90 - (t*60 % 90); ctx.move_to(xx, 1215 + k*6); ctx.line_to(xx + 60, 1215 + k*6); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- 2: the cargo
def s_cargo(ctx, t, lt):
    cam = (1.02 + lt*0.03, 0, 0)
    def mid():
        planks(ctx)
        ctx.rectangle(-3000, 1500, 9000, 3000); fill_ink(ctx, hexc(WOOD2), 5)
        # back row of crates
        for k, x in enumerate((140, 320, 760, 940)):
            crate(ctx, x, 1500, 170, 150 + 30*(k % 2))
        # shelf
        ctx.rectangle(-3000, 980, 9000, 26); fill_ink(ctx, hexc(WOOD), 4)
        words = ["Boots", "dishes", "axes", "beads", "jars"]
        tt = [lt_of(2, w) - 0.1 for w in words]
        def pop_s(i): return sstep((lt - tt[i])/0.25)*(1 + 0.15*math.sin(clamp((lt - tt[i])/0.35)*math.pi))
        s0 = pop_s(0)
        if s0 > 0: boot(ctx, 210, 980, 1.3*s0); boot(ctx, 300, 980, 1.3*s0, '#5a3a26')
        s1 = pop_s(1)
        if s1 > 0: dishes(ctx, 560, 970, 1.3*s1)
        s2 = pop_s(2)
        if s2 > 0: axe(ctx, 830, 980, 1.3*s2, 0.25)
        s3 = pop_s(3)
        if s3 > 0: beads(ctx, 330, 1290, 1.5*s3)
        s4 = pop_s(4)
        if s4 > 0:
            jar(ctx, 620, 1480, 1.1*s4); jar(ctx, 820, 1480, 1.0*s4)
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- 3: snags under the surface (cross-section)
def underwater(ctx, wl, t, bed=1650):
    ctx.rectangle(-3000, wl, 9000, 4000)
    g = cairo.LinearGradient(0, wl, 0, bed); g.add_color_stop_rgb(0, *hexc('#7d6e48')); g.add_color_stop_rgb(1, *hexc('#4a3f2a'))
    ctx.set_source(g); ctx.fill()
    # suspended silt
    rnd = random.Random(6)
    for k in range(60):
        x = (rnd.uniform(-300, 1400) + t*25) % 1700 - 300; y = rnd.uniform(wl + 30, bed)
        ctx.arc(x, y, rnd.uniform(2, 5), 0, 6.3); ctx.set_source_rgba(0.85, 0.75, 0.5, 0.35); ctx.fill()
    ctx.move_to(-3000, wl); ctx.line_to(6000, wl); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    # riverbed
    ctx.move_to(-3000, bed)
    for i in range(0, 9001, 60): ctx.line_to(-3000 + i, bed + 14*math.sin(i*0.01))
    ctx.line_to(6000, 6000); ctx.line_to(-3000, 6000); ctx.close_path()
    g = cairo.LinearGradient(0, bed, 0, bed + 400); g.add_color_stop_rgb(0, *hexc(MUD)); g.add_color_stop_rgb(1, *hexc(MUD2))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()

def hull_bottom(ctx, x, wl, s=1.0, hole=0.0, sink=0.0):
    """underside of the Arabia seen from the cross-section: hull below waterline, cabins above"""
    ctx.save(); ctx.translate(x, wl + sink); ctx.scale(s, s)
    ctx.rectangle(-380, -150, 760, 120); fill_ink(ctx, hexc(CREAM), 5)
    ctx.move_to(-390, -30); ctx.line_to(330, -30); ctx.curve_to(380, -32, 410, -45, 425, -70)
    ctx.curve_to(415, 30, 380, 70, 320, 75); ctx.line_to(-360, 75); ctx.curve_to(-390, 70, -395, 10, -390, -30); ctx.close_path()
    fill_ink(ctx, hexc('#d8cdb2'), 5)
    ctx.set_source_rgba(0.15, 0.12, 0.3, 0.25); ctx.rectangle(-388, 20, 790, 55); ctx.fill()
    if hole > 0:
        ctx.save(); ctx.translate(250, 70)
        ctx.move_to(-50*hole, 0); ctx.line_to(-30*hole, -40*hole); ctx.line_to(-8*hole, -14*hole); ctx.line_to(10*hole, -50*hole)
        ctx.line_to(34*hole, -12*hole); ctx.line_to(52*hole, 0); ctx.close_path(); fill_ink(ctx, hexc('#1c1612'), 4)
        ctx.restore()
    paddle_box(ctx, -20, -40, 150, t_global[0]*2)
    ctx.restore()
t_global = [0.0]

def s_snags(ctx, t, lt):
    t_global[0] = t
    cam = (1.0 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky_day(ctx))
    def mid():
        underwater(ctx, 560, t)
        snag(ctx, 250, 1660, 480, 640, 40)
        snag(ctx, 780, 1680, 900, 900, 30)
        snag(ctx, 1000, 1640, 1080, 1200, 26, False)
        hull_bottom(ctx, 270 + lt*80, 560, 0.6)
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- 4: pilots and wrecks
def wreck(ctx, x, wl, s=1.0, ang=0.3):
    ctx.save(); ctx.translate(x, wl); ctx.rotate(ang); ctx.scale(s, s)
    stack(ctx, -30, -330, 0, 30); stack(ctx, 30, -300, 0, 30)
    ctx.rectangle(-80, -120, 160, 120); fill_ink(ctx, hexc('#c9c0a8'), 4)
    ctx.restore()

def s_pilot(ctx, t, lt):
    cam = (1.0 + lt*0.035, 0, 0)
    def mid():
        planks(ctx, '#8a5a32')
        # window onto the river
        ctx.rectangle(110, 260, 860, 620); fill_ink(ctx, hexc('#b8d0ec'), 6)
        ctx.save(); ctx.rectangle(110, 260, 860, 620); ctx.clip()
        sky(ctx, '#3e7fd2', '#b8d0ec', 260, 700)
        far_bank(ctx, 640)
        river(ctx, 640, t)
        wreck(ctx, 280, 760, 0.9, -0.35)
        wreck(ctx, 800, 750, 0.8, 0.4)
        snag(ctx, 520, 1000, 560, 620, 16, True)
        ctx.restore()
        ctx.set_source_rgb(*INK); ctx.set_line_width(14)
        ctx.move_to(540, 260); ctx.line_to(540, 880); ctx.stroke()
        ctx.rectangle(80, 870, 920, 40); fill_ink(ctx, hexc(WOOD2), 5)
        # pilot behind the wheel
        person(ctx, 540, 1880, 760, '#3a3f55', 'bowlerm', 'stern' if lt < 1.4 else 'scared', look=-0.5)
        # ship's wheel in front of his chest/belly
        cx, cy = 540, 1590; R = 200; sp = 0.25*math.sin(t*1.5)
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for k in range(8):
            a = sp + k*math.pi/4
            ctx.move_to(cx, cy); ctx.line_to(cx + math.cos(a)*R*1.25, cy + math.sin(a)*R*1.25)
            ctx.set_source_rgb(*INK); ctx.set_line_width(30); ctx.stroke_preserve(); ctx.set_source_rgb(*hexc(WOOD)); ctx.set_line_width(18); ctx.stroke()
        ctx.arc(cx, cy, R, 0, 6.3); ctx.set_source_rgb(*INK); ctx.set_line_width(38); ctx.stroke()
        ctx.arc(cx, cy, R, 0, 6.3); ctx.set_source_rgb(*hexc(WOOD)); ctx.set_line_width(26); ctx.stroke()
        ctx.arc(cx, cy, 40, 0, 6.3); fill_ink(ctx, hexc(WOOD2), 5)
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- 5: heading for the snag
def s_approach(ctx, t, lt):
    cam = (1.0 + lt*0.03, 0, 0)
    river_scene(ctx, cam, t)
    def mid():
        river(ctx, 1150, t)
        u = lt/(T[6] - T[5])
        steamboat(ctx, lerp(390, 480, u), 1170, 0.78, 0.0, t, t*2.5)
        # branch tips barely breaking the surface ahead
        for x, h in ((870, 40), (905, 26), (935, 34)):
            ctx.move_to(x, 1160); ctx.line_to(x + 8, 1160 - h); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
            ctx.move_to(x, 1160); ctx.line_to(x + 8, 1160 - h); ctx.set_source_rgb(*hexc('#6b5a48')); ctx.set_line_width(6); ctx.stroke()
            ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(4); ctx.move_to(x - 20, 1166); ctx.line_to(x + 30, 1166); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- 6: snap, the snag punches through
_t_hit = T[6] - 0.1 + 0.9
def s_snap(ctx, t, lt):
    t_global[0] = t
    hit = lt - 0.9
    cam = (1.0 + lt*0.04, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky_day(ctx))
    def mid():
        underwater(ctx, 560, t)
        # boat slides right until the hull meets the snag tip, then stops dead
        bx = lerp(320, 450, sstep(clamp(lt/0.9))) if hit < 0 else 450
        snag(ctx, 470, 1660, 638, 640, 46)
        hull_bottom(ctx, bx, 560, 0.75, hole=clamp(hit*3), sink=clamp(hit)*30)
        if hit > 0:
            bubbles(ctx, 638, 640, t, 14, 60, 300, 3, 0.9)
            rnd = random.Random(8)
            for k in range(10):
                a = rnd.uniform(-2.8, -0.3); d = sstep(clamp(hit/0.6))*rnd.uniform(80, 220)
                ctx.save(); ctx.translate(638 + math.cos(a)*d, 640 + math.sin(a)*d*0.6 + hit*hit*120); ctx.rotate(rnd.uniform(0, 3) + hit*3)
                ctx.rectangle(-22, -6, 44, 12); fill_ink(ctx, hexc('#d8cdb2'), 2.5); ctx.restore()
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- 7: sinking into the mud
_t_settle = T[7] - 0.1 + 2.6
def s_sink(ctx, t, lt):
    cam = (1.0 + lt*0.03, 0, 0)
    river_scene(ctx, cam, t)
    u = sstep(clamp(lt/2.6))
    def mid():
        ctx.rectangle(-3000, 1150, 9000, 3000); ctx.set_source_rgb(*hexc(RIVER2)); ctx.fill()
        steamboat(ctx, 540, 1170 + u*190, 0.85, 0.07*u, t, t*2.5*(1 - u), smoke_a=1 - u)
        # river surface drawn in front, slightly see-through
        river(ctx, 1150, t, 0.88)
        bubbles(ctx, 700, 1300, t, 12, 220, 150, 5, 0.6*(1 - clamp((lt - 2.6)/1.0)))
        # ripples
        for k in range(3):
            ph = (lt*0.6 + k/3) % 1
            ctx.save(); ctx.translate(540, 1150); ctx.scale(1, 0.12); ctx.arc(0, 0, 420 + ph*260, 0, 6.3); ctx.restore()
            ctx.set_source_rgba(1, 1, 1, 0.4*(1 - ph)); ctx.set_line_width(5); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- 8: next morning, only the stacks
def s_morning(ctx, t, lt):
    cam = (1.3 + lt*0.03, 130, 60)
    river_scene(ctx, cam, t, sky_dawn)
    tg = lt_of(8, "Within") + 0.2
    gone = sstep((lt - tg)/1.2)
    def mid():
        ctx.rectangle(-3000, 1150, 9000, 3000); ctx.set_source_rgb(*hexc(RIVER2)); ctx.fill()
        steamboat(ctx, 520, 1170 + 240 + gone*390, 0.9, 0.07, t, 0, smoke_a=0)
        river(ctx, 1150, t, 0.95)
        ctx.set_source_rgba(1, 0.8, 0.6, 0.12); ctx.rectangle(-3000, -3000, 9000, 9000); ctx.fill()
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- 9/10: Luckily (passengers ashore) / Unluckily (the mule)
def s_lucky(ctx, t, lt):
    cam = (1.0 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 700, 260, 0.9)))
    def far():
        ctx.rectangle(-3000, 900, 9000, 3000); fill_ink(ctx, hexc(RIVER), 4)
        far_bank(ctx, 880, 6)
        wreck(ctx, 640, 980, 0.8, 0.1)
    layer(ctx, cam, 0.5, far)
    def mid():
        ctx.move_to(-3000, 1350)
        for i in range(0, 9001, 100): ctx.line_to(-3000 + i, 1350 + 12*math.sin(i*0.01))
        ctx.line_to(6000, 6000); ctx.line_to(-3000, 6000); ctx.close_path(); fill_ink(ctx, hexc(GRASS), 5)
        people = ((200, '#41506b', 'bowler', 1), (420, '#7a4a6b', 'bonnet', 0), (640, '#3d6b52', 'top', 1), (860, '#8a5a3a', 'bonnet', 0))
        for i, (x, coat, hat, adult) in enumerate(people):
            hgt = 400 if adult else 360
            person(ctx, x, 1760, hgt, coat, hat, 'smile', look=0.3*math.sin(i), arms=(-0.1, 0.1))
            shadow(ctx, x, 1760, 80)
            rnd = random.Random(i)
            for k in range(3):   # drips, they are soaked
                ph = (lt*1.2 + rnd.random()) % 1
                ctx.arc(x + rnd.uniform(-50, 50), 1760 - hgt*0.55 + ph*200, 6, 0, 6.3); ctx.set_source_rgba(0.6, 0.8, 1, 1 - ph); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_mule(ctx, t, lt):
    cam = (1.0 + lt*0.02, 0, 0)
    def mid():
        planks(ctx, '#6d4527', 0.35)
        ctx.rectangle(-3000, 1500, 9000, 3000); fill_ink(ctx, mixc(hexc(WOOD2), (0.05, 0.05, 0.15), 0.35), 5)
        sawmill(ctx, 230, 1500, 0.85)
        # rope from the saw frame to the mule's neck
        ctx.move_to(370, 1330); ctx.curve_to(470, 1400, 600, 1370, 720, 1300)
        ctx.set_source_rgb(*hexc('#c9a066')); ctx.set_line_width(8); ctx.stroke()
        mule(ctx, 640, 1500, 1.0, ear=clamp(lt/2), t=t)
        # dark water creeping over the floor
        wl = 1500 - 60*sstep(lt/3)
        ctx.rectangle(-3000, wl, 9000, 3000); ctx.set_source_rgba(*hexc('#2f3a4a'), 0.75); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.25); ctx.set_line_width(4)
        for k in range(8):
            xx = (k*160 + t*20) % 1300 - 100; ctx.move_to(xx, wl + 20); ctx.line_to(xx + 60, wl + 20); ctx.stroke()
        ctx.set_source_rgba(0.05, 0.05, 0.2, 0.35); ctx.rectangle(-3000, -3000, 9000, 9000); ctx.fill()
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- 11: analogy, conveyor belt of sand
def s_belt(ctx, t, lt):
    cam = (1.0 + lt*0.025, 0, 0)
    slow_t = lt_of(11, "Where")
    def mid():
        ctx.rectangle(-3000, -3000, 9000, 9000); ctx.set_source_rgb(*hexc('#e9dcc0')); ctx.fill()
        ctx.set_source_rgba(0.6, 0.4, 0.3, 0.18)
        for k in range(-20, 40): ctx.rectangle(k*90, -3000, 45, 9000); ctx.fill()
        ctx.rectangle(-3000, 1560, 9000, 3000); fill_ink(ctx, hexc('#9a8a70'), 5)
        # belt
        y = 1000; x0, x1 = -200, 700
        rrect(ctx, x0, y, x1 - x0, 70, 35); fill_ink(ctx, hexc('#3a3a42'), 6)
        for x in range(x0 + 35, x1, 110):
            ctx.arc(x, y + 35, 24, 0, 6.3); fill_ink(ctx, hexc('#8c9098'), 3)
        for lx in (0, 560): ctx.rectangle(lx, y + 70, 30, 490); fill_ink(ctx, hexc('#5c6068'), 4)
        # belt speed: fast, then slows at "Where the water slows"
        sp = 220 if lt < slow_t else lerp(220, 40, sstep((lt - slow_t)/0.8))
        pos = lt*sp if lt < slow_t else slow_t*220 + (lt - slow_t)*(220 + sp)/2
        for k in range(8):
            px = x0 + ((k*150 + pos) % 1200)
            if px > x1 - 20: continue
            ctx.move_to(px - 60, y); ctx.curve_to(px - 30, y - 60, px + 30, y - 60, px + 60, y); ctx.close_path(); fill_ink(ctx, hexc('#d9b26a'), 3.5)
        # sand dropping off the end into a growing heap
        heap = 30 + 150*sstep(lt/4.0)
        ctx.move_to(740 - heap*1.3, 1560); ctx.curve_to(740 - heap*0.5, 1560 - heap, 740 + heap*0.5, 1560 - heap, 740 + heap*1.3, 1560); ctx.close_path()
        fill_ink(ctx, hexc('#d9b26a'), 5)
        for k in range(10):
            ph = (lt*1.5 + k/10) % 1
            ctx.arc(725 + 15*math.sin(k*2.3), lerp(y + 20, 1560 - heap*0.8, ph), 8, 0, 6.3); ctx.set_source_rgb(*hexc('#c99a52')); ctx.fill()
        person(ctx, 300, 1760, 440, '#41506b', 'glasses', 'smile', look=1)
        shadow(ctx, 300, 1760, 80)
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- 12: time-lapse cross-section, mud and corn
def s_bury(ctx, t, lt):
    cam = (1.0 + lt*0.02, 0, 0)
    D = T[13] - T[12]
    u = sstep(lt/(D*0.65))
    c = sstep((lt - lt_of(12, "farmers") + 0.2)/0.8)
    layer(ctx, cam, 0.2, lambda: sky_day(ctx))
    def mid():
        top = lerp(1300, 760, u)
        # river water, sliding away to the right as the mud rises
        wx = lerp(-200, 1500, u)
        ctx.rectangle(wx, 760, 3000, 2000); ctx.set_source_rgb(*hexc(RIVER)); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        # rising mud
        ctx.rectangle(-3000, top, 9000, 4000); ctx.set_source_rgb(*hexc(SOIL)); ctx.fill()
        soil_layers(ctx, top, 1900, 6 + int(u*4))
        # left bank sloping into the water
        ctx.move_to(-3000, 760); ctx.line_to(wx, 760); ctx.line_to(wx, top); ctx.line_to(-3000, top); ctx.close_path()
        ctx.set_source_rgb(*hexc(SOIL)); ctx.fill()
        ctx.move_to(-3000, 760); ctx.line_to(wx, 760); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ctx.move_to(-3000, top); ctx.line_to(6000, top); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ctx.rectangle(-3000, 700, wx + 3000, 60); ctx.set_source_rgb(*hexc(GRASS)); ctx.fill()
        # the wreck lying on the old bed
        ctx.save(); ctx.translate(540, 1560); ctx.rotate(0.07); ctx.scale(0.55, 0.55)
        hull_bottom(ctx, 0, 0, 1.0)
        for sx in (150, 205): ctx.rectangle(sx - 17, -420, 34, 270); fill_ink(ctx, hexc(DARK), 4)
        ctx.restore()
        ctx.set_source_rgba(*hexc(MUD2), 0.35); ctx.rectangle(-3000, 1300, 9000, 600); ctx.fill()
        # corn sprouting on top
        if c > 0:
            for k in range(11):
                corn(ctx, 20 + k*100, 760, 220*c, math.sin(t + k), ear=c > 0.8)
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- 13: the metal detector
_t_beep = T[13] - 0.1 + lt_of(13, "Iron") - 0.2
def s_detect(ctx, t, lt):
    t_global[0] = t
    cam = (1.0 + lt*0.02, 0, 0)
    gy = 980
    layer(ctx, cam, 0.2, lambda: sky_day(ctx))
    def far():
        ctx.rectangle(-3000, 860, 9000, 200); fill_ink(ctx, hexc('#b6a35a'), 4)
        corn_row(ctx, 880, 110, t, -900, 2000, 50, 5)
    layer(ctx, cam, 0.45, far)
    def mid():
        field(ctx, gy)
        soil_layers(ctx, gy + 40, 1920, 8)
        ctx.rectangle(-3000, gy, 9000, 40); fill_ink(ctx, hexc('#9a7a4a'), 4)
        ctx.save(); ctx.translate(720, 1690); ctx.rotate(0.07); ctx.scale(0.5, 0.5)
        hull_bottom(ctx, 0, 0, 1.0)
        ctx.restore()
        # stubble
        ctx.set_source_rgb(*hexc('#c9b04a')); ctx.set_line_width(5)
        for k in range(30): x = -200 + k*55; ctx.move_to(x, gy + 4); ctx.line_to(x + 6, gy - 26); ctx.stroke()
        walk = sstep(clamp(lt/(_t_beep - T[13] + 0.1)))
        x1 = lerp(470, 640, walk)
        run = None if walk >= 1 else lt*5
        person(ctx, x1, gy, 430, '#7a4a3a', 'cap', 'smile' if lt > _t_beep - T[13] + 0.1 else 'neutral', look=1, prop=detector, run=run, arms=(-0.15, -0.2))
        person(ctx, x1 - 320, gy, 410, '#41506b', 'cap', 'neutral' if lt < _t_beep - T[13] + 0.1 else 'shock', look=1, run=run)
        # ping rings going down from the detector head
        if lt > 0.5:
            for k in range(3):
                ph = (lt*0.7 + k/3) % 1
                r = 60 + ph*700
                ctx.save(); ctx.translate(x1 + 135, gy); ctx.scale(1, 0.8)
                ctx.arc(0, 0, r, 0.15*math.pi, 0.85*math.pi); ctx.restore()
                ctx.set_source_rgba(1, 0.9, 0.4, 0.7*(1 - ph)); ctx.set_line_width(8); ctx.stroke()
        if lt > _t_beep - T[13] + 0.1:
            g = cairo.RadialGradient(720, 1690, 10, 720, 1690, 300)
            a = 0.5 + 0.3*math.sin(t*10)
            g.add_color_stop_rgba(0, 1, 0.9, 0.4, a); g.add_color_stop_rgba(1, 1, 0.9, 0.4, 0)
            ctx.set_source(g); ctx.arc(720, 1690, 300, 0, 6.3); ctx.fill()
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- 14: pumps keep the pit dry
def s_pumps(ctx, t, lt):
    t_global[0] = t
    cam = (1.0 + lt*0.03, 0, 0)
    gy = 820
    layer(ctx, cam, 0.2, lambda: sky_day(ctx))
    def far():
        corn_row(ctx, 740, 120, t, -900, 2000, 50, 7)
    layer(ctx, cam, 0.45, far)
    def mid():
        field(ctx, gy)
        soil_layers(ctx, gy + 20, 1920, 7)
        # pit
        ctx.move_to(240, gy); ctx.line_to(300, 1640); ctx.line_to(780, 1640); ctx.line_to(840, gy); ctx.close_path()
        ctx.set_source_rgb(*hexc('#a7895e')); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ctx.save(); ctx.move_to(240, gy); ctx.line_to(300, 1640); ctx.line_to(780, 1640); ctx.line_to(840, gy); ctx.close_path(); ctx.clip()
        ctx.save(); ctx.translate(540, 1600); ctx.scale(0.55, 0.55); steamboat(ctx, 0, 0, 1.0, 0.0, t, 0.0, smoke_a=0); ctx.restore()
        ctx.rectangle(-3000, 1600, 9000, 200); ctx.set_source_rgb(*hexc('#6b7a6a')); ctx.fill()
        ctx.restore()
        # wells + pumps on both rims, water arcing out
        for side, wx in ((-1, 170), (1, 910)):
            ctx.rectangle(wx - 14, gy, 28, 900); fill_ink(ctx, hexc('#8c9098'), 4)
            rrect(ctx, wx - 50, gy - 90, 100, 90, 10); fill_ink(ctx, hexc('#c94f5f'), 5)
            ctx.arc(wx, gy - 45, 22 + 3*math.sin(t*20), 0, 6.3); fill_ink(ctx, hexc(DARK), 3)
            # spout
            for k in range(14):
                ph = (t*1.4 + k/14) % 1
                px = wx + side*(40 + ph*170); py = gy - 100 - math.sin(ph*math.pi)*220 + ph*ph*90
                ctx.arc(px, py, 14 - ph*5, 0, 6.3); ctx.set_source_rgba(0.6, 0.8, 1, 0.85); ctx.fill()
        # worker on the pit floor with a shovel
        person(ctx, 380, 1640, 300, '#3d6b52', 'cap', 'strain', prop=shovel)
        shadow(ctx, 380, 1640, 55)
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- 15: the museum
def s_museum(ctx, t, lt):
    cam = (1.0 + lt*0.025, 0, 0)
    def mid():
        ctx.rectangle(-3000, -3000, 9000, 9000); ctx.set_source_rgb(*hexc('#e6dcc6')); ctx.fill()
        ctx.set_source_rgba(0.55, 0.4, 0.3, 0.15)
        for k in range(-20, 40): ctx.rectangle(k*80, -3000, 40, 9000); ctx.fill()
        # shelves full of cargo
        for r, y in enumerate((520, 820, 1120)):
            ctx.rectangle(60, y, 960, 22); fill_ink(ctx, hexc(WOOD), 4)
            for k in range(5):
                x = 140 + k*190
                kind = (k + r) % 4
                if kind == 0: boot(ctx, x - 20, y, 0.85)
                elif kind == 1: dishes(ctx, x, y - 10, 0.8)
                elif kind == 2: jar(ctx, x, y, 0.75)
                else: axe(ctx, x, y, 0.75, 0.2)
        ctx.rectangle(-3000, 1560, 9000, 3000); fill_ink(ctx, hexc('#9a7a58'), 5)
        # cleaning table
        ctx.rectangle(500, 1330, 460, 30); fill_ink(ctx, hexc(WOOD), 4)
        for lx in (520, 920): ctx.rectangle(lx, 1360, 22, 200); fill_ink(ctx, hexc(WOOD2), 4)
        boot(ctx, 660, 1330, 1.0, '#5a4636')
        # dust puffs as she brushes
        for k in range(4):
            ph = (lt*1.5 + k/4) % 1
            ctx.arc(650 + ph*80, 1250 - ph*90, 10 + ph*20, 0, 6.3); ctx.set_source_rgba(0.6, 0.5, 0.4, 0.5*(1 - ph)); ctx.fill()
        person(ctx, 380, 1760, 520, '#3a5f7a', 'glasses', 'smile', look=1,
               arms=(-0.1, 1.55 + 0.12*math.sin(t*8)), prop=brush)
        shadow(ctx, 380, 1760, 90)
    layer(ctx, cam, 1.0, mid)

# ---------------------------------------------------------------- 16: the pickles
_t_crunch = T[16] - 0.1 + lt_of(16, "still edible") + 0.1
def s_pickles(ctx, t, lt):
    cam = (1.02 + lt*0.03, 0, 0)
    tc = _t_crunch - (T[16] - 0.1)
    def mid():
        ctx.rectangle(-3000, -3000, 9000, 9000); ctx.set_source_rgb(*hexc('#f0e2c2')); ctx.fill()
        ctx.set_source_rgba(0.75, 0.45, 0.3, 0.16)
        for k in range(-20, 40): ctx.rectangle(k*100, -3000, 50, 9000); ctx.fill()
        # window with a sunny cornfield
        ctx.rectangle(560, 300, 400, 420); fill_ink(ctx, hexc('#b8d0ec'), 6)
        ctx.save(); ctx.rectangle(560, 300, 400, 420); ctx.clip()
        sky(ctx, '#ffb86b', '#f6d9a8', 300, 720); ctx.rectangle(500, 600, 600, 200); ctx.set_source_rgb(*hexc('#b6a35a')); ctx.fill()
        for k in range(6): corn(ctx, 580 + k*70, 720, 120, math.sin(t + k), False)
        ctx.restore()
        ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.move_to(760, 300); ctx.line_to(760, 720); ctx.move_to(560, 510); ctx.line_to(960, 510); ctx.stroke()
        # table
        ctx.rectangle(-3000, 1380, 9000, 3000); fill_ink(ctx, hexc(WOOD), 6)
        ctx.set_source_rgba(0, 0, 0, 0.15); ctx.set_line_width(4)
        for k in range(4): ctx.move_to(-3000, 1440 + k*120); ctx.line_to(6000, 1440 + k*120); ctx.stroke()
        jar(ctx, 760, 1400, 1.35, lid=sstep(lt/0.6))
        has_pickle = lt > 1.0
        bite = lt > tc
        person(ctx, 330, 1880, 700, '#7a4a3a', 'cap', 'smile', look=1,
               arms=(-0.1, lerp(0.2, 1.6, sstep((lt - 1.0)/0.6))), prop=pickle_prop if has_pickle else None)
        if False:
            for k in range(5):
                ph = clamp((lt - tc)/0.6)
                ctx.arc(420 + k*16, 1120 - ph*60 - k*10, 6, 0, 6.3); ctx.set_source_rgba(0.6, 0.8, 0.4, 1 - ph); ctx.fill()
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_setting), (T[2]-0.1, s_cargo), (T[3]-0.1, s_snags), (T[4]-0.1, s_pilot),
         (T[5]-0.1, s_approach), (T[6]-0.1, s_snap), (T[7]-0.1, s_sink), (T[8]-0.1, s_morning),
         (T[9]-0.1, s_lucky), (T[10]-0.1, s_mule), (T[11]-0.1, s_belt), (T[12]-0.1, s_bury),
         (T[13]-0.1, s_detect), (T[14]-0.1, s_pumps), (T[15]-0.1, s_museum), (T[16]-0.1, s_pickles), (END, None)]

KICKS = [(_t_hit, 24), (_t_settle, 14), (_t_beep + 0.1, 8), (_t_crunch, 6)]
RUMBLE = [(_t_hit, T[7] - 0.1, 2.5), (T[7] - 0.1, _t_settle, 1.8)]
