# ---------------------------------------------------------------- story: The Leaning Tower of Pisa (1173-2001)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)

FLASH_AT = [T[1] - 0.05]
KICKS = []
RUMBLE = []
MARBLE = hexc('#f1ead9'); MARBLE_D = hexc('#cfc4ab'); GRASS = '#7fae55'
DEG = math.pi/180

# ---------------------------------------------------------------- hero: the tower
def tower(ctx, x, gy, w=300, floors=8, tilt=0.0, curve=0.0, u=128, low_lift=0.0, sensors=False, t=0.0, scaff=0.0):
    """Bell tower pivoting on its base centre. tilt>0 leans right. From floor 3 up, every floor is
    a wedge (taller on the low/right side) that turns back by `curve` -> banana shape."""
    ctx.save(); ctx.translate(x, gy); ctx.rotate(tilt)
    for i in range(floors):
        top = (i == 7)
        fh = u*1.45 if i == 0 else (u*0.85 if top else u)
        ww = w*0.72 if top else w
        c = curve if i >= 3 else 0.0
        sl = math.sin(c)*ww/2
        yl = -fh + sl; yr = -fh - sl
        # body wedge
        ctx.move_to(-ww/2, 0); ctx.line_to(ww/2, 0); ctx.line_to(ww/2, yr); ctx.line_to(-ww/2, yl); ctx.close_path()
        g = cairo.LinearGradient(-ww/2, 0, ww/2, 0)
        g.add_color_stop_rgb(0, *mixc(MARBLE, (1, 1, 1), 0.3)); g.add_color_stop_rgb(0.55, *MARBLE); g.add_color_stop_rgb(1, *mixc(MARBLE, (0.25, 0.22, 0.45), 0.35))
        ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        # arcades
        n = 4 if top else 5
        for k in range(n):
            ax = -ww/2 + (k + 0.5)*ww/n; aw = ww/n*0.56
            yt = lerp(yl, yr, (ax + ww/2)/ww)
            ah = (-yt)*0.62
            ab = -(-yt)*0.12
            ctx.move_to(ax - aw/2, ab); ctx.line_to(ax - aw/2, ab - ah + aw/2)
            ctx.arc(ax, ab - ah + aw/2, aw/2, math.pi, 2*math.pi); ctx.line_to(ax + aw/2, ab); ctx.close_path()
            if i == 0:
                fill_ink(ctx, MARBLE_D, 3)
            else:
                fill_ink(ctx, hexc('#4a4560'), 3)
                ctx.rectangle(ax + aw/2 + 1, ab - ah*0.9, ww/n*0.2 - 2, ah*0.9); ctx.set_source_rgba(1, 1, 1, 0.5); ctx.fill()
        if top:
            # bell inside the chamber
            ctx.move_to(-26, -fh*0.62); ctx.curve_to(-30, -fh*0.35, -44, -fh*0.25, -50, -fh*0.22); ctx.line_to(50, -fh*0.22)
            ctx.curve_to(44, -fh*0.25, 30, -fh*0.35, 26, -fh*0.62); ctx.close_path(); fill_ink(ctx, hexc('#c99a3a'), 4)
        # cornice band
        ctx.move_to(-ww/2 - 12, yl + 14); ctx.line_to(ww/2 + 12, yr + 14); ctx.line_to(ww/2 + 12, yr - 4); ctx.line_to(-ww/2 - 12, yl - 4); ctx.close_path()
        fill_ink(ctx, mixc(MARBLE, (0.6, 0.55, 0.45), 0.25), 4)
        if sensors and i in (2, 5):
            on = 0.5 + 0.5*math.sin(t*6 + i)
            ctx.arc(ww/2 + 10, -fh*0.5, 12, 0, 6.3); ctx.set_source_rgb(0.2 + 0.8*on, 0.85, 0.3); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
        ctx.translate(0, -fh); ctx.rotate(-c)
    if scaff > 0:
        # wooden scaffold poles on top of an unfinished tower
        ctx.set_source_rgba(*hexc('#8a5a36'), scaff); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for sx in (-w/2 - 10, w/2 + 10):
            ctx.move_to(sx, 40); ctx.line_to(sx, -170); ctx.stroke()
        ctx.move_to(-w/2 - 10, -120); ctx.line_to(w/2 + 10, -120); ctx.stroke()
    ctx.restore()

def tower_top(x, gy, tilt, H):
    return x + math.sin(tilt)*H, gy - math.cos(tilt)*H

# ---------------------------------------------------------------- world
def lawn(ctx, gy):
    ctx.rectangle(-3000, gy, 9000, 3000)
    g = cairo.LinearGradient(0, gy, 0, gy + 900); g.add_color_stop_rgb(0, *hexc(GRASS)); g.add_color_stop_rgb(1, *hexc('#5f8f40'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgba(0.2, 0.35, 0.1, 0.25); ctx.set_line_width(4)
    for k in range(50):
        xx = (k*137) % 1600 - 250; yy = gy + 40 + (k*71 % 700)
        ctx.move_to(xx, yy); ctx.line_to(xx + 8, yy - 18); ctx.move_to(xx + 14, yy); ctx.line_to(xx + 18, yy - 14); ctx.stroke()

def soil(ctx, gy, depth=1400, sink=0.0, sx=0.0):
    """cross-section: clay / sand / grey mud with shells. sink dips the surface around sx."""
    def sy(xx): return gy + sink*math.exp(-((xx - sx)/320)**2)
    layers = [(0, '#9a6a44'), (0.22, '#d8b56e'), (0.45, '#8a8f8a'), (0.7, '#6d6f74')]
    for j, (f, col) in enumerate(layers):
        y0 = gy + f*depth
        ctx.move_to(-3000, y0 if j else sy(-3000))
        for xx in range(-3000, 6001, 40):
            ctx.line_to(xx, (y0 + 14*math.sin(xx*0.006 + j)) if j else sy(xx))
        ctx.line_to(6000, gy + depth + 2000); ctx.line_to(-3000, gy + depth + 2000); ctx.close_path()
        fill_ink(ctx, hexc(col), 4)
    rnd = random.Random(2)
    for k in range(40):
        xx = rnd.uniform(-200, 1300); yy = gy + depth*rnd.uniform(0.47, 0.95)
        ctx.save(); ctx.translate(xx, yy); ctx.scale(1, 0.6); ctx.arc(0, 0, 9, math.pi, 2*math.pi); ctx.restore()
        ctx.set_source_rgba(0.95, 0.93, 0.88, 0.8); ctx.fill()
    ctx.set_source_rgba(0.1, 0.1, 0.12, 0.18)
    for k in range(60):
        ctx.arc(rnd.uniform(-200, 1300), gy + depth*rnd.uniform(0.05, 0.4), 4, 0, 6.3); ctx.fill()
    # grass lip
    ctx.move_to(-3000, sy(-3000))
    for xx in range(-3000, 6001, 40): ctx.line_to(xx, sy(xx))
    ctx.set_source_rgb(*hexc(GRASS)); ctx.set_line_width(22); ctx.stroke()

def cathedral(ctx, x, gy, s=1.0):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    ctx.rectangle(-420, -300, 840, 300); fill_ink(ctx, MARBLE, 6)
    ctx.move_to(-440, -300); ctx.line_to(0, -470); ctx.line_to(440, -300); ctx.close_path(); fill_ink(ctx, mixc(MARBLE, (0.6, 0.55, 0.45), 0.2), 6)
    ctx.arc(250, -330, 120, math.pi, 2*math.pi); ctx.close_path(); fill_ink(ctx, hexc('#c98a5a'), 6)
    for row, yy in enumerate((-250, -150)):
        for k in range(9):
            ax = -360 + k*90
            ctx.move_to(ax - 22, yy + 70); ctx.line_to(ax - 22, yy + 22); ctx.arc(ax, yy + 22, 22, math.pi, 2*math.pi); ctx.line_to(ax + 22, yy + 70); ctx.close_path()
            fill_ink(ctx, hexc('#4a4560'), 3)
    rrect(ctx, -50, -110, 100, 110, 40); fill_ink(ctx, hexc('#6a4a32'), 4)
    ctx.restore()

def sun(ctx, x, y, r=90):
    ctx.arc(x, y, r, 0, 6.3); ctx.set_source_rgba(1, 0.95, 0.6, 0.95); ctx.fill()

def sky_day(ctx): sky(ctx, '#3e7fd2', '#b8d0ec', -900, 1400)
def sky_gold(ctx): sky(ctx, '#ffb86b', '#f6d9a8', -900, 1400)

def banana(ctx2, ex, ey, hh):
    ctx2.save(); ctx2.translate(ex, ey - hh*0.3); ctx2.rotate(-0.5)
    ctx2.move_to(-hh*0.1, 0); ctx2.curve_to(-hh*0.3, -hh*0.6, hh*0.1, -hh*1.2, hh*0.5, -hh*1.3)
    ctx2.curve_to(hh*0.1, -hh*1.0, hh*0.05, -hh*0.5, hh*0.15, 0); ctx2.close_path()
    fill_ink(ctx2, hexc('#f5d33b'), max(3, hh*0.06))
    ctx2.restore()

def level_tool(ctx2, ex, ey, hh):
    rrect(ctx2, ex - hh*0.9, ey - hh*0.12, hh*1.0, hh*0.24, 6); fill_ink(ctx2, hexc('#c94a3a'), 4)
    ctx2.arc(ex - hh*0.4, ey, hh*0.07, 0, 6.3); fill_ink(ctx2, hexc('#9fe07a'), 3)

def push_arrow(ctx, x, y, L, a=1.0, ang=math.pi/2):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang - math.pi/2)
    ctx.move_to(-16, -L); ctx.line_to(16, -L); ctx.line_to(16, -40); ctx.line_to(40, -40); ctx.line_to(0, 0); ctx.line_to(-40, -40); ctx.line_to(-16, -40); ctx.close_path()
    ctx.set_source_rgba(0.85, 0.25, 0.2, a); ctx.fill_preserve(); ctx.set_source_rgba(*INK, a); ctx.set_line_width(4); ctx.stroke()
    ctx.restore()

TOURIST = ['#41506b', '#7a4a6b', '#3d6b52', '#a65b3c', '#5c7fa3', '#c9665a']

# ---------------------------------------------------------------- shots
def s_hook(ctx, t, lt):
    gy = 1450
    cam = (1.05 + lt*0.035, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 120, 260, 1.2), cloud(ctx, 780, 180, 1.0)))
    def mid():
        lawn(ctx, gy)
        wob = 0.6*DEG*math.sin(lt*2.2)
        tower(ctx, 470, gy, 260, 8, 5.5*DEG + wob, 0.6*DEG, 112)
        # tourist "holding it up"
        person(ctx, 800, gy + 330, 480, TOURIST[3], 'cap', 'strain', arms=(-1.6, -2.3), look=-1, lean=-0.08)
    layer(ctx, cam, 1.0, mid)

def s_setting(ctx, t, lt):
    gy = 1350
    k = sstep(lt/5)
    cam = (lerp(1.25, 1.0, k), lerp(-150, 0, k), 80)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 100, 260, 1.2), sun(ctx, 860, 220)))
    def far():
        ctx.rectangle(-2000, gy - 220, 6000, 300); ctx.set_source_rgb(*hexc('#4f86a8')); ctx.fill()
        for j, sx in enumerate((-80, 260)):
            bx = sx + 40*math.sin(t*0.6 + j)
            ctx.move_to(bx - 90, gy - 230); ctx.line_to(bx + 90, gy - 230); ctx.line_to(bx + 60, gy - 190); ctx.line_to(bx - 60, gy - 190); ctx.close_path(); fill_ink(ctx, hexc('#7a4a2c'), 4)
            ctx.move_to(bx, gy - 230); ctx.line_to(bx, gy - 380); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
            ctx.move_to(bx + 4, gy - 370); ctx.line_to(bx + 80, gy - 260); ctx.line_to(bx + 4, gy - 250); ctx.close_path(); fill_ink(ctx, (0.97, 0.95, 0.9), 4)
    layer(ctx, cam, 0.45, far)
    def mid():
        lawn(ctx, gy)
        cathedral(ctx, 300, gy + 60, 0.75)
        # the planned tower, drawn as a ghost outline
        ctx.push_group(); tower(ctx, 860, gy + 60, 200, 8, 0, 0, 82); src = ctx.pop_group()
        ctx.set_source(src); ctx.paint_with_alpha(0.25 + 0.15*math.sin(t*3))
        person(ctx, 700, gy + 420, 400, '#7a2f3a', 'topm', 'smile', arms=(-0.2, -2.0), look=1)
    layer(ctx, cam, 1.0, mid)

def s_soil(ctx, t, lt):
    gy = 800
    k = sstep(lt/3.5)
    cam = (1.05 + lt*0.03, 0, lerp(-200, 120, k))
    layer(ctx, cam, 0.2, lambda: sky_day(ctx))
    def mid():
        soil(ctx, gy, 1500)
        def shovel(ctx2, ex, ey, hh):
            ctx2.move_to(ex, ey); ctx2.line_to(ex - 90, ey + 120); ctx2.set_source_rgb(*INK); ctx2.set_line_width(9); ctx2.stroke()
            ctx2.move_to(ex - 120, ey + 110); ctx2.line_to(ex - 60, ey + 150); ctx2.line_to(ex - 80, ey + 190); ctx2.line_to(ex - 140, ey + 160); ctx2.close_path(); fill_ink(ctx2, hexc('#9aa3ad'), 4)
        # shovel sinks into the mud as he steps on it
        person(ctx, 560, gy + 10 + 30*sstep((lt - 1.0)/1.2), 420, '#8a6a4a', 'cap', 'scared' if lt > 1.8 else 'neutral', arms=(0.2, -0.4), prop=shovel, look=-1)
        # wet bubbles in the mud layer
        for j in range(6):
            ph = (lt*0.6 + j/6) % 1
            ctx.arc(150 + j*160, gy + 1350 - ph*300, 10 + 6*ph, 0, 6.3); ctx.set_source_rgba(0.85, 0.9, 0.95, 0.6*(1 - ph)); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_foundation(ctx, t, lt):
    gy = 1050
    cam = (1.0 + lt*0.04, 0, 120)
    layer(ctx, cam, 0.2, lambda: sky_day(ctx))
    def mid():
        soil(ctx, gy, 1300)
        # shallow slab, with a measuring stick
        ctx.rectangle(300, gy, 480, 110); fill_ink(ctx, hexc('#b9b0a0'), 5)
        ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(3)
        for k in range(1, 6): ctx.move_to(300 + k*80, gy); ctx.line_to(300 + k*80, gy + 110); ctx.stroke()
        n = 1 + min(2, int(lt*1.0))
        tower(ctx, 540, gy, 420, n, 0, 0, 150)
        # stone block being lowered
        by = lerp(-200, gy - 1.45*150 - 150*(n - 1) - 120, clamp((lt % 1.0)*1.4))
        ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.move_to(540, -400); ctx.line_to(540, by); ctx.stroke()
        rrect(ctx, 470, by, 140, 100, 8); fill_ink(ctx, MARBLE, 5)
        # depth bracket
        ctx.set_source_rgb(0.85, 0.2, 0.15); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(830, gy); ctx.line_to(860, gy); ctx.line_to(860, gy + 110); ctx.line_to(830, gy + 110); ctx.stroke()
        person(ctx, 160, gy + 10, 360, '#8a6a4a', 'cap', 'smile', arms=(-0.2, -1.9), look=1)
    layer(ctx, cam, 1.0, mid)

def s_sink(ctx, t, lt):
    gy = 1250
    k = sstep((lt - 0.8)/2.2)
    tilt = 1.6*DEG*k
    cam = (1.0 + lt*0.04, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 200, 240, 1.1)))
    def mid():
        soil(ctx, gy, 1200, sink=40*k, sx=680)
        tower(ctx, 540, gy + 10*k, 380, 3, tilt, 0, 150, scaff=1.0)
        # plumb line from the top corner
        tx, ty = tower_top(540 + 190, gy, tilt, 1.45*150 + 2*150)
        ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.move_to(tx, ty); ctx.line_to(tx, gy - 20); ctx.stroke()
        ctx.move_to(tx - 16, gy - 20); ctx.line_to(tx + 16, gy - 20); ctx.line_to(tx, gy + 12); ctx.close_path(); fill_ink(ctx, hexc('#c99a3a'), 3)
        person(ctx, 950, gy + 380, 420, '#8a6a4a', 'cap', 'shock' if k > 0.4 else 'neutral', arms=(-0.2, -1.2), look=-1)
    layer(ctx, cam, 1.0, mid)

def s_war(ctx, t, lt):
    gy = 1350
    cam = (1.05 + lt*0.03, 0, 0)
    # years fly by: day/night cycling
    ph = (lt*0.9) % 1
    dark = 0.5 - 0.5*math.cos(ph*2*math.pi)
    def bg():
        sky_day(ctx)
        ctx.set_source_rgba(0.12, 0.13, 0.3, 0.65*dark); ctx.rectangle(-4000, -4000, 9000, 9000); ctx.fill()
        sun(ctx, lerp(-100, 1200, ph), 300 - 200*math.sin(ph*math.pi), 70)
    layer(ctx, cam, 0.2, bg)
    def mid():
        lawn(ctx, gy)
        tower(ctx, 560, gy + 60, 340, 3, 1.6*DEG, 0, 130, scaff=1.0)
        # vines creeping up the unfinished tower
        ctx.set_source_rgb(*hexc('#3f7a3a')); ctx.set_line_width(8)
        hv = 60 + lt*70
        ctx.move_to(420, gy + 60)
        for j in range(12): ctx.line_to(420 + 14*math.sin(j*1.2), gy + 60 - hv*j/11)
        ctx.stroke()
        # soldiers marching past with banners
        for j in range(3):
            x = 1200 - ((lt*230 + j*170) % 1500)
            def flag(ctx2, ex, ey, hh, j=j):
                ctx2.move_to(ex, ey + 20); ctx2.line_to(ex, ey - hh*2.2); ctx2.set_source_rgb(*INK); ctx2.set_line_width(7); ctx2.stroke()
                ctx2.move_to(ex, ey - hh*2.2); ctx2.line_to(ex + hh*0.9, ey - hh*1.95 + 8*math.sin(t*6 + j)); ctx2.line_to(ex, ey - hh*1.7); ctx2.close_path()
                fill_ink(ctx2, hexc('#c9362c' if j % 2 else '#2f5e7e'), 4)
            person(ctx, x, gy + 520, 320, '#5a5a66', 'cap', 'stern', run=lt*9 + j, lean=-0.05, look=-1, arms=(-0.4, -0.8), prop=flag)
        ctx.set_source_rgba(0.12, 0.13, 0.3, 0.45*dark); ctx.rectangle(-4000, -4000, 9000, 9000); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_cheat(ctx, t, lt):
    gy = 1500
    n = 3 + min(3, int(lt*0.9))
    cam = (1.0 + lt*0.03, 0, 60)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 760, 260, 1.0)))
    def mid():
        lawn(ctx, gy)
        tower(ctx, 470, gy, 330, n, 2.2*DEG, 2.5*DEG, 130, scaff=1.0)
        # red marker on the taller (low) side of the newest floor
        a = 0.5 + 0.5*math.sin(t*6)
        hx, hy = tower_top(470 + 165, gy, 2.2*DEG, 1.45*130 + (n - 1)*130)
        ctx.set_source_rgba(0.9, 0.2, 0.15, a); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(hx + 40, hy - 10); ctx.line_to(hx + 40, hy + 120); ctx.stroke()
        for yy in (hy - 10, hy + 120): ctx.move_to(hx + 25, yy); ctx.line_to(hx + 55, yy); ctx.stroke()
        person(ctx, 900, gy + 320, 440, '#8a6a4a', 'cap', 'smile', arms=(-0.3, -1.9), look=-1)
    layer(ctx, cam, 1.0, mid)

def s_banana(ctx, t, lt):
    gy = 1500
    cam = (1.0 + lt*0.035, 0, 40)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 120, 220, 1.1)))
    def mid():
        lawn(ctx, gy)
        tower(ctx, 400, gy, 260, 8, 4.5*DEG, 2.4*DEG, 110)
        person(ctx, 870, gy + 330, 520, TOURIST[1], 'bonnet', 'smile', arms=(-0.2, -2.6 + 0.1*math.sin(t*4)), prop=banana, look=-1)
    layer(ctx, cam, 1.0, mid)

def s_1990(ctx, t, lt):
    gy = 1350
    tc = char_t(8, "Italy") - T[8]
    cam = (1.05 + lt*0.035, 0, 60)
    layer(ctx, cam, 0.2, lambda: sky(ctx, '#7f9fbf', '#d3dde6', -900, 1400))
    def mid():
        lawn(ctx, gy)
        tower(ctx, 470, gy, 260, 8, 5.5*DEG, 0.8*DEG, 112)
        # fence halves slide shut in front of the tower
        g = sstep((lt - tc)/0.5)
        for side in (-1, 1):
            x0 = 540 + side*lerp(1100, 0, g)
            ctx.save(); ctx.translate(x0, gy + 330)
            for j in range(9):
                xx = side*(30 + j*60) - 9
                ctx.rectangle(xx, -280, 18, 280); fill_ink(ctx, hexc('#2c2a2e'), 3)
            ctx.rectangle(min(0, side*560), -230, 560, 22); fill_ink(ctx, hexc('#2c2a2e'), 3)
            ctx.rectangle(min(0, side*560), -90, 560, 22); fill_ink(ctx, hexc('#2c2a2e'), 3)
            ctx.restore()
        for j in range(4):
            person(ctx, 140 + j*270, gy + 520, 340, TOURIST[j], ['cap', 'bonnet', 'bowler', None][j], 'scared' if g > 0.5 else 'smile', look=0)
    layer(ctx, cam, 1.0, mid)

def s_lucky(ctx, t, lt):
    tu = T[10] - T[9]
    unl = lt > tu
    gy = 1500
    u = lt - tu
    tilt = 5.5*DEG + (0.9*DEG*abs(math.sin(u*2.4)) if unl else 0.15*DEG*math.sin(lt*3))
    cam = (1.08 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 760, 240, 1.0)))
    def mid():
        lawn(ctx, gy)
        tower(ctx, 470, gy, 260, 8, tilt, 0.8*DEG, 112)
        if unl:
            person(ctx, 790, gy + 300, 440, '#8a6a4a', 'cap', 'strain', arms=(-1.7, -2.2), look=-1, lean=-0.18)
        else:
            person(ctx, 870, gy + 300, 440, '#8a6a4a', 'cap', 'smile', look=-1)
    layer(ctx, cam, 1.0, mid)

def s_mattress(ctx, t, lt):
    k = clamp((lt - 1.0)/2.5)
    lean = 0.04 + 0.22*sstep(k)
    cam = (1.08 + lt*0.035, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#e8d7b4')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        ctx.set_source_rgba(*hexc('#c7b28a'), 0.6)
        for i in range(-10, 30): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()
        ctx.rectangle(-1000, 1500, 3000, 1200); fill_ink(ctx, hexc('#8a5a36'))
        # mattress with a dent under the leaning side
        dent = 25 + 90*sstep(k)
        top = 1300
        ctx.move_to(120, 1500); ctx.line_to(120, top + 20)
        for xx in range(120, 961, 20):
            ctx.line_to(xx, top + dent*math.exp(-((xx - 600)/110)**2) + 15*math.exp(-((xx - 470)/90)**2))
        ctx.line_to(960, 1500); ctx.close_path(); fill_ink(ctx, hexc('#9fc0e0'), 6)
        ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(5)
        for j in range(5): ctx.move_to(160 + j*170, top + 60); ctx.line_to(160 + j*170, 1480); ctx.stroke()
        person(ctx, 540, top + dent*0.85, 820, '#3d6b52', None, 'scared' if k > 0.5 else 'neutral', lean=lean, arms=(-0.9, 0.9))
    layer(ctx, cam, 1.0, mid)

def s_press(ctx, t, lt):
    gy = 1000
    k = sstep(lt/4)
    cam = (1.0 + lt*0.03, 0, 280)
    layer(ctx, cam, 0.2, lambda: sky_day(ctx))
    def mid():
        soil(ctx, gy, 1300, sink=30 + 50*k, sx=700)
        tower(ctx, 540, gy + 20, 300, 8, (3 + 2.5*k)*DEG, 0.8*DEG, 105)
        # pressure arrows: small on the high side, big on the low side
        push_arrow(ctx, 400, gy + 260, 90 + 20*math.sin(t*4), 0.9)
        push_arrow(ctx, 690, gy + 300, 170 + 90*k + 20*math.sin(t*4), 0.95)
        # mud squeezed out sideways
        for j in range(4):
            ph = (lt*0.8 + j/4) % 1
            ctx.arc(760 + ph*260, gy + 140 + j*30, 14*(1 - ph) + 4, 0, 6.3); ctx.set_source_rgba(*hexc('#6d6f74'), 0.9); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_saved(ctx, t, lt):
    gy = 900
    k = sstep(lt/4)
    cam = (1.05 + lt*0.03, 0, 120)
    layer(ctx, cam, 0.2, lambda: sky_gold(ctx))
    def mid():
        soil(ctx, gy, 1400)
        tower(ctx, 540, gy, 380, 3, 1.6*DEG, 0, 130, scaff=1.0)
        # mud grains packing tighter: dots spreading less, water squeezed up
        rnd = random.Random(6)
        spread = lerp(1.0, 0.55, k)
        for j in range(70):
            bx = rnd.uniform(200, 880); by = rnd.uniform(0, 1)
            yy = gy + 420 + 700*(by*spread + (1 - spread))
            ctx.arc(bx, yy, 13, 0, 6.3); fill_ink(ctx, hexc('#a3a59e'), 2.5)
        for j in range(6):
            ph = (lt*0.7 + j/6) % 1
            ctx.arc(250 + j*110, gy + 900 - ph*500, 9, 0, 6.3); ctx.set_source_rgba(0.6, 0.8, 1.0, 0.8*(1 - ph)); ctx.fill()
        # calendar pages flying off (years passing)
        for j in range(4):
            ph = (lt*0.5 + j/4) % 1
            ctx.save(); ctx.translate(860 + ph*300, 300 - ph*250); ctx.rotate(ph*3)
            rrect(ctx, -50, -60, 100, 120, 8); fill_ink(ctx, (0.98, 0.97, 0.94), 4)
            ctx.rectangle(-50, -60, 100, 26); ctx.set_source_rgb(0.8, 0.2, 0.15); ctx.fill()
            ctx.restore()
    layer(ctx, cam, 1.0, mid)

def s_dig(ctx, t, lt):
    gy = 1050
    k = sstep((lt - 0.8)/4.0)
    tilt = (5.5 - 0.5*k)*DEG
    cam = (1.0 + lt*0.03, 0, 200)
    layer(ctx, cam, 0.2, lambda: sky_day(ctx))
    def mid():
        soil(ctx, gy, 1300, sink=70, sx=700)
        # steel safety cables to the ground on the left
        tx, ty = tower_top(540, gy, tilt, 600)
        ctx.set_source_rgb(*hexc('#3a3a42')); ctx.set_line_width(7)
        ctx.move_to(tx - 100, ty); ctx.line_to(-80, gy); ctx.move_to(tx - 100, ty + 60); ctx.line_to(30, gy); ctx.stroke()
        tower(ctx, 540, gy + 20, 300, 8, tilt, 0.8*DEG, 105)
        # slanted drill tubes under the high (left) side pulling soil out
        for j in range(3):
            x0 = 130 + j*50; y0 = gy + 10
            x1 = 390 + j*30; y1 = gy + 180 + j*40
            ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.set_source_rgb(*INK); ctx.set_line_width(20); ctx.stroke()
            ctx.move_to(x0, y0); ctx.line_to(x1, y1); ctx.set_source_rgb(*hexc('#9aa3ad')); ctx.set_line_width(12); ctx.stroke()
            ph = (lt*0.9 + j/3) % 1
            ctx.arc(lerp(x1, x0, ph), lerp(y1, y0, ph), 10, 0, 6.3); fill_ink(ctx, hexc('#9a6a44'), 3)
        # bucket of soil filling up
        rrect(ctx, 60, gy - 90, 110, 90, 10); fill_ink(ctx, hexc('#5a5a66'), 4)
        ctx.arc(115, gy - 90, 55*min(1, 0.3 + lt*0.15), math.pi, 2*math.pi); ctx.close_path(); fill_ink(ctx, hexc('#9a6a44'), 3)
        def glasses_clip(ctx2, ex, ey, hh):
            rrect(ctx2, ex - 10, ey - hh*0.6, hh*0.55, hh*0.7, 6); fill_ink(ctx2, hexc('#f4f1ea'), 3)
        person(ctx, 930, gy + 600, 420, '#5b6b7a', 'glasses', 'smile' if k > 0.5 else 'neutral', arms=(-0.2, -1.4), prop=glasses_clip, look=-1)
    layer(ctx, cam, 1.0, mid)

def s_reopen(ctx, t, lt):
    gy = 1350
    tw = char_t(15, "Still") - T[15]
    tn = char_t(15, "Nobody") - T[15]
    cam = (1.05 + lt*0.03, 0, 40)
    layer(ctx, cam, 0.2, lambda: (sky_gold(ctx), cloud(ctx, 160, 240, 1.0, (1, 0.95, 0.88))))
    def mid():
        lawn(ctx, gy)
        tower(ctx, 470, gy, 260, 8, 4.0*DEG, 0.8*DEG, 112, sensors=True, t=t)
        if lt < tn:
            # crowd streams back in
            for j in range(5):
                x = 1300 - ((lt*200 + j*190) % 1200)
                person(ctx, x, gy + 420 + (j % 2)*60, 380, TOURIST[j], ['cap', 'bonnet', None, 'bowler', 'cap'][j], 'smile', run=lt*8 + j, look=-1)
            if lt > tw:
                person(ctx, 160, gy + 500, 440, '#5b6b7a', 'glasses', 'smile', arms=(-0.2, -2.5), look=1)
        else:
            # everyone does the pose
            for j in range(4):
                x = 680 + j*120
                person(ctx, x, gy + 380 + j*70, 360 + j*30, TOURIST[j], ['cap', 'bonnet', None, 'bowler'][j], 'strain', arms=(-1.3, -1.9), look=-1, lean=-0.06)
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_setting), (T[2]-0.1, s_soil), (T[3]-0.1, s_foundation), (T[4]-0.1, s_sink),
         (T[5]-0.1, s_war), (T[6]-0.1, s_cheat), (T[7]-0.1, s_banana), (T[8]-0.1, s_1990),
         (T[9]-0.1, s_lucky), (T[11]-0.1, s_mattress), (T[12]-0.1, s_press), (T[13]-0.1, s_saved),
         (T[14]-0.1, s_dig), (T[15]-0.1, s_reopen), (END, None)]

KICKS += [(T[4] - 0.1 + 0.9, 12), (char_t(8, "Italy") + 0.4, 16), (T[10] + 0.1, 10), (T[11] - 0.1 + 2.0, 9)]
RUMBLE = [(T[4] - 0.1 + 0.8, T[4] - 0.1 + 3.0, 4)]
