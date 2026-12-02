# ---------------------------------------------------------------- story: The Vasa (Stockholm, 1628)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)

FLASH_AT = [T[1] - 0.05]
KICKS = []
RUMBLE = []
WOOD = hexc('#8a5a34'); WOOD_D = hexc('#5e3a22'); GOLD = hexc('#e0b04a'); SEA = hexc('#3f6f94')

def sky_day(ctx, y0=-700, y1=1300): sky(ctx, '#3e7fd2', '#b8d0ec', y0, y1)

def crown(ctx, x, gy, ht, lean=0.0):
    hh = ht/3.5; hy = gy - 1.45*hh - 1.05*hh - 0.48*hh
    ctx.save(); ctx.translate(x, gy); ctx.rotate(lean); ctx.translate(-x, -gy)
    w = hh*0.7; y = hy - hh*0.45
    ctx.move_to(x - w/2, y); ctx.line_to(x - w/2, y - hh*0.35); ctx.line_to(x - w/4, y - hh*0.18); ctx.line_to(x, y - hh*0.42)
    ctx.line_to(x + w/4, y - hh*0.18); ctx.line_to(x + w/2, y - hh*0.35); ctx.line_to(x + w/2, y); ctx.close_path()
    fill_ink(ctx, GOLD, max(3, hh*0.05), PLUM)
    ctx.restore()

def king(ctx, x, gy, ht, face='smile', **kw):
    person(ctx, x, gy, ht, '#3b3f8f', None, face, **kw)
    crown(ctx, x, gy, ht, kw.get('lean', 0.0))

def water(ctx, wl, t, a=1.0, x0=-3000, x1=6000, deep=2500):
    ctx.rectangle(x0, wl, x1 - x0, deep)
    g = cairo.LinearGradient(0, wl, 0, wl + 1200); g.add_color_stop_rgba(0, *hexc('#4f86a8'), a); g.add_color_stop_rgba(1, *hexc('#1f3d5c'), a)
    ctx.set_source(g); ctx.fill()
    ctx.set_source_rgba(1, 1, 1, 0.45*a); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(14):
        xx = ((k*233 + t*40) % 1800) - 400; yy = wl + 30 + (k*53 % 260)
        ctx.move_to(xx, yy); ctx.line_to(xx + 70, yy); ctx.stroke()
    ctx.move_to(x0, wl)
    for i in range(0, int(x1 - x0) + 1, 40): ctx.line_to(x0 + i, wl + 6*math.sin(i*0.03 + t*2.5))
    ctx.set_source_rgba(*INK, a); ctx.set_line_width(5); ctx.stroke()

def ship(ctx, x, wl, s=1.0, tilt=0.0, sink=0.0, deck2=1.0, sails=0.0, wind=0.0, t=0.0, flood=0.0, masts=True):
    """Vasa, bow to the right. origin at waterline centre."""
    ctx.save(); ctx.translate(x, wl + sink); ctx.rotate(tilt); ctx.scale(s, s)
    if masts:
        for mx, mh in ((-230, 760), (20, 900), (250, 720)):
            ctx.rectangle(mx - 12, -mh, 24, mh - 200); fill_ink(ctx, WOOD_D, 5)
            ctx.rectangle(mx - 40, -mh + 120, 80, 18); fill_ink(ctx, WOOD_D, 4)
            for k, (yy, w) in enumerate(((-mh + 150, 230), (-mh + 420, 290))):
                b = 25 + 70*sails + 15*math.sin(t*3 + k)*sails
                ctx.move_to(mx - w/2, yy); ctx.line_to(mx + w/2, yy)
                ctx.curve_to(mx + w/2 + b*0.6, yy + 110, mx + w/2 + b*0.3, yy + 200, mx + w/2 - 10, yy + 240)
                ctx.line_to(mx - w/2 + 10, yy + 240)
                ctx.curve_to(mx - w/2 + b*0.3, yy + 200, mx - w/2 + b*0.6, yy + 110, mx - w/2, yy)
                ctx.close_path(); fill_ink(ctx, hexc('#efe6d0'), 5)
            # pennant
            ctx.move_to(mx, -mh); ctx.line_to(mx - 120 - 40*wind, -mh + 15 + 12*math.sin(t*6)); ctx.line_to(mx, -mh + 35); ctx.close_path()
            fill_ink(ctx, hexc('#2f5fb0'), 3)
    # hull
    ctx.move_to(-470, -330); ctx.line_to(-380, -330); ctx.line_to(-370, -270)
    ctx.curve_to(-100, -255, 200, -250, 360, -230); ctx.line_to(470, -260)
    ctx.curve_to(450, -100, 380, 40, 260, 110); ctx.curve_to(80, 150, -250, 150, -400, 90)
    ctx.curve_to(-460, 0, -480, -200, -470, -330); ctx.close_path()
    g = cairo.LinearGradient(0, -330, 0, 150); g.add_color_stop_rgb(0, *mixc(WOOD, (1, 1, 1), 0.1)); g.add_color_stop_rgb(1, *mixc(WOOD_D, (0.1, 0.1, 0.25), 0.3))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    # planks + gold trim
    ctx.set_source_rgba(0, 0, 0, 0.22); ctx.set_line_width(3)
    for yy in (-120, -40, 40):
        ctx.move_to(-440, yy); ctx.curve_to(-100, yy + 10, 200, yy + 5, 430, yy - 30); ctx.stroke()
    ctx.set_source_rgb(*GOLD); ctx.set_line_width(9)
    ctx.move_to(-470, -300); ctx.curve_to(-100, -235, 200, -230, 440, -235); ctx.stroke()
    # stern statues
    for k in range(3):
        ctx.arc(-430 + k*28, -290 + k*6, 11, 0, 6.3); fill_ink(ctx, GOLD, 3)
    # gun ports: lower row always, upper row with deck2
    rows = [(-80, 1.0), (-180, deck2)]
    for ry, a in rows:
        if a <= 0: continue
        for k in range(8):
            px = -330 + k*90; py = ry + (px/430)**2*-20
            ctx.rectangle(px - 20, py - 22, 40, 40)
            ctx.set_source_rgba(*hexc('#c9362c'), a); ctx.fill_preserve(); ctx.set_source_rgba(*INK, a); ctx.set_line_width(4); ctx.stroke()
            ctx.rectangle(px - 9, py - 9, 18, 14); ctx.set_source_rgba(0.1, 0.1, 0.1, a); ctx.fill()
            ctx.move_to(px, py - 2); ctx.line_to(px + 34*a, py - 2); ctx.set_source_rgba(*hexc('#7a6a52'), a); ctx.set_line_width(12); ctx.stroke()
    # lion figurehead
    ctx.arc(470, -235, 24, 0, 6.3); fill_ink(ctx, GOLD, 4)
    if flood > 0:
        ctx.set_source_rgba(*hexc('#7fb3e0'), 0.9)
        for k in range(8):
            px = -330 + k*90; py = -80
            L = 40 + 80*flood*(0.6 + 0.4*math.sin(t*9 + k))
            ctx.move_to(px - 18, py - 18); ctx.curve_to(px - 10, py + 10, px - 30, py + L*0.6, px - 26, py + L)
            ctx.line_to(px + 6, py + L); ctx.curve_to(px + 4, py + L*0.5, px + 14, py, px + 18, py - 18); ctx.close_path(); ctx.fill()
    ctx.restore()

def cannon(ctx, x, y, s=1.0, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    rrect(ctx, -70, -26, 150, 52, 22); fill_ink(ctx, hexc('#b07a3a'), 5)
    ctx.arc(-70, 0, 26, 0, 6.3); fill_ink(ctx, hexc('#8a5a2a'), 4)
    for wx in (-40, 40): ctx.arc(wx, 34, 20, 0, 6.3); fill_ink(ctx, WOOD_D, 4)
    ctx.restore()

def shore(ctx, gy, x0=-2000, x1=300):
    ctx.move_to(x0, gy); ctx.line_to(x1, gy); ctx.line_to(x1 + 80, gy + 60); ctx.line_to(x0, gy + 60); ctx.close_path()
    fill_ink(ctx, hexc('#7fae55'), 5)
    ctx.rectangle(x0, gy + 60, x1 - x0 + 80, 600); fill_ink(ctx, hexc('#8d8478'), 5)

def town(ctx, gy):
    cols = ['#c98a5a', '#d9b26a', '#b7553f', '#e3cf9e', '#a65b3c']
    for i in range(9):
        w = 150 + (i*37 % 60); h = 260 + (i*71 % 160)
        x = -600 + i*190
        ctx.rectangle(x, gy - h, w, h); fill_ink(ctx, hexc(cols[i % 5]), 4)
        ctx.move_to(x - 10, gy - h); ctx.line_to(x + w/2, gy - h - 90); ctx.line_to(x + w + 10, gy - h); ctx.close_path(); fill_ink(ctx, hexc('#6d3c2f'), 4)
        for r in range(2):
            for c in range(2):
                ctx.rectangle(x + 25 + c*(w - 80), gy - h + 60 + r*100, 30, 46); fill_ink(ctx, hexc('#3b4a63'), 3)
    ctx.move_to(700, gy - 300); ctx.line_to(740, gy - 620); ctx.line_to(780, gy - 300); ctx.close_path(); fill_ink(ctx, hexc('#4f7f6a'), 4)
    ctx.rectangle(690, gy - 300, 100, 300); fill_ink(ctx, hexc('#e3cf9e'), 4)

def bubbles(ctx, x, y, t, n=12, spread=300, a=1.0):
    rnd = random.Random(2)
    for k in range(n):
        ph = (t*0.6 + rnd.random()) % 1
        bx = x + rnd.uniform(-spread, spread) + 20*math.sin(t*3 + k); by = y - ph*500
        ctx.arc(bx, by, 8 + 14*rnd.random(), 0, 6.3); ctx.set_source_rgba(0.9, 0.95, 1, 0.7*a*(1 - ph)); ctx.fill_preserve()
        ctx.set_source_rgba(*INK, 0.4*a*(1 - ph)); ctx.set_line_width(2); ctx.stroke()

def wind_lines(ctx, t, a=1.0, y0=300, y1=1100):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    rnd = random.Random(8)
    for k in range(9):
        y = rnd.uniform(y0, y1); sp = 900 + rnd.random()*500
        x = ((t*sp + rnd.random()*2000) % 2200) - 600
        ctx.move_to(x, y); ctx.curve_to(x + 120, y - 20, x + 220, y + 20, x + 340, y)
        ctx.set_source_rgba(1, 1, 1, 0.75*a); ctx.set_line_width(8); ctx.stroke()

def book(ctx, x, y, w, h, col, rot=0.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    rrect(ctx, -w/2, -h, w, h, 8); fill_ink(ctx, hexc(col), 5)
    ctx.rectangle(-w/2 + 14, -h + 8, w - 28, h - 16); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.fill()
    ctx.restore()

def room(ctx):
    ctx.set_source_rgb(*hexc('#e8d7b4')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
    ctx.set_source_rgba(*hexc('#c7b28a'), 0.6)
    for i in range(-10, 30): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()
    ctx.rectangle(-1000, 1400, 3000, 1200); fill_ink(ctx, hexc('#8a5a36'))

# ---------------------------------------------------------------- shots
def s_hook(ctx, t, lt):
    wl = 1250
    cam = (1.05 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 120, 300, 1.2), cloud(ctx, 760, 200, 1.0)))
    layer(ctx, cam, 0.45, lambda: town(ctx, wl - 20))
    tk = char_t(0, "It sank") - T[0]
    u = clamp((lt - tk)/2.0)
    def mid():
        ship(ctx, 540, wl, 0.95, tilt=0.55*sstep(u), sink=260*u*u, sails=0.6, t=t, flood=u)
        water(ctx, wl, t, 0.92)
        if u > 0: bubbles(ctx, 540, wl + 200, t, 10, 250, u)
    layer(ctx, cam, 1.0, mid)

def s_setting(ctx, t, lt):
    wl = 1500
    k = sstep(lt/4.0)
    cam = (lerp(1.6, 1.15, k), lerp(-150, 0, k), lerp(-350, -100, k))
    layer(ctx, cam, 0.2, lambda: sky_day(ctx))
    def mid():
        ship(ctx, 540, wl, 1.15, deck2=0, sails=0.2, t=t, masts=True)
        water(ctx, wl, t)
        king(ctx, 820, wl + 330, 460, 'smile', look=-1, arms=(-0.2, -2.4))
    layer(ctx, cam, 1.0, mid)

def s_more_guns(ctx, t, lt):
    wl = 1500
    cam = (1.1 + lt*0.035, 0, -60)
    layer(ctx, cam, 0.2, lambda: sky_day(ctx))
    def mid():
        d2 = sstep((lt - 1.0)/1.6)
        ship(ctx, 480, wl, 1.0, deck2=d2, sails=0.0, t=t)
        water(ctx, wl, t)
        # cannons lowered on ropes
        for k in range(3):
            ph = clamp((lt - 0.2 - k*0.5)/1.2)
            cx = 300 + k*180; cy = lerp(300, wl - 260, sstep(ph))
            ctx.move_to(cx, -300); ctx.line_to(cx, cy - 26); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            if ph < 1: cannon(ctx, cx, cy, 0.8)
        king(ctx, 920, wl + 420, 560, 'smile', look=-1, arms=(-0.2, -2.6 + 0.2*math.sin(lt*6)))
    layer(ctx, cam, 1.0, mid)

def s_ballast(ctx, t, lt):
    wl = 900
    cam = (1.08 + lt*0.04, 0, 120)
    def mid():
        ctx.set_source_rgb(*hexc('#2a2420')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        # cut-away hold: big guns on top, tiny pile of stones at the bottom
        wob = 0.06*math.sin(lt*2.2)
        ctx.save(); ctx.translate(540, 1150); ctx.rotate(wob)
        ctx.move_to(-520, -500); ctx.line_to(520, -500); ctx.curve_to(520, 0, 300, 380, 0, 400); ctx.curve_to(-300, 380, -520, 0, -520, -500); ctx.close_path()
        fill_ink(ctx, hexc('#6b4a33'), 8)
        ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(4)
        for yy in (-380, -260, -140, -20):
            ctx.move_to(-500, yy); ctx.line_to(500, yy); ctx.stroke()
        for row, yy in enumerate((-440, -320)):
            for k in range(4): cannon(ctx, -330 + k*220, yy, 0.85)
        rnd = random.Random(4)
        for k in range(7):
            ctx.arc(-80 + rnd.uniform(-60, 60) + k*25, 330 - rnd.random()*30, 26 + rnd.random()*10, 0, 6.3); fill_ink(ctx, hexc('#9a958d'), 4)
        ctx.restore()
        person(ctx, 870, 1880, 520, '#7a4a6b', 'cap', 'scared', look=-1, arms=(-0.3, -1.2))
    layer(ctx, cam, 1.0, mid)

def s_test(ctx, t, lt):
    cam = (1.05 + lt*0.03, 0, 0)
    roll = 0.10*math.sin(lt*2.6)*clamp(lt/1.0)
    def deck():
        ctx.save(); ctx.translate(540, 1300); ctx.rotate(roll); ctx.translate(-540, -1300)
        ctx.rectangle(-500, 1300, 2100, 900); fill_ink(ctx, hexc('#a0703e'), 6)
        ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(3)
        for i in range(-500, 1600, 90): ctx.move_to(i, 1300); ctx.line_to(i - 60, 2200); ctx.stroke()
        ctx.rectangle(-500, 1240, 2100, 60); fill_ink(ctx, WOOD_D, 5)
        dirx = math.cos(lt*2.6)
        for i in range(6):
            x = 540 + 260*math.sin(lt*2.6 - 0.3 + i*0.15) + (i - 2.5)*120
            person(ctx, x, 1560 + (i % 3)*70, 420, ['#41506b', '#3d6b52', '#a65b3c'][i % 3], 'cap', 'scared',
                   run=lt*14 + i, lean=0.12*(1 if dirx > 0 else -1), look=1 if dirx > 0 else -1)
        ctx.restore()
    layer(ctx, cam, 0.2, lambda: sky_day(ctx))
    layer(ctx, cam, 1.0, deck)

def s_sail(ctx, t, lt):
    wl = 1200
    cam = (1.05 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 200, 300, 1.1), cloud(ctx, 800, 220, 0.8)))
    layer(ctx, cam, 0.45, lambda: town(ctx, wl - 20))
    def mid():
        ship(ctx, 700 + lt*30, wl, 0.6, sails=0.4, t=t)
        water(ctx, wl, t)
        shore(ctx, wl + 320, -2000, 520)
        cols = ['#41506b', '#7a4a6b', '#3d6b52', '#a65b3c', '#5c7fa3']
        hats = ['bowler', 'bonnet', 'cap', 'bonnet', 'top']
        for i in range(5):
            jump = abs(math.sin(lt*6 + i))*30
            person(ctx, 30 + i*110, wl + 330 - jump, 330, cols[i], hats[i], 'smile', arms=(-2.6, 2.6), look=1)
        king(ctx, 460, wl + 560, 380, 'smile', look=1, arms=(-0.2, -2.5))
    layer(ctx, cam, 1.0, mid)

def s_gust(ctx, t, lt):
    wl = 1500
    cam = (1.15 + lt*0.04, 0, -250)
    gu = sstep((lt - 0.3)/0.8)
    layer(ctx, cam, 0.2, lambda: sky_day(ctx))
    def mid():
        ship(ctx, 540, wl, 1.0, tilt=0.08*gu, sails=gu, wind=gu, t=t)
        water(ctx, wl, t)
        wind_lines(ctx, t, gu, 100, 1000)
    layer(ctx, cam, 1.0, mid)

def s_lean(ctx, t, lt):
    wl = 1350
    cam = (1.05 + lt*0.03, 0, 0)
    u = sstep(lt/1.4)
    layer(ctx, cam, 0.2, lambda: sky_day(ctx))
    def mid():
        ship(ctx, 540, wl, 0.95, tilt=0.08 + 0.42*u, sink=60*u, sails=1.0, wind=1, t=t, flood=clamp((lt - 0.9)/0.6))
        water(ctx, wl, t, 0.9)
        wind_lines(ctx, t, 0.7)
    layer(ctx, cam, 1.0, mid)

def s_sink(ctx, t, lt):
    wl = 1100
    cam = (1.0 + lt*0.03, 0, 0)
    u = clamp(lt/4.0)
    layer(ctx, cam, 0.2, lambda: sky(ctx, '#6f8fb0', '#c8d3de', -700, 1300))
    def mid():
        ship(ctx, 540, wl, 0.9, tilt=0.5 - 0.2*u, sink=150 + 820*sstep(u), sails=0.5, t=t, flood=1)
        water(ctx, wl, t, 0.9)
        bubbles(ctx, 540, wl + 400, t, 16, 350)
    layer(ctx, cam, 1.0, mid)

def s_distance(ctx, t, lt):
    wl = 1200
    cam = (1.08 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky(ctx, '#6f8fb0', '#c8d3de', -700, 1300))
    layer(ctx, cam, 0.45, lambda: town(ctx, wl - 20))
    def mid():
        water(ctx, wl, t)
        # dock on the left
        ctx.rectangle(-700, wl - 40, 900, 50); fill_ink(ctx, hexc('#a0703e'), 5)
        for x in range(-650, 200, 120): ctx.rectangle(x, wl, 22, 200); fill_ink(ctx, WOOD_D, 4)
        # masts poking out far right
        for mx, h in ((760, 360), (850, 440), (940, 330)):
            ctx.save(); ctx.translate(mx, wl); ctx.rotate(0.12)
            ctx.rectangle(-12, -h, 24, h); fill_ink(ctx, WOOD_D, 5)
            ctx.rectangle(-60, -h + 90, 120, 16); fill_ink(ctx, WOOD_D, 4)
            ctx.restore()
        # dotted wake line from dock to masts
        ctx.set_source_rgba(1, 1, 1, 0.8)
        n = int(clamp(lt/2.2)*24)
        for k in range(n): ctx.arc(230 + k*21, wl + 90, 7, 0, 6.3); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_lucky(ctx, t, lt):
    wl = 1150
    cam = (1.08 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky(ctx, '#6f8fb0', '#c8d3de', -700, 1300))
    def mid():
        water(ctx, wl, t)
        shore(ctx, wl + 260, -2000, 600)
        for i in range(3):
            x = 760 - i*120 - lt*60; y = wl + 120 + 15*math.sin(t*3 + i)
            person(ctx, x, y + 300, 330, '#41506b', 'cap', 'strain', legs_hidden=1, arms=(-2.3 + 0.6*math.sin(t*5 + i), 2.3 - 0.6*math.sin(t*5 + i)), look=-1)
            water(ctx, y, t, 0.0)
        ctx.rectangle(-2000, wl + 150, 2700, 120); ctx.set_source_rgba(*hexc('#4f86a8'), 0.85); ctx.fill()
        for i in range(3):
            person(ctx, 120 + i*120, wl + 560, 340, ['#3d6b52', '#a65b3c', '#5c7fa3'][i], 'cap', 'neutral', look=1)
    layer(ctx, cam, 1.0, mid)

def s_sad(ctx, t, lt):
    wl = 1250
    cam = (1.15 + lt*0.02, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky(ctx, '#23264f', '#7a5f86', -700, 1300))
    def mid():
        water(ctx, wl, t*0.4)
        ctx.rectangle(-2000, wl, 5000, 3000); ctx.set_source_rgba(0.1, 0.1, 0.3, 0.35); ctx.fill()
        # a single floating cap, drifting
        x = 540 + lt*20; y = wl - 6 + 6*math.sin(t*1.5)
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.5)
        ctx.arc(0, 0, 60, math.pi, 2*math.pi); ctx.close_path(); fill_ink(ctx, hexc('#5b4a3c'), 6)
        ctx.restore()
        ctx.set_source_rgba(1, 1, 1, 0.35); ctx.set_line_width(4)
        for r in (90, 140):
            ctx.save(); ctx.translate(x, y + 10); ctx.scale(1, 0.2); ctx.arc(0, 0, r + 20*math.sin(t + r), 0, 6.3); ctx.restore(); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_books(ctx, t, lt):
    cam = (1.1 + lt*0.035, 0, 0)
    def mid():
        room(ctx)
        sizes = [(420, 120, '#2f5e7e'), (380, 110, '#c9362c'), (300, 70, '#3d6b52'), (240, 50, '#e0b04a'), (200, 40, '#7a4a6b')]
        y = 1400
        wob = 0.02*math.sin(lt*3)
        for w, h, c in sizes:
            book(ctx, 380 + wob*(1400 - y), y, w, h, c, wob); y -= h
        person(ctx, 860, 1900, 640, '#5c7fa3', 'glasses', 'smile', look=-1)
    layer(ctx, cam, 1.0, mid)

def s_topple(ctx, t, lt):
    tf = 1.4
    cam = (1.1 + lt*0.035, 0, 0)
    def mid():
        room(ctx)
        sizes = [(200, 40, '#7a4a6b'), (240, 50, '#e0b04a'), (300, 70, '#3d6b52'), (380, 110, '#c9362c'), (420, 120, '#2f5e7e')]
        u = clamp((lt - tf)/0.7)
        ang = 0.02*math.sin(lt*5) + 1.3*u*u
        y = 1400
        ctx.save(); ctx.translate(480, 1400); ctx.rotate(ang); ctx.translate(-480, -1400)
        for k, (w, h, c) in enumerate(sizes):
            book(ctx, 380 + k*4*math.sin(lt*4), y - k*60*u*u, w, h, c, 0.0); y -= h
        ctx.restore()
        person(ctx, 860, 1900, 640, '#5c7fa3', 'glasses', 'shock' if lt > tf else 'neutral', look=-1)
    layer(ctx, cam, 1.0, mid)

def s_wreck(ctx, t, lt):
    cam = (1.05 + lt*0.03, 0, 0)
    def mid():
        g = cairo.LinearGradient(0, -500, 0, 2200); g.add_color_stop_rgb(0, *hexc('#2d5a7a')); g.add_color_stop_rgb(1, *hexc('#0c1a2a'))
        ctx.set_source(g); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        for k in range(6):
            ctx.move_to(100 + k*180, -300); ctx.line_to(40 + k*180, 1500); ctx.line_to(140 + k*180, 1500); ctx.close_path()
            ctx.set_source_rgba(1, 1, 1, 0.04); ctx.fill()
        ctx.rectangle(-2000, 1500, 5000, 1000); fill_ink(ctx, hexc('#3a3528'), 5)
        ctx.save(); ctx.translate(0, 0)
        ship(ctx, 540, 1400, 0.95, tilt=0.06, sails=0, t=0, masts=False)
        ctx.restore()
        ctx.rectangle(-2000, -2000, 5000, 5000); ctx.set_source_rgba(0.05, 0.12, 0.2, 0.35); ctx.fill()
        for k in range(4):
            fx = ((lt*80*(1 + k % 2) + k*300) % 1500) - 200; fy = 700 + k*130
            ctx.save(); ctx.translate(fx, fy)
            ctx.move_to(-30, 0); ctx.curve_to(-10, -18, 20, -18, 30, 0); ctx.curve_to(20, 18, -10, 18, -30, 0)
            ctx.move_to(-30, 0); ctx.line_to(-50, -14); ctx.line_to(-50, 14); ctx.close_path()
            fill_ink(ctx, hexc('#9fb8c8'), 3); ctx.restore()
    layer(ctx, cam, 1.0, mid)

def s_raise(ctx, t, lt):
    wl = 1150
    cam = (1.02 + lt*0.03, 0, 0)
    u = sstep(lt/3.5)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 150, 260, 1.0)))
    def mid():
        sy = lerp(900, 280, u)
        for px in (180, 900):
            rrect(ctx, px - 150, wl - 70, 300, 120, 30); fill_ink(ctx, hexc('#c9c2b0'), 6)
            ctx.rectangle(px - 20, wl - 380, 40, 320); fill_ink(ctx, hexc('#e0503a'), 5)
            ctx.move_to(px, wl - 380); ctx.line_to(540 + (px - 540)*0.45, wl + sy - 220); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
        ship(ctx, 540, wl, 0.8, tilt=0.03, sink=sy, sails=0, t=0, masts=False)
        water(ctx, wl, t, 0.8)
        bubbles(ctx, 540, wl + sy, t, 10, 300, 1 - u)
    layer(ctx, cam, 1.0, mid)

def s_museum(ctx, t, lt):
    cam = (1.1 + lt*0.03, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#2a2a3a')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        for k in range(5):
            ctx.arc(100 + k*220, 150, 40, 0, 6.3); ctx.set_source_rgba(1, 0.9, 0.6, 0.6); ctx.fill()
            ctx.move_to(100 + k*220, 150); ctx.line_to(20 + k*220, 1500); ctx.line_to(180 + k*220, 1500); ctx.close_path()
            ctx.set_source_rgba(1, 0.9, 0.6, 0.06); ctx.fill()
        ship(ctx, 540, 1250, 0.9, sails=0, t=0, masts=True)
        ctx.rectangle(-2000, 1500, 5000, 1000); fill_ink(ctx, hexc('#6b5a4a'), 5)
        ctx.rectangle(-2000, 1500, 5000, 30); fill_ink(ctx, hexc('#c9c2b0'), 4)
        cols = ['#41506b', '#7a4a6b', '#3d6b52', '#a65b3c', '#5c7fa3', '#c9665a', '#e0b04a']
        hats = ['cap', 'bonnet', None, 'glasses', 'cap', 'bonnet', None]
        for i in range(7):
            x = ((i*170 + lt*40*(1 if i % 2 else -1)) % 1300) - 100
            person(ctx, x, 1750 + (i % 2)*80, 380, cols[i], hats[i], 'smile', look=-0.5 if x > 540 else 0.5,
                   arms=(-0.2, -2.5) if i == 3 else None, blink=((int(t*10) + i*5) % 21 == 0))
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_setting), (T[2]-0.1, s_more_guns), (T[3]-0.1, s_ballast), (T[4]-0.1, s_test),
         (T[5]-0.1, s_sail), (T[6]-0.1, s_gust), (T[7]-0.1, s_lean), (T[8]-0.1, s_sink), (T[9]-0.1, s_distance),
         (T[10]-0.1, s_lucky), (T[11]-0.1, s_sad), (T[12]-0.1, s_books), (T[13]-0.1, s_topple),
         (T[14]-0.1, s_wreck), (T[15]-0.1, s_raise), (T[16]-0.1, s_museum), (END, None)]

_lean = T[7] - 0.1 + 1.0
_top = T[13] - 0.1 + 1.4 + 0.6
KICKS += [(char_t(0, "It sank"), 12), (T[6] + 0.25, 10), (_lean, 22), (T[8] + 0.3, 14), (_top, 18)]
RUMBLE = [(T[7] + 0.3, T[9] - 0.2, 5)]
