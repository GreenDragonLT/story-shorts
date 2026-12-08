# ---------------------------------------------------------------- story: Kiruna Church on wheels (Sweden, 2025)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)

FLASH_AT = [T[1] - 0.05]
KICKS = []
RUMBLE = []
RED = '#b0362b'; ROOF = '#3a2c2e'; TRIM = '#f1e6d2'
GRASS = '#7d9a5a'; ROAD = '#6f6c6a'

def sky_day(ctx): sky(ctx, '#3e7fd2', '#b8d0ec', -900, 1500)
def sky_gold(ctx): sky(ctx, '#ffb86b', '#f6d9a8', -900, 1500)

def mountains(ctx, gy, col='#7d8ea6'):
    ctx.move_to(-3000, gy)
    for i in range(0, 61):
        x = -3000 + i*150
        ctx.line_to(x, gy - 160 - 140*abs(math.sin(i*0.37)) - 60*abs(math.sin(i*1.3)))
    ctx.line_to(6000, gy + 900); ctx.line_to(-3000, gy + 900); ctx.close_path(); fill_ink(ctx, hexc(col), 4)
    ctx.set_source_rgba(1, 1, 1, 0.35)
    for i in range(0, 60, 4):
        x = -3000 + i*150; y = gy - 160 - 140*abs(math.sin(i*0.37)) - 60*abs(math.sin(i*1.3))
        ctx.move_to(x - 40, y + 30); ctx.line_to(x, y + 4); ctx.line_to(x + 40, y + 30); ctx.close_path(); ctx.fill()

def headframe(ctx, x, gy, s=1.0):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    ctx.move_to(-120, 0); ctx.line_to(-200, 120); ctx.line_to(400, 120); ctx.line_to(320, 0); ctx.close_path(); fill_ink(ctx, hexc('#6c6058'), 4)  # spoil hill
    ctx.rectangle(-60, -420, 120, 420); fill_ink(ctx, hexc('#5d6470'), 5)
    ctx.move_to(-75, -420); ctx.line_to(0, -480); ctx.line_to(75, -420); ctx.close_path(); fill_ink(ctx, hexc('#3f444d'), 5)
    for k in range(4): ctx.rectangle(-30, -380 + k*90, 60, 30); fill_ink(ctx, hexc('#ffd27a'), 3)
    ctx.rectangle(60, -200, 200, 200); fill_ink(ctx, hexc('#4e5560'), 5)
    ctx.restore()

def ground(ctx, gy, col=GRASS):
    ctx.rectangle(-4000, gy, 10000, 4000); fill_ink(ctx, hexc(col), 5)

def road(ctx, gy, w=160):
    ctx.rectangle(-4000, gy, 10000, w); fill_ink(ctx, hexc(ROAD), 4)
    ctx.set_source_rgba(1, 1, 1, 0.55)
    for i in range(-40, 80): ctx.rectangle(i*120, gy + w/2 - 5, 60, 10); ctx.fill()

def trailers(ctx, x0, x1, y, roll=0.0):
    """low remote-controlled flatbeds: deck from y-70 to y-40, many wheels touching y"""
    rrect(ctx, x0, y - 74, x1 - x0, 36, 8); fill_ink(ctx, hexc('#e2a628'), 4)
    ctx.set_source_rgba(0, 0, 0, 0.25)
    for xx in range(int(x0) + 20, int(x1) - 10, 60): ctx.rectangle(xx, y - 66, 30, 8); ctx.fill()
    n = int((x1 - x0)//34)
    for k in range(n):
        wx = x0 + 17 + k*(x1 - x0 - 34)/max(1, n - 1)
        ctx.arc(wx, y - 19, 19, 0, 6.3); fill_ink(ctx, hexc('#26252b'), 3)
        a = roll + k*0.7
        ctx.move_to(wx, y - 19); ctx.line_to(wx + 13*math.cos(a), y - 19 + 13*math.sin(a))
        ctx.set_source_rgb(0.75, 0.75, 0.78); ctx.set_line_width(4); ctx.stroke()

def beams(ctx, x0, x1, y):
    for k, dy in enumerate((0,)):
        ctx.rectangle(x0, y - 34, x1 - x0, 34); fill_ink(ctx, hexc('#4a5563'), 4)
        ctx.set_source_rgba(1, 1, 1, 0.2); ctx.rectangle(x0 + 4, y - 30, x1 - x0 - 8, 6); ctx.fill()

def church(ctx, x, gy, s=1.0, beam=0.0, trail=0.0, roll=0.0, beam_slide=1.0, crack=0.0, jolt=0.0):
    """side view, ~620 wide x ~720 tall at s=1, base centre (x, gy).
    beam: 0/1 beams present (slide in with beam_slide 0..1); trail: trailers under it (lifts church 76+34)."""
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    lift = 0
    if trail > 0:
        trailers(ctx, -330, 330, 0, roll); lift = 74
    if beam > 0:
        bx = lerp(-1100, 0, sstep(beam_slide))
        beams(ctx, bx - 360, bx + 360, -lift)
        lift += 34
    ctx.translate(0, -lift); ctx.rotate(jolt)
    # main hall walls
    ctx.rectangle(-230, -130, 520, 130); fill_ink(ctx, hexc(RED), 5)
    # big steep roof
    ctx.move_to(-260, -120); ctx.line_to(-60, -430); ctx.line_to(140, -430); ctx.line_to(320, -120); ctx.close_path()
    g = cairo.LinearGradient(0, -430, 0, -120); g.add_color_stop_rgb(0, *hexc('#4a3a3c')); g.add_color_stop_rgb(1, *hexc(ROOF))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    # roof gable with red wall band and window
    ctx.move_to(-10, -330); ctx.line_to(40, -400); ctx.line_to(90, -330); ctx.close_path(); fill_ink(ctx, hexc(RED), 4)
    ctx.rectangle(28, -370, 24, 34); fill_ink(ctx, hexc('#f3d590'), 3)
    # shingle lines
    ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(3)
    for k in range(1, 6):
        yy = -120 - k*52; xa = lerp(-260, -60, k*52/310); xb = lerp(320, 140, k*52/310)
        ctx.move_to(xa, yy); ctx.line_to(xb, yy); ctx.stroke()
    # wall planks + windows
    ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(2)
    for xx in range(-220, 290, 24): ctx.move_to(xx, -126); ctx.line_to(xx, -4); ctx.stroke()
    for wx in (-130, -20, 90, 200):
        rrect(ctx, wx, -104, 40, 64, 18); fill_ink(ctx, hexc('#3b4a63'), 3)
        ctx.set_source_rgb(*hexc(TRIM)); ctx.set_line_width(4); rrect(ctx, wx, -104, 40, 64, 18); ctx.stroke()
    # bell tower (left)
    ctx.rectangle(-330, -380, 110, 380); fill_ink(ctx, hexc(RED), 5)
    ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(2)
    for xx in range(-320, -220, 22): ctx.move_to(xx, -376); ctx.line_to(xx, -4); ctx.stroke()
    ctx.rectangle(-306, -330, 62, 60); fill_ink(ctx, hexc('#2a2224'), 3)  # belfry opening
    ctx.move_to(-345, -380); ctx.line_to(-275, -640); ctx.line_to(-205, -380); ctx.close_path(); fill_ink(ctx, hexc(ROOF), 5)
    ctx.move_to(-275, -640); ctx.line_to(-275, -690); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.move_to(-293, -672); ctx.line_to(-257, -672); ctx.stroke()
    # door
    rrect(ctx, -298, -96, 46, 96, 20); fill_ink(ctx, hexc('#5a2a1e'), 4)
    if crack > 0:
        ctx.set_source_rgb(*INK); ctx.set_line_width(6)
        pts = [(60, -130), (40, -90), (75, -60), (50, -20), (70, 0)]
        n = max(2, int(len(pts)*crack + 0.99))
        ctx.move_to(*pts[0])
        for p in pts[1:n]: ctx.line_to(*p)
        ctx.stroke()
    ctx.restore()

def church_top(ctx, x, y, ang, s=1.0):
    """church seen from above: nave + tower square + apse (altar end)"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.rectangle(-250, -110, 500, 220); fill_ink(ctx, hexc(ROOF), 6)
    ctx.move_to(-250, 0); ctx.line_to(250, 0); ctx.set_source_rgba(1, 1, 1, 0.25); ctx.set_line_width(5); ctx.stroke()
    ctx.arc(250, 0, 80, -math.pi/2, math.pi/2); ctx.close_path(); fill_ink(ctx, hexc('#4a3a3c'), 6)   # apse = altar end
    ctx.rectangle(-360, -60, 120, 120); fill_ink(ctx, hexc(RED), 6)                                  # tower
    ctx.move_to(-360, -60); ctx.line_to(-240, 60); ctx.move_to(-240, -60); ctx.line_to(-360, 60)
    ctx.set_source_rgba(0, 0, 0, 0.35); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

def worker(ctx, x, gy, ht, face='neutral', **kw):
    person(ctx, x, gy, ht, '#e07a2e', None, face, **kw)
    hh = ht/3.5
    hy = gy - 1.45*hh - 1.05*hh - 0.48*hh
    ctx.save(); ctx.translate(x, gy); ctx.rotate(kw.get('lean', 0.0)); ctx.translate(-x, -gy)
    ctx.arc(x, hy - hh*0.18, hh*0.56, math.pi, 2*math.pi); ctx.close_path(); fill_ink(ctx, hexc('#f2c230'), max(3, hh*0.07), PLUM)
    ctx.rectangle(x - hh*0.7, hy - hh*0.2, hh*1.4, hh*0.1); fill_ink(ctx, hexc('#f2c230'), max(3, hh*0.05), PLUM)
    ctx.restore()

def town_row(ctx, gy, x0=-1400, n=14, seed=2, h0=260):
    rnd = random.Random(seed)
    cols = ['#c9a45c', '#d7c6a2', '#a65b3c', '#7f9fb5', '#e3b23c', '#9c6b54']
    x = x0
    for i in range(n):
        w = rnd.choice([200, 240, 280]); h = h0 + rnd.choice([0, 40, 80])
        house(ctx, x, gy, w, h, rnd.choice(cols), seed=seed*10 + i); x += w + 30

CROWD = [('#41506b', 'cap'), ('#7a4a6b', 'bonnet'), ('#3d6b52', None), ('#a65b3c', 'cap'), ('#5c7fa3', 'glasses'), ('#c9665a', 'bonnet'), ('#6b5a8a', 'bowler')]

# ---------------------------------------------------------------- shots
def s_hook(ctx, t, lt):
    gy = 1380
    cam = (1.02 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 100, 300, 1.1), cloud(ctx, 760, 220, 0.9)))
    layer(ctx, cam, 0.4, lambda: mountains(ctx, gy - 140))
    def mid():
        ground(ctx, gy - 40)
        road(ctx, gy - 40, 200)
        church(ctx, 560 + lt*14, gy + 60, 0.95, beam=1, trail=1, roll=lt*1.2)
        for i in range(3):
            c, h = CROWD[i]
            person(ctx, 220 + i*235 + lt*14, gy + 380, 300, c, h, 'smile', run=lt*4 + i, look=1,
                   arms=(-0.15 - 0.2*math.sin(lt*4 + i), 0.15 - 0.2*math.sin(lt*4 + i)))
    layer(ctx, cam, 1.0, mid)

def s_setting(ctx, t, lt):
    gy = 1300
    k = sstep(lt/4.0)
    cam = (lerp(1.25, 1.0, k), lerp(150, 0, k), lerp(100, 0, k))
    layer(ctx, cam, 0.15, lambda: (sky_day(ctx), cloud(ctx, 160, 260, 1.2), cloud(ctx, 800, 360, 0.8)))
    layer(ctx, cam, 0.35, lambda: mountains(ctx, gy - 220))
    def mid():
        ground(ctx, gy - 80, '#8a8f6a')
        headframe(ctx, 820, gy - 80, 0.9)
        town_row(ctx, gy + 120, -900, 9, seed=3, h0=240)
        ground(ctx, gy + 120, GRASS)
    layer(ctx, cam, 1.0, mid)

def s_pride(ctx, t, lt):
    gy = 1500
    cam = (1.0 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 120, 250, 1.0), cloud(ctx, 820, 330, 0.8)))
    layer(ctx, cam, 0.4, lambda: mountains(ctx, gy - 300))
    def mid():
        ground(ctx, gy - 40)
        church(ctx, 600, gy, 1.0)
        # sparkle
        a = 0.5 + 0.5*math.sin(lt*5)
        for sx, sy in ((330, 780), (860, 1000)):
            ctx.set_source_rgba(1, 1, 0.85, a); ctx.set_line_width(6)
            ctx.move_to(sx - 26, sy); ctx.line_to(sx + 26, sy); ctx.move_to(sx, sy - 26); ctx.line_to(sx, sy + 26); ctx.stroke()
        person(ctx, 230, gy + 280, 360, '#5c7fa3', 'cap', 'smile', look=1, arms=(0.1, 2.3))
        person(ctx, 860, gy + 290, 360, '#c9665a', 'bonnet', 'smile', look=-1, arms=(-2.3, -0.1))
    layer(ctx, cam, 1.0, mid)

def underground(ctx, gy, depth, t):
    ctx.rectangle(-4000, gy, 10000, 4000)
    g = cairo.LinearGradient(0, gy, 0, gy + 1400); g.add_color_stop_rgb(0, *hexc('#8a6a4a')); g.add_color_stop_rgb(1, *hexc('#4a3428'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    # ore body (dark)
    ctx.move_to(250, gy + 260); ctx.curve_to(500, gy + 200, 800, gy + 300, 1000, gy + 1500); ctx.line_to(600, gy + 1600); ctx.curve_to(450, gy + 900, 300, gy + 500, 250, gy + 260)
    ctx.close_path(); fill_ink(ctx, hexc('#2f2c33'), 4)
    rnd = random.Random(4)
    ctx.set_source_rgba(0.7, 0.7, 0.75, 0.5)
    for k in range(30): ctx.arc(300 + rnd.random()*600, gy + 300 + rnd.random()*1100, 6, 0, 6.3); ctx.fill()
    # shaft + levels down to current depth
    ctx.rectangle(160, gy, 40, depth); fill_ink(ctx, hexc('#1a1a1f'), 3)
    lv = 0
    for k in range(1, 10):
        yy = gy + k*150
        if yy > gy + depth: break
        ctx.rectangle(200, yy - 18, 520 - k*15, 36); fill_ink(ctx, hexc('#1a1a1f'), 3); lv = yy
    return gy + depth

def s_dig(ctx, t, lt):
    gy = 800
    dur = T[4] - T[3]
    depth = lerp(300, 880, sstep(lt/dur))
    cam = (1.0 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky_day(ctx))
    def mid():
        mountains(ctx, gy - 60)
        ground(ctx, gy - 60, GRASS)
        town_row(ctx, gy, -1300, 12, seed=5, h0=200)
        bot = underground(ctx, gy, depth, t)
        # drill at the bottom of the shaft
        dx = 300 + 60*math.sin(lt*2); dy = bot - 20
        rrect(ctx, dx - 60, dy - 40, 120, 50, 10); fill_ink(ctx, hexc('#f2c230'), 4)
        ctx.move_to(dx + 60, dy - 15); ctx.line_to(dx + 140, dy - 15 + 6*math.sin(lt*40)); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
        for k in range(5):
            ctx.arc(dx + 150 + (k*23 + lt*200) % 80, dy - 30 + (k*17 % 40), 7, 0, 6.3); ctx.set_source_rgb(*hexc('#a08060')); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_crack(ctx, t, lt):
    gy = 1350
    tc = 0.6
    cr = sstep((lt - tc)/1.4)
    cam = (1.05 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky_day(ctx))
    layer(ctx, cam, 0.4, lambda: mountains(ctx, gy - 300))
    def mid():
        ground(ctx, gy - 120, '#8d8478')
        house(ctx, 40, gy - 120, 300, 420, '#c9a45c', seed=41)
        house(ctx, 720, gy - 120, 300, 380, '#7f9fb5', seed=42)
        street(ctx, gy)
        # cracks spreading across the street
        ctx.set_source_rgb(*INK); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        pts = [(-50, gy + 80), (150, gy + 140), (260, gy + 110), (420, gy + 220), (560, gy + 180), (720, gy + 300), (900, gy + 260), (1130, gy + 360)]
        n = int(cr*(len(pts) - 1))
        if cr > 0:
            ctx.move_to(*pts[0])
            for p in pts[1:n + 1]: ctx.line_to(*p)
            if n < len(pts) - 1:
                f = cr*(len(pts) - 1) - n; a = pts[n]; b = pts[n + 1]
                ctx.line_to(lerp(a[0], b[0], f), lerp(a[1], b[1], f))
            ctx.stroke()
            if cr > 0.5:
                ctx.move_to(420, gy + 220); ctx.line_to(380, gy + 360); ctx.line_to(430, gy + 470); ctx.stroke()
        person(ctx, 540, gy + 380, 380, '#41506b', 'cap', 'scared' if cr > 0.2 else 'neutral', arms=(-2.4, 2.4) if cr > 0.2 else None, look=0)
    layer(ctx, cam, 1.0, mid)

def s_move(ctx, t, lt):
    gy = 1300
    cam = (1.3 + lt*0.03, 0, 150)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 500, 260, 1.0)))
    layer(ctx, cam, 0.4, lambda: mountains(ctx, gy - 260))
    def mid():
        ground(ctx, gy)
        road(ctx, gy + 60, 220)
        # houses carried on trucks driving right, in a loop
        rnd = random.Random(8)
        cols = ['#c9a45c', '#a65b3c', '#7f9fb5', '#e3b23c']
        for k in range(4):
            x = ((lt*170 + k*420) % 1680) - 500
            yb = gy + 200
            rrect(ctx, x - 20, yb - 70, 330, 50, 8); fill_ink(ctx, hexc('#5a5a66'), 4)
            rrect(ctx, x + 310, yb - 150, 110, 130, 14); fill_ink(ctx, hexc('#2f6f9e'), 4)
            ctx.rectangle(x + 340, yb - 135, 60, 45); fill_ink(ctx, hexc('#bcd8ea'), 3)
            for wx in (x + 30, x + 140, x + 250, x + 370):
                ctx.arc(wx, yb - 15, 26, 0, 6.3); fill_ink(ctx, hexc('#26252b'), 4)
            ctx.save(); ctx.translate(x + 20, yb - 70); ctx.scale(0.5, 0.5)
            house(ctx, 0, 0, 560, 380, cols[k], seed=60 + k)
            ctx.restore()
    layer(ctx, cam, 1.0, mid)

def s_onepiece(ctx, t, lt):
    gy = 1450
    cam = (1.0 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky_day(ctx))
    layer(ctx, cam, 0.4, lambda: mountains(ctx, gy - 340))
    def mid():
        ground(ctx, gy - 40)
        church(ctx, 600, gy, 1.0)
        # heavy-weight bar: bouncing gauge needle on a big dial
        cx, cy = 540, 1720
        ctx.arc(cx, cy, 120, math.pi, 2*math.pi); ctx.close_path(); fill_ink(ctx, hexc('#f4f1ea'), 6)
        for k in range(7):
            a = math.pi + k*math.pi/6
            ctx.move_to(cx + 95*math.cos(a), cy + 95*math.sin(a)); ctx.line_to(cx + 115*math.cos(a), cy + 115*math.sin(a))
        ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ctx.move_to(cx + 90*math.cos(math.pi*1.05), cy + 90*math.sin(math.pi*1.05)); ctx.arc(cx, cy, 90, math.pi*1.05, math.pi*1.25)
        ctx.set_source_rgb(*hexc('#4f9a4a')); ctx.set_line_width(10); ctx.stroke()
        ctx.arc(cx, cy, 90, math.pi*1.75, math.pi*1.97); ctx.set_source_rgb(*hexc('#d23b2a')); ctx.stroke()
        na = math.pi*(1.0 + 0.92*sstep(lt/1.5)) + 0.05*math.sin(lt*14)*clamp(lt - 1.5)
        ctx.move_to(cx, cy); ctx.line_to(cx + 100*math.cos(na), cy + 100*math.sin(na)); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
        ctx.arc(cx, cy, 14, 0, 6.3); ctx.fill()
        worker(ctx, 240, 1800, 330, 'shock' if lt > 1.5 else 'neutral', look=1)
        worker(ctx, 840, 1800, 330, 'shock' if lt > 1.7 else 'neutral', look=-1)
    layer(ctx, cam, 1.0, mid)

def s_beams(ctx, t, lt):
    gy = 1500
    dur = T[8] - T[7]
    bs = sstep(lt/(dur*0.45)); tr = sstep((lt - dur*0.5)/(dur*0.35))
    cam = (1.0 + lt*0.025, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky_day(ctx))
    layer(ctx, cam, 0.4, lambda: mountains(ctx, gy - 380))
    def mid():
        ground(ctx, gy - 40)
        if tr <= 0:
            church(ctx, 600, gy, 0.95, beam=1, beam_slide=bs)
        else:
            # trailers drive in from the right, then the church sits on them
            if tr < 1:
                up = 74*0.95*sstep(tr/0.3)
                ctx.save(); ctx.translate(lerp(1500, 600, sstep((tr - 0.3)/0.7)), gy); ctx.scale(0.95, 0.95)
                trailers(ctx, -330, 330, 0, lt*3); ctx.restore()
                ctx.save(); ctx.translate(0, -up)
                church(ctx, 600, gy, 0.95, beam=1)
                ctx.restore()
                # jacks holding it up while the trailers roll in
                if up > 2:
                    for jx in (272, 928):
                        ctx.rectangle(jx - 18, gy - up, 36, up); fill_ink(ctx, hexc('#d23b2a'), 4)
            else:
                church(ctx, 600, gy, 0.95, beam=1, trail=1)
        worker(ctx, 220, gy + 270, 340, 'strain' if bs < 1 else 'smile', look=1, arms=(0.1, 1.5))
        # remote control in the other worker's hand
        def remote(c2, ex, ey, hh):
            rrect(c2, ex - 10, ey - 60, 44, 70, 8); fill_ink(c2, hexc('#3a3a42'), 3)
            c2.arc(ex + 12, ey - 40, 8, 0, 6.3); c2.set_source_rgb(0.9, 0.2, 0.15); c2.fill()
        worker(ctx, 860, gy + 270, 340, 'smile', look=-1, arms=(-0.1, 0.5), prop=remote)
    layer(ctx, cam, 1.0, mid)

def s_widen(ctx, t, lt):
    # top-down view of the road growing wider
    dur = T[9] - T[8]
    w = lerp(170, 450, sstep((lt - 0.3)/(dur*0.75)))
    cam = (1.0 + lt*0.02, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#86a35f')); ctx.rectangle(-3000, -3000, 8000, 8000); ctx.fill()
        rnd = random.Random(3)
        for k in range(16):
            x = rnd.choice([rnd.uniform(-200, 140), rnd.uniform(940, 1280)]); y = rnd.uniform(-200, 2100)
            ctx.arc(x, y, 50, 0, 6.3); fill_ink(ctx, hexc('#4f7f3a'), 4)
        ctx.rectangle(540 - w/2, -3000, w, 8000); fill_ink(ctx, hexc(ROAD), 5)
        ctx.set_source_rgba(1, 1, 1, 0.6)
        for i in range(-30, 40): ctx.rectangle(534, i*120, 12, 60); ctx.fill()
        # two small yellow machines pushing the edges out
        for side in (-1, 1):
            mx = 540 + side*(w/2 + 40); my = 1100 + side*300 - lt*60*side
            ctx.save(); ctx.translate(mx, my)
            rrect(ctx, -45, -70, 90, 140, 14); fill_ink(ctx, hexc('#f2c230'), 4)
            ctx.rectangle(-30, -30, 60, 50); fill_ink(ctx, hexc('#3a3a42'), 3)
            ctx.rectangle(-side*60 - 10, -80, 20, 160); fill_ink(ctx, hexc('#9aa3ad'), 4)
            ctx.restore()
    layer(ctx, cam, 1.0, mid)

def snail(ctx, x, y, s=1.0, t=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(-70, 0); ctx.curve_to(-60, -30, 60, -30, 90, -10); ctx.line_to(110, -60); ctx.line_to(100, -5); ctx.curve_to(110, 0, 100, 4, 80, 4); ctx.line_to(-70, 4); ctx.close_path()
    fill_ink(ctx, hexc('#c9b089'), 4)
    ctx.arc(0, -55, 55, 0, 6.3); fill_ink(ctx, hexc('#a0703e'), 5)
    ctx.set_source_rgb(*INK); ctx.set_line_width(4)
    ctx.arc(0, -55, 30, 0, 5); ctx.stroke()
    ctx.arc(112, -64, 6, 0, 6.3); ctx.fill()
    ctx.restore()

def s_roll(ctx, t, lt):
    gy = 1380
    cam = (1.0 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 180 - lt*5, 260, 1.0), cloud(ctx, 800, 320, 0.8)))
    layer(ctx, cam, 0.4, lambda: mountains(ctx, gy - 140))
    def mid():
        ground(ctx, gy - 40)
        road(ctx, gy - 40, 260)
        church(ctx, 520 + lt*6, gy + 110, 0.9, beam=1, trail=1, roll=lt*0.8)
        snail(ctx, 140 + lt*36, gy + 320, 0.9, t)
    layer(ctx, cam, 1.0, mid)

def s_lucky(ctx, t, lt):
    tu = T[11] - T[10] - 0.3
    gy = 1200
    cam = (1.0 + lt*0.025, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky_day(ctx))
    layer(ctx, cam, 0.4, lambda: mountains(ctx, gy - 140))
    def mid():
        ground(ctx, gy - 40)
        # winding road from old town (left) to new town (right) seen from high up
        ctx.move_to(230, gy + 500); ctx.curve_to(450, gy + 50, 650, gy + 650, 860, gy + 120)
        ctx.set_source_rgb(*INK); ctx.set_line_width(70); ctx.stroke()
        ctx.move_to(230, gy + 500); ctx.curve_to(450, gy + 50, 650, gy + 650, 860, gy + 120)
        ctx.set_source_rgb(*hexc(ROAD)); ctx.set_line_width(58); ctx.stroke()
        # tiny new town at the far end
        for k in range(3): house(ctx, 720 + k*90, gy + 90, 80, 110, ['#c9a45c', '#7f9fb5', '#e3b23c'][k], seed=70 + k)
        # tiny church at the start, path dots showing the 5 km trip
        u = sstep(lt/max(0.1, tu)) if lt < tu else 1.0
        ctx.set_source_rgba(1, 1, 1, 0.9)
        for k in range(12):
            if k/12 > u: break
            s_ = k/11
            # point on bezier
            x = (1-s_)**3*230 + 3*(1-s_)**2*s_*450 + 3*(1-s_)*s_**2*650 + s_**3*860
            y = (1-s_)**3*(gy+500) + 3*(1-s_)**2*s_*(gy+50) + 3*(1-s_)*s_**2*(gy+650) + s_**3*(gy+120)
            ctx.arc(x, y, 9, 0, 6.3); ctx.fill()
        church(ctx, 290, gy + 560, 0.3)
        person(ctx, 540, 1860, 420, '#41506b', 'cap', 'smile', look=1, arms=(0.1, 2.4))
    layer(ctx, cam, 1.0, mid)

def s_hour(ctx, t, lt):
    gy = 1420
    cam = (1.0 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky_day(ctx))
    layer(ctx, cam, 0.4, lambda: mountains(ctx, gy - 140))
    def mid():
        ground(ctx, gy - 40)
        road(ctx, gy - 40, 220)
        church(ctx, 560 + lt*4, gy + 100, 0.8, beam=1, trail=1, roll=lt*0.5)
        # clock on a post, hands spinning through an hour
        cx, cy = 900, 500
        ctx.rectangle(cx - 10, cy, 20, gy - 40 - cy); fill_ink(ctx, hexc('#4a5563'), 4)
        ctx.arc(cx, cy, 110, 0, 6.3); fill_ink(ctx, hexc('#f4f1ea'), 6)
        ctx.set_source_rgb(*INK)
        for k in range(12):
            a = k*math.pi/6; ctx.arc(cx + 88*math.cos(a), cy + 88*math.sin(a), 6, 0, 6.3); ctx.fill()
        am = -math.pi/2 + lt*2.2; ah = -math.pi/2 + lt*2.2/12
        ctx.set_line_width(8); ctx.move_to(cx, cy); ctx.line_to(cx + 80*math.cos(am), cy + 80*math.sin(am)); ctx.stroke()
        ctx.set_line_width(11); ctx.move_to(cx, cy); ctx.line_to(cx + 50*math.cos(ah), cy + 50*math.sin(ah)); ctx.stroke()
        person(ctx, 150, gy + 420, 360, '#7a4a6b', 'bonnet', 'bored', look=1, blink=(int(t*10) % 17 == 0))
    layer(ctx, cam, 1.0, mid)

def kitchen(ctx):
    ctx.set_source_rgb(*hexc('#e8d7b4')); ctx.rectangle(-3000, -3000, 8000, 8000); ctx.fill()
    ctx.set_source_rgba(*hexc('#c7b28a'), 0.6)
    for i in range(-30, 50): ctx.rectangle(i*90, -3000, 40, 8000); ctx.fill()
    ctx.rectangle(-3000, 1500, 8000, 3000); fill_ink(ctx, hexc('#9a6a44'))
    ctx.set_source_rgba(0, 0, 0, 0.12)
    for i in range(-30, 50): ctx.rectangle(i*160, 1500, 6, 3000); ctx.fill()
    ctx.rectangle(-3000, 1100, 900 + 2900, 400); fill_ink(ctx, hexc('#7f9fb5'), 5)   # counter left
    ctx.rectangle(-3000, 1070, 900 + 2900, 40); fill_ink(ctx, hexc('#efe8dc'), 4)

def cake(ctx, x, y, tilt=0.0, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt); ctx.scale(s, s)
    ctx.save(); ctx.scale(1, 0.25); ctx.arc(0, 0, 130, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#e8e8ee'), 4)   # plate
    ctx.rectangle(-95, -140, 190, 130); fill_ink(ctx, hexc('#f3c9d6'), 5)
    ctx.rectangle(-95, -90, 190, 22); fill_ink(ctx, hexc('#fff4e0'), 3)
    ctx.move_to(-95, -140)
    for k in range(9): ctx.line_to(-95 + k*190/8, -140 + (16 if k % 2 else 0))
    ctx.line_to(95, -140); ctx.close_path(); fill_ink(ctx, (1, 1, 1), 3)
    for k in range(3): ctx.arc(-50 + k*50, -150, 14, 0, 6.3); fill_ink(ctx, hexc('#d23b2a'), 3)
    ctx.restore()

def s_cake(ctx, t, lt):
    cam = (1.0 + lt*0.03, 0, 0)
    def mid():
        kitchen(ctx)
        x = 330 + lt*25
        def plate(c2, ex, ey, hh):
            cake(c2, ex + 40, ey + 8, 0.0, 0.8)
        person(ctx, x, 1700, 620, '#5c7fa3', 'cap', 'strain', look=1, arms=(0.1, 1.3), prop=plate)
    layer(ctx, cam, 1.0, mid)

def s_frame(ctx, t, lt):
    gy = 1500
    tb = 1.0
    cam = (1.0 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky_day(ctx))
    layer(ctx, cam, 0.4, lambda: mountains(ctx, gy - 300))
    def mid():
        ground(ctx, gy - 20, '#8d8478')
        # bump in the road
        bx = 600
        ctx.arc(bx, gy - 20, 60, math.pi, 2*math.pi); ctx.close_path(); fill_ink(ctx, hexc('#7c7468'), 4)
        u = lt - tb
        jolt = 0.06*math.exp(-max(0, u)*4)*math.sin(max(0, u)*30) if u > 0 else 0
        church(ctx, 560, gy - 20, 0.95, jolt=jolt, crack=sstep(u/0.5) if u > 0 else 0)
    layer(ctx, cam, 1.0, mid)

def s_walk(ctx, t, lt):
    gy = 1350
    dur = T[15] - T[14]
    k = clamp(lt/dur)
    # sky goes day -> evening -> day (two days)
    a = math.sin(k*math.pi)
    def sk():
        top = mixc(hexc('#3e7fd2'), hexc('#ff9a5a'), a); hor = mixc(hexc('#b8d0ec'), hexc('#f6d9a8'), a)
        g = cairo.LinearGradient(0, -900, 0, 1500); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *hor)
        ctx.set_source(g); ctx.rectangle(-4000, -4000, 9000, 9000); ctx.fill()
    cam = (1.0 + lt*0.02, 0, 0)
    layer(ctx, cam, 0.2, sk)
    layer(ctx, cam, 0.4, lambda: mountains(ctx, gy - 160))
    def mid():
        ground(ctx, gy - 40)
        road(ctx, gy - 40, 220)
        church(ctx, 560, gy + 90, 0.85, beam=1, trail=1, roll=lt*0.8)
        for i in range(5):
            c, h = CROWD[i]
            x = ((i*1300/5 + lt*60) % 1300) - 110
            person(ctx, x, gy + 400 + (i % 2)*40, 300, c, h, 'smile', run=lt*4 + i*1.3, look=1)
    layer(ctx, cam, 1.0, mid)

def s_turn(ctx, t, lt):
    dur = T[16] - T[15]
    ang = math.pi*sstep((lt - 0.4)/(dur*0.7))
    cam = (1.0 + lt*0.02, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#86a35f')); ctx.rectangle(-3000, -3000, 8000, 8000); ctx.fill()
        # plaza
        ctx.rectangle(140, 560, 800, 800); fill_ink(ctx, hexc('#cfc6b4'), 5)
        # new town blocks
        for k, (bx, by) in enumerate(((60, 120), (420, 120), (780, 120), (60, 1480), (420, 1480), (780, 1480))):
            ctx.rectangle(bx, by, 260, 300); fill_ink(ctx, hexc(['#c9a45c', '#7f9fb5', '#e3b23c'][k % 3]), 5)
        church_top(ctx, 560, 960, ang, 0.9)
        # sun direction arrow-free marker: little sun at the left (west)
        ctx.arc(100, 960, 30, 0, 6.3); fill_ink(ctx, hexc('#ffcf4a'), 4)
    layer(ctx, cam, 1.0, mid)

def s_end(ctx, t, lt):
    gy = 1480
    cam = (1.0 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_gold(ctx), cloud(ctx, 200, 300, 1.0, (1, 0.95, 0.9)), cloud(ctx, 820, 220, 0.8, (1, 0.95, 0.9))))
    layer(ctx, cam, 0.4, lambda: mountains(ctx, gy - 360, '#8f86a0'))
    def mid():
        ground(ctx, gy - 40)
        town_row(ctx, gy - 40, -1400, 6, seed=9, h0=300)
        ground(ctx, gy - 40)
        church(ctx, 600, gy, 0.95)
        person(ctx, 220, gy + 300, 360, '#5c7fa3', 'cap', 'smile', look=1, blink=(int(t*10) % 19 == 0))
        person(ctx, 860, gy + 310, 360, '#c9665a', 'bonnet', 'smile', look=-1)
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_setting), (T[2]-0.1, s_pride), (T[3]-0.1, s_dig), (T[4]-0.1, s_crack),
         (T[5]-0.1, s_move), (T[6]-0.1, s_onepiece), (T[7]-0.1, s_beams), (T[8]-0.1, s_widen),
         (T[9]-0.1, s_roll), (T[10]-0.1, s_lucky), (T[11]-0.1, s_hour), (T[12]-0.1, s_cake), (T[13]-0.1, s_frame),
         (T[14]-0.1, s_walk), (T[15]-0.1, s_turn), (T[16]-0.1, s_end), (END, None)]

KICKS += [(T[4] - 0.1 + 0.6, 12), (T[6] - 0.1 + 1.5, 10), (T[13] - 0.1 + 1.0, 18)]
RUMBLE = [(T[4] - 0.1 + 0.5, T[4] - 0.1 + 2.2, 4)]
