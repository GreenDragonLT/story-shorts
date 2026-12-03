# ---------------------------------------------------------------- story: Big Ben's crack (London, 1859)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)

FLASH_AT = [T[1] - 0.05]
KICKS = []
RUMBLE = []
BRONZE = hexc('#c8913a'); BRONZE_D = hexc('#6e4a1e')
STONE = hexc('#d8c08a'); STONE_D = hexc('#a88a55')
GOLD = hexc('#e8c25a')

def sky_day(ctx, y0=-700, y1=1500): sky(ctx, '#3e7fd2', '#b8d0ec', y0, y1)
def sky_gold(ctx, y0=-700, y1=1500): sky(ctx, '#ffb86b', '#f6d9a8', y0, y1)
def sky_dusk(ctx, y0=-700, y1=1500): sky(ctx, '#23264f', '#7a5f86', y0, y1)

# ---------------------------------------------------------------- hero: the bell
def bell(ctx, x, y, s=1.0, crack=0.0, turn=0.0, notch=0.0, wob=0.0, glow=0.0):
    """Front view of the great bell. (x, y) = centre of the lip. Height ~620*s.
    crack 0..1 grows a crack up from the lip; turn 0..1 rotates it a quarter turn
    (crack slides to the side); notch 0..1 shows the square cut; wob squashes the rim."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s*(1 + 0.04*wob), s*(1 - 0.03*wob))
    # headstock / yoke
    rrect(ctx, -120, -700, 240, 70, 14); fill_ink(ctx, hexc('#5a4632'), 6)
    rrect(ctx, -70, -650, 140, 60, 12); fill_ink(ctx, BRONZE_D, 6)
    # body
    ctx.move_to(-160, -600)
    ctx.curve_to(-60, -630, 60, -630, 160, -600)
    ctx.curve_to(240, -560, 245, -330, 255, -210)
    ctx.curve_to(265, -100, 300, -40, 340, 0)
    ctx.curve_to(120, 30, -120, 30, -340, 0)
    ctx.curve_to(-300, -40, -265, -100, -255, -210)
    ctx.curve_to(-245, -330, -240, -560, -160, -600)
    ctx.close_path()
    g = cairo.LinearGradient(-340, 0, 340, 0)
    g.add_color_stop_rgb(0, *mixc(BRONZE, (0.1, 0.08, 0.2), 0.35))
    g.add_color_stop_rgb(0.35, *mixc(BRONZE, (1, 1, 1), 0.25))
    g.add_color_stop_rgb(0.6, *BRONZE)
    g.add_color_stop_rgb(1, *mixc(BRONZE, (0.1, 0.08, 0.25), 0.55))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    # decorative bands
    ctx.set_source_rgba(0.25, 0.15, 0.05, 0.55); ctx.set_line_width(5)
    for yy, hw in ((-520, 215), (-490, 222), (-90, 275), (-60, 292)):
        ctx.move_to(-hw, yy); ctx.curve_to(-hw*0.4, yy + 14, hw*0.4, yy + 14, hw, yy); ctx.stroke()
    # highlight
    ctx.set_source_rgba(1, 0.95, 0.8, 0.35); ctx.set_line_width(18); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-120, -540); ctx.curve_to(-150, -400, -160, -250, -180, -110); ctx.stroke()
    # crack (front, slides right when turned)
    if crack > 0:
        cx = lerp(70, 300, turn)
        a = clamp(1.0 - turn*1.05)
        if a > 0:
            pts = [(0, 12), (-14, -40), (12, -90), (-10, -140), (16, -200), (-6, -250), (14, -310), (-4, -360)]
            n = 1 + crack*(len(pts) - 1)
            sq = math.cos(turn*math.pi/2)  # foreshortening as it turns away
            ctx.move_to(cx + pts[0][0]*sq, pts[0][1])
            last = pts[0]
            for k in range(1, len(pts)):
                if k <= n:
                    ctx.line_to(cx + pts[k][0]*sq, pts[k][1]); last = pts[k]
                else:
                    f = n - (k - 1)
                    if f > 0:
                        px = lerp(pts[k-1][0], pts[k][0], f); py = lerp(pts[k-1][1], pts[k][1], f)
                        ctx.line_to(cx + px*sq, py); last = (px, py)
                    break
            if glow > 0:
                ctx.set_source_rgba(1, 0.9, 0.4, 0.6*glow*a); ctx.set_line_width(26); ctx.stroke_preserve()
            ctx.set_source_rgba(*INK, a); ctx.set_line_width(9); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
            if notch > 0:
                nx, ny = cx + last[0]*sq, last[1]
                ctx.rectangle(nx - 16*sq, ny - 30, 32*sq, 32)
                ctx.set_source_rgba(0.12, 0.08, 0.05, a*notch); ctx.fill()
    ctx.restore()

def hammer(ctx, px, py, ang, size=1.0, col='#4a4a55'):
    """Hammer on a pivot (px, py); head hangs down-left at angle ang (0 = resting on the bell side)."""
    ctx.save(); ctx.translate(px, py); ctx.rotate(ang)
    ctx.move_to(0, 0); ctx.line_to(-150, 260)
    ctx.set_source_rgb(*INK); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
    ctx.move_to(0, 0); ctx.line_to(-150, 260); ctx.set_source_rgb(*hexc('#7a5a3a')); ctx.set_line_width(14); ctx.stroke()
    ctx.translate(-150, 260); ctx.rotate(-0.5)
    hw, hh = 90*size, 70*size
    rrect(ctx, -hw, -hh/2, hw*2, hh, 14*size); fill_ink(ctx, hexc(col), 6)
    ctx.set_source_rgba(1, 1, 1, 0.25); ctx.rectangle(-hw + 10, -hh/2 + 8, hw*2 - 20, 10); ctx.fill()
    ctx.restore()
    ctx.arc(px, py, 22, 0, 6.3); fill_ink(ctx, hexc('#2c2a2e'), 5)

def strike_angle(lt, hits, rest=0.0, back=-0.9):
    """hammer angle: pulls back before each hit time then slams to rest"""
    a = rest
    for h in hits:
        u = lt - h
        if -0.6 < u <= 0: a = lerp(rest, back, sstep((u + 0.6)/0.45))
        elif 0 < u < 0.25: a = rest + 0.08*math.sin(u*40)*(1 - u/0.25)
    return a

def rings(ctx, x, y, t0, t, col=(1, 0.93, 0.6), n=3, sp=600, wobble=0.0):
    u = t - t0
    if u < 0: return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(n):
        r = (u - k*0.18)*sp
        if r <= 0: continue
        a = clamp(1 - r/(sp*1.3))
        if a <= 0: continue
        ctx.new_path()
        for base in (0.0, math.pi):
            for j in range(31):
                ang = base - 0.8 + 1.6*j/30
                rr = r*(1 + wobble*0.05*math.sin(j*1.9 + u*25))
                px = x + math.cos(ang)*rr; py = y + math.sin(ang)*rr
                if j == 0: ctx.move_to(px, py)
                else: ctx.line_to(px, py)
        ctx.set_source_rgba(*INK, a*0.8); ctx.set_line_width(18); ctx.stroke_preserve()
        ctx.set_source_rgba(*col, a); ctx.set_line_width(10); ctx.stroke()

# ---------------------------------------------------------------- the clock tower
def tower(ctx, x, gy, s=1.0, bell_crack=0.0, lit=False, bell_glow=0.0, night=False):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    def stone(path_fn, lw=6):
        path_fn(); g = cairo.LinearGradient(-180, 0, 180, 0)
        g.add_color_stop_rgb(0, *mixc(STONE, (1, 1, 1), 0.15)); g.add_color_stop_rgb(0.7, *STONE); g.add_color_stop_rgb(1, *mixc(STONE_D, (0.15, 0.12, 0.3), 0.3))
        ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(lw); ctx.stroke()
    # shaft
    stone(lambda: ctx.rectangle(-150, -1320, 300, 1320))
    ctx.set_source_rgba(0.35, 0.25, 0.1, 0.35); ctx.set_line_width(4)
    for xx in (-100, -50, 0, 50, 100):
        ctx.move_to(xx, -1300); ctx.line_to(xx, -20); ctx.stroke()
    for yy in range(-1250, 0, 140):
        ctx.move_to(-150, yy); ctx.line_to(150, yy); ctx.stroke()
        for xx in (-75, 25):
            rrect(ctx, xx, yy + 30, 34, 70, 16); ctx.set_source_rgba(0.2, 0.22, 0.35, 0.5); ctx.fill()
    ctx.set_source_rgba(0.15, 0.12, 0.3, 0.18); ctx.rectangle(110, -1320, 40, 1320); ctx.fill()
    # clock stage
    stone(lambda: ctx.rectangle(-175, -1640, 350, 330))
    ctx.arc(0, -1475, 135, 0, 6.3); fill_ink(ctx, hexc('#2f3a4a'), 6)
    ctx.arc(0, -1475, 118, 0, 6.3); fill_ink(ctx, hexc('#ffe9a8') if lit else hexc('#f4ecd8'), 4)
    ctx.set_source_rgb(*INK)
    for k in range(12):
        a = k*math.pi/6
        ctx.arc(math.cos(a)*100, -1475 + math.sin(a)*100, 6, 0, 6.3); ctx.fill()
    ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(0, -1475); ctx.line_to(0, -1555); ctx.stroke()
    ctx.move_to(0, -1475); ctx.line_to(50, -1475); ctx.stroke()
    for xx in (-150, 150):
        ctx.move_to(xx, -1640); ctx.line_to(xx, -1700); ctx.set_line_width(14); ctx.stroke()
    # belfry with open arch
    stone(lambda: ctx.rectangle(-160, -1840, 320, 200))
    ctx.move_to(-115, -1650); ctx.line_to(-115, -1760); ctx.curve_to(-115, -1830, 115, -1830, 115, -1760); ctx.line_to(115, -1650); ctx.close_path()
    fill_ink(ctx, hexc('#2a2440') if not lit else hexc('#4a3a30'), 5)
    ctx.save()
    ctx.move_to(-115, -1650); ctx.line_to(-115, -1760); ctx.curve_to(-115, -1830, 115, -1830, 115, -1760); ctx.line_to(115, -1650); ctx.close_path(); ctx.clip()
    bell(ctx, 0, -1655, 0.24, crack=bell_crack, glow=bell_glow)
    ctx.restore()
    # spire
    ctx.move_to(-175, -1840); ctx.line_to(0, -2230); ctx.line_to(175, -1840); ctx.close_path(); fill_ink(ctx, hexc('#3d4f6a'), 6)
    ctx.set_source_rgba(1, 1, 1, 0.12); ctx.move_to(-175, -1840); ctx.line_to(0, -2230); ctx.line_to(-40, -1840); ctx.close_path(); ctx.fill()
    ctx.move_to(0, -2230); ctx.line_to(0, -2320); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
    ctx.move_to(0, -2230); ctx.line_to(0, -2315); ctx.set_source_rgb(*GOLD); ctx.set_line_width(6); ctx.stroke()
    for xx in (-170, 170):
        ctx.move_to(xx - 18, -1840); ctx.line_to(xx, -1930); ctx.line_to(xx + 18, -1840); ctx.close_path(); fill_ink(ctx, hexc('#3d4f6a'), 4)
    ctx.restore()

def thames(ctx, y, t):
    ctx.rectangle(-3000, y, 9000, 3000)
    g = cairo.LinearGradient(0, y, 0, y + 600); g.add_color_stop_rgb(0, *hexc('#4f7f94')); g.add_color_stop_rgb(1, *hexc('#2f5468'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.45); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(12):
        xx = ((k*233 + t*40) % 1700) - 300; yy = y + 30 + (k*53 % 260)
        ctx.move_to(xx, yy); ctx.line_to(xx + 70, yy); ctx.stroke()

def palace(ctx, x0, x1, gy):
    ctx.rectangle(x0, gy - 380, x1 - x0, 380); fill_ink(ctx, STONE, 5)
    ctx.set_source_rgba(0.35, 0.25, 0.1, 0.4); ctx.set_line_width(4)
    for xx in range(int(x0) + 30, int(x1), 60):
        ctx.move_to(xx, gy - 370); ctx.line_to(xx, gy - 10); ctx.stroke()
    for xx in range(int(x0) + 20, int(x1) - 30, 120):
        for yy in (gy - 330, gy - 180):
            rrect(ctx, xx, yy, 34, 90, 16); ctx.set_source_rgba(0.2, 0.22, 0.35, 0.6); ctx.fill()
    for xx in range(int(x0), int(x1) + 1, 60):
        ctx.move_to(xx - 12, gy - 380); ctx.line_to(xx, gy - 430); ctx.line_to(xx + 12, gy - 380); ctx.close_path(); fill_ink(ctx, STONE_D, 3)

def belfry_bg(ctx, night=False):
    ctx.set_source_rgb(*hexc('#3a3046' if not night else '#232036')); ctx.rectangle(-3000, -3000, 9000, 9000); ctx.fill()
    ctx.set_source_rgba(0.6, 0.5, 0.4, 0.15)
    for i in range(-10, 30):
        for j in range(-5, 30):
            ctx.rectangle(i*120 + (j % 2)*60, j*70, 112, 62); ctx.fill()
    # timber beams
    for yy in (180, 330):
        ctx.rectangle(-2000, yy, 6000, 70); fill_ink(ctx, hexc('#6b4a33'), 5)
    # arched windows with sky light
    for xx in (60, 860):
        ctx.move_to(xx, 1100); ctx.line_to(xx, 700); ctx.curve_to(xx, 560, xx + 160, 560, xx + 160, 700); ctx.line_to(xx + 160, 1100); ctx.close_path()
        fill_ink(ctx, hexc('#9fc0e6') if not night else hexc('#3a3f70'), 6)
        for k in range(1, 5):
            ctx.move_to(xx, 700 + k*80); ctx.line_to(xx + 160, 700 + k*80)
        ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
    ctx.rectangle(-2000, 1700, 6000, 2000); fill_ink(ctx, hexc('#5a4030'), 6)
    ctx.set_source_rgba(0, 0, 0, 0.2)
    for i in range(-10, 30): ctx.rectangle(i*140, 1700, 6, 2000); ctx.fill()

def wallpaper(ctx):
    ctx.set_source_rgb(*hexc('#e8d7b4')); ctx.rectangle(-3000, -3000, 9000, 9000); ctx.fill()
    ctx.set_source_rgba(*hexc('#c7b28a'), 0.6)
    for i in range(-20, 40): ctx.rectangle(i*90, -3000, 40, 9000); ctx.fill()

def wine_glass(ctx, x, y, s=1.0, broken=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.save(); ctx.scale(1, 0.25); ctx.arc(0, 0, 110, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#dbeef7'), 5)
    ctx.rectangle(-10, -260, 20, 260); fill_ink(ctx, hexc('#dbeef7'), 5)
    ctx.move_to(-150, -560); ctx.curve_to(-160, -360, -80, -260, 0, -260); ctx.curve_to(80, -260, 160, -360, 150, -560); ctx.close_path()
    ctx.set_source_rgba(0.85, 0.95, 1, 0.75); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(-100, -520); ctx.curve_to(-110, -420, -80, -350, -50, -320); ctx.stroke()
    if broken > 0:
        ctx.set_source_rgb(*INK); ctx.set_line_width(5)
        for k, (a0, L) in enumerate([(-2.3, 220), (-1.2, 180), (-0.4, 200), (-2.8, 140), (-1.8, 160)]):
            L *= broken
            ctx.move_to(40, -470)
            ctx.line_to(40 + math.cos(a0)*L*0.5 + 15*math.sin(k*3), -470 - math.sin(a0)*L*0.5)
            ctx.line_to(40 + math.cos(a0)*L, -470 - math.sin(a0)*L*1.0 + 20)
            ctx.stroke()
    ctx.restore()

def table(ctx, y):
    ctx.rectangle(-2000, y, 6000, 2000); fill_ink(ctx, hexc('#8a5a36'), 6)
    ctx.set_source_rgba(0, 0, 0, 0.15); ctx.set_line_width(4)
    for k in range(6): ctx.move_to(-2000, y + 60 + k*90); ctx.line_to(4000, y + 60 + k*90 + 10); ctx.stroke()

def calendar(ctx, x, y, page, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rrect(ctx, -130, -160, 260, 320, 16); fill_ink(ctx, (0.97, 0.96, 0.92), 6)
    ctx.rectangle(-130, -160, 260, 80); fill_ink(ctx, hexc('#c9362c'), 6)
    for r in range(3):
        for c in range(4):
            ctx.rectangle(-100 + c*52, -50 + r*60, 34, 34); ctx.set_source_rgba(0, 0, 0, 0.18 + 0.08*((r + c + page) % 3 == 0)); ctx.fill()
    for xx in (-60, 60):
        ctx.arc(xx, -160, 14, 0, 6.3); fill_ink(ctx, hexc('#888888'), 4)
    ctx.restore()

def cobweb(ctx, x, y, r, a):
    if a <= 0: return
    ctx.set_source_rgba(0.92, 0.92, 0.95, a); ctx.set_line_width(3)
    for k in range(7):
        ang = math.pi/2 + k*math.pi/12
        ctx.move_to(x, y); ctx.line_to(x + math.cos(ang)*r, y - math.sin(ang)*r*-1)
    ctx.stroke()
    for j in range(1, 5):
        rr = r*j/5
        ctx.move_to(x + math.cos(math.pi/2)*rr, y + rr)
        for k in range(1, 7):
            ang = math.pi/2 + k*math.pi/12
            ctx.line_to(x + math.cos(ang)*rr, y + math.sin(ang)*rr)
        ctx.stroke()

def bus(ctx, x, gy, s=1.0):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    rrect(ctx, -280, -400, 560, 360, 30); fill_ink(ctx, hexc('#c9362c'), 6)
    for row in (-370, -220):
        for k in range(5):
            rrect(ctx, -250 + k*104, row, 84, 90, 10); fill_ink(ctx, hexc('#bcd8ea'), 4)
    ctx.rectangle(-280, -250, 560, 18); fill_ink(ctx, hexc('#f2e6c8'), 3)
    for wx in (-170, 170):
        ctx.arc(wx, -40, 52, 0, 6.3); fill_ink(ctx, hexc('#2a2a33'), 6)
        ctx.arc(wx, -40, 22, 0, 6.3); fill_ink(ctx, hexc('#c8ccd2'), 4)
    ctx.restore()

def bowler_crowd(ctx, gy, t, face='smile', look=-0.6, n=6, x0=40, dx=180, ht=420, blinkseed=0):
    cols = ['#41506b', '#7a4a6b', '#3d6b52', '#a65b3c', '#5c7fa3', '#c9665a']
    hats = ['bowler', 'bonnet', 'top', 'cap', 'bonnet', 'bowlerm']
    for i in range(n):
        x = x0 + i*dx
        person(ctx, x, gy + (i % 2)*40, ht, cols[i % 6], hats[i % 6], face if isinstance(face, str) else face[i % len(face)],
               look=look, blink=((int(t*10) + i*7 + blinkseed) % 23 == 0))

# ---------------------------------------------------------------- shots
def s_hook(ctx, t, lt):
    cam = (1.0 + lt*0.04, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 80, 300, 1.3), cloud(ctx, 780, 180, 1.0)))
    def mid():
        ctx.save(); ctx.translate(540, 0); ctx.scale(2.6, 2.6); ctx.translate(-540, 0)
        tower(ctx, 540, 2105, 1.0, bell_crack=1.0, bell_glow=0.6 + 0.4*math.sin(t*5))
        ctx.restore()
    layer(ctx, cam, 1.0, mid)

def s_setting(ctx, t, lt):
    k = sstep(lt/5.0)
    cam = (lerp(1.25, 1.0, k), 0, lerp(-200, 0, k))
    layer(ctx, cam, 0.15, lambda: (sky_day(ctx, -900, 1500), cloud(ctx, 100, 250, 1.2), cloud(ctx, 760, 420, 0.9)))
    def mid():
        thames(ctx, 1500, t)
        palace(ctx, -400, 340, 1500)
        palace(ctx, 760, 1500, 1500)
        tower(ctx, 550, 1500, 0.62)
        # the bell going up on ropes
        by = lerp(1450, 520, sstep((lt - 0.6)/4.5))
        ctx.set_source_rgb(*INK); ctx.set_line_width(5)
        ctx.move_to(550, 360); ctx.line_to(550, by - 170*0.35); ctx.stroke()
        bell(ctx, 550, by, 0.24, wob=0)
        for i, x in enumerate((150, 930)):
            person(ctx, x, 1880, 380, ['#5b6b7a', '#7a4a6b'][i], ['cap', 'bowler'][i], 'smile', look=(1 if i == 0 else -1))
    layer(ctx, cam, 1.0, mid)

def s_second(ctx, t, lt):
    tm = char_t(2, "melted") - T[2] + 0.1
    cam = (1.08 + lt*0.035, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#4a3a38')); ctx.rectangle(-3000, -3000, 9000, 9000); ctx.fill()
        ctx.set_source_rgba(0.7, 0.5, 0.4, 0.15)
        for i in range(-10, 30):
            for j in range(-5, 40): ctx.rectangle(i*120 + (j % 2)*60, j*70, 112, 62); ctx.fill()
        ctx.rectangle(-2000, 1500, 6000, 2000); fill_ink(ctx, hexc('#5c5048'), 6)
        if lt < tm:
            # first bell on a test frame, struck, cracked
            ctx.rectangle(160, 520, 760, 50); fill_ink(ctx, hexc('#6b4a33'), 5)
            for xx in (180, 880): ctx.rectangle(xx, 520, 40, 1000); fill_ink(ctx, hexc('#6b4a33'), 5)
            bell(ctx, 540, 1300, 1.05, crack=clamp((lt - 0.8)/0.6), glow=0.0)
            hammer(ctx, 990, 760, strike_angle(lt, [0.8]), 1.0)
            person(ctx, 150, 1900, 420, '#5b6b7a', 'cap', 'shock' if lt > 0.9 else 'neutral', look=1)
        else:
            u = lt - tm
            # pouring molten bronze into a mould
            ctx.move_to(260, 1500); ctx.line_to(320, 1050); ctx.line_to(760, 1050); ctx.line_to(820, 1500); ctx.close_path(); fill_ink(ctx, hexc('#8a7a6a'), 6)
            ctx.save(); ctx.translate(400, 560); ctx.rotate(0.5 + 0.15*sstep(u/0.8))
            ctx.move_to(-150, -120); ctx.line_to(150, -120); ctx.line_to(110, 120); ctx.line_to(-110, 120); ctx.close_path(); fill_ink(ctx, hexc('#3a3a42'), 7)
            ctx.move_to(-130, -110); ctx.line_to(130, -110); ctx.set_source_rgb(1, 0.6, 0.15); ctx.set_line_width(16); ctx.stroke()
            ctx.restore()
            ctx.move_to(520, 640); ctx.curve_to(560, 800, 540, 950, 545, 1060)
            ctx.set_source_rgb(*INK); ctx.set_line_width(40); ctx.stroke_preserve()
            ctx.set_source_rgb(1, 0.62 + 0.1*math.sin(t*20), 0.15); ctx.set_line_width(28); ctx.stroke()
            ctx.arc(545, 1060, 60, math.pi, 2*math.pi); ctx.set_source_rgba(1, 0.8, 0.3, 0.8); ctx.fill()
            for k in range(8):
                ph = (t*1.3 + k/8) % 1
                ctx.arc(545 + 120*math.sin(k*2.1)*ph, 1040 - 220*ph, 10*(1 - ph), 0, 6.3); ctx.set_source_rgba(1, 0.8, 0.3, 1 - ph); ctx.fill()
            person(ctx, 880, 1900, 460, '#5b6b7a', 'cap', 'strain', look=-1, arms=(-0.3, -1.4))
    layer(ctx, cam, 1.0, mid)

def s_loud(ctx, t, lt):
    cam = (1.1 + lt*0.045, 0, 0)
    def mid():
        wallpaper(ctx)
        table(ctx, 1450)
        # blueprint of the clock on the table
        rrect(ctx, 80, 1340, 440, 160, 10); fill_ink(ctx, hexc('#3f6fb0'), 5)
        ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(4)
        ctx.arc(300, 1420, 50, 0, 6.3); ctx.stroke()
        person(ctx, 640, 1700, 820, '#2f3a4a', 'topm', 'smile' if lt < 1.4 else 'stern', arms=(-2.6 + 0.2*math.sin(lt*6), 2.6 - 0.2*math.sin(lt*6)), look=-0.3)
        if lt > 1.5:
            rings(ctx, 640, 700, T[3] - 0.1 + 1.5, t, n=4, sp=700)
    layer(ctx, cam, 1.0, mid)

def s_hammer(ctx, t, lt):
    ta = char_t(4, "Far") - T[4] + 0.1
    cam = (1.05 + lt*0.035, 0, 0)
    def mid():
        belfry_bg(ctx)
        # big hammer hoisted on a chain
        hy = lerp(1500, 1050, sstep(lt/1.5))
        ctx.move_to(540, 120); ctx.line_to(540, hy - 130); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
        ctx.save(); ctx.translate(540, hy)
        rrect(ctx, -230, -130, 460, 260, 30); fill_ink(ctx, hexc('#4a4a55'), 8)
        ctx.set_source_rgba(1, 1, 1, 0.22); ctx.rectangle(-210, -110, 420, 20); ctx.fill()
        ctx.restore()
        # the advised hammer, tiny, on the floor
        rrect(ctx, 720, 1640, 120, 60, 10); fill_ink(ctx, hexc('#6a6a75'), 5)
        person(ctx, 250, 1900, 560, '#2f3a4a', 'topm', 'smile', look=1, arms=(-0.2, -1.9))
        person(ctx, 900, 1900, 560, '#7a4a2c', 'cap', 'scared' if lt > ta else 'neutral', look=-1,
               arms=(-0.2, -0.2) if lt < ta else (-0.2, -2.4 + 0.25*math.sin(lt*9)))
    layer(ctx, cam, 1.0, mid)

def s_strikes(ctx, t, lt):
    hits = [0.9, 2.2]
    cam = (1.08 + lt*0.04, 0, 60)
    def mid():
        belfry_bg(ctx)
        ctx.rectangle(-2000, 180, 6000, 70); fill_ink(ctx, hexc('#6b4a33'), 5)
        wob = sum(math.exp(-(lt - h)*5)*math.sin((lt - h)*40) for h in hits if lt > h)
        bell(ctx, 430, 1420, 1.1, wob=wob)
        hammer(ctx, 900, 900, strike_angle(lt, hits, rest=0.0, back=-1.0), 1.0)
        for h in hits: rings(ctx, 430, 1050, T[5] - 0.1 + h, t, n=3, sp=900)
    layer(ctx, cam, 1.0, mid)

def s_loved(ctx, t, lt):
    gy = 1500
    cam = (1.05 + lt*0.04, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 120, 320, 1.0)))
    def far():
        house(ctx, -200, gy - 40, 300, 600, '#b85c3c', seed=1)
        tower(ctx, 540, gy - 40, 0.5)
        house(ctx, 900, gy - 40, 320, 560, '#c9a46a', seed=2)
        rings(ctx, 540, gy - 40 - 1730*0.5, T[6] - 0.1 + 0.2, t, n=4, sp=500)
    layer(ctx, cam, 0.45, far)
    def mid():
        street(ctx, gy)
        bowler_crowd(ctx, gy + 380, t, face='smile', look=0, n=5, x0=120, dx=210, ht=460)
    layer(ctx, cam, 1.0, mid)

def s_crack(ctx, t, lt):
    hit = char_t(7, "cracked") - T[7] - 0.15
    cam = (1.12 + lt*0.05, 0, 100)
    def mid():
        belfry_bg(ctx)
        wob = math.exp(-(lt - hit)*5)*math.sin((lt - hit)*40) if lt > hit else 0
        bell(ctx, 430, 1420, 1.1, crack=sstep((lt - hit)/0.25), wob=wob, glow=clamp(1 - (lt - hit)/1.2) if lt > hit else 0)
        hammer(ctx, 900, 900, strike_angle(lt, [hit], back=-1.0), 1.0)
        if lt > hit:
            rings(ctx, 430, 1050, T[7] - 0.1 + hit, t, n=2, sp=700, wobble=0.5, col=(0.9, 0.7, 0.5))
    layer(ctx, cam, 1.0, mid)

def s_silent(ctx, t, lt):
    tq = char_t(8, "small") - T[8]
    cam = (1.06 + lt*0.04, 0, 0)
    def mid():
        belfry_bg(ctx, night=True)
        bell(ctx, 380, 1450, 0.95, crack=1.0)
        hammer(ctx, 840, 950, -0.6, 1.0)
        # little quarter bell hung to the right
        ctx.move_to(860, 260); ctx.line_to(860, 1150); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        sw = 0.15*math.sin((lt - tq)*7) if lt > tq else 0
        ctx.save(); ctx.translate(860, 1150); ctx.rotate(sw)
        bell(ctx, 0, 380, 0.5)
        ctx.restore()
        if lt > tq:
            for k in range(3): rings(ctx, 860, 1400, T[8] - 0.1 + tq + k*0.9, t, n=2, sp=300)
    layer(ctx, cam, 1.0, mid)

def s_court(ctx, t, lt):
    tf = char_t(9, "The foundry") - T[9]
    tc = char_t(9, "It ended") - T[9]
    cam = (1.08 + lt*0.035, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#6b4a33')); ctx.rectangle(-3000, -3000, 9000, 9000); ctx.fill()
        ctx.set_source_rgba(0, 0, 0, 0.15)
        for i in range(-10, 30): ctx.rectangle(i*160, -3000, 10, 9000); ctx.fill()
        # judge's bench
        ctx.rectangle(220, 760, 640, 320); fill_ink(ctx, hexc('#8a5a36'), 6)
        ctx.rectangle(200, 740, 680, 40); fill_ink(ctx, hexc('#a0703e'), 5)
        if lt > tc:
            person(ctx, 540, 900, 620, '#1f1d22', None, 'stern', legs_hidden=1)
            # wig
            for k in range(5):
                ctx.arc(540 - 90 + k*45, 900 - 620*0.87, 34, 0, 6.3); ctx.set_source_rgb(0.95, 0.95, 0.93); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
        else:
            ctx.arc(540, 700, 60, 0, 6.3); fill_ink(ctx, GOLD, 5)
        ctx.rectangle(-2000, 1500, 6000, 2000); fill_ink(ctx, hexc('#5a4030'), 6)
        point = 1.25
        person(ctx, 250, 1880, 600, '#2f3a4a', 'topm', 'stern', look=1, arms=(-0.2, -point if lt < tf + 0.3 else -0.3))
        person(ctx, 820, 1880, 600, '#7a4a2c', 'cap', 'stern' if lt > tf else 'shock', look=-1 if lt < tf else 1,
               arms=(0.2, 0.2) if lt < tf else (point, 0.2))
        if lt > tf:
            # the hammer they blame, on the floor at the right
            ctx.save(); ctx.translate(1010, 1700); rrect(ctx, -90, -60, 180, 120, 14); fill_ink(ctx, hexc('#4a4a55'), 6); ctx.restore()
    layer(ctx, cam, 1.0, mid)

def s_lucky(ctx, t, lt):
    tu = T[11] - T[10]
    unl = lt > tu
    cam = (1.05 + lt*0.03, 0, 0)
    def mid():
        belfry_bg(ctx, night=unl)
        bell(ctx, 540, 1450, 1.0, crack=1.0)
        if not unl:
            # workers with a rope coil, relieved
            person(ctx, 160, 1900, 520, '#5b6b7a', 'cap', 'smile', look=1)
            person(ctx, 920, 1900, 520, '#7a4a2c', 'cap', 'smile', look=-1)
            ctx.arc(340, 1840, 60, 0, 6.3); ctx.set_source_rgb(*hexc('#c2a070')); ctx.set_line_width(16); ctx.stroke()
        else:
            u = lt - tu
            cobweb(ctx, 0, 250, 260, clamp(u))
            cobweb(ctx, 1080, 250, 260, clamp(u - 0.3))
            calendar(ctx, 880, 1500, int(u*6), 0.9)
            person(ctx, 180, 1900, 520, '#5b6b7a', 'cap', 'bored', look=1)
            # dust specks
            ctx.set_source_rgba(1, 1, 0.9, 0.5)
            for k in range(14):
                ctx.arc((k*97) % 1080, (k*173 + t*30) % 1900, 4, 0, 6.3); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_glass(ctx, t, lt):
    tb = char_t(12, "Hit it") - T[12] + 0.5
    taps = [char_t(12, "tapping") - T[12] + 0.2, char_t(12, "sings") - T[12]]
    cam = (1.1 + lt*0.035, 0, 0)
    def mid():
        wallpaper(ctx); table(ctx, 1350)
        wine_glass(ctx, 470, 1380, 1.2, broken=sstep((lt - tb)/0.2) if lt > tb else 0)
        if lt < tb - 0.4:
            # spoon tapping
            ang = 0.3 - 0.35*sum(max(0, 1 - abs(lt - tp)/0.15) for tp in taps)
            ctx.save(); ctx.translate(900, 1000); ctx.rotate(ang)
            ctx.move_to(0, 0); ctx.line_to(-280, -60); ctx.set_source_rgb(*INK); ctx.set_line_width(22); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
            ctx.move_to(0, 0); ctx.line_to(-280, -60); ctx.set_source_rgb(0.8, 0.82, 0.86); ctx.set_line_width(12); ctx.stroke()
            ctx.save(); ctx.translate(-300, -64); ctx.scale(1.4, 1); ctx.arc(0, 0, 30, 0, 6.3); ctx.restore(); fill_ink(ctx, (0.8, 0.82, 0.86), 5)
            ctx.restore()
            for tp in taps: rings(ctx, 470, 1380 - 1.2*450, T[12] - 0.1 + tp, t, n=3, sp=500)
        else:
            hx = lerp(1300, 640, sstep((lt - tb + 0.4)/0.4))
            ctx.save(); ctx.translate(hx, 820)
            ctx.move_to(0, 0); ctx.line_to(400, 200); ctx.set_source_rgb(*INK); ctx.set_line_width(30); ctx.stroke()
            ctx.move_to(0, 0); ctx.line_to(400, 200); ctx.set_source_rgb(*hexc('#a0703e')); ctx.set_line_width(18); ctx.stroke()
            rrect(ctx, -70, -110, 140, 200, 16); fill_ink(ctx, hexc('#4a4a55'), 6)
            ctx.restore()
    layer(ctx, cam, 1.0, mid)

def s_brittle(ctx, t, lt):
    hits = [0.5, 1.6, 2.7, 3.8, 4.9]
    tc = char_t(13, "until") - T[13]
    cam = (1.15 + lt*0.04, 0, 120)
    def mid():
        belfry_bg(ctx)
        wob = sum(math.exp(-(lt - h)*6)*math.sin((lt - h)*40)*1.8 for h in hits if lt > h)
        cr = clamp((lt - tc)/(5.5 - tc))
        bell(ctx, 430, 1420, 1.1, wob=wob, crack=cr, glow=0.8 if cr > 0 else 0)
        hammer(ctx, 900, 900, strike_angle(lt, hits, back=-0.8), 1.0)
        # flex arrows at the rim
        if wob != 0:
            a = clamp(abs(wob))
            ctx.set_source_rgba(1, 0.4, 0.3, a); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            for side in (-1, 1):
                x0 = 430 + side*400
                ctx.move_to(x0, 1380); ctx.line_to(x0 + side*60*wob, 1380); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_fix(ctx, t, lt):
    t_turn = (0.4, 2.0)
    t_ham = char_t(14, "fitted") - T[14]
    t_cut = char_t(14, "cut a") - T[14]
    cam = (1.1 + lt*0.03, 0, 60)
    def mid():
        belfry_bg(ctx)
        turn = sstep((lt - t_turn[0])/(t_turn[1] - t_turn[0]))
        # crack: first turns away, then we see the old crack from the side with the notch
        if lt < t_cut - 0.2:
            bell(ctx, 430, 1420, 1.05, crack=1.0, turn=turn*0.95)
        else:
            bell(ctx, 430, 1420, 1.05, crack=1.0, turn=0.0, notch=sstep((lt - t_cut)/0.6))
        # turning arrow
        if t_turn[0] < lt < t_turn[1] + 0.5:
            ctx.set_source_rgba(1, 0.9, 0.4, 0.9); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.save(); ctx.translate(480, 1460); ctx.scale(1, 0.25)
            ctx.arc(0, 0, 380, 0.3, 2.6); ctx.restore(); ctx.stroke()
        # hammer swap: big one slides out, small one slides in
        if lt < t_ham:
            hammer(ctx, 900, 900, 0.0, 1.0)
        else:
            u = sstep((lt - t_ham)/0.6)
            hammer(ctx, 900 + 600*u, 880, 0.0, 1.0)
            hammer(ctx, 900 + 600*(1 - u), 880, 0.0, 0.55, col='#7a7a88')
        if lt > t_cut - 0.2:
            # worker with a chisel at the crack
            def chisel(ctx2, ex, ey, hh):
                ctx2.move_to(ex, ey); ctx2.line_to(ex + 80, ey - 40); ctx2.set_source_rgb(*INK); ctx2.set_line_width(10); ctx2.stroke()
            person(ctx, 820, 1950, 520, '#7a4a2c', 'cap', 'strain', look=-1, arms=(0.2, -1.8 + 0.2*math.sin(lt*14)))
    layer(ctx, cam, 1.0, mid)

def s_today(ctx, t, lt):
    gy = 1500
    cam = (1.06 + lt*0.04, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_gold(ctx), cloud(ctx, 100, 380, 1.1, (1, 0.93, 0.85)), cloud(ctx, 760, 260, 0.9, (1, 0.93, 0.85))))
    def far():
        thames(ctx, gy - 40, t)
        palace(ctx, -400, 360, gy - 40)
        tower(ctx, 560, gy - 40, 0.55, lit=True)
        palace(ctx, 760, 1500, gy - 40)
        for k in range(3): rings(ctx, 560, gy - 40 - 1730*0.55, T[15] - 0.1 + 0.2 + k*0.8, t, n=2, sp=450)
    layer(ctx, cam, 0.5, far)
    def mid():
        ctx.rectangle(-2000, gy + 200, 6000, 2000); fill_ink(ctx, hexc('#8d8478'), 5)
        bus(ctx, 1300 - lt*260, 1860, 0.9)
        person(ctx, 150, 1880, 430, '#5c7fa3', None, 'smile', look=1, arms=(-0.2, -2.4))
    layer(ctx, cam, 1.0, mid)

def s_twist(ctx, t, lt):
    hits = [char_t(16, "bong") - T[16] - 0.2]
    cam = (1.15 + lt*0.04, 0, 100)
    def mid():
        belfry_bg(ctx)
        wob = sum(math.exp(-(lt - h)*4)*math.sin((lt - h)*40) for h in hits if lt > h)
        bell(ctx, 430, 1420, 1.1, crack=1.0, turn=0.0, notch=1.0, wob=wob, glow=0.5 + 0.5*math.sin(t*4))
        hammer(ctx, 950, 880, strike_angle(lt, hits, back=-0.8), 0.55, col='#7a7a88')
        for h in hits: rings(ctx, 430, 1050, T[16] - 0.1 + h, t, n=4, sp=700, wobble=0.4)
        person(ctx, 920, 1960, 440, '#5c7fa3', None, 'smile', look=-1, lean=-0.12 if lt > hits[0] + 0.4 else 0)
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_setting), (T[2]-0.1, s_second), (T[3]-0.1, s_loud), (T[4]-0.1, s_hammer),
         (T[5]-0.1, s_strikes), (T[6]-0.1, s_loved), (T[7]-0.1, s_crack), (T[8]-0.1, s_silent),
         (T[9]-0.1, s_court), (T[10]-0.1, s_lucky), (T[12]-0.1, s_glass), (T[13]-0.1, s_brittle),
         (T[14]-0.1, s_fix), (T[15]-0.1, s_today), (T[16]-0.1, s_twist), (END, None)]

_second_hit = T[2] - 0.1 + 0.8
_crack = T[7] - 0.1 + (char_t(7, "cracked") - T[7] - 0.15)
_glass = T[12] - 0.1 + (char_t(12, "Hit it") - T[12] + 0.5)
_twist = T[16] - 0.1 + (char_t(16, "bong") - T[16] - 0.2)
KICKS += [(_second_hit, 12), (T[5] - 0.1 + 0.9, 12), (T[5] - 0.1 + 2.2, 14), (_crack, 26), (_crack + 0.2, 12),
          (_glass, 14), (_twist, 12)]
for h in [0.5, 1.6, 2.7, 3.8, 4.9]: KICKS.append((T[13] - 0.1 + h, 9))
RUMBLE = [(_crack, _crack + 1.2, 5)]
