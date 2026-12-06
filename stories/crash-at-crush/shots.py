# ---------------------------------------------------------------- story: The Crash at Crush (Texas, 1896)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)

FLASH_AT = [T[1] - 0.05]
KICKS = []
RUMBLE = []
RED, RED_T = '#c8402f', '#2f7a3a'      # engine 1001: red with green trim
GRN, GRN_T = '#3f8f4a', '#b5382c'      # engine 999: green with red trim
GRASS = '#cdbb6a'; DIRT = '#b9a36a'

def sky_day(ctx, y0=-600, y1=1300): sky(ctx, '#3e7fd2', '#b8d0ec', y0, y1)
def sky_gold(ctx, y0=-600, y1=1300): sky(ctx, '#ffb86b', '#f6d9a8', y0, y1)

# ---------------------------------------------------------------- world pieces
def field(ctx, top, t=0.0, scroll=0.0):
    ctx.rectangle(-3000, top, 9000, 4000)
    g = cairo.LinearGradient(0, top, 0, top + 1200); g.add_color_stop_rgb(0, *hexc(GRASS)); g.add_color_stop_rgb(1, *hexc('#a8984e'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgb(*hexc('#8c7d3c')); ctx.set_line_width(4); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(60):
        x = ((k*173 - scroll*(0.6 + (k % 3)*0.2)) % 2600) - 700; y = top + 30 + (k*97 % 1100)
        for d in (-10, 0, 10): ctx.move_to(x, y); ctx.line_to(x + d, y - 22); ctx.stroke()

def far_hills(ctx, y):
    ctx.move_to(-2000, y + 900)
    for i in range(0, 41): ctx.line_to(-2000 + i*150, y - 60 - 50*math.sin(i*0.7)**2)
    ctx.line_to(4000, y + 900); ctx.close_path(); fill_ink(ctx, hexc('#a3a46a'), 4)

def track(ctx, y, x0=-3000, x1=6000, scroll=0.0):
    ctx.move_to(x0, y + 40); ctx.line_to(x0, y + 4); ctx.line_to(x1, y + 4); ctx.line_to(x1, y + 40); ctx.close_path()
    fill_ink(ctx, hexc('#9b8f7f'), 4)
    ctx.set_source_rgb(*hexc('#5a4030'))
    for i in range(int(x0), int(x1), 46):
        xx = i - (scroll % 46); ctx.rectangle(xx, y + 4, 26, 12); ctx.fill()
    ctx.rectangle(x0, y - 4, x1 - x0, 9); fill_ink(ctx, hexc('#6b6e78'), 2.5)

def tent(ctx, x, gy, w, h, c1='#d94b3a', c2='#f4efe2', sc=1.0):
    if sc <= 0: return
    ctx.save(); ctx.translate(x, gy); ctx.scale(sc, sc)
    ctx.rectangle(-w/2, -h*0.45, w, h*0.45); fill_ink(ctx, hexc(c2), 4.5)
    n = 6
    for k in range(n):
        ctx.move_to(0, -h); ctx.line_to(-w/2 - 14 + k*(w + 28)/n, -h*0.45); ctx.line_to(-w/2 - 14 + (k + 1)*(w + 28)/n, -h*0.45); ctx.close_path()
        fill_ink(ctx, hexc(c1 if k % 2 == 0 else c2), 4)
    rrect(ctx, -w*0.12, -h*0.36, w*0.24, h*0.36, 10); fill_ink(ctx, hexc('#4a3226'), 4)
    ctx.move_to(0, -h); ctx.line_to(0, -h - 70); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(0, -h - 70); ctx.line_to(56, -h - 55); ctx.line_to(0, -h - 40); ctx.close_path(); fill_ink(ctx, hexc('#f2c230'), 3)
    ctx.restore()

def loco(ctx, x, gy, s, col, trim, d=1, t=0.0, wheel=0.0, tilt=0.0, crush=0.0, smoke=0.0, speed=0.0, paint=1.0):
    """4-4-0 steam engine, side view; local front (cowcatcher tip) at +340, rails at y=0."""
    ctx.save(); ctx.translate(x, gy); ctx.scale(s*d, s)
    ctx.translate(-90, 0); ctx.rotate(-tilt); ctx.translate(90, 0)
    ctx.scale(1 - 0.22*crush, 1)
    c = mixc(hexc('#6d6a66'), hexc(col), paint); tr = mixc(hexc('#4b4844'), hexc(trim), paint)
    # frame
    ctx.rectangle(-305, -128, 590, 26); fill_ink(ctx, hexc('#2a2a30'), 5)
    # cab
    ctx.rectangle(-312, -335, 150, 210); fill_ink(ctx, c, 6)
    ctx.rectangle(-288, -305, 70, 66); fill_ink(ctx, hexc('#ffe2a1'), 4)
    rrect(ctx, -330, -362, 186, 30, 8); fill_ink(ctx, tr, 5)
    # boiler
    rrect(ctx, -172, -272, 438, 146, 64)
    g = cairo.LinearGradient(0, -272, 0, -126)
    g.add_color_stop_rgb(0, *mixc(c, (1, 1, 1), 0.25)); g.add_color_stop_rgb(0.5, *c); g.add_color_stop_rgb(1, *mixc(c, (0.1, 0.1, 0.25), 0.4))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    for bx in (-70, 50, 170):
        ctx.rectangle(bx, -270, 16, 142); ctx.set_source_rgb(*tr); ctx.fill()
    # dome, sand box
    ctx.arc(10, -272, 34, math.pi, 2*math.pi); ctx.close_path(); fill_ink(ctx, hexc('#d9a441'), 5)
    ctx.arc(-100, -272, 26, math.pi, 2*math.pi); ctx.close_path(); fill_ink(ctx, tr, 5)
    # smokestack (balloon funnel)
    ctx.move_to(196, -272); ctx.line_to(226, -272); ctx.line_to(258, -396); ctx.line_to(164, -396); ctx.close_path(); fill_ink(ctx, hexc('#2c2a2e'), 5)
    rrect(ctx, 154, -410, 114, 20, 6); fill_ink(ctx, hexc('#2c2a2e'), 5)
    # headlamp
    ctx.rectangle(244, -318, 56, 46); fill_ink(ctx, hexc('#3a3a42'), 4)
    ctx.arc(300, -295, 14, 0, 6.3); fill_ink(ctx, hexc('#ffe27a'), 3)
    # cylinder + cowcatcher
    rrect(ctx, 168, -156, 96, 54, 10); fill_ink(ctx, tr, 5)
    ctx.move_to(262, -110); ctx.line_to(340, -6); ctx.line_to(262, -6); ctx.close_path(); fill_ink(ctx, hexc('#2a2a30'), 5)
    ctx.set_source_rgb(*hexc('#6b6e78')); ctx.set_line_width(3)
    for k in range(3): ctx.move_to(270 + k*14, -100 + k*14); ctx.line_to(270 + k*14, -8); ctx.stroke()
    # wheels
    for wx, r in ((-130, 62), (10, 62), (190, 34), (250, 34)):
        ctx.arc(wx, -r, r, 0, 6.3); fill_ink(ctx, hexc('#2c2a2e'), 5)
        ctx.arc(wx, -r, r*0.78, 0, 6.3); ctx.set_source_rgb(*tr); ctx.fill()
        ctx.set_source_rgb(*hexc('#2c2a2e')); ctx.set_line_width(5)
        for k in range(6):
            a = wheel + k*math.pi/3
            ctx.move_to(wx, -r); ctx.line_to(wx + math.cos(a)*r*0.78, -r + math.sin(a)*r*0.78); ctx.stroke()
        ctx.arc(wx, -r, r*0.2, 0, 6.3); fill_ink(ctx, hexc('#d9a441'), 3)
    # side rod
    ry = -62 + 26*math.sin(wheel); rx = 26*math.cos(wheel)
    ctx.move_to(-130 + rx, ry); ctx.line_to(10 + rx, ry); ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke()
    ctx.move_to(-130 + rx, ry); ctx.line_to(10 + rx, ry); ctx.set_source_rgb(*hexc('#b9bcc4')); ctx.set_line_width(7); ctx.stroke()
    ctx.restore()

def stack_pos(x, gy, s, d, tilt=0.0):
    lx, ly = 210 + 90, -410
    cx = lx*math.cos(tilt) + ly*math.sin(tilt) - 90; cy = -lx*math.sin(tilt) + ly*math.cos(tilt)
    return x + d*s*cx, gy + s*cy

def smoke_trail(ctx, sx, sy, s, t, d=1, drift=200.0, a=0.75):
    for k in range(7):
        age = (t*1.6 + k/7) % 1
        px = sx - d*age*drift*s; py = sy - 40*s - age*260*s
        ctx.arc(px, py, (24 + 70*age)*s, 0, 6.3); ctx.set_source_rgba(0.35, 0.34, 0.36, a*(1 - age)); ctx.fill()

def boxcar(ctx, x, gy, s, col, wheel=0.0):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    ctx.rectangle(-150, -246, 300, 190); fill_ink(ctx, hexc(col), 5)
    rrect(ctx, -160, -262, 320, 22, 6); fill_ink(ctx, hexc('#4a3226'), 4)
    ctx.rectangle(-40, -226, 80, 150); fill_ink(ctx, mixc(hexc(col), (0, 0, 0), 0.2), 4)
    ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(3)
    for k in range(1, 6):
        if abs(-150 + k*50) > 45: ctx.move_to(-150 + k*50, -244); ctx.line_to(-150 + k*50, -58); ctx.stroke()
    ctx.rectangle(-160, -62, 320, 14); fill_ink(ctx, hexc('#2a2a30'), 3)
    for wx in (-95, 95):
        ctx.arc(wx, -28, 28, 0, 6.3); fill_ink(ctx, hexc('#2c2a2e'), 4)
        ctx.arc(wx, -28, 8, 0, 6.3); ctx.set_source_rgb(*hexc('#b9bcc4')); ctx.fill()
    ctx.restore()

def train(ctx, front, gy, s, d, col, trim, t, wheel=0.0, ncars=3, smoke=True, paint=1.0, tilt=0.0, crush=0.0, carcol='#8a5a36'):
    ox = front - d*340*s
    for k in range(ncars):
        boxcar(ctx, ox - d*(340 + 160 + k*330)*s, gy, s, carcol if k % 2 == 0 else '#7a4a2c', wheel)
    loco(ctx, ox, gy, s, col, trim, d, t, wheel, tilt, crush, paint=paint)
    if smoke:
        sx, sy = stack_pos(ox, gy, s, d, tilt)
        smoke_trail(ctx, sx, sy, s, t, d)
    return ox

def boom(ctx, x, y, u, big=1.0):
    if u <= 0: return
    r = (120 + 560*sstep(u))*big
    a = clamp(1.3 - u)
    for k in range(8):
        ang = k*0.8 + 0.3
        ctx.arc(x + math.cos(ang)*r*0.55, y + math.sin(ang)*r*0.35 - r*0.25, r*0.45, 0, 6.3)
        ctx.set_source_rgba(0.93, 0.93, 0.95, 0.85*a); ctx.fill()
    ctx.move_to(x + r*0.8, y)
    for k in range(1, 25):
        ang = k*math.pi/12; rr = r*(0.8 if k % 2 == 0 else 0.45)
        ctx.line_to(x + rr*math.cos(ang), y + rr*math.sin(ang)*0.8)
    ctx.close_path(); ctx.set_source_rgba(1, 0.72, 0.2, a); ctx.fill_preserve(); ctx.set_source_rgba(*INK, a); ctx.set_line_width(6); ctx.stroke()
    ctx.arc(x, y, r*0.25, 0, 6.3); ctx.set_source_rgba(1, 0.95, 0.7, a); ctx.fill()

def steam(ctx, x, y, r, a=0.9, seed=0):
    rnd = random.Random(seed)
    for k in range(9):
        ang = rnd.random()*6.3; d = rnd.random()*r*0.6
        ctx.arc(x + math.cos(ang)*d, y + math.sin(ang)*d*0.7, r*(0.35 + 0.25*rnd.random()), 0, 6.3)
        ctx.set_source_rgba(0.97, 0.97, 0.99, a); ctx.fill()

def iron(ctx, x, y, r, rot=0.0, kind=0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    if kind == 0:      # jagged plate
        ctx.move_to(r, 0)
        for k in range(1, 7):
            a = k*2*math.pi/6; rr = r*(0.7 + 0.3*math.sin(k*2.1))
            ctx.line_to(rr*math.cos(a), rr*math.sin(a))
        ctx.close_path(); fill_ink(ctx, hexc('#55525a'), max(3, r*0.12))
    elif kind == 1:    # bolt
        ctx.rectangle(-r*0.2, -r*0.9, r*0.4, r*1.4); fill_ink(ctx, hexc('#9aa0aa'), max(2.5, r*0.1))
        ctx.rectangle(-r*0.45, -r*1.05, r*0.9, r*0.35); fill_ink(ctx, hexc('#7a808a'), max(2.5, r*0.1))
    else:              # chain links
        for j in range(3):
            ctx.save(); ctx.translate(j*r*0.8, 0); ctx.scale(1, 0.55); ctx.arc(0, 0, r*0.5, 0, 6.3); ctx.restore()
            ctx.set_source_rgb(*INK); ctx.set_line_width(max(4, r*0.28)); ctx.stroke_preserve()
            ctx.set_source_rgb(*hexc('#8a8f98')); ctx.set_line_width(max(2, r*0.14)); ctx.stroke()
    ctx.restore()

def rope_line(ctx, x0, x1, y, sag=30):
    for x in range(int(x0), int(x1) + 1, 260):
        ctx.rectangle(x - 9, y - 90, 18, 110); fill_ink(ctx, hexc('#7a4a2c'), 4)
    ctx.set_source_rgb(*INK); ctx.set_line_width(6)
    ctx.move_to(x0, y - 80)
    for x in range(int(x0), int(x1), 260): ctx.curve_to(x + 80, y - 80 + sag, x + 180, y - 80 + sag, x + 260, y - 80)
    ctx.stroke()

def mini_crowd(ctx, x0, x1, y, rows=3, seed=1, sc=1.0, bob=0.0, t=0.0):
    rnd = random.Random(seed)
    cols = ['#41506b', '#7a4a6b', '#3d6b52', '#a65b3c', '#5c7fa3', '#c9665a', '#6b5a3a', '#e0b84a']
    for r in range(rows):
        yy = y + r*26*sc; step = 34*sc
        x = x0 + (r % 2)*step/2
        while x < x1:
            j = rnd.random(); hop = bob*abs(math.sin(t*6 + x*0.05))
            rrect(ctx, x - 12*sc, yy - 40*sc - hop, 24*sc, 44*sc, 8*sc); ctx.set_source_rgb(*hexc(cols[int(j*8)])); ctx.fill()
            ctx.arc(x, yy - 52*sc - hop, 11*sc, 0, 6.3); ctx.set_source_rgb(*hexc('#f3e3cf')); ctx.fill()
            if j > 0.6:
                ctx.arc(x, yy - 58*sc - hop, 12*sc, math.pi, 2*math.pi); ctx.set_source_rgb(*hexc('#2c2a2e')); ctx.fill()
            x += step*(0.8 + 0.4*rnd.random())

def eye_patch(ctx, x, gy, ht, look=0.0):
    hh = ht/3.5; hw = hh*1.06
    cy = gy - 1.45*hh - 1.05*hh - 0.48*hh
    ex = x - hw*0.13 + look*hw*0.08
    ctx.set_source_rgb(*INK); ctx.set_line_width(hh*0.04)
    ctx.move_to(x - hw*0.5, cy - hh*0.25); ctx.line_to(x + hw*0.5, cy + hh*0.12); ctx.stroke()
    ctx.save(); ctx.translate(ex, cy - hh*0.01); ctx.scale(1, 0.85); ctx.arc(0, 0, hh*0.13, 0, 6.3); ctx.restore(); ctx.fill()

def newspaper(ctx, x, y, w, h, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.rectangle(-w/2, -h/2, w, h); fill_ink(ctx, hexc('#f2ecd9'), 5)
    ctx.rectangle(-w/2 + w*0.08, -h/2 + h*0.06, w*0.84, h*0.1); ctx.set_source_rgb(*hexc('#2c2a2e')); ctx.fill()
    px, py, pw, ph = -w/2 + w*0.08, -h/2 + h*0.22, w*0.84, h*0.42
    ctx.rectangle(px, py, pw, ph); fill_ink(ctx, hexc('#cfc6ae'), 3)
    ctx.save(); ctx.rectangle(px, py, pw, ph); ctx.clip()
    bx, by = px + pw/2, py + ph*0.55
    ctx.move_to(bx + pw*0.3, by)
    for k in range(1, 17):
        a = k*math.pi/8; rr = pw*(0.3 if k % 2 == 0 else 0.16)
        ctx.line_to(bx + rr*math.cos(a), by + rr*math.sin(a)*0.8)
    ctx.close_path(); fill_ink(ctx, hexc('#5a5550'), 3)
    ctx.restore()
    ctx.set_source_rgba(0.2, 0.2, 0.2, 0.45)
    for k in range(5):
        for c in range(2):
            ctx.rectangle(-w/2 + w*0.08 + c*w*0.44, -h/2 + h*(0.70 + k*0.05), w*0.38, h*0.022); ctx.fill()
    ctx.restore()

def office(ctx):
    ctx.set_source_rgb(*hexc('#e2cfa6')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
    ctx.set_source_rgba(*hexc('#c4a878'), 0.55)
    for i in range(-10, 30): ctx.rectangle(i*90, -2000, 36, 6000); ctx.fill()
    ctx.rectangle(-2000, 1560, 5000, 2000); fill_ink(ctx, hexc('#8a5a36'))
    ctx.rectangle(-2000, 1560, 5000, 30); fill_ink(ctx, hexc('#6b4128'), 3)

# ---------------------------------------------------------------- shots
TP0 = 4.0   # hook impact (shot-local)

def s_hook(ctx, t, lt):
    gy = 1250
    cam = (1.0 + lt*0.03, 0, 140)
    layer(ctx, cam, 0.2, lambda: (sky_gold(ctx), cloud(ctx, 120, 260, 1.1), cloud(ctx, 760, 170, 0.9)))
    def far():
        far_hills(ctx, gy - 230)
        mini_crowd(ctx, -300, 1400, gy - 250, 3, 4, 0.9)
    layer(ctx, cam, 0.45, far)
    def mid():
        field(ctx, gy - 140, t)
        track(ctx, gy)
        if lt < TP0:
            d = 400*(1 - lt/TP0)**1.15
            train(ctx, 540 - d, gy, 0.66, 1, RED, RED_T, t, lt*14)
            train(ctx, 540 + d, gy, 0.66, -1, GRN, GRN_T, t, -lt*14)
        else:
            u = lt - TP0; tl = 0.3*sstep(u/0.25)
            train(ctx, 540, gy, 0.66, 1, RED, RED_T, t, 0, tilt=tl, crush=sstep(u/0.2), smoke=False)
            train(ctx, 540, gy, 0.66, -1, GRN, GRN_T, t, 0, tilt=tl, crush=sstep(u/0.2), smoke=False)
            rnd = random.Random(5)
            for k in range(16):
                vx = rnd.uniform(-700, 700); vy = rnd.uniform(-1500, -800)
                iron(ctx, 540 + vx*u, gy - 200 + vy*u + 1300*u*u, 14 + rnd.random()*16, u*6 + k, k % 3)
            boom(ctx, 540, gy - 200, u/1.2, 0.9)
    layer(ctx, cam, 1.0, mid)

def s_town(ctx, t, lt):
    gy = 1300
    k = sstep(lt/5.0)
    cam = (lerp(1.25, 1.02, k), 0, lerp(110, 0, k))
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 150, 300, 1.0), cloud(ctx, 780, 210, 0.8)))
    layer(ctx, cam, 0.45, lambda: far_hills(ctx, gy - 170))
    def pop(t0):
        u = clamp((lt - t0)/0.45)
        return 0 if lt < t0 else sstep(u)*(1 + 0.12*math.sin(u*math.pi))
    def mid():
        field(ctx, gy - 120, t)
        tent(ctx, 540, gy, 440, 400, sc=pop(0.5))
        tent(ctx, 160, gy + 40, 250, 260, '#3f6fb0', sc=pop(1.1))
        tent(ctx, 925, gy + 40, 250, 260, '#3d8a52', sc=pop(1.6))
        # bunting between tents
        if lt > 2.1:
            ctx.set_source_rgb(*INK); ctx.set_line_width(3)
            ctx.move_to(160, gy - 300); ctx.curve_to(300, gy - 250, 420, gy - 260, 540, gy - 420); ctx.stroke()
            ctx.move_to(540, gy - 420); ctx.curve_to(660, gy - 260, 780, gy - 250, 925, gy - 300); ctx.stroke()
            cols = ['#d94b3a', '#f2c230', '#3f6fb0']
            for j in range(12):
                u = j/11; x = lerp(190, 900, u); y = gy - 290 - 110*math.sin(u*math.pi)**4
                ctx.move_to(x - 14, y); ctx.line_to(x + 14, y); ctx.line_to(x, y + 28); ctx.close_path(); fill_ink(ctx, hexc(cols[j % 3]), 2.5)
        # water tank on stilts (pop-up town well)
        sc = pop(2.3)
        if sc > 0:
            ctx.save(); ctx.translate(760, gy + 170); ctx.scale(sc, sc)
            for dx in (-60, 60): ctx.rectangle(dx - 8, -260, 16, 260); fill_ink(ctx, hexc('#7a4a2c'), 3)
            rrect(ctx, -90, -400, 180, 150, 14); fill_ink(ctx, hexc('#a0703e'), 5)
            ctx.restore()
        shadow(ctx, 300, gy + 450, 110)
        person(ctx, 300, gy + 450, 620, '#6b3a3a', 'bowlerm', 'smile', arms=(-0.15, 1.9 + 0.08*math.sin(lt*3)))
    layer(ctx, cam, 1.0, mid)

def s_paint(ctx, t, lt):
    cam = (1.04 + lt*0.035, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx, -400, 800), cloud(ctx, 700, 200, 0.9)))
    def mid():
        field(ctx, 640, t)
        track(ctx, 1080); track(ctx, 1640)
        p1 = sstep((lt - 0.2)/1.6); p2 = sstep((lt - 1.4)/1.6)
        ox = train(ctx, 690, 1080, 0.72, 1, RED, RED_T, t, 0, paint=p1)
        ox2 = train(ctx, 410, 1640, 0.72, -1, GRN, GRN_T, t, 0, paint=p2)
        # sparkles sweep along each engine as the colour lands
        for p, oy, xa, xb in ((p1, 1080, 690 - 470, 690), (p2, 1640, 410, 410 + 470)):
            if 0.05 < p < 0.98 or (p >= 0.98 and int(t*4) % 2 == 0):
                for j in range(3):
                    x = lerp(xa, xb, (p + j*0.33) % 1); y = oy - 200 + 60*math.sin(j*2 + t*5)
                    ctx.move_to(x, y - 26); ctx.line_to(x + 7, y - 7); ctx.line_to(x + 26, y); ctx.line_to(x + 7, y + 7)
                    ctx.line_to(x, y + 26); ctx.line_to(x - 7, y + 7); ctx.line_to(x - 26, y); ctx.line_to(x - 7, y - 7); ctx.close_path()
                    fill_ink(ctx, (1, 0.97, 0.75), 2.5)
    layer(ctx, cam, 1.0, mid)

def s_mech(ctx, t, lt):
    cam = (1.04 + lt*0.035, 0, 60)
    layer(ctx, cam, 0.2, lambda: sky_day(ctx, -400, 900))
    def mid():
        field(ctx, 1000, t)
        track(ctx, 1420)
        loco(ctx, 470, 1420, 1.3, RED, RED_T, 1, t)
        # pressure gauge on the boiler
        gx, gy_ = 560, 1170
        ctx.arc(gx, gy_, 62, 0, 6.3); fill_ink(ctx, hexc('#f2ecd9'), 6)
        ctx.set_source_rgb(*INK)
        for k in range(7):
            a = math.pi*0.8 + k*math.pi*1.4/6
            ctx.move_to(gx + math.cos(a)*44, gy_ + math.sin(a)*44); ctx.line_to(gx + math.cos(a)*56, gy_ + math.sin(a)*56)
            ctx.set_line_width(4); ctx.stroke()
        a = math.pi*1.55 + 0.06*math.sin(t*9)
        ctx.move_to(gx, gy_); ctx.line_to(gx + math.cos(a)*46, gy_ + math.sin(a)*46); ctx.set_source_rgb(*hexc('#b5382c')); ctx.set_line_width(7); ctx.stroke()
        ctx.arc(gx, gy_, 9, 0, 6.3); ctx.set_source_rgb(*INK); ctx.fill()
        nod = 0.05*math.sin(lt*7)
        def wrench(c2, ex, ey, hh):
            c2.move_to(ex, ey); c2.line_to(ex + 10, ey - 90); c2.set_source_rgb(*INK); c2.set_line_width(14); c2.stroke()
            c2.move_to(ex, ey); c2.line_to(ex + 10, ey - 90); c2.set_source_rgb(*hexc('#9aa0aa')); c2.set_line_width(7); c2.stroke()
            c2.arc(ex + 12, ey - 100, 18, 0, 6.3); fill_ink(c2, hexc('#9aa0aa'), 4)
        for x, face, lean, kw in ((190, 'smile', nod, dict(prop=wrench)), (470, 'smile', -nod, {}), (840, 'scared', 0.0, dict(arms=(-2.0, 2.0))) ):
            shadow(ctx, x, 1830, 90)
            person(ctx, x, 1830, 500, '#3e5f86', 'cap', face, lean=lean, look=1 if x < 600 else -1, **kw)
    layer(ctx, cam, 1.0, mid)

def s_crowd(ctx, t, lt):
    cam = (1.02 + lt*0.03, 0, lerp(80, -40, sstep(lt/5)))
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx, -400, 900), cloud(ctx, 160, 220, 1.0), cloud(ctx, 820, 330, 0.8)))
    def far():
        far_hills(ctx, 820)
        tent(ctx, 260, 860, 200, 200, sc=1.0); tent(ctx, 820, 870, 180, 180, '#3f6fb0', sc=1.0)
        mini_crowd(ctx, -400, 1500, 880, 5, 9, 1.0, 6, t)
    layer(ctx, cam, 0.45, far)
    def mid():
        ctx.rectangle(-3000, 1050, 9000, 4000); fill_ink(ctx, hexc(GRASS), 5)
        mini_crowd(ctx, -400, 1500, 1110, 4, 2, 1.5, 8, t)
        cols = ['#41506b', '#7a4a6b', '#3d6b52', '#a65b3c', '#5c7fa3', '#c9665a']
        hats = ['cap', 'bonnet', 'bowler', 'cap', 'bowlerm', 'bonnet']
        for i in range(5):
            x = 130 + i*205; b = 10*abs(math.sin(t*5 + i))
            person(ctx, x, 1470 - b, 330, cols[(i + 2) % 6], hats[(i + 3) % 6], 'smile', arms=(-0.15, 0.15),
                   blink=((int(t*10) + i*7) % 23 == 0))
        for i in range(4):
            x = 180 + i*240; wave = 2.4 + 0.25*math.sin(t*7 + i) if i % 2 == 0 else 0.1
            shadow(ctx, x, 1880, 90)
            person(ctx, x, 1880, 520, cols[i], hats[i], 'smile', arms=(0.05, wave if wave > 1 else -0.05), look=0.5*math.sin(i))
    layer(ctx, cam, 1.0, mid)

def s_charge(ctx, t, lt):
    gy = 1350
    split = 2.4
    if lt < split:
        cam = (1.05 + lt*0.03, 0, 100)
        layer(ctx, cam, 0.2, lambda: sky_gold(ctx))
        layer(ctx, cam, 0.45, lambda: far_hills(ctx, gy - 230))
        def mid():
            field(ctx, gy - 140, t); track(ctx, gy)
            front = 520 + 30*lt + 75*lt*lt
            ox = train(ctx, front, gy, 0.7, 1, RED, RED_T, t, lt*lt*4)
            # crewman jumps from the cab and runs off
            cabx = ox - 235*0.7; caby = gy - 150
            tj = 0.8
            if lt < tj:
                pass
            elif lt < tj + 0.5:
                u = (lt - tj)/0.5
                x0 = 520 + 30*tj + 75*tj*tj - 238 - 165
                x = lerp(x0, 150, u); y = lerp(caby + 60, gy + 120, u) - 110*math.sin(u*math.pi)
                person(ctx, x, y, 300, '#3e5f86', 'cap', 'scared', arms=(-2.4, 2.4), lean=-0.3*u)
            else:
                u = lt - tj - 0.5
                x = 150 - 260*u
                shadow(ctx, x, gy + 120, 60)
                person(ctx, x, gy + 120, 300, '#3e5f86', 'cap', 'smile', run=lt*14, lean=-0.15, look=-1)
        layer(ctx, cam, 1.0, mid)
    else:
        u = lt - split; v = 2200
        cam = (1.1 + u*0.04, 0, 80)
        layer(ctx, cam, 0.2, lambda: sky_gold(ctx))
        def far():
            ctx.save(); ctx.translate(-(u*v*0.12) % 900, 0)
            far_hills(ctx, gy - 230); ctx.restore()
        layer(ctx, cam, 0.45, far)
        def mid():
            field(ctx, gy - 140, t, scroll=u*v)
            track(ctx, gy, scroll=u*v)
            jig = 4*math.sin(t*40)
            train(ctx, 860, gy + jig*0.3, 0.75, 1, RED, RED_T, t, u*30, ncars=4)
            sx, sy = stack_pos(860 - 340*0.75, gy, 0.75, 1)
            smoke_trail(ctx, sx, sy, 0.9, t*2.2, 1, drift=900, a=0.6)
            ctx.set_source_rgba(1, 1, 1, 0.7); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            for k in range(9):
                x = 1100 - ((u*1800 + k*260) % 1400); y = 700 + k*90
                ctx.move_to(x, y); ctx.line_to(x - 160, y); ctx.stroke()
        layer(ctx, cam, 1.0, mid)

def s_snap(ctx, t, lt):
    gy = 1350
    tm = 0.35
    te = char_t(6, "both") - T[6] + 0.25
    cam = (1.12 + lt*0.04, 0, 40)
    layer(ctx, cam, 0.2, lambda: sky_gold(ctx))
    layer(ctx, cam, 0.45, lambda: far_hills(ctx, gy - 230))
    def mid():
        field(ctx, gy - 140, t); track(ctx, gy)
        if lt < tm:
            d = (tm - lt)*1000
            train(ctx, 540 - d, gy, 0.6, 1, RED, RED_T, t, lt*30)
            train(ctx, 540 + d, gy, 0.6, -1, GRN, GRN_T, t, -lt*30)
        else:
            u = lt - tm
            tl = 0.32*sstep(u/0.3); cr = sstep(u/0.2)
            if lt < te + 0.15:
                train(ctx, 540, gy, 0.6, 1, RED, RED_T, t, 0, tilt=tl, crush=cr, smoke=False)
                train(ctx, 540, gy, 0.6, -1, GRN, GRN_T, t, 0, tilt=tl, crush=cr, smoke=False)
                steam(ctx, 540, gy - 230, 120 + 200*u, 0.8, 3)
            else:
                # wreck: boxcars piled, engines torn open
                for dd, col, tr in ((1, RED, RED_T), (-1, GRN, GRN_T)):
                    train(ctx, 540, gy, 0.6, dd, col, tr, t, 0, tilt=0.32, crush=1.0, smoke=False)
            ue = lt - te
            if ue > 0:
                steam(ctx, 540, gy - 350 - ue*200, 300 + 600*sstep(ue/1.0), 0.85*clamp(2.5 - ue), 7)
                boom(ctx, 540, gy - 260, ue/1.4, 1.5)
                rnd = random.Random(13)
                for k in range(30):
                    vx = rnd.uniform(-1300, 1300); vy = rnd.uniform(-2200, -900)
                    iron(ctx, 540 + vx*ue, gy - 260 + vy*ue + 1100*ue*ue, 16 + rnd.random()*26, ue*(4 + k % 3), k % 3)
    layer(ctx, cam, 1.0, mid)

def s_debris(ctx, t, lt):
    gy = 1500
    cam = (1.02 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky_gold(ctx, -600, 1500))
    layer(ctx, cam, 0.45, lambda: far_hills(ctx, gy - 330))
    def mid():
        field(ctx, gy - 220, t); track(ctx, gy - 120, -3000, 400)
        # smoke column over the wreck at left
        for k in range(7):
            ctx.arc(150 + 70*math.sin(k*1.7 + t), gy - 200 - k*170 - lt*40, 130 + k*30, 0, 6.3)
            ctx.set_source_rgba(0.55, 0.53, 0.55, 0.7); ctx.fill()
        boom(ctx, 150, gy - 220, 0.35 + 0.05*math.sin(t*9), 0.8)
        rope_line(ctx, 360, 1300, gy + 40)
        cols = ['#41506b', '#7a4a6b', '#3d6b52', '#a65b3c', '#5c7fa3']
        hats = ['cap', 'bonnet', 'bowler', 'cap', 'bonnet']
        for i in range(3):
            x = 520 + i*175; duck = 0.1*sstep((lt - 0.4 - i*0.1)/0.4)
            person(ctx, x, gy + 230 + (i % 2)*40, 380, cols[i], hats[i], 'scared', arms=(-2.5, 2.5), lean=duck, look=-1)
        rnd = random.Random(17)
        for k in range(22):
            t0 = rnd.uniform(-0.6, 2.6); u = lt - t0
            if u < 0 or u > 1.6: continue
            vx = rnd.uniform(500, 1100); vy = rnd.uniform(-1500, -900)
            x = 150 + vx*u; y = gy - 260 + vy*u + 700*u*u
            iron(ctx, x, y, 18 + rnd.random()*22, u*6 + k, k % 3)
    layer(ctx, cam, 1.0, mid)

def s_photo(ctx, t, lt):
    gy = 1720
    th = 0.75
    hit = lt > th
    cam = (1.06 + lt*0.04, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky_gold(ctx, -600, 1500))
    def mid():
        field(ctx, 1150, t)
        for k in range(4):
            ctx.arc(120 + 60*math.sin(k + t), 1000 - k*150, 120 + k*20, 0, 6.3); ctx.set_source_rgba(0.55, 0.53, 0.55, 0.6); ctx.fill()
        # tripod camera
        cx, cy = 430, 1360
        ctx.set_source_rgb(*INK); ctx.set_line_width(10)
        for d in (-80, 0, 80): ctx.move_to(cx, cy); ctx.line_to(cx + d, gy); ctx.stroke()
        rrect(ctx, cx - 70, cy - 130, 170, 130, 10); fill_ink(ctx, hexc('#6b4a33'), 5)
        ctx.move_to(cx - 70, cy - 120); ctx.line_to(cx - 150, cy - 100); ctx.line_to(cx - 150, cy - 30); ctx.line_to(cx - 70, cy - 10); ctx.close_path()
        fill_ink(ctx, hexc('#2c2a2e'), 5)
        ctx.arc(cx - 160, cy - 65, 30, 0, 6.3); fill_ink(ctx, hexc('#9fc0d8'), 4)
        lean = -0.18*sstep((lt - th)/0.25)
        shadow(ctx, 720, gy, 100)
        person(ctx, 720, gy, 560, '#5b4a3c', 'bowler', 'shock' if hit else 'neutral', lean=lean,
               arms=(-2.55, 0.2) if hit else (-0.6, 0.15), look=-1)
        if not hit:
            u = lt/th
            iron(ctx, lerp(-80, 690, u), lerp(700, 1040, u) - 80*math.sin(u*math.pi), 34, lt*14, 1)
        else:
            u = lt - th
            if u < 0.35:
                r = 60 + 160*u
                ctx.move_to(660 + r, 1050)
                for k in range(1, 17):
                    a = k*math.pi/8; rr = r*(1 if k % 2 == 0 else 0.45)
                    ctx.line_to(660 + rr*math.cos(a), 1050 + rr*math.sin(a))
                ctx.close_path(); ctx.set_source_rgba(1, 0.95, 0.6, 1 - u/0.35); ctx.fill()
            iron(ctx, 600 - 300*u, 1100 + 900*u*u, 34, 3 + u*10, 1)
    layer(ctx, cam, 1.0, mid)

def s_lucky(ctx, t, lt):
    cam = (1.0 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky_gold(ctx, -600, 900))
    def mid():
        field(ctx, 520, t)
        track(ctx, 760)
        for dd, col, tr in ((1, RED, RED_T), (-1, GRN, GRN_T)):
            train(ctx, 540, 760, 0.32, dd, col, tr, t, 0, tilt=0.32, crush=1.0, smoke=False, ncars=4)
        for k in range(5):
            ctx.arc(540 + 40*math.sin(k + t), 600 - k*90 - lt*20, 60 + k*14, 0, 6.3); ctx.set_source_rgba(0.55, 0.53, 0.55, 0.6); ctx.fill()
        # the long gap: a two-headed arrow from the track to the rope
        g = sstep((lt - 0.3)/1.0)
        y0, y1 = 860, lerp(860, 1480, g)
        ctx.set_source_rgb(*hexc('#f4efe2')); ctx.set_line_width(12); ctx.set_dash([30, 22]); ctx.move_to(540, y0); ctx.line_to(540, y1); ctx.stroke(); ctx.set_dash([])
        for yy, s in ((y0, -1), (y1, 1)):
            if g > 0.05:
                ctx.move_to(540, yy + s*10); ctx.line_to(500, yy - s*40); ctx.line_to(580, yy - s*40); ctx.close_path(); fill_ink(ctx, hexc('#f4efe2'), 4)
        rope_line(ctx, -100, 1200, 1560)
        mini_crowd(ctx, -100, 1200, 1640, 6, 3, 2.0, 4, t)
    layer(ctx, cam, 1.0, mid)

def s_unlucky(ctx, t, lt):
    gy = 1500
    cam = (1.04 + lt*0.035, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky_gold(ctx, -600, 1500))
    def mid():
        field(ctx, 1150, t)
        rope_line(ctx, -100, 1200, 1250)
        cols = ['#41506b', '#7a4a6b', '#3d6b52', '#a65b3c']
        hats = ['cap', 'bonnet', 'bowler', 'bonnet']
        for i in range(3):
            x = 150 + i*290 + lt*60
            shadow(ctx, x, gy + 220 + (i % 2)*60, 80)
            person(ctx, x, gy + 220 + (i % 2)*60, 430, cols[i], hats[i], 'scared', run=lt*13 + i, lean=0.12, arms=(-2.6, 2.6))
        for k, (x, t0) in enumerate(((330, 0.25), (760, 0.85), (520, 1.45))):
            u = lt - t0; yl = gy + 170 + k*25
            if u < 0:
                ctx.save(); ctx.translate(x, yl); ctx.scale(1, 0.2); ctx.arc(0, 0, 60*clamp(1 + u), 0, 6.3); ctx.restore()
                ctx.set_source_rgba(0.1, 0.08, 0.2, 0.25*clamp(1 + u)); ctx.fill()
                iron(ctx, x + 300*u, yl + 1800*u*abs(u)*-1 + 0, 50, u*8, 0 if k != 1 else 2)
            else:
                iron(ctx, x, yl - 30, 50, 0.4 + k, 0 if k != 1 else 2)
                if u < 0.5:
                    for j in range(6):
                        a = math.pi + j*math.pi/5
                        ctx.arc(x + math.cos(a)*90*(0.4 + u*2), yl - 10 + math.sin(a)*50*(0.4 + u*2), 12, 0, 6.3)
                        ctx.set_source_rgba(*hexc(DIRT), 1 - u*2); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_soda(ctx, t, lt):
    tc = char_t(11, "crack") - T[11] + 0.1
    cam = (1.06 + lt*0.035, 0, 0)
    def mid():
        office(ctx)
        shaking = lt < tc - 0.3
        sh = 0.45*math.sin(lt*22) if shaking else 0.0
        popped = lt > tc
        def bottle(c2, ex, ey, hh):
            c2.save(); c2.translate(ex, ey); c2.rotate(sh*0.4)
            c2.move_to(-60, 120); c2.line_to(-60, -120); c2.curve_to(-60, -190, -26, -200, -26, -250); c2.line_to(26, -250)
            c2.curve_to(26, -200, 60, -190, 60, -120); c2.line_to(60, 120); c2.close_path()
            fill_ink(c2, hexc('#7fc2a0'), 6)
            c2.rectangle(-56, -60, 112, 70); c2.set_source_rgb(*hexc('#c9362c')); c2.fill()
            rnd = random.Random(2)
            for k in range(18):
                yy = 110 - ((lt*(260 if shaking else 120) + rnd.random()*360) % 360)
                c2.arc(rnd.uniform(-40, 40), yy, 5 + rnd.random()*6, 0, 6.3); c2.set_source_rgba(1, 1, 1, 0.8); c2.fill()
            if not popped:
                c2.rectangle(-32, -272, 64, 26); fill_ink(c2, hexc('#d9a441'), 4)
            c2.restore()
        person(ctx, 540, 1980, 1050, '#3d6b52', None, 'scared' if lt > tc - 0.4 else 'smile', arms=(-0.2, 1.9 + sh*0.3), legs_hidden=1, look=0.5)
        hh = 1050/3.5; tw = hh*0.82
        sx = 540 + tw*0.42; sy = 1980 - 2.5*hh + hh*0.18
        ang = 0.35 + 1.9 + sh*0.3
        bx = sx + math.sin(ang)*hh*1.15; by = sy + math.cos(ang)*hh*1.15
        bottle(ctx, bx, by - 60, hh)
        if popped:
            u = lt - tc
            capx = bx + 200*u; capy = by - 330 - 900*u + 1200*u*u
            ctx.rectangle(capx - 32, capy, 64, 26); fill_ink(ctx, hexc('#d9a441'), 4)
            rnd = random.Random(8)
            for k in range(40):
                ang2 = -math.pi/2 + rnd.uniform(-0.6, 0.6); sp = rnd.uniform(500, 1400)
                x = bx + math.cos(ang2)*sp*u; y = by - 330 + math.sin(ang2)*sp*u + 900*u*u
                ctx.arc(x, y, 10 + rnd.random()*12, 0, 6.3); fill_ink(ctx, (0.93, 0.97, 0.95), 2.5)
        ctx.rectangle(-200, 1600, 1480, 60); fill_ink(ctx, hexc('#a0703e'), 5)
        ctx.rectangle(-200, 1660, 1480, 400); fill_ink(ctx, hexc('#7a4a2c'), 5)
    layer(ctx, cam, 1.0, mid)

def s_boiler(ctx, t, lt):
    tc = char_t(12, "Crack it") - T[12] + 0.2
    tb = tc + 0.55
    cam = (1.02 + lt*0.025, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#2b2f3a')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.04)
        for i in range(-10, 30): ctx.rectangle(i*90, -2000, 36, 6000); ctx.fill()
        # firebox
        ctx.rectangle(150, 1430, 780, 200); fill_ink(ctx, hexc('#3a2a22'), 6)
        for k in range(7):
            x = 200 + k*105; h = 90 + 40*math.sin(t*9 + k*1.7)
            ctx.move_to(x - 40, 1600); ctx.curve_to(x - 30, 1600 - h*0.6, x - 5, 1600 - h*0.8, x, 1600 - h)
            ctx.curve_to(x + 5, 1600 - h*0.8, x + 30, 1600 - h*0.6, x + 40, 1600); ctx.close_path()
            ctx.set_source_rgb(1, 0.6 + 0.2*(k % 2), 0.15); ctx.fill()
        # boiler shell (cutaway)
        rrect(ctx, 110, 860, 860, 560, 240); fill_ink(ctx, hexc('#8a9099'), 10)
        ctx.save(); rrect(ctx, 150, 900, 780, 480, 210); ctx.clip()
        ctx.set_source_rgb(*hexc('#1d2530')); ctx.paint()
        wob = 8*math.sin(t*6)
        ctx.rectangle(100, 990 + wob, 900, 500)
        g = cairo.LinearGradient(0, 990, 0, 1400); g.add_color_stop_rgb(0, *hexc('#5aa6d8')); g.add_color_stop_rgb(1, *hexc('#2f6c9e'))
        ctx.set_source(g); ctx.fill()
        rnd = random.Random(1)
        for k in range(26):
            x = 170 + rnd.random()*740; y = 1380 - ((lt*200 + rnd.random()*400) % 400)
            ctx.arc(x, y, 6 + rnd.random()*8, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.6); ctx.fill()
        ctx.restore()
        rrect(ctx, 150, 900, 780, 480, 210); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        # rivets
        ctx.set_source_rgb(*hexc('#5a5f68'))
        for k in range(14): ctx.arc(200 + k*52, 880, 6, 0, 6.3); ctx.fill(); ctx.arc(200 + k*52, 1400, 6, 0, 6.3); ctx.fill()
        # pressure squeezing in: arrows around the shell
        pa = clamp(lt/0.8)*(1 if lt < tb else 0)
        if pa > 0:
            pul = 10*math.sin(t*8)
            for (x, y, a) in ((540, 700, math.pi/2), (540, 1680, -math.pi/2)):
                ctx.save(); ctx.translate(x + math.cos(a)*pul, y + math.sin(a)*pul); ctx.rotate(a)
                ctx.move_to(-70, -18); ctx.line_to(20, -18); ctx.line_to(20, -42); ctx.line_to(80, 0); ctx.line_to(20, 42); ctx.line_to(20, 18); ctx.line_to(-70, 18); ctx.close_path()
                ctx.set_source_rgba(*hexc('#f2c230'), pa); ctx.fill_preserve(); ctx.set_source_rgba(*INK, pa); ctx.set_line_width(5); ctx.stroke()
                ctx.restore()
        # crack
        if lt > tc:
            g2 = sstep((lt - tc)/0.3)
            ctx.set_source_rgb(*INK); ctx.set_line_width(10)
            pts = [(760, 870), (735, 930), (770, 990), (740, 1050)]
            ctx.move_to(*pts[0])
            for p in pts[1:int(1 + g2*3)]: ctx.line_to(*p)
            ctx.stroke()
        if lt > tb:
            u = lt - tb
            R = 120 + 1500*sstep(u/2.2)
            rnd = random.Random(4)
            for k in range(16):
                a = rnd.random()*6.3; d = rnd.random()*R*0.5
                ctx.arc(750 + math.cos(a)*d - R*0.2, 950 + math.sin(a)*d*0.8 - R*0.25, R*(0.3 + 0.2*rnd.random()), 0, 6.3)
                ctx.set_source_rgba(0.97, 0.97, 0.99, 0.95); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_quiet(ctx, t, lt):
    cam = (1.04 + lt*0.02, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky(ctx, '#3b3a6b', '#e3a07a', -600, 1100))
    def mid():
        field(ctx, 960, 0)
        ctx.set_source_rgba(0.1, 0.08, 0.2, 0.25); ctx.rectangle(-2000, 960, 5000, 3000); ctx.fill()
        track(ctx, 1080)
        for dd in (1, -1):
            train(ctx, 540, 1080, 0.3, dd, '#4a4450', '#3a3440', t, 0, tilt=0.32, crush=1.0, smoke=False, ncars=5, carcol='#4a3a3a')
        ctx.set_source_rgba(0.75, 0.73, 0.78, 0.35); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(540, 980)
        for k in range(1, 12): ctx.line_to(540 + 30*math.sin(k*0.8 + t*0.8), 980 - k*45)
        ctx.stroke()
        rope_line(ctx, -100, 1200, 1420, 60)
        # a lone hat in the grass
        ctx.save(); ctx.translate(700, 1700)
        ctx.save(); ctx.scale(1, 0.25); ctx.arc(0, 0, 90, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#2c2a2e'), 5)
        ctx.arc(0, -10, 58, math.pi, 2*math.pi); ctx.close_path(); fill_ink(ctx, hexc('#2c2a2e'), 5)
        ctx.restore()
    layer(ctx, cam, 1.0, mid)

def s_pay(ctx, t, lt):
    tpass = char_t(14, "free train") - T[14]
    cam = (1.02 + lt*0.02, 0, 0)
    def mid():
        office(ctx)
        # window
        rrect(ctx, 120, 420, 300, 380, 10); fill_ink(ctx, hexc('#9fc6e6'), 6)
        ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.move_to(270, 420); ctx.line_to(270, 800); ctx.move_to(120, 610); ctx.line_to(420, 610); ctx.stroke()
        # official behind the desk
        person(ctx, 290, 1700, 820, '#2f3a4f', 'topm', 'stern', legs_hidden=1, arms=(-0.2, 1.3), look=1)
        ctx.rectangle(-100, 1380, 720, 44); fill_ink(ctx, hexc('#a0703e'), 5)
        ctx.rectangle(-60, 1424, 640, 500); fill_ink(ctx, hexc('#7a4a2c'), 5)
        for k in range(3): ctx.rectangle(60, 1340 - k*14, 120, 30); fill_ink(ctx, hexc('#f2ecd9'), 3)
        # envelope travelling to the photographer
        u = sstep((lt - 0.4)/1.3)
        ex, ey = lerp(540, 650, u), lerp(1260, 1320, u)
        rrect(ctx, ex - 60, ey - 40, 120, 80, 6); fill_ink(ctx, hexc('#f2ecd9'), 4)
        for j in range(3):
            ctx.rectangle(ex - 40 + j*14, ey - 62 - j*4, 50, 30); fill_ink(ctx, hexc('#7fae55'), 2.5)
        shadow(ctx, 770, 1760, 100)
        person(ctx, 770, 1760, 560, '#5b4a3c', 'bowler', 'smile' if lt > 1.8 else 'neutral', arms=(-0.9, 0.2), look=-1)
        eye_patch(ctx, 770, 1760, 560, -1)
        if lt > tpass:
            a = sstep((lt - tpass)/0.3)
            ctx.save(); ctx.translate(880, 1100); ctx.rotate(0.15); ctx.scale(a, a)
            rrect(ctx, -80, -50, 160, 100, 10); fill_ink(ctx, hexc('#f2c230'), 5)
            ctx.scale(0.18, 0.18); loco(ctx, 0, 200, 1.0, RED, RED_T, 1, t)
            ctx.restore()
    layer(ctx, cam, 1.0, mid)

def s_crush(ctx, t, lt):
    tr = char_t(15, "rehired") - T[15]
    morning = lt > tr
    cam = (1.05 + lt*0.03, 0, 0)
    if not morning:
        layer(ctx, cam, 0.2, lambda: sky(ctx, '#3b3a6b', '#e3a07a', -600, 1300))
    else:
        layer(ctx, cam, 0.2, lambda: (sky(ctx, '#3e7fd2', '#b8d0ec', -600, 1300), cloud(ctx, 150, 260, 1.0), cloud(ctx, 800, 360, 0.8)))
    def mid():
        street(ctx, 1450)
        # depot building
        ctx.rectangle(-100, 720, 760, 730); fill_ink(ctx, hexc('#c9a46a'), 6)
        ctx.move_to(-140, 730); ctx.line_to(260, 560); ctx.line_to(700, 730); ctx.close_path(); fill_ink(ctx, hexc('#7a3a2c'), 6)
        for wx in (40, 360): ctx.rectangle(wx, 860, 130, 180); fill_ink(ctx, hexc('#ffd27a') if not morning else hexc('#3b4a63'), 5)
        rrect(ctx, 200, 1170, 120, 280, 8); fill_ink(ctx, hexc('#4a3226'), 5)
        if not morning:
            person(ctx, 330, 1720, 560, '#2f3a4f', 'topm', 'stern', arms=(-0.2, 2.0), look=1)
            def box(c2, ex, ey, hh): rrect(c2, ex - 70, ey - 40, 140, 100, 8); fill_ink(c2, hexc('#a0703e'), 4)
            x = 760 + lt*60
            shadow(ctx, x, 1760, 100)
            person(ctx, x, 1760, 600, '#6b3a3a', 'bowlerm', 'bored', run=lt*6, arms=(-0.5, -0.6), prop=box, look=1)
        else:
            u = lt - tr
            person(ctx, 300, 1720, 560, '#2f3a4f', 'topm', 'smile', arms=(-0.2, 1.4), look=1)
            for k in range(3): newspaper(ctx, 450 + k*10, 1700 - k*24, 180, 56, 0)
            shadow(ctx, 600, 1760, 100)
            person(ctx, 600, 1760, 600, '#6b3a3a', 'bowlerm', 'smile', arms=(-0.3, 2.0), look=1)
            hh = 600/3.5
            newspaper(ctx, 600 + 1.15*hh + 20, 1760 - 3.13*hh - 150 - 30*sstep(u/0.3), 300, 400, 0.08)
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_town), (T[2]-0.1, s_paint), (T[3]-0.1, s_mech), (T[4]-0.1, s_crowd),
         (T[5]-0.1, s_charge), (T[6]-0.1, s_snap), (T[7]-0.1, s_debris), (T[8]-0.1, s_photo),
         (T[9]-0.1, s_lucky), (T[10]-0.1, s_unlucky), (T[11]-0.1, s_soda), (T[12]-0.1, s_boiler),
         (T[13]-0.1, s_quiet), (T[14]-0.1, s_pay), (T[15]-0.1, s_crush), (END, None)]

_tm = T[6] - 0.1 + 0.35
_te = char_t(6, "both") + 0.15
_tph = T[8] - 0.1 + 0.75
_tcr = char_t(12, "Crack it") + 0.1
KICKS += [(TP0, 22), (TP0 + 0.15, 12), (_tm, 16), (_te, 26), (_te + 0.2, 14), (_tph, 14),
          (T[10] - 0.1 + 0.25, 12), (T[10] - 0.1 + 0.85, 12), (T[10] - 0.1 + 1.45, 12),
          (char_t(11, "crack") + 0.0, 9), (_tcr + 0.55, 16), (T[5] - 0.1 + 2.4, 6)]
RUMBLE = [(TP0, TP0 + 1.2, 6), (T[5] - 0.1 + 2.4, T[6] - 0.1, 4), (_te, _te + 2.4, 8), (_tcr + 0.55, _tcr + 2.0, 5)]
