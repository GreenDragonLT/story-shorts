# ---------------------------------------------------------------- story: The Monument That Grows Out of the Ground (Mexico City)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)

FLASH_AT = [T[1] - 0.05]
KICKS = []
RUMBLE = []
GOLD = hexc('#e8b830'); GOLD_D = hexc('#b07d1a')
STONE = hexc('#e9dfca'); STONE_D = hexc('#bfb196')
CLAY = '#7a6250'; FIRM = '#4e4440'
WATER = '#4f9ad0'

def sky_mx(ctx, y0=-800, y1=1400):
    sky(ctx, '#3e7fd2', '#b8d0ec', y0, y1)

def sky_gold(ctx, y0=-800, y1=1400):
    sky(ctx, '#ffb86b', '#f6d9a8', y0, y1)

def sky_night(ctx, y0=-800, y1=1400):
    sky(ctx, '#23264f', '#7a5f86', y0, y1)
    ctx.set_source_rgba(1, 1, 0.9, 0.8)
    rnd = random.Random(2)
    for k in range(40): ctx.arc(rnd.uniform(-400, 1500), rnd.uniform(-800, 900), rnd.uniform(2, 4), 0, 6.3); ctx.fill()

# ---------------------------------------------------------------- hero: the angel column
def angel_fig(ctx, x, y, s=1.0, rot=0.0, flap=0.0):
    """golden winged angel, feet at (x, y)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    # wings
    for side in (-1, 1):
        ctx.move_to(side*10, -110)
        ctx.curve_to(side*70, -190 - flap, side*150, -200 - flap, side*170, -170 - flap)
        ctx.curve_to(side*130, -150, side*110, -110, side*80, -80)
        ctx.curve_to(side*60, -70, side*30, -80, side*10, -90); ctx.close_path()
        fill_ink(ctx, mixc(GOLD, (1, 1, 1), 0.15), 5)
        ctx.set_source_rgba(*GOLD_D, 0.8); ctx.set_line_width(3)
        for k in range(3):
            ctx.move_to(side*(40 + k*35), -120 - k*12 - flap*0.5); ctx.line_to(side*(30 + k*30), -95 - k*4); ctx.stroke()
    # robe
    ctx.move_to(-22, -120); ctx.curve_to(-30, -70, -45, -20, -50, 0); ctx.line_to(50, 0)
    ctx.curve_to(40, -20, 30, -70, 22, -120); ctx.close_path()
    g = cairo.LinearGradient(-50, 0, 50, 0); g.add_color_stop_rgb(0, *mixc(GOLD, (1, 1, 1), 0.3)); g.add_color_stop_rgb(1, *GOLD_D)
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    # raised arm with wreath
    ctx.move_to(14, -112); ctx.line_to(40, -175); ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.move_to(14, -112); ctx.line_to(40, -175); ctx.set_source_rgb(*GOLD); ctx.set_line_width(8); ctx.stroke()
    ctx.arc(44, -195, 20, 0, 6.3); ctx.set_source_rgb(*INK); ctx.set_line_width(11); ctx.stroke_preserve()
    ctx.set_source_rgb(*GOLD); ctx.set_line_width(5); ctx.stroke()
    # head
    ctx.arc(0, -140, 22, 0, 6.3); fill_ink(ctx, GOLD, 5)
    ctx.restore()

def angel_column(ctx, x, P, ground_y, s=1.0, angel_on=True, angel_rot=0.0, angel_drop=None, t=0.0):
    """P = fixed top of the step stack (monument reference). Steps fill down to ground_y."""
    sh = 18*s
    # steps (behind ground cover; from ground_y up to P)
    n = max(0, int((ground_y - P)/sh) + 1)
    for k in range(n - 1, -1, -1):
        y = P + k*sh
        w = (330 + 26*k)*s
        ctx.rectangle(x - w/2, y, w, sh); fill_ink(ctx, mixc(STONE, STONE_D, 0.25 + 0.1*(k % 2)), 3*s)
    # plinth block
    ctx.rectangle(x - 150*s, P - 230*s, 300*s, 230*s); fill_ink(ctx, STONE, 6*s)
    ctx.set_source_rgba(0.15, 0.12, 0.3, 0.18); ctx.rectangle(x + 100*s, P - 230*s, 50*s, 230*s); ctx.fill()
    ctx.rectangle(x - 170*s, P - 250*s, 340*s, 28*s); fill_ink(ctx, STONE_D, 5*s)
    # bronze figures at the corners (simple seated shapes)
    for side in (-1, 1):
        bx = x + side*125*s
        ctx.arc(bx, P - 280*s, 26*s, 0, 6.3); fill_ink(ctx, hexc('#4d6b5a'), 4*s)
        rrect(ctx, bx - 30*s, P - 260*s, 60*s, 40*s, 10*s); fill_ink(ctx, hexc('#4d6b5a'), 4*s)
    # shaft
    top = P - 1050*s
    ctx.move_to(x - 48*s, P - 250*s); ctx.line_to(x - 38*s, top); ctx.line_to(x + 38*s, top); ctx.line_to(x + 48*s, P - 250*s); ctx.close_path()
    g = cairo.LinearGradient(x - 48*s, 0, x + 48*s, 0); g.add_color_stop_rgb(0, *mixc(STONE, (1, 1, 1), 0.3)); g.add_color_stop_rgb(1, *STONE_D)
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6*s); ctx.stroke()
    ctx.set_source_rgba(*GOLD_D, 0.9); ctx.set_line_width(5*s)
    for k in range(1, 5):
        yy = P - 250*s - k*(800*s)/5
        ctx.move_to(x - 44*s, yy); ctx.line_to(x + 44*s, yy); ctx.stroke()
    # capital
    rrect(ctx, x - 70*s, top - 40*s, 140*s, 46*s, 10*s); fill_ink(ctx, GOLD, 5*s)
    rrect(ctx, x - 55*s, top - 70*s, 110*s, 32*s, 8*s); fill_ink(ctx, STONE, 5*s)
    if angel_on:
        angel_fig(ctx, x, top - 70*s, s, angel_rot, 4*math.sin(t*2))
    if angel_drop is not None:
        ax, ay, ar = angel_drop
        angel_fig(ctx, ax, ay, s, ar)

def ground_cover(ctx, gy, col='#b3ab9d'):
    ctx.rectangle(-3000, gy, 9000, 4000); fill_ink(ctx, hexc(col), 5)
    ctx.set_source_rgba(0, 0, 0, 0.07)
    for i in range(-3000, 6000, 90): ctx.rectangle(i, gy + 30, 50, 8); ctx.fill()

MX_COLS = ['#e0607a', '#3fb6a8', '#f2c230', '#d9773a', '#7a5fb0', '#5c9fd6', '#e89a6b']
def mx_building(ctx, x, gy, w, h, col, seed=0):
    rnd = random.Random(seed)
    ctx.rectangle(x, gy - h, w, h); fill_ink(ctx, hexc(col), 5)
    ctx.set_source_rgba(0.15, 0.12, 0.3, 0.18); ctx.rectangle(x + w*0.85, gy - h, w*0.15, h); ctx.fill()
    ctx.rectangle(x - 8, gy - h - 18, w + 16, 22); fill_ink(ctx, mixc(hexc(col), (1, 1, 1), 0.45), 4)
    cols = max(2, int(w // 90)); rows = max(1, int((h - 120)//120))
    for r in range(rows):
        for c in range(cols):
            wx = x + (c + 0.5)*w/cols - 22; wy = gy - h + 40 + r*120
            rrect(ctx, wx, wy, 44, 70, 18); fill_ink(ctx, hexc('#2f4a63'), 3.5)
            ctx.rectangle(wx - 6, wy + 66, 56, 10); fill_ink(ctx, hexc('#f4ead8'), 2.5)
            if rnd.random() < 0.4:   # flower pot balcony
                ctx.arc(wx + 22, wy + 84, 10, 0, 6.3); ctx.set_source_rgb(*hexc('#d94a6a')); ctx.fill()
    rrect(ctx, x + w*0.15, gy - 110, 54, 110, 22); fill_ink(ctx, hexc('#5a3a26'), 4)

def jacaranda(ctx, x, gy, s=1.0):
    ctx.rectangle(x - 14*s, gy - 260*s, 28*s, 260*s); fill_ink(ctx, hexc('#6b4a33'), 4)
    for dx, dy, r in [(0, -320, 120), (-90, -260, 90), (90, -260, 95), (0, -220, 90)]:
        ctx.arc(x + dx*s, gy + dy*s, r*s, 0, 6.3); fill_ink(ctx, hexc('#9a7ad6'), 5)
    ctx.set_source_rgba(1, 1, 1, 0.25)
    for k in range(6): ctx.arc(x + (k*37 % 160 - 80)*s, gy + (-340 + k*23 % 120)*s, 12*s, 0, 6.3); ctx.fill()

def volcanoes(ctx, gy):
    for vx, vh, vw in ((80, 520, 520), (820, 440, 480)):
        ctx.move_to(vx - vw, gy); ctx.line_to(vx - 70, gy - vh); ctx.line_to(vx + 70, gy - vh); ctx.line_to(vx + vw, gy); ctx.close_path()
        fill_ink(ctx, hexc('#8fa0b8'), 4)
        ctx.move_to(vx - 140, gy - vh + 110); ctx.line_to(vx - 70, gy - vh); ctx.line_to(vx + 70, gy - vh); ctx.line_to(vx + 140, gy - vh + 110)
        ctx.curve_to(vx + 60, gy - vh + 80, vx - 60, gy - vh + 130, vx - 140, gy - vh + 110); ctx.close_path(); fill_ink(ctx, (0.97, 0.97, 1.0), 3)

def city_row(ctx, gy, x0=-500, n=9, seed=0, hmin=420, hmax=720):
    rnd = random.Random(seed); x = x0
    for i in range(n):
        w = rnd.uniform(190, 280); h = rnd.uniform(hmin, hmax)
        mx_building(ctx, x, gy, w, h, MX_COLS[(i + seed) % len(MX_COLS)], seed*10 + i)
        x += w + 12

def drop(ctx, x, y, r=12, a=1.0):
    ctx.move_to(x, y - r*1.8); ctx.curve_to(x + r, y - r*0.6, x + r, y + r, x, y + r)
    ctx.curve_to(x - r, y + r, x - r, y - r*0.6, x, y - r*1.8); ctx.close_path()
    ctx.set_source_rgba(*hexc(WATER), a); ctx.fill_preserve(); ctx.set_source_rgba(*INK, a); ctx.set_line_width(3); ctx.stroke()

def underground(ctx, gy, depth=900, wet=1.0, squeeze=0.0, t=0.0, firm_y=None):
    """cross-section below gy: soft clay 'sponge' layer, then firm ground"""
    thick = depth*(1 - 0.28*squeeze)
    firm_y = gy + thick if firm_y is None else firm_y
    ctx.rectangle(-3000, gy, 9000, firm_y - gy)
    g = cairo.LinearGradient(0, gy, 0, firm_y); g.add_color_stop_rgb(0, *hexc('#8d725c')); g.add_color_stop_rgb(1, *hexc(CLAY))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    # sponge pores
    rnd = random.Random(5)
    for k in range(90):
        x = rnd.uniform(-400, 1500); y = gy + 30 + rnd.random()*(firm_y - gy - 60)
        r = rnd.uniform(10, 26)*(1 - 0.5*squeeze)
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 1 - 0.45*squeeze)
        ctx.arc(0, 0, r, 0, 6.3); ctx.restore()
        if rnd.random() < wet:
            ctx.set_source_rgb(*hexc(WATER)); ctx.fill_preserve()
        else:
            ctx.set_source_rgb(*hexc('#5a4536')); ctx.fill_preserve()
        ctx.set_source_rgba(*INK, 0.6); ctx.set_line_width(2.5); ctx.stroke()
    ctx.rectangle(-3000, firm_y, 9000, 3000); fill_ink(ctx, hexc(FIRM), 5)
    ctx.set_source_rgba(0, 0, 0, 0.25)
    for k in range(30):
        ctx.arc((k*173) % 1700 - 300, firm_y + 60 + (k*97 % 700), 14 + k % 3*6, 0, 6.3); ctx.fill()

def pump(ctx, x, gy, t, on=True):
    # pipe down into the ground
    ctx.rectangle(x - 22, gy - 60, 44, 1000); fill_ink(ctx, hexc('#8a9099'), 5)
    # pumphouse
    rrect(ctx, x - 110, gy - 230, 220, 180, 14); fill_ink(ctx, hexc('#3fb6a8'), 6)
    ctx.arc(x, gy - 140, 50, 0, 6.3); fill_ink(ctx, hexc('#c8ccd2'), 5)
    a = t*6 if on else 0
    ctx.move_to(x, gy - 140); ctx.line_to(x + 40*math.cos(a), gy - 140 + 40*math.sin(a)); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    # outlet pipe to the right with water pouring
    ctx.rectangle(x + 110, gy - 190, 180, 36); fill_ink(ctx, hexc('#8a9099'), 5)
    if on:
        for k in range(5):
            ph = (t*2 + k/5) % 1
            drop(ctx, x + 300 + ph*40, gy - 160 + ph*200, 11, 1 - ph*0.5)
    # rising water drops inside the pipe
    if on:
        for k in range(6):
            ph = (t*0.9 + k/6) % 1
            drop(ctx, x, gy + 900 - ph*900, 9, 0.9)

# ---------------------------------------------------------------- shots
def s_hook(ctx, t, lt):
    gy = 1500
    u = sstep(lt/6.0)
    P = gy - (9 + u*14)*18*0.62
    cam = (1.0 + lt*0.03, 0, 120)
    layer(ctx, cam, 0.2, lambda: (sky_mx(ctx), cloud(ctx, 100, 250, 1.1), cloud(ctx, 780, 160, 0.9)))
    layer(ctx, cam, 0.45, lambda: city_row(ctx, gy - 40, -500, 9, 1, 380, 620))
    def mid():
        angel_column(ctx, 540, P, gy, 0.62, t=t)
        ground_cover(ctx, gy)
        jacaranda(ctx, 70, gy + 40, 0.9); jacaranda(ctx, 1010, gy + 40, 0.9)
        person(ctx, 240, gy + 360, 380, '#d9773a', 'cap', 'shock', look=1, arms=(-0.3, -2.7))
        person(ctx, 840, gy + 360, 380, '#5c9fd6', None, 'shock', look=-1, arms=(2.7, 0.3))
    layer(ctx, cam, 1.0, mid)

def s_setting(ctx, t, lt):
    gy = 1500
    k = sstep(lt/4.8)
    s = 0.82; P = gy - 9*18*s
    top = P - 1050*s
    cam = (lerp(2.0, 1.0, k), 0, lerp(top - 960 - 60, 0, k))
    layer(ctx, cam, 0.2, lambda: (sky_mx(ctx, -1400, 1500), cloud(ctx, 120, 100, 1.2), cloud(ctx, 760, 20, 1.0)))
    layer(ctx, cam, 0.45, lambda: city_row(ctx, gy - 40, -500, 9, 2, 380, 620))
    def mid():
        angel_column(ctx, 540, P, gy, s, t=t)
        ground_cover(ctx, gy)
        jacaranda(ctx, 60, gy + 40, 0.9); jacaranda(ctx, 1020, gy + 40, 0.9)
        cols = ['#41506b', '#7a4a6b', '#3d6b52', '#a65b3c', '#2c2a2e']
        hats = ['top', 'bonnet', 'bowler', 'bonnet', 'topm']
        for i, x in enumerate((150, 330, 750, 930, 560)):
            if x == 560: continue
            person(ctx, x, gy + 330 + (i % 2)*40, 360, cols[i], hats[i], 'smile', look=(1 if x < 540 else -1), blink=((int(t*10) + i*7) % 23 == 0))
    layer(ctx, cam, 1.0, mid)

def s_lake(ctx, t, lt):
    gy = 1150
    td = (char_t(2, "and over") - T[2])
    dr = sstep((lt - td)/1.6)
    cam = (1.05 + lt*0.03, 0, 100)
    layer(ctx, cam, 0.2, lambda: sky_mx(ctx))
    layer(ctx, cam, 0.4, lambda: volcanoes(ctx, gy))
    def mid():
        # lake bed (revealed as it drains)
        ctx.rectangle(-3000, gy, 9000, 3000); fill_ink(ctx, hexc('#9c8466'), 5)
        ctx.set_source_rgba(0.3, 0.2, 0.1, 0.25)
        for k in range(40): ctx.arc((k*173) % 1500 - 200, gy + 50 + (k*61 % 900), 8, 0, 6.3); ctx.fill()
        # water, shrinking into puddles
        wa = 1 - dr
        if wa > 0.02:
            ctx.save(); ctx.translate(540, gy + 450); ctx.scale(1, 0.55)
            ctx.arc(0, 0, 1100*(0.25 + 0.75*wa), 0, 6.3); ctx.restore()
            ctx.set_source_rgba(*hexc(WATER), 0.95); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            ctx.set_source_rgba(1, 1, 1, 0.5*wa); ctx.set_line_width(6)
            for k in range(8):
                xx = (k*190 + t*30) % 1300 - 100; yy = gy + 120 + (k*83 % 600)
                ctx.move_to(xx, yy); ctx.line_to(xx + 70, yy); ctx.stroke()
        # island with temple
        ctx.save(); ctx.translate(540, gy + 420); ctx.scale(1, 0.4)
        ctx.arc(0, 0, 330, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#6f9a4a'), 5)
        for k in range(4):
            w = 300 - k*60; y = gy + 380 - k*70
            ctx.rectangle(540 - w/2, y - 70, w, 70); fill_ink(ctx, hexc('#d9c49a'), 5)
        ctx.rectangle(540 - 40, gy + 100, 80, 60); fill_ink(ctx, hexc('#c9362c'), 4)
        ctx.rectangle(520, gy + 220, 40, 160); fill_ink(ctx, hexc('#b8a47c'), 3)
        # canoe paddling (only while water)
        if wa > 0.4:
            cx = 180 + lt*70
            ctx.move_to(cx - 110, gy + 600); ctx.curve_to(cx - 60, gy + 640, cx + 60, gy + 640, cx + 110, gy + 600); ctx.close_path(); fill_ink(ctx, hexc('#7a4a2c'), 5)
            person(ctx, cx, gy + 712, 260, '#3fb6a8', None, 'smile', legs_hidden=1, arms=(-0.2, -1.2 + 0.5*math.sin(t*5)))
        # later: little Spanish-era houses appearing on the dried bed
        if dr > 0.3:
            for k, x in enumerate((60, 900, 180, 1000)):
                a = clamp((dr - 0.3 - k*0.12)*4)
                if a > 0:
                    mx_building(ctx, x - 80, gy + 650 + k % 2*150, 160, 200*a, MX_COLS[k], k)
    layer(ctx, cam, 1.0, mid)

def s_sponge(ctx, t, lt):
    gy = 700
    cam = (1.0 + lt*0.04, 0, lerp(-80, 120, sstep(lt/3.5)))
    layer(ctx, cam, 0.2, lambda: sky_mx(ctx, -800, 700))
    def mid():
        city_row(ctx, gy, -300, 7, 3, 250, 420)
        street(ctx, gy, '#8d8478'); ctx.new_path()
        underground(ctx, gy + 60, 1000, 1.0, 0.0, t)
        # water beads glinting
        rnd = random.Random(8)
        for k in range(8):
            ph = (t*0.7 + rnd.random()) % 1
            drop(ctx, rnd.uniform(0, 1080), gy + 200 + rnd.random()*700 + ph*30, 9, 0.6 + 0.4*math.sin(ph*math.pi))
    layer(ctx, cam, 1.0, mid)

def s_pump(ctx, t, lt):
    gy = 760
    dry = clamp(lt/4.0)
    cam = (1.05 + lt*0.035, 0, 60)
    layer(ctx, cam, 0.2, lambda: sky_mx(ctx, -800, 760))
    def mid():
        city_row(ctx, gy, -300, 7, 4, 280, 460)
        street(ctx, gy); ctx.new_path()
        underground(ctx, gy + 60, 1000, 1.0 - 0.6*dry, 0.0, t)
        pump(ctx, 540, gy + 60, t)
        person(ctx, 250, gy + 55, 300, '#f2c230', 'cap', 'smile', look=1)
    layer(ctx, cam, 1.0, mid)

def s_squeeze(ctx, t, lt):
    sq = sstep(lt/3.0)
    gy0 = 760; gy = gy0 + 150*sq
    firm = gy0 + 60 + 1000
    cam = (1.05 + lt*0.035, 0, 80)
    layer(ctx, cam, 0.2, lambda: sky_mx(ctx, -800, 900))
    def mid():
        # ghost line where the street used to be
        ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(6); ctx.set_dash([24, 18])
        ctx.move_to(-200, gy0); ctx.line_to(1300, gy0); ctx.stroke(); ctx.set_dash([])
        city_row(ctx, gy, -300, 7, 4, 280, 460)
        street(ctx, gy); ctx.new_path()
        underground(ctx, gy + 60, firm - gy - 60, 0.4, sq, t, firm_y=firm)
        # cracks in the street
        if sq > 0.3:
            ctx.set_source_rgb(*INK); ctx.set_line_width(5)
            for cx in (200, 620, 900):
                ctx.move_to(cx, gy + 2)
                for j in range(4): ctx.line_to(cx + (18 if j % 2 else -14), gy + 10 + j*12*sq)
                ctx.stroke()
        for i, x in enumerate((300, 780)):
            person(ctx, x, gy + 50, 300, ['#e0607a', '#5c9fd6'][i], ['bonnet', 'cap'][i], 'scared', arms=(-2.4, 2.4))
    layer(ctx, cam, 1.0, mid)

def s_anchor(ctx, t, lt):
    gy = 900; firm = 1500
    cam = (lerp(1.25, 1.0, sstep(lt/2.5)), 0, lerp(400, 60, sstep(lt/2.5)))
    layer(ctx, cam, 0.2, lambda: sky_mx(ctx, -900, 900))
    def mid():
        underground(ctx, gy + 30, 0, 0.3, 0.6, t, firm_y=firm)
        # deep foundation piles down to firm ground
        for px in (430, 500, 580, 650):
            ctx.rectangle(px - 16, gy, 32, firm + 160 - gy); fill_ink(ctx, hexc('#9aa3ad'), 4)
        rrect(ctx, 360, gy - 10, 360, 60, 10); fill_ink(ctx, hexc('#9aa3ad'), 5)
        angel_column(ctx, 540, gy - 10, gy - 10, 0.52, t=t)
        ctx.rectangle(-3000, gy, 3360, 30); fill_ink(ctx, hexc('#b3ab9d'), 4)
        ctx.rectangle(720, gy, 3000, 30); fill_ink(ctx, hexc('#b3ab9d'), 4)
        # glow on the firm layer where piles sit
        a = 0.35 + 0.25*math.sin(t*4)
        for px in (430, 500, 580, 650):
            ctx.arc(px, firm + 160, 30, 0, 6.3); ctx.set_source_rgba(1, 0.85, 0.3, a); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_rise(ctx, t, lt):
    k = sstep(lt/2.6)
    gy = 1350 + 230*k
    s = 0.72; P = 1350 - 9*18*s
    cam = (1.0 + lt*0.03, 0, 120)
    layer(ctx, cam, 0.2, lambda: (sky_mx(ctx), cloud(ctx, 150, 200, 1.0)))
    layer(ctx, cam, 0.45, lambda: city_row(ctx, gy - 30, -500, 9, 5, 380, 600))
    def mid():
        angel_column(ctx, 540, P, gy, s, t=t)
        ground_cover(ctx, gy)
        jacaranda(ctx, 70, gy + 40, 0.85); jacaranda(ctx, 1010, gy + 40, 0.85)
        person(ctx, 230, gy + 330, 330, '#3fb6a8', 'cap', 'shock', look=1)
        person(ctx, 860, gy + 330, 330, '#e0607a', 'bonnet', 'shock', look=-1)
    layer(ctx, cam, 1.0, mid)

def s_steps(ctx, t, lt):
    gy = 1500
    dur = T[9] - T[8]
    t9 = char_t(8, "Workers") - T[8]
    nsteps = 9 if lt < t9 else min(23, 9 + int((lt - t9)/((dur - t9 - 0.3)/14)) + 1)
    s = 1.0
    P = gy - nsteps*18*s
    cam = (1.22 + lt*0.03, 0, 250)
    layer(ctx, cam, 0.2, lambda: sky_mx(ctx))
    layer(ctx, cam, 0.45, lambda: city_row(ctx, gy - 60, -500, 9, 6, 380, 600))
    def mid():
        angel_column(ctx, 540, P, gy, s, t=t)
        ground_cover(ctx, gy)
        def block(ctx2, ex, ey, hh):
            ctx2.rectangle(ex - 50, ey - 30, 100, 34); fill_ink(ctx2, STONE, 4)
        hardhat = lambda x, face, ph: person(ctx, x, gy + 60, 300, '#e07a2e', 'cap', face, arms=(0.3, -1.3 + 0.2*math.sin(t*6 + ph)), prop=block, look=1 if x < 540 else -1)
        if lt > t9 - 0.3:
            hardhat(220, 'strain', 0); hardhat(860, 'strain', 2)
        else:
            person(ctx, 250, gy + 60, 300, '#41506b', 'bowler', 'neutral', look=1)
    layer(ctx, cam, 1.0, mid)

def s_lucky(ctx, t, lt):
    gy = 1500
    s = 0.72; P = gy - 23*18*s
    cam = (1.0 + lt*0.04, 0, 40)
    layer(ctx, cam, 0.2, lambda: (sky_mx(ctx), cloud(ctx, 100, 200, 1.0), cloud(ctx, 800, 300, 0.8)))
    layer(ctx, cam, 0.45, lambda: city_row(ctx, gy - 40, -500, 9, 7, 380, 620))
    def mid():
        angel_column(ctx, 540, P, gy, s, t=t)
        ground_cover(ctx, gy)
        for i, x in enumerate((200, 880)):
            person(ctx, x, gy + 320, 340, ['#7a5fb0', '#f2c230'][i], [None, 'cap'][i], 'smile', look=(1 if x < 540 else -1), arms=(-0.4, -2.6) if i == 0 else (2.6, 0.4))
    layer(ctx, cam, 1.0, mid)

def s_quake(ctx, t, lt):
    gy = 1550
    s = 0.72; P = gy - 23*18*s
    tq = char_t(10, "earthquake") - T[10] - 0.1
    tf = char_t(10, "shook") - T[10] + 0.3
    top = P - 1050*s - 70*s
    u = lt - tf
    if u < 0:
        ang_on = True; rot = 0.12*math.sin(lt*22)*clamp((lt - tq)*2); drop_ = None
    else:
        ang_on = False
        fall = min(u, 0.9)
        x = 540 + 260*fall; y = top + 1800*fall*fall*1.15
        y = min(y, gy + 60)
        r = 0.4 + 2.2*fall if y < gy + 60 else 1.9
        drop_ = (x, y, r)
    cam = (1.0 + lt*0.03, 0, -60)
    layer(ctx, cam, 0.2, lambda: sky_night(ctx))
    layer(ctx, cam, 0.45, lambda: city_row(ctx, gy - 40, -500, 9, 8, 380, 620))
    def mid():
        ctx.save(); ctx.translate(540, P); ctx.rotate(0.02*math.sin(lt*25)*clamp((lt - tq)*2)*(1 if u < 0.6 else 0)); ctx.translate(-540, -P)
        if ang_on:
            angel_column(ctx, 540, P, gy, s, True, rot, t=t)
        else:
            angel_column(ctx, 540, P, gy, s, False, t=t)
        ctx.restore()
        ground_cover(ctx, gy, '#7d7890')
        if drop_ is not None:
            angel_fig(ctx, drop_[0], drop_[1], s, drop_[2])
            if drop_[1] >= gy + 59:
                # broken bits
                rnd = random.Random(4)
                for k in range(8):
                    ctx.arc(drop_[0] + rnd.uniform(-160, 160), gy + 70 + rnd.uniform(-10, 30), rnd.uniform(8, 18), 0, 6.3); fill_ink(ctx, GOLD, 3)
    layer(ctx, cam, 1.0, mid)

def s_analogy(ctx, t, lt):
    tsq = char_t(11, "Squeeze") - T[11]
    sq = sstep((lt - tsq)/1.4)
    cam = (1.08 + lt*0.035, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#e8d7b4')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        ctx.set_source_rgba(*hexc('#c7b28a'), 0.6)
        for i in range(-10, 30): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()
        ctx.rectangle(-1000, 1300, 3000, 1200); fill_ink(ctx, hexc('#8a5a36'))
        # plate
        ctx.save(); ctx.translate(500, 1300); ctx.scale(1, 0.18); ctx.arc(0, 0, 330, 0, 6.3); ctx.restore(); fill_ink(ctx, (0.96, 0.96, 0.98), 5)
        # sponge
        h = 380*(1 - 0.45*sq); top = 1290 - h
        rrect(ctx, 300, top, 400, h, 26); fill_ink(ctx, mixc(hexc('#f2d24a'), hexc('#c9a52a'), sq*0.6), 6)
        rnd = random.Random(3)
        for k in range(26):
            ctx.save(); ctx.translate(330 + rnd.random()*340, top + 20 + rnd.random()*(h - 40)); ctx.scale(1, 1 - 0.45*sq)
            ctx.arc(0, 0, 9 + rnd.random()*8, 0, 6.3); ctx.restore(); ctx.set_source_rgb(*hexc('#b8901f')); ctx.fill()
        # pencil through the sponge down to the plate (stays put)
        ctx.rectangle(478, 780, 44, 510); fill_ink(ctx, hexc('#f2a03a'), 5)
        ctx.move_to(478, 780); ctx.line_to(500, 730); ctx.line_to(522, 780); ctx.close_path(); fill_ink(ctx, hexc('#f0d9b5'), 4)
        ctx.move_to(492, 748); ctx.line_to(500, 730); ctx.line_to(508, 748); ctx.close_path(); ctx.set_source_rgb(*INK); ctx.fill()
        # redraw sponge front strip so the pencil looks pushed through
        rrect(ctx, 300, top + 30, 170, h - 30, 20); ctx.set_source_rgb(*mixc(hexc('#f2d24a'), hexc('#c9a52a'), sq*0.6)); ctx.fill()
        rrect(ctx, 530, top + 30, 170, h - 30, 20); ctx.fill()
        rrect(ctx, 300, top, 400, h, 26); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        # hands pressing down on both sides
        if lt > tsq - 0.4:
            for hx in (370, 630):
                ctx.save(); ctx.translate(hx, top - 40); ctx.scale(1, 0.7)
                ctx.arc(0, 0, 70, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#f3e3cf'), 5, PLUM)
                ctx.move_to(hx, top - 80); ctx.line_to(hx + (hx - 500)*0.4, top - 600); ctx.set_source_rgb(*hexc('#41506b')); ctx.set_line_width(46); ctx.stroke()
        # water running out onto the plate
        if sq > 0.05:
            for k in range(8):
                ph = (t*1.6 + k/8) % 1
                side = -1 if k % 2 else 1
                drop(ctx, 500 + side*(210 + ph*60), 1150 + ph*130, 12, 1 - ph*0.4)
            ctx.save(); ctx.translate(500, 1300); ctx.scale(1, 0.15); ctx.arc(0, 0, 300*sq, 0, 6.3); ctx.restore()
            ctx.set_source_rgba(*hexc(WATER), 0.7); ctx.fill()
        person(ctx, 900, 1750, 600, '#7a5fb0', 'glasses', 'shock' if sq > 0.6 else 'neutral', legs_hidden=1, look=-1)
    layer(ctx, cam, 1.0, mid)

def s_city_sponge(ctx, t, lt):
    sink = 40*lt
    gy = 760 + sink
    cam = (1.0 + lt*0.03, 0, 100)
    layer(ctx, cam, 0.2, lambda: (sky_mx(ctx, -800, 900), cloud(ctx, 120, 150, 1.0)))
    def mid():
        city_row(ctx, gy, -400, 8, 9, 260, 520)
        street(ctx, gy); ctx.new_path()
        # sponge-coloured ground: the city sits on a giant sponge
        ctx.rectangle(-2000, gy + 60, 5000, 3000); fill_ink(ctx, hexc('#e3c24a'), 6)
        rnd = random.Random(12)
        for k in range(70):
            ctx.save(); ctx.translate(rnd.uniform(-200, 1300), gy + 100 + rnd.random()*1100); ctx.scale(1, 0.8)
            ctx.arc(0, 0, rnd.uniform(12, 30), 0, 6.3); ctx.restore(); ctx.set_source_rgb(*hexc('#b8901f')); ctx.fill()
        for k in range(10):
            ph = (t*1.2 + k/10) % 1
            drop(ctx, 60 + k*105, gy + 1300 + ph*250, 12, 1 - ph)
        # tiny angel column in the skyline, standing on its own
        angel_column(ctx, 820, 760 - 4*18*0.3, gy, 0.3, t=t)
    layer(ctx, cam, 1.0, mid)

def cathedral(ctx, x, gy, tilt=0.0):
    ctx.save(); ctx.translate(x, gy); ctx.rotate(tilt)
    col = hexc('#c9a989')
    ctx.rectangle(-340, -420, 680, 420); fill_ink(ctx, col, 6)
    for side in (-1, 1):
        tx = side*260
        ctx.rectangle(tx - 80, -760, 160, 760); fill_ink(ctx, col, 6)
        ctx.rectangle(tx - 60, -840, 120, 80); fill_ink(ctx, mixc(col, (1, 1, 1), 0.2), 5)
        ctx.save(); ctx.translate(tx, -840); ctx.scale(1, 1.4); ctx.arc(0, 0, 50, math.pi, 2*math.pi); ctx.restore(); ctx.close_path(); fill_ink(ctx, hexc('#9aa3ad'), 5)
        for j in range(3):
            rrect(ctx, tx - 22, -700 + j*170, 44, 90, 20); fill_ink(ctx, hexc('#3b4a63'), 4)
    ctx.save(); ctx.translate(0, -420); ctx.scale(1, 0.9); ctx.arc(0, 0, 130, math.pi, 2*math.pi); ctx.restore(); ctx.close_path(); fill_ink(ctx, hexc('#d9b26a'), 5)
    rrect(ctx, -70, -260, 140, 260, 60); fill_ink(ctx, hexc('#5a3a26'), 5)
    ctx.arc(0, -340, 40, 0, 6.3); fill_ink(ctx, hexc('#7fb3e0'), 4)
    ctx.restore()

def s_cathedral(ctx, t, lt):
    gy = 1350
    tc = char_t(13, "Streets") - T[13]
    tp = char_t(13, "pipes") - T[13]
    cam = (1.05 + lt*0.035, 0, 60)
    layer(ctx, cam, 0.2, lambda: sky_mx(ctx))
    def mid():
        ctx.rectangle(-2000, gy, 6000, 3000); fill_ink(ctx, hexc('#b3ab9d'), 5)
        cathedral(ctx, 540, gy + 20, -0.06)
        ctx.rectangle(-2000, gy + 40, 6000, 3000); fill_ink(ctx, hexc('#8d8478'), 5)
        # crack zig-zagging toward camera
        c = clamp((lt - tc)/0.6)
        if c > 0:
            ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.set_line_join(cairo.LINE_JOIN_MITER)
            pts = [(420, gy + 60), (480, gy + 160), (390, gy + 260), (500, gy + 380), (410, gy + 500), (540, gy + 640)]
            n = 1 + int(c*(len(pts) - 1))
            ctx.move_to(*pts[0])
            for p in pts[1:n + 1]: ctx.line_to(*p)
            ctx.stroke()
        # burst pipe spraying
        if lt > tp:
            u = lt - tp
            ctx.rectangle(700, gy + 380, 400, 50); fill_ink(ctx, hexc('#8a9099'), 5)
            rnd = random.Random(6)
            for k in range(26):
                ph = (u*1.3 + rnd.random()) % 1
                ang = -math.pi/2 + rnd.uniform(-0.5, 0.5)
                sp = 900
                x = 760 + math.cos(ang)*sp*ph; y = gy + 380 + math.sin(ang)*sp*ph + 900*ph*ph
                drop(ctx, x, y, 11, 1 - ph*0.6)
        person(ctx, 200, gy + 420, 360, '#e0607a', 'bonnet', 'shock' if lt > tc else 'neutral', look=1)
    layer(ctx, cam, 1.0, mid)

def s_satellite(ctx, t, lt):
    cam = (1.05 + lt*0.04, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#0e1030')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        rnd = random.Random(1)
        for k in range(80):
            ctx.arc(rnd.uniform(-200, 1300), rnd.uniform(-200, 2100), rnd.uniform(1.5, 3.5), 0, 6.3); ctx.set_source_rgba(1, 1, 0.9, 0.5 + 0.5*rnd.random()); ctx.fill()
        # earth curve
        ctx.arc(540, 3400, 2000, 0, 6.3)
        g = cairo.LinearGradient(0, 1400, 0, 2100); g.add_color_stop_rgb(0, *hexc('#3f7fd2')); g.add_color_stop_rgb(1, *hexc('#24548f'))
        ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        ctx.save(); ctx.translate(560, 1500); ctx.scale(1, 0.35)
        ctx.arc(0, 0, 260, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#7fae55'), 5)
        # pulsing radar beam to the city dot
        sx = 200 + lt*180; sy = 650
        for k in range(3):
            ph = (t*1.5 + k/3) % 1
            ctx.move_to(sx, sy + 40); ctx.line_to(lerp(sx, 560, ph) - 60*ph, lerp(sy, 1490, ph)); ctx.line_to(lerp(sx, 560, ph) + 60*ph, lerp(sy, 1490, ph)); ctx.close_path()
            ctx.set_source_rgba(1, 0.85, 0.3, 0.25*(1 - ph)); ctx.fill()
        ctx.arc(560, 1490, 14 + 6*math.sin(t*8), 0, 6.3); ctx.set_source_rgb(1, 0.4, 0.3); ctx.fill()
        # satellite
        ctx.save(); ctx.translate(sx, sy); ctx.rotate(0.15)
        for side in (-1, 1):
            ctx.rectangle(side*60 - (130 if side < 0 else 0), -30, 130, 60); fill_ink(ctx, hexc('#3b5fa8'), 5)
            ctx.set_source_rgba(1, 1, 1, 0.4); ctx.set_line_width(2)
            for j in range(1, 4): ctx.move_to(side*60 - (130 if side < 0 else 0) + j*32, -30); ctx.line_to(side*60 - (130 if side < 0 else 0) + j*32, 30)
            ctx.stroke()
        rrect(ctx, -60, -50, 120, 100, 14); fill_ink(ctx, hexc('#d9b26a'), 5)
        ctx.arc(0, 60, 30, 0, math.pi); ctx.close_path(); fill_ink(ctx, hexc('#c8ccd2'), 4)
        ctx.restore()
    layer(ctx, cam, 1.0, mid)

def s_end(ctx, t, lt):
    k = sstep(lt/5.0)
    s = 0.62
    gy = 1500 + 60*k
    P = 1500 - 23*18*s
    cam = (lerp(1.25, 0.95, k), 0, lerp(-250, 80, k))
    layer(ctx, cam, 0.2, lambda: (sky_gold(ctx, -1500, 1500), cloud(ctx, 100, 100, 1.0, (1, 0.95, 0.85)), cloud(ctx, 800, 250, 0.8, (1, 0.95, 0.85))))
    layer(ctx, cam, 0.45, lambda: city_row(ctx, gy - 30, -600, 10, 10, 380, 600))
    def mid():
        angel_column(ctx, 540, P, gy, s, t=t)
        ground_cover(ctx, gy)
        jacaranda(ctx, 40, gy + 40, 0.8); jacaranda(ctx, 1040, gy + 40, 0.8)
        for i, x in enumerate((210, 380, 720, 880)):
            person(ctx, x, gy + 300 + (i % 2)*30, 300, MX_COLS[i], ['cap', 'bonnet', None, 'cap'][i], 'smile', look=(1 if x < 540 else -1), blink=((int(t*10) + i*5) % 21 == 0))
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_setting), (T[2]-0.1, s_lake), (T[3]-0.1, s_sponge), (T[4]-0.1, s_pump),
         (T[5]-0.1, s_squeeze), (T[6]-0.1, s_anchor), (T[7]-0.1, s_rise), (T[8]-0.1, s_steps),
         (T[9]-0.1, s_lucky), (T[10]-0.1, s_quake), (T[11]-0.1, s_analogy), (T[12]-0.1, s_city_sponge),
         (T[13]-0.1, s_cathedral), (T[14]-0.1, s_satellite), (T[15]-0.1, s_end), (END, None)]

_tq = char_t(10, "earthquake") - 0.1 - 0.1
_tf = T[10] - 0.1 + (char_t(10, "shook") - T[10] + 0.3)
_tland = _tf + 0.75
KICKS += [(T[5] - 0.1 + 1.5, 10), (_tq, 14), (_tland, 24), (char_t(13, "Streets") + 0.05, 12), (char_t(13, "pipes") + 0.0, 10)]
RUMBLE = [(T[5] - 0.1 + 0.3, T[5] + 2.8, 4), (_tq, _tf + 0.6, 9)]
