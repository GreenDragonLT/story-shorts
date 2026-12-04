# ---------------------------------------------------------------- story: The Burning of Parliament (London, 1834)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)

FLASH_AT = [T[1] - 0.05]
KICKS = []
RUMBLE = []
STONE = '#d8c79f'; STONE_D = '#b9a67c'; WOOD = '#c9a26a'; BRICK = '#9c5a3c'
FIRE_O = hexc('#ff8a1e'); FIRE_Y = hexc('#ffd84a'); FIRE_R = hexc('#e0401e')

def night(ctx, glow=0.0):
    sky(ctx, '#23264f', '#7a5f86', -900, 1300)
    if glow > 0:
        g = cairo.RadialGradient(540, 1100, 50, 540, 1100, 1300)
        g.add_color_stop_rgba(0, 1, 0.55, 0.15, 0.75*glow); g.add_color_stop_rgba(1, 1, 0.4, 0.1, 0)
        ctx.set_source(g); ctx.rectangle(-4000, -4000, 9000, 9000); ctx.fill()
    ctx.set_source_rgba(1, 1, 0.9, 0.7*(1 - glow*0.6))
    for k in range(18):
        ctx.arc((k*263) % 1500 - 200, (k*151) % 700 - 300, 3 + k % 3, 0, 6.3); ctx.fill()

def flame(ctx, x, y, h, t, seed=0, a=1.0):
    if h <= 2 or a <= 0: return
    f = 1 + 0.18*math.sin(t*13 + seed*2.1) + 0.1*math.sin(t*23 + seed)
    hh = h*f; w = h*0.42
    sway = 0.15*h*math.sin(t*7 + seed)
    for col, s in ((FIRE_R, 1.0), (FIRE_O, 0.78), (FIRE_Y, 0.5)):
        ctx.move_to(x - w*s, y)
        ctx.curve_to(x - w*s, y - hh*s*0.5, x + sway - w*0.2*s, y - hh*s*0.75, x + sway, y - hh*s)
        ctx.curve_to(x + sway + w*0.2*s, y - hh*s*0.75, x + w*s, y - hh*s*0.5, x + w*s, y)
        ctx.close_path(); ctx.set_source_rgba(*col, a); ctx.fill()

def smoke(ctx, x, y, t, a=1.0, s=1.0, seed=0):
    if a <= 0: return
    for k in range(7):
        ph = (t*0.25 + k/7 + seed*0.13) % 1
        r = (80 + 220*ph)*s
        ctx.arc(x + 60*math.sin(k*1.9 + seed) + ph*260*s, y - ph*1300*s, r, 0, 6.3)
        ctx.set_source_rgba(0.22, 0.18, 0.2, 0.55*a*(1 - ph)); ctx.fill()

def tally(ctx, x, y, L, ang=0.0, split=0.0, s=1.0):
    """notched willow stick, centred at x,y. split 0..1 separates the two halves"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    for side in ((-1, 1) if split > 0 else (0,)):
        dy = side*split*40
        hgt = 34 if side == 0 else 17
        y0 = -17 + (17 if side == 1 else 0) + dy
        rrect(ctx, -L/2, y0, L, hgt, 8); fill_ink(ctx, hexc('#d9b27a'), 4)
    ctx.set_source_rgb(*INK); ctx.set_line_width(5)
    for k in range(7):
        nx = -L/2 + L*(0.12 + k*0.11); d = 10 + (k % 3)*6
        ctx.move_to(nx - 6, -17 - split*40); ctx.line_to(nx, -17 - split*40 + d); ctx.line_to(nx + 6, -17 - split*40); ctx.stroke()
        if split > 0:
            ctx.move_to(nx - 6, 17 + split*40); ctx.line_to(nx, 17 + split*40 - d); ctx.line_to(nx + 6, 17 + split*40); ctx.stroke()
    ctx.restore()

def palace(ctx, x, gy, w, burn=0.0, t=0.0, ruin=0.0, col=STONE):
    """old Gothic Palace of Westminster facade; x = left edge, w = width"""
    h = 380
    body = hexc(col)
    if burn > 0.3: body = mixc(body, (0.35, 0.22, 0.18), min(0.6, (burn - 0.3)))
    if ruin > 0: body = mixc(body, (0.25, 0.22, 0.22), 0.6*ruin)
    # back roof line (lost when ruined)
    if ruin < 1:
        ctx.move_to(x + 20, gy - h)
        n = 6
        for k in range(n):
            px = x + 20 + (k + 0.5)*(w - 40)/n
            ctx.line_to(px, gy - h - 110*(1 - ruin)); ctx.line_to(x + 20 + (k + 1)*(w - 40)/n, gy - h)
        ctx.close_path(); fill_ink(ctx, mixc(hexc('#5d5866'), (0.1, 0.1, 0.1), 0.5*burn), 5)
    # main block, ruined top is jagged
    if ruin > 0:
        ctx.move_to(x, gy)
        for k in range(13):
            ctx.line_to(x + k*w/12, gy - h + (60 + 70*((k*7) % 3))*ruin)
        ctx.line_to(x + w, gy); ctx.close_path()
    else:
        ctx.rectangle(x, gy - h, w, h)
    fill_ink(ctx, body, 6)
    ctx.set_source_rgba(0.15, 0.12, 0.3, 0.18); ctx.rectangle(x + w*0.9, gy - h, w*0.1, h); ctx.fill()
    # towers with pinnacles
    for k, tx in enumerate((x - 30, x + w*0.5 - 55, x + w - 80)):
        th = 560 if k == 1 else 480
        ctx.rectangle(tx, gy - th, 110, th); fill_ink(ctx, mixc(body, (1, 1, 1), 0.08), 6)
        if ruin < 0.5:
            for px in (tx - 6, tx + 98):
                ctx.move_to(px, gy - th); ctx.line_to(px + 9, gy - th - 70); ctx.line_to(px + 18, gy - th); ctx.close_path(); fill_ink(ctx, body, 4)
            ctx.move_to(tx, gy - th); ctx.line_to(tx + 55, gy - th - 50); ctx.line_to(tx + 110, gy - th); ctx.close_path(); fill_ink(ctx, hexc('#5d5866'), 5)
        # tower window
        win(ctx, tx + 35, gy - th + 90, 40, 110, burn, t, k + 10, ruin)
    # rows of pointed windows
    nw = int(w // 95)
    for r in range(2):
        for k in range(nw):
            wx = x + 30 + k*(w - 60)/nw
            if any(abs(wx + 20 - (tx + 55)) < 75 for tx in (x - 30, x + w*0.5 - 55, x + w - 80)): continue
            win(ctx, wx, gy - h + 70 + r*160, 42, 100, burn, t, k + r*17, ruin)
    # door
    ctx.move_to(x + w*0.5 - 40, gy); ctx.line_to(x + w*0.5 - 40, gy - 110); ctx.curve_to(x + w*0.5 - 40, gy - 160, x + w*0.5 + 40, gy - 160, x + w*0.5 + 40, gy - 110)
    ctx.line_to(x + w*0.5 + 40, gy); ctx.close_path(); fill_ink(ctx, hexc('#5a3a28'), 5)
    # flames on the roof
    if burn > 0.15:
        b = (burn - 0.15)/0.85
        for k in range(12):
            fx = x + 10 + k*(w - 20)/11
            flame(ctx, fx, gy - h + 20 + 30*ruin, (120 + 160*((k*5) % 3)/2)*b, t, k, min(1, b*2))
        for k in range(3):
            smoke(ctx, x + w*(0.2 + 0.3*k), gy - h - 150, t, b, 1.0, k)

def win(ctx, wx, wy, ww, wh, burn, t, seed, ruin=0.0):
    ctx.move_to(wx, wy + wh); ctx.line_to(wx, wy + ww*0.5); ctx.curve_to(wx, wy, wx + ww*0.5, wy - ww*0.2, wx + ww*0.5, wy - ww*0.3)
    ctx.curve_to(wx + ww*0.5, wy - ww*0.2, wx + ww, wy, wx + ww, wy + ww*0.5); ctx.line_to(wx + ww, wy + wh); ctx.close_path()
    if burn > 0.05:
        fl = 0.75 + 0.25*math.sin(t*11 + seed*1.7)
        col = mixc(hexc('#3a3550'), mixc(FIRE_O, FIRE_Y, fl), clamp(burn*1.6))
    elif ruin > 0:
        col = hexc('#1d1a22')
    else:
        col = hexc('#3a3550')
    fill_ink(ctx, col, 4)

def thames(ctx, gy, t, glow=0.0, day=False):
    ctx.rectangle(-3000, gy, 9000, 2500)
    g = cairo.LinearGradient(0, gy, 0, gy + 900)
    if day:
        g.add_color_stop_rgb(0, *hexc('#5b86a8')); g.add_color_stop_rgb(1, *hexc('#3e6687'))
    else:
        g.add_color_stop_rgb(0, *mixc(hexc('#2b2d52'), (0.85, 0.4, 0.15), 0.55*glow)); g.add_color_stop_rgb(1, *hexc('#1c1d38'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(7)
    for k in range(22):
        xx = ((k*197 + t*35) % 1700) - 300; yy = gy + 40 + (k*61 % 600)
        if glow > 0 and 200 < xx < 900:
            ctx.set_source_rgba(1, 0.65 + 0.2*math.sin(t*6 + k), 0.2, 0.8*glow)
        else:
            ctx.set_source_rgba(1, 1, 1, 0.35)
        ctx.move_to(xx, yy); ctx.line_to(xx + 70 + 20*math.sin(t*3 + k), yy); ctx.stroke()

def boat(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-160, -40); ctx.line_to(160, -40); ctx.line_to(120, 20); ctx.line_to(-120, 20); ctx.close_path(); fill_ink(ctx, hexc('#6b4a33'), 5)
    ctx.restore()

def brick_wall(ctx, col=BRICK, y0=-2000, y1=3000):
    ctx.set_source_rgb(*hexc(col)); ctx.rectangle(-2000, y0, 5000, y1 - y0); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(4)
    for r in range(int((y1 - y0)/60)):
        yy = y0 + r*60
        ctx.move_to(-2000, yy); ctx.line_to(3000, yy); ctx.stroke()
        for c in range(-20, 30):
            xx = c*130 + (65 if r % 2 else 0)
            ctx.move_to(xx, yy); ctx.line_to(xx, yy + 60); ctx.stroke()

def furnace(ctx, x, gy, s=1.0, heat=0.3, t=0.0, open_=1.0, sticks=0):
    """brick furnace with an arched mouth; heat 0..1"""
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    ctx.rectangle(-260, -520, 520, 520); fill_ink(ctx, hexc('#6e3b2a'), 6)
    ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(4)
    for r in range(9):
        ctx.move_to(-260, -r*58); ctx.line_to(260, -r*58); ctx.stroke()
    # flue pipe up
    ctx.rectangle(-60, -1400, 120, 880); fill_ink(ctx, mixc(hexc('#4a4650'), (0.9, 0.3, 0.1), 0.6*heat), 6)
    # mouth
    ctx.move_to(-150, -60); ctx.line_to(-150, -250); ctx.curve_to(-150, -360, 150, -360, 150, -250); ctx.line_to(150, -60); ctx.close_path()
    g = cairo.RadialGradient(0, -170, 10, 0, -170, 220)
    g.add_color_stop_rgb(0, *mixc(FIRE_Y, (1, 1, 1), 0.3*heat)); g.add_color_stop_rgb(1, *mixc(FIRE_R, (0.3, 0.05, 0.02), 1 - heat))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    for k in range(5):
        flame(ctx, -100 + k*50, -70, (60 + 110*heat)*(0.7 + 0.3*((k*3) % 2)), t, k)
    for k in range(sticks):
        tally(ctx, -40 + (k % 4)*25, -85 - (k // 4)*14, 200, 0.12*((k % 3) - 1), 0, 0.8)
    ctx.restore()

def cart(ctx, x, gy, s=1.0, n=14):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    rnd = random.Random(7)
    for k in range(n):
        tally(ctx, rnd.uniform(-130, 130), -150 - rnd.uniform(0, 90) - (k // 5)*20, 230, rnd.uniform(-0.35, 0.35), 0, 0.85)
    ctx.rectangle(-210, -170, 420, 110); fill_ink(ctx, hexc('#8a5a36'), 6)
    ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(4)
    for k in range(1, 4): ctx.move_to(-210 + k*105, -170); ctx.line_to(-210 + k*105, -60); ctx.stroke()
    ctx.move_to(210, -110); ctx.line_to(340, -60); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
    for wx in (-120, 120):
        ctx.arc(wx, -55, 55, 0, 6.3); fill_ink(ctx, hexc('#6b4a33'), 6)
        ctx.arc(wx, -55, 12, 0, 6.3); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.restore()

def wallpaper(ctx, base='#e8d7b4', stripe='#c7b28a'):
    ctx.set_source_rgb(*hexc(base)); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
    ctx.set_source_rgba(*hexc(stripe), 0.6)
    for i in range(-10, 30): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()

def floorboards(ctx, y, col='#8a5a36'):
    ctx.rectangle(-2000, y, 5000, 2000); fill_ink(ctx, hexc(col), 5)
    ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(4)
    for k in range(10): ctx.move_to(-2000, y + 40 + k*55); ctx.line_to(3000, y + 40 + k*55); ctx.stroke()

def heatwave(ctx, x, y, L, t, a=1.0):
    if a <= 0: return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_width(9)
    ctx.set_source_rgba(1, 0.45, 0.1, 0.8*a)
    ctx.move_to(x, y)
    for k in range(1, 11): ctx.line_to(x + 16*math.sin(k*1.1 + t*7), y - k*L/10)
    ctx.stroke()

def holding_stick(ctx, ex, ey, hh):
    tally(ctx, ex + 20, ey - 30, hh*1.4, -1.1, 0, 0.9)

def clock_tower(ctx, x, gy, s=1.0, swing=0.0):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    ctx.rectangle(-95, -1150, 190, 1150); fill_ink(ctx, hexc(STONE), 6)
    ctx.set_source_rgba(0.15, 0.12, 0.3, 0.18); ctx.rectangle(55, -1150, 40, 1150); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(4)
    for k in range(10):
        ctx.move_to(-60, -100 - k*95); ctx.line_to(-60, -40 - k*95); ctx.move_to(60, -100 - k*95); ctx.line_to(60, -40 - k*95); ctx.stroke()
    # clock stage
    ctx.rectangle(-120, -1460, 240, 310); fill_ink(ctx, hexc('#e3d4ac'), 6)
    ctx.arc(0, -1305, 98, 0, 6.3); fill_ink(ctx, hexc('#f6f1df'), 6)
    ctx.set_source_rgb(*INK); ctx.set_line_width(6)
    for k in range(12):
        a = k*math.pi/6; ctx.move_to(80*math.cos(a), -1305 + 80*math.sin(a)); ctx.line_to(90*math.cos(a), -1305 + 90*math.sin(a)); ctx.stroke()
    ctx.set_line_width(9); ctx.move_to(0, -1305); ctx.line_to(0, -1375); ctx.stroke(); ctx.move_to(0, -1305); ctx.line_to(48, -1305); ctx.stroke()
    # belfry with the bell
    ctx.rectangle(-105, -1680, 210, 220); fill_ink(ctx, hexc('#c9b88f'), 6)
    ctx.rectangle(-70, -1660, 140, 180); fill_ink(ctx, hexc('#2a2638'), 4)
    ctx.save(); ctx.translate(0, -1650); ctx.rotate(swing)
    ctx.move_to(-20, 20); ctx.curve_to(-25, 60, -50, 120, -60, 150); ctx.line_to(60, 150); ctx.curve_to(50, 120, 25, 60, 20, 20); ctx.close_path()
    fill_ink(ctx, hexc('#c8a24a'), 5)
    ctx.restore()
    # spire
    ctx.move_to(-115, -1680); ctx.line_to(0, -2000); ctx.line_to(115, -1680); ctx.close_path(); fill_ink(ctx, hexc('#4a5a6a'), 6)
    ctx.move_to(0, -2000); ctx.line_to(0, -2060); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    ctx.restore()

def new_palace(ctx, x, gy, w):
    h = 330
    ctx.rectangle(x, gy - h, w, h); fill_ink(ctx, hexc('#e0cd9a'), 6)
    ctx.set_source_rgba(0, 0, 0, 0.22); ctx.set_line_width(4)
    for k in range(int(w // 40)):
        ctx.move_to(x + 20 + k*40, gy - h + 30); ctx.line_to(x + 20 + k*40, gy - 30); ctx.stroke()
    for k in range(int(w // 60)):
        px = x + 10 + k*60
        ctx.move_to(px, gy - h); ctx.line_to(px + 8, gy - h - 50); ctx.line_to(px + 16, gy - h); ctx.close_path(); fill_ink(ctx, hexc('#e0cd9a'), 3)

# ---------------------------------------------------------------- shots
def s_hook(ctx, t, lt):
    gy = 1150
    cam = (1.08 + lt*0.035, 0, 60)
    layer(ctx, cam, 0.2, lambda: night(ctx, 0.9))
    layer(ctx, cam, 0.5, lambda: palace(ctx, 60, gy, 960, 1.0, t))
    def mid():
        thames(ctx, gy, t, 1.0)
        def surprised(ctx2, ex, ey, hh): tally(ctx2, ex + 10, ey - 50, hh*1.3, -1.3, 0, 0.9)
        person(ctx, 760, 1900, 900, '#3d3a5c', 'top', 'shock', arms=(-0.2, -2.3), prop=surprised, look=-1, legs_hidden=1)
    layer(ctx, cam, 1.0, mid)

def s_tally(ctx, t, lt):
    cam = (1.06 + lt*0.03, 0, 0)
    ts_ = char_t(1, "split") - T[1] + 0.2
    sp = sstep((lt - ts_)/0.7)
    def mid():
        wallpaper(ctx, '#d9cba8', '#b9a67c')
        floorboards(ctx, 1450)
        ctx.rectangle(80, 1130, 920, 50); fill_ink(ctx, hexc('#7a4a2c'), 6)
        for lx in (140, 900): ctx.rectangle(lx, 1180, 40, 280); fill_ink(ctx, hexc('#6b4a33'), 5)
        # a lender and a clerk, each will get a half
        hx = lerp(0, 150, sp)
        person(ctx, 180, 1480, 760, '#5b6b7a', 'top', 'smile', arms=(-0.2, -1.3), look=1)
        person(ctx, 900, 1480, 760, '#7a4a6b', 'bowler', 'neutral', arms=(-1.3, 0.2), look=-1)
        tally(ctx, 540 - hx, 1000 - 40*sp, 380, 0, sp*0.0, 1.2) if sp <= 0 else None
        if sp > 0:
            # two matching halves moving apart
            for side in (-1, 1):
                ctx.save(); ctx.translate(540 + side*hx, 1000 - 40*sp + side*30*sp)
                rrect(ctx, -228, -10, 456, 22, 8); fill_ink(ctx, hexc('#d9b27a'), 4)
                ctx.set_source_rgb(*INK); ctx.set_line_width(5)
                for k in range(7):
                    nx = -228 + 456*(0.12 + k*0.11); d = 12 + (k % 3)*7
                    yy = -10 if side == -1 else 12
                    ctx.move_to(nx - 7, yy); ctx.line_to(nx, yy + (d if side == -1 else -d)); ctx.line_to(nx + 7, yy); ctx.stroke()
                ctx.restore()
        # knife making a notch before the split
        if lt < ts_:
            kx = 540 - 150 + 300*((lt*1.4) % 1)
            ctx.move_to(kx, 900); ctx.line_to(kx + 20, 975); ctx.set_source_rgb(*hexc('#c8ccd2')); ctx.set_line_width(14); ctx.stroke()
            ctx.move_to(kx, 900); ctx.line_to(kx - 15, 840); ctx.set_source_rgb(*hexc('#5a3a28')); ctx.set_line_width(20); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_paper(ctx, t, lt):
    cam = (1.1 + lt*0.04, 0, 80)
    def mid():
        wallpaper(ctx, '#d9cba8', '#b9a67c')
        floorboards(ctx, 1400)
        cart(ctx, 330, 1500, 1.25, 18)
        cart(ctx, 760, 1560, 1.1, 16)
        # clerk with a paper ledger, pleased
        def ledger(ctx2, ex, ey, hh):
            ctx2.save(); ctx2.translate(ex + 10, ey - 40); ctx2.rotate(-0.15)
            ctx2.rectangle(-55, -70, 110, 140); fill_ink(ctx2, (0.98, 0.97, 0.92), 4)
            ctx2.set_source_rgba(0, 0, 0, 0.4); ctx2.set_line_width(3)
            for k in range(6): ctx2.move_to(-40, -45 + k*20); ctx2.line_to(40, -45 + k*20); ctx2.stroke()
            ctx2.restore()
        person(ctx, 880, 1880, 820, '#41506b', 'top', 'smile', arms=(-0.2, -1.9 + 0.15*math.sin(lt*3)), prop=ledger, look=-1, legs_hidden=1)
    layer(ctx, cam, 1.0, mid)

def s_order(ctx, t, lt):
    cam = (1.1 + lt*0.04, 0, 60)
    ti = char_t(3, "Instead") - T[3]
    def mid():
        wallpaper(ctx, '#cfc2a0', '#ad9c75')
        floorboards(ctx, 1400)
        cart(ctx, 300, 1450, 1.0, 14)
        # a poor family hoping for firewood
        happy = lt < ti
        person(ctx, 140, 1650, 560, '#7a6a55', 'cap', 'smile' if happy else 'shock', arms=(-1.5, 1.5) if happy else (-0.2, 0.2))
        person(ctx, 330, 1680, 470, '#8a5a6b', 'bonnet', 'smile' if happy else 'shock', arms=(-1.3, 1.3) if happy else (-0.2, 0.2))
        # the clerk of works pointing down
        point = (-0.2, -0.4) if lt > ti else (-0.2, 0.1)
        person(ctx, 820, 1720, 760, '#2f3550', 'top', 'stern', arms=point, look=-1)
        if lt > ti:
            a = clamp((lt - ti)*3)
            ctx.set_source_rgba(*INK, a); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(1000, 1480); ctx.line_to(1000, 1620); ctx.stroke()
            ctx.move_to(960, 1580); ctx.line_to(1000, 1630); ctx.line_to(1040, 1580); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_furnace(ctx, t, lt):
    cam = (1.04 + lt*0.035, 0, 120)
    def mid():
        brick_wall(ctx, '#7d4a35')
        ctx.rectangle(-2000, 1500, 5000, 1000); fill_ink(ctx, hexc('#5a4a40'), 5)
        furnace(ctx, 330, 1500, 1.0, 0.45, t, sticks=min(12, int(lt*2.5)))
        furnace(ctx, 860, 1500, 0.8, 0.45, t + 1, sticks=min(10, int(lt*2)))
        # workmen shoving sticks
        for i, (x, s) in enumerate(((560, 620), (1010, 520))):
            ph = math.sin(lt*5 + i*1.5)
            def push(ctx2, ex, ey, hh): tally(ctx2, ex - 60, ey - 5, hh*1.5, 0.15, 0, 0.9)
            person(ctx, x + 15*ph, 1720 + i*20, s, '#6b5a45', 'cap', 'strain', arms=(-1.2, -1.5 - 0.2*ph), prop=push, lean=-0.1, look=-1)
    layer(ctx, cam, 1.0, mid)

def s_stuffing(ctx, t, lt):
    cam = (1.25 + lt*0.05, -60, 60)
    heat = clamp(0.5 + lt*0.18)
    def mid():
        brick_wall(ctx, '#7d4a35')
        ctx.rectangle(-2000, 1500, 5000, 1000); fill_ink(ctx, hexc('#5a4a40'), 5)
        # little window: day passing, dawn -> afternoon sun moving
        ctx.rectangle(130, 420, 260, 200);
        g = cairo.LinearGradient(0, 420, 0, 620); g.add_color_stop_rgb(0, *hexc('#3e7fd2')); g.add_color_stop_rgb(1, *hexc('#ffd59a'))
        ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
        sx = 160 + 200*clamp(lt/2.6); sy = 600 - 150*math.sin(clamp(lt/2.6)*math.pi*0.8)
        ctx.save(); ctx.rectangle(130, 420, 260, 200); ctx.clip()
        ctx.arc(sx, sy, 30, 0, 6.3); fill_ink(ctx, hexc('#ffd84a'), 4); ctx.restore()
        ctx.move_to(260, 420); ctx.line_to(260, 620); ctx.move_to(130, 520); ctx.line_to(390, 520); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
        furnace(ctx, 420, 1500, 1.15, heat, t, sticks=12)
        # big pile of sticks going in fast
        rnd = random.Random(2)
        for k in range(10):
            ph = (lt*1.6 + k/10) % 1
            x = lerp(900, 470, ph); y = lerp(1450, 1360, ph) - 60*math.sin(ph*math.pi)
            tally(ctx, x, y, 210, rnd.uniform(-0.3, 0.3), 0, 0.9)
        person(ctx, 900, 1880, 800, '#6b5a45', 'cap', 'strain', arms=(-1.3, -1.4 + 0.3*math.sin(lt*9)), lean=-0.12, look=-1, legs_hidden=1)
    layer(ctx, cam, 1.0, mid)

def s_floor(ctx, t, lt):
    cam = (1.06 + lt*0.035, 0, 0)
    fy = 1250
    def mid():
        # red Lords chamber above
        wallpaper(ctx, '#a8463c', '#8a3530')
        for k in range(3):
            win(ctx, 140 + k*330, 260, 130, 330, 0, t, k)
        rrect(ctx, -100, fy - 170, 1300, 120, 20); fill_ink(ctx, hexc('#b8362c'), 6)   # red bench
        # floor cut-away with the furnace glow below
        ctx.rectangle(-2000, fy, 5000, 60); fill_ink(ctx, hexc('#8a5a36'), 6)
        brick_wall(ctx, '#5a3428', fy + 60, 2600)
        g = cairo.RadialGradient(540, 1700, 20, 540, 1700, 560)
        g.add_color_stop_rgba(0, 1, 0.6, 0.15, 0.9); g.add_color_stop_rgba(1, 1, 0.3, 0.05, 0)
        ctx.set_source(g); ctx.rectangle(-2000, fy + 60, 5000, 2000); ctx.fill()
        for k in range(5): flame(ctx, 380 + k*80, 1900, 140, t, k)
        for k in range(6): heatwave(ctx, 140 + k*160, fy + 20, 170, t + k, clamp(lt*0.8))
        # two tourists hopping
        for i, x in enumerate((360, 720)):
            hop = abs(math.sin(lt*6 + i*1.3))*45*clamp(lt - 0.8)
            person(ctx, x, fy - hop, 700, ['#5c7fa3', '#7a4a6b'][i], ['top', 'bonnet'][i], 'strain' if lt > 1.0 else 'neutral',
                   arms=(-0.5, 0.5), look=1 if i == 0 else -1)
    layer(ctx, cam, 1.0, mid)

def s_catch(ctx, t, lt):
    gy = 1300
    tc = 0.9
    b = sstep((lt - tc)/2.8)
    cam = (lerp(1.25, 1.0, sstep(lt/4.0)), 0, lerp(-120, 0, sstep(lt/4.0)))
    def bg():
        sky(ctx, '#3a3a6a', '#d88a5a', -900, 1300)
        if b > 0: night(ctx, b)
    layer(ctx, cam, 0.2, bg)
    def mid():
        street(ctx, gy)
        palace(ctx, 40, gy, 1000, b*1.0 if lt > tc else 0.0, t)
        # first flicker in one window
        if lt > tc - 0.3:
            flame(ctx, 330, gy - 230, 90*clamp((lt - tc + 0.3)*2), t, 3)
    layer(ctx, cam, 1.0, mid)

def s_crowd(ctx, t, lt):
    gy = 1050
    cam = (1.05 + lt*0.035, 0, 0)
    layer(ctx, cam, 0.2, lambda: night(ctx, 1.0))
    def far():
        palace(ctx, 40, gy, 1000, 1.0, t)
        # reflection
        ctx.save(); ctx.translate(0, 2*gy); ctx.scale(1, -0.6)
        ctx.push_group(); palace(ctx, 40, gy, 1000, 1.0, t); ctx.pop_group_to_source(); ctx.restore()
    def ref():
        ctx.save(); ctx.translate(0, gy); ctx.scale(1, -0.55); ctx.translate(0, -gy)
        ctx.push_group(); palace(ctx, 40, gy, 1000, 1.0, t); ctx.pop_group_to_source(); ctx.paint_with_alpha(0.28); ctx.restore()
    layer(ctx, cam, 0.5, lambda: palace(ctx, 40, gy, 1000, 1.0, t))
    def mid():
        thames(ctx, gy, t, 1.0)
        ref()
        boat(ctx, 300 + lt*40, 1380, 1.0)
        person(ctx, 240 + lt*40, 1345, 300, '#3d3a5c', 'top', 'shock', arms=(-0.3, -2.4))
        person(ctx, 360 + lt*40, 1345, 260, '#7a4a6b', 'bonnet', 'shock')
        # crowd on the near bank
        ctx.rectangle(-2000, 1620, 5000, 600); fill_ink(ctx, hexc('#4a4450'), 5)
        cols = ['#41506b', '#7a4a6b', '#3d6b52', '#a65b3c', '#5c7fa3', '#c9665a', '#5b4a3c']
        hats = ['top', 'bonnet', 'cap', 'top', 'bowler', 'bonnet', 'topm']
        for i in range(8):
            x = 20 + i*150
            person(ctx, x, 1990 + (i % 2)*30, 560, cols[i % 7], hats[i % 7], 'shock' if i % 3 else 'scared', legs_hidden=1,
                   arms=(-0.2, -2.6) if i % 4 == 1 else None)
        ctx.set_source_rgba(1, 0.5, 0.15, 0.12); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_lucky(ctx, t, lt):
    tu = T[10] - T[9]
    unl = lt > tu - 0.1
    gy = 1350
    cam = (1.1 + lt*0.03, 0, 0)
    if not unl:
        layer(ctx, cam, 0.2, lambda: night(ctx, 0.5))
        def mid():
            street(ctx, gy)
            cols = ['#41506b', '#7a4a6b', '#3d6b52']
            for i, (x, hat) in enumerate([(220, 'top'), (540, 'bonnet'), (860, 'bowler')]):
                person(ctx, x, gy + 350, 640, cols[i], hat, 'smile')
                rnd = random.Random(i)
                ctx.set_source_rgba(0.15, 0.12, 0.12, 0.6)
                for k in range(6): ctx.arc(x + rnd.uniform(-60, 60), gy + 350 - rnd.uniform(250, 560), 9 + rnd.random()*8, 0, 6.3); ctx.fill()
        layer(ctx, cam, 1.0, mid)
    else:
        u = lt - tu
        layer(ctx, cam, 0.2, lambda: sky(ctx, '#8a8a9a', '#d0c8c0', -900, 1400))
        def mid():
            street(ctx, gy)
            palace(ctx, 40, gy, 1000, 0.0, t, ruin=1.0)
            for k in range(3): smoke(ctx, 200 + k*300, gy - 250, t, 0.6, 0.8, k)
            for i, x in enumerate((300, 540, 780)):
                person(ctx, x, gy + 420, 560, ['#2f3550', '#41506b', '#3d3a5c'][i], ['top', 'topm', 'bowlerm'][i], 'bored', look=[-0.5, 0, 0.5][i])
        layer(ctx, cam, 1.0, mid)

def s_fireplace(ctx, t, lt):
    cam = (1.08 + lt*0.035, 0, 0)
    tw = char_t(11, "Wood") - T[11]
    heat = clamp(0.2 + 0.8*sstep((lt - tw + 0.5)/2.5))
    def mid():
        wallpaper(ctx, '#3f6b5a', '#33594a')
        floorboards(ctx, 1500)
        # fireplace surround
        ctx.rectangle(190, 700, 700, 800); fill_ink(ctx, hexc('#cfc2a0'), 7)
        ctx.rectangle(140, 680, 800, 60); fill_ink(ctx, hexc('#b9a67c'), 6)
        # chimney breast glowing up the wall
        ctx.rectangle(330, -600, 420, 1280)
        g = cairo.LinearGradient(0, 680, 0, -600)
        g.add_color_stop_rgb(0, *mixc(hexc('#9c5a3c'), (1, 0.35, 0.08), heat)); g.add_color_stop_rgb(1, *mixc(hexc('#9c5a3c'), (1, 0.35, 0.08), max(0, heat - 0.4)))
        ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        ctx.move_to(310, 1500); ctx.line_to(310, 1050); ctx.curve_to(310, 900, 770, 900, 770, 1050); ctx.line_to(770, 1500); ctx.close_path()
        fill_ink(ctx, hexc('#1d1418'), 6)
        rnd = random.Random(3)
        for k in range(14):
            tally(ctx, 540 + rnd.uniform(-160, 160), 1440 - (k // 4)*28, 260, rnd.uniform(-0.4, 0.4), 0, 0.9)
        for k in range(6):
            flame(ctx, 380 + k*65, 1440, (90 + 230*heat)*(0.75 + 0.25*(k % 2)), t, k)
        for k in range(4): heatwave(ctx, 400 + k*90, 650, 300, t + k, max(0, heat - 0.4)*1.5)
        person(ctx, 990, 1880, 760, '#7a4a6b', 'bonnet', 'shock' if heat > 0.6 else 'neutral', look=-1, legs_hidden=1, arms=(-0.2, -0.6))
    layer(ctx, cam, 1.0, mid)

def s_flues(ctx, t, lt):
    cam = (1.05 + lt*0.03, 0, 0)
    tc = char_t(12, "until") - T[12] + 0.3
    hp = clamp(lt/(tc))       # heat progress along the flue
    def mid():
        # cut-away of an old timber wall
        ctx.set_source_rgb(*hexc('#4a3a34')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        for k in range(8):
            ctx.rectangle(-60 + k*160, -400, 110, 2800); fill_ink(ctx, hexc('#b07a46'), 5)
            ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(3)
            for j in range(12): ctx.move_to(-40 + k*160, j*200 - 300); ctx.curve_to(-20 + k*160, j*200 - 250, 0 + k*160, j*200 - 280, 30 + k*160, j*200 - 220); ctx.stroke()
        for j in range(4):
            ctx.rectangle(-2000, 200 + j*480, 5000, 80); fill_ink(ctx, hexc('#9a6a3c'), 5)
        # flue path: from bottom left, up, across, up to the right
        pts = [(140, 2100), (140, 1300), (900, 1300), (900, 600), (520, 600), (520, 240)]
        segs = [(pts[i], pts[i+1]) for i in range(len(pts) - 1)]
        lens = [math.hypot(b[0]-a[0], b[1]-a[1]) for a, b in segs]; tot = sum(lens)
        for wdt, col in ((110, INK), (94, hexc('#5a565e'))):
            ctx.move_to(*pts[0])
            for p in pts[1:]: ctx.line_to(*p)
            ctx.set_source_rgb(*col); ctx.set_line_width(wdt); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
        # glowing heat front
        dist = hp*tot; ctx.move_to(*pts[0]); acc = 0
        for (a, b), L in zip(segs, lens):
            if acc + L <= dist: ctx.line_to(*b); acc += L
            else:
                f = (dist - acc)/L; ctx.line_to(a[0] + (b[0]-a[0])*f, a[1] + (b[1]-a[1])*f); break
        ctx.set_source_rgb(1, 0.45 + 0.1*math.sin(t*8), 0.1); ctx.set_line_width(70); ctx.stroke()
        # the beam where it catches
        if lt > tc:
            u = lt - tc
            for k in range(5): flame(ctx, 600 + k*70, 240 + 80, 120 + 160*clamp(u*1.5), t, k)
            ctx.set_source_rgba(1, 0.5, 0.1, 0.25*clamp(u*2)); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def hall(ctx, x, gy, w, wet=0.0):
    h = 430
    ctx.rectangle(x, gy - h, w, h); fill_ink(ctx, mixc(hexc(STONE), (0.25, 0.22, 0.25), 0.45), 6)
    ctx.move_to(x - 30, gy - h); ctx.line_to(x + w/2, gy - h - 330); ctx.line_to(x + w + 30, gy - h); ctx.close_path(); fill_ink(ctx, hexc('#5d5866'), 6)
    win(ctx, x + w/2 - 80, gy - h - 140, 160, 260, 0, 0, 1)
    for tx in (x - 40, x + w - 50):
        ctx.rectangle(tx, gy - h - 120, 90, h + 120); fill_ink(ctx, mixc(hexc(STONE), (0.25, 0.22, 0.25), 0.35), 6)
    ctx.move_to(x + w/2 - 60, gy); ctx.line_to(x + w/2 - 60, gy - 120); ctx.curve_to(x + w/2 - 60, gy - 190, x + w/2 + 60, gy - 190, x + w/2 + 60, gy - 120)
    ctx.line_to(x + w/2 + 60, gy); ctx.close_path(); fill_ink(ctx, hexc('#5a3a28'), 5)

def s_hall(ctx, t, lt):
    gy = 1250
    cam = (1.08 + lt*0.04, 0, 0)
    layer(ctx, cam, 0.2, lambda: night(ctx, 0.6))
    def mid():
        # burning ruins to the right, hall saved on the left
        palace(ctx, 700, gy, 700, 0.8, t, ruin=0.6)
        hall(ctx, 120, gy, 500)
        street(ctx, gy)
        # hand pump engine + firefighters spraying
        for i, x in enumerate((180, 420)):
            def hose(ctx2, ex, ey, hh):
                ctx2.move_to(ex, ey); ctx2.line_to(ex + 50, ey - 40); ctx2.set_source_rgb(*hexc('#3a3a42')); ctx2.set_line_width(16); ctx2.stroke()
            person(ctx, x, gy + 520, 520, '#2f4a7a', 'cap', 'strain', arms=(-0.2, -2.0), prop=hose, lean=-0.05)
            # water arc
            ex = x + 120; ey = gy + 520 - 520*0.72
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            for k in range(14):
                u = ((lt*2 + k/14) % 1)
                px = ex + 50 + u*360; py = ey - 40 - 900*u + 700*u*u
                ctx.arc(px, py, 14, 0, 6.3); ctx.set_source_rgba(0.6, 0.8, 1, 0.9); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_compete(ctx, t, lt):
    cam = (1.08 + lt*0.04, 0, 0)
    def mid():
        wallpaper(ctx, '#e8d7b4', '#c7b28a')
        floorboards(ctx, 1500)
        # easel with drawings, each new one slides in
        for k in range(3):
            bx = 90 + k*320; by = 520
            ctx.rectangle(bx, by, 280, 360); fill_ink(ctx, (0.98, 0.97, 0.92), 5)
            ctx.save(); ctx.translate(bx + 30, by + 300); ctx.scale(0.22, 0.22)
            if k == 2:
                new_palace(ctx, 0, 0, 1000); clock_tower(ctx, 900, 0, 0.55)
            else:
                ctx.rectangle(0, -300 - k*60, 1000, 300 + k*60); fill_ink(ctx, hexc(['#d0a080', '#b0b8c0'][k]), 14)
                ctx.move_to(0, -300 - k*60); ctx.line_to(500, -600 - k*60); ctx.line_to(1000, -300 - k*60); ctx.close_path(); fill_ink(ctx, hexc('#7a6a6a'), 14)
            ctx.restore()
        # judges, one points at the third
        pick = lt > 1.8
        person(ctx, 300, 1880, 760, '#2f3550', 'topm', 'smile' if pick else 'neutral', arms=(-0.2, -2.4) if pick else None, look=1, legs_hidden=1)
        person(ctx, 760, 1900, 700, '#41506b', 'top', 'smile' if pick else 'bored', look=1, legs_hidden=1)
        if pick:
            ctx.set_source_rgba(1, 0.85, 0.2, 0.5*clamp((lt - 1.8)*3)); ctx.set_line_width(14)
            rrect(ctx, 720, 500, 320, 400, 20); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_bigben(ctx, t, lt):
    gy = 1350
    tb = char_t(15, "bell") - T[15]
    swing = 0.25*math.sin((lt - tb)*5)*math.exp(-max(0, lt - tb)*0.5) if lt > tb else 0.0
    k = sstep(lt/4.5)
    cam = (lerp(1.15, 1.0, k), 0, lerp(-200, 0, k))
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#3e7fd2', '#b8d0ec', -1200, 1400), cloud(ctx, 120, 200, 1.1), cloud(ctx, 640, 60, 0.9)))
    def mid():
        thames(ctx, gy, t, day=True)
        new_palace(ctx, -100, gy, 900)
        clock_tower(ctx, 840, gy, 0.6, swing)
        # sound rings
        if lt > tb:
            u = (lt - tb) % 1.2
            ctx.set_source_rgba(1, 1, 1, 0.7*(1 - u/1.2)); ctx.set_line_width(8)
            ctx.arc(840, gy - 0.6*1570, 100 + 300*u, 0, 6.3); ctx.stroke()
        # gentleman on the near bank holding a single tally stick
        ctx.rectangle(-2000, 1680, 5000, 600); fill_ink(ctx, hexc('#9a917f'), 5)
        person(ctx, 300, 2000, 620, '#41506b', 'top', 'smile', arms=(-0.2, -1.6), prop=holding_stick, look=1, legs_hidden=1)
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_tally), (T[2]-0.1, s_paper), (T[3]-0.1, s_order), (T[4]-0.1, s_furnace),
         (T[5]-0.1, s_stuffing), (T[6]-0.1, s_floor), (T[7]-0.1, s_catch), (T[8]-0.1, s_crowd),
         (T[9]-0.1, s_lucky), (T[11]-0.1, s_fireplace), (T[12]-0.1, s_flues), (T[13]-0.1, s_hall),
         (T[14]-0.1, s_compete), (T[15]-0.1, s_bigben), (END, None)]

_tc = T[7] - 0.1 + 0.9
_tflue = T[12] - 0.1 + char_t(12, "until") - T[12] + 0.3
_tbell = T[15] - 0.1 + char_t(15, "bell") - T[15]
KICKS += [(char_t(1, "split") + 0.15, 10), (_tc, 16), (_tc + 1.4, 12), (T[10] - 0.15, 10), (_tflue, 14), (_tbell, 12),
          (T[14] - 0.1 + 1.8, 8)]
RUMBLE = [(_tc + 0.6, T[9] - 0.1, 3)]
