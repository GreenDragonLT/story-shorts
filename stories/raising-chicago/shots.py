# ---------------------------------------------------------------- story: The Raising of Chicago (1856-1860s)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)

FLASH_AT = [T[1] - 0.05]
KICKS = []
RUMBLE = []
MUD = '#6b4a2c'; MUD2 = '#4e3420'; LAKE = '#4f86a8'

def day_sky(ctx, y0=-600, y1=1400):
    sky(ctx, '#3e7fd2', '#b8d0ec', y0, y1)

def grey_sky(ctx, y0=-600, y1=1400):
    sky(ctx, '#6f7f95', '#c3cbd4', y0, y1)

def mud_ground(ctx, gy, t, wet=1.0):
    ctx.rectangle(-3000, gy, 9000, 3000)
    ctx.set_source_rgb(*hexc(MUD)); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgba(0.85, 0.75, 0.6, 0.35*wet); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(14):
        xx = (k*233) % 1500 - 200; yy = gy + 50 + (k*71 % 700)
        ctx.move_to(xx, yy); ctx.curve_to(xx + 40, yy - 8, xx + 80, yy + 8, xx + 120, yy); ctx.stroke()

def plank_walk(ctx, x0, x1, y):
    ctx.rectangle(x0, y, x1 - x0, 26); fill_ink(ctx, hexc('#a0703e'), 4)
    ctx.set_source_rgba(0, 0, 0, 0.3); ctx.set_line_width(3)
    for xx in range(int(x0) + 60, int(x1), 60): ctx.move_to(xx, y); ctx.line_to(xx, y + 26); ctx.stroke()

def jack(ctx, x, y_bot, y_top, s=1.0, turn=0.0):
    """screw jack standing on y_bot, cap touching y_top"""
    h = max(40*s, y_bot - y_top)
    rrect(ctx, x - 34*s, y_bot - 40*s, 68*s, 40*s, 6*s); fill_ink(ctx, hexc('#5a5a66'), 3)
    sh = h - 60*s
    ctx.rectangle(x - 13*s, y_top + 20*s, 26*s, sh); fill_ink(ctx, hexc('#9aa3ad'), 3)
    ctx.set_source_rgba(0, 0, 0, 0.45); ctx.set_line_width(2.5*s)
    ph = (turn*24*s) % (14*s)
    yy = y_top + 24*s + ph
    while yy < y_top + 20*s + sh - 2:
        ctx.move_to(x - 13*s, yy); ctx.line_to(x + 13*s, yy - 6*s); ctx.stroke(); yy += 14*s
    rrect(ctx, x - 30*s, y_top, 60*s, 22*s, 4*s); fill_ink(ctx, hexc('#5a5a66'), 3)
    # lever bar through the nut
    ny = y_top + 46*s
    a = math.sin(turn*2.0)
    ctx.move_to(x - 70*s*a, ny - 4*s); ctx.line_to(x + 70*s*a, ny + 4*s)
    ctx.set_source_rgb(*INK); ctx.set_line_width(8*s); ctx.stroke()
    ctx.move_to(x - 70*s*a, ny - 4*s); ctx.line_to(x + 70*s*a, ny + 4*s)
    ctx.set_source_rgb(*hexc('#7a4a2c')); ctx.set_line_width(4*s); ctx.stroke()

def block(ctx, x, gy, w, h, col, lift=0.0, seed=0, jacks=0, turn=0.0, lit=False, shop=False):
    """brick building raised `lift` px above street level gy, jackscrews in the gap"""
    if lift > 4:
        ctx.rectangle(x - 6, gy - lift, w + 12, lift + 6); ctx.set_source_rgb(*hexc('#2c2224')); ctx.fill()
        # timber cribbing at the sides
        for cx in (x + 8, x + w - 48):
            yy = gy
            while yy > gy - lift + 4:
                ctx.rectangle(cx, yy - 20, 40, 20); fill_ink(ctx, hexc('#8a6240'), 2.5); yy -= 20
        if jacks:
            for k in range(jacks):
                jx = x + 70 + k*(w - 140)/max(1, jacks - 1)
                jack(ctx, jx, gy, gy - lift, 0.7, turn + k)
    house(ctx, x, gy - lift, w, h, col, lit=lit, seed=seed)
    if shop:
        ctx.rectangle(x + 20, gy - lift - 170, w - 40, 130); fill_ink(ctx, hexc('#ffe2a1'), 4)
        for k in range(1, 4):
            ctx.move_to(x + 20 + k*(w - 40)/4, gy - lift - 170); ctx.line_to(x + 20 + k*(w - 40)/4, gy - lift - 40)
        ctx.set_source_rgb(*INK); ctx.set_line_width(3); ctx.stroke()
        # striped awning
        for k in range(8):
            ctx.move_to(x + 10 + k*(w - 20)/8, gy - lift - 200); ctx.line_to(x + 10 + (k + 1)*(w - 20)/8, gy - lift - 200)
            ctx.line_to(x + (k + 1)*(w - 20)/8 + 10, gy - lift - 160); ctx.line_to(x + 10 + k*(w - 20)/8, gy - lift - 160); ctx.close_path()
            fill_ink(ctx, hexc('#c9362c' if k % 2 == 0 else '#f4f1ea'), 3)

def hotel(ctx, x, gy, lift=0.0, turn=0.0, s=1.0, steps=0):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    block(ctx, -360, 0, 720, 1050, '#b0653f', lift, seed=4, jacks=6, turn=turn)
    # flag on top
    ctx.rectangle(-6, -lift - 1250, 12, 180); fill_ink(ctx, hexc('#5a5a66'), 3)
    ctx.move_to(6, -lift - 1250); ctx.line_to(120, -lift - 1220); ctx.line_to(6, -lift - 1190); ctx.close_path(); fill_ink(ctx, hexc('#3f7fd2'), 3)
    if steps:
        stairs(ctx, -200, 0, lift, 160)
    ctx.restore()

def stairs(ctx, x, gy, lift, w):
    if lift < 10: return
    n = max(1, int(lift/34))
    sh = lift/n
    for k in range(n):
        ctx.rectangle(x + k*0, gy - (k + 1)*sh, w, sh); fill_ink(ctx, hexc('#9b8f80'), 3)

def horse(ctx, x, gy, s=1.0, walk=0.0, face=1):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s*face, s)
    col = hexc('#7a4a2c')
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k, lx in enumerate((-110, -80, 80, 110)):
        a = 0.35*math.sin(walk + k*1.6)
        ctx.move_to(lx, -170); ctx.line_to(lx + 150*math.sin(a), -170 + 150*math.cos(a))
        ctx.set_source_rgb(*INK); ctx.set_line_width(26); ctx.stroke()
        ctx.move_to(lx, -170); ctx.line_to(lx + 150*math.sin(a), -170 + 150*math.cos(a))
        ctx.set_source_rgb(*col); ctx.set_line_width(16); ctx.stroke()
    ctx.save(); ctx.translate(0, -220); ctx.scale(1, 0.55); ctx.arc(0, 0, 160, 0, 6.3); ctx.restore(); fill_ink(ctx, col, 5)
    ctx.move_to(110, -260); ctx.line_to(170, -380); ctx.line_to(220, -360); ctx.line_to(170, -230); ctx.close_path(); fill_ink(ctx, col, 5)
    ctx.save(); ctx.translate(215, -370); ctx.rotate(0.5); ctx.scale(1, 0.55); ctx.arc(0, 0, 60, 0, 6.3); ctx.restore(); fill_ink(ctx, col, 5)
    ctx.arc(205, -395, 7, 0, 6.3); ctx.set_source_rgb(*INK); ctx.fill()
    ctx.move_to(165, -420); ctx.line_to(180, -455); ctx.line_to(190, -415); ctx.close_path(); fill_ink(ctx, col, 3)
    ctx.move_to(-160, -230); ctx.curve_to(-210, -200, -220, -140, -200, -100); ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke()
    ctx.restore()

def rain(ctx, t, a=0.6):
    ctx.set_source_rgba(0.85, 0.9, 1.0, a); ctx.set_line_width(4); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    rnd = random.Random(2)
    for k in range(90):
        x = rnd.random()*1600 - 300; sp = 1800 + rnd.random()*600
        y = ((t*sp + rnd.random()*2600) % 2600) - 500
        ctx.move_to(x, y); ctx.line_to(x - 12, y + 50); ctx.stroke()

def reeds(ctx, x, gy, n=5, t=0.0, s=1.0):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(n):
        xx = x + k*22*s; sw = 10*math.sin(t*1.5 + k)
        ctx.move_to(xx, gy); ctx.curve_to(xx, gy - 60*s, xx + sw, gy - 110*s, xx + sw*1.5, gy - (150 + k % 3*30)*s)
        ctx.set_source_rgb(*hexc('#4f6f3a')); ctx.set_line_width(7*s); ctx.stroke()
        ctx.save(); ctx.translate(xx + sw*1.5, gy - (150 + k % 3*30)*s); ctx.scale(1, 2.4); ctx.arc(0, 0, 8*s, 0, 6.3); ctx.restore()
        fill_ink(ctx, hexc('#6b4a2c'), 2)

def wood_house(ctx, x, gy, w, h, col='#b39270', lift=0.0):
    yb = gy - lift
    ctx.rectangle(x, yb - h, w, h); fill_ink(ctx, hexc(col), 5)
    ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(3)
    for yy in range(int(yb - h) + 24, int(yb), 24): ctx.move_to(x, yy); ctx.line_to(x + w, yy); ctx.stroke()
    ctx.move_to(x - 25, yb - h); ctx.line_to(x + w/2, yb - h - w*0.45); ctx.line_to(x + w + 25, yb - h); ctx.close_path(); fill_ink(ctx, hexc('#7d4a38'), 5)
    ctx.rectangle(x + w*0.15, yb - h*0.62, w*0.25, h*0.28); fill_ink(ctx, hexc('#3b4a63'), 3)
    ctx.rectangle(x + w*0.6, yb - h*0.62, w*0.25, h*0.28); fill_ink(ctx, hexc('#3b4a63'), 3)
    rrect(ctx, x + w*0.42, yb - h*0.4, w*0.18, h*0.4, 4); fill_ink(ctx, hexc('#4a3226'), 3)

def log_roller(ctx, x, y, r, rot):
    ctx.arc(x, y, r, 0, 6.3); fill_ink(ctx, hexc('#a0703e'), 4)
    ctx.set_source_rgb(*INK); ctx.set_line_width(3)
    ctx.move_to(x + r*0.7*math.cos(rot), y + r*0.7*math.sin(rot)); ctx.line_to(x - r*0.7*math.cos(rot), y - r*0.7*math.sin(rot)); ctx.stroke()

def pipe_section(ctx, x0, x1, y, r, flow=0.0, water=False):
    ctx.rectangle(x0, y - r, x1 - x0, 2*r); fill_ink(ctx, hexc('#a2846a'), 5)
    ctx.rectangle(x0, y - r*0.62, x1 - x0, r*1.24); ctx.set_source_rgb(*hexc('#3a2c24')); ctx.fill()
    if water:
        ctx.rectangle(x0, y, x1 - x0, r*0.62); ctx.set_source_rgb(*hexc('#4f86a8')); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.6); ctx.set_line_width(5)
        for k in range(12):
            xx = x0 + ((k*140 + flow*260) % (x1 - x0))
            ctx.move_to(xx, y + r*0.3); ctx.line_to(xx + 50, y + r*0.3); ctx.stroke()
    ctx.set_source_rgb(*INK); ctx.set_line_width(4)
    for xx in range(int(x0) + 160, int(x1), 220):
        ctx.rectangle(xx, y - r - 6, 22, 2*r + 12); fill_ink(ctx, hexc('#8a6e58'), 3)

def train_car(ctx, x, gy, w, t, cut=1.0):
    ctx.rectangle(x, gy - 560, w, 440); fill_ink(ctx, hexc('#5a2a2a'), 6)
    ctx.move_to(x - 20, gy - 560); ctx.curve_to(x + w*0.3, gy - 640, x + w*0.7, gy - 640, x + w + 20, gy - 560); ctx.close_path(); fill_ink(ctx, hexc('#3a2a2a'), 6)
    ctx.rectangle(x - 10, gy - 140, w + 20, 30); fill_ink(ctx, hexc('#3a3a42'), 4)
    for wx in (x + 120, x + 230, x + w - 230, x + w - 120):
        ctx.arc(wx, gy - 70, 50, 0, 6.3); fill_ink(ctx, hexc('#2a2a33'), 5)
        ctx.move_to(wx, gy - 70); ctx.line_to(wx + 45*math.cos(t*9), gy - 70 + 45*math.sin(t*9)); ctx.set_source_rgb(0.6, 0.6, 0.65); ctx.set_line_width(5); ctx.stroke()
    # cutaway interior with two bunks
    ix, iw = x + 60, w - 120
    ctx.rectangle(ix, gy - 520, iw, 360); fill_ink(ctx, hexc('#e8d7b4'), 4)
    ctx.set_source_rgba(*hexc('#c7b28a'), 0.7)
    for i in range(int(iw // 50)): ctx.rectangle(ix + i*50, gy - 520, 22, 360); ctx.fill()
    for by in (gy - 400, gy - 230):
        ctx.rectangle(ix + 10, by, iw - 20, 30); fill_ink(ctx, hexc('#7a4a2c'), 4)
        rrect(ctx, ix + 20, by - 26, iw - 40, 30, 12); fill_ink(ctx, hexc('#d8dfe8'), 3)

# ---------------------------------------------------------------- shots
def s_hook(ctx, t, lt):
    gy = 1500
    lift = 30 + 110*sstep(lt/5.5)
    cam = (0.88 + lt*0.03, 0, 140)
    layer(ctx, cam, 0.2, lambda: (day_sky(ctx), cloud(ctx, 100, 200, 1.2), cloud(ctx, 760, 120, 1.0)))
    def mid():
        street(ctx, gy)
        hotel(ctx, 540, gy, lift, turn=lt*3)
        # guest at a window, sipping tea, calm
        wy = gy - lift - 560
        ctx.rectangle(390, wy - 40, 150, 190); fill_ink(ctx, hexc('#ffe2a1'), 4)
        ctx.save(); ctx.rectangle(390, wy - 40, 150, 140); ctx.clip()
        person(ctx, 462, wy + 330, 300, '#41506b', 'bowler', 'smile', legs_hidden=1, arms=(0.2, -1.9),
               prop=lambda c, ex, ey, hh: (rrect(c, ex - 14, ey - 30, 30, 32, 6), fill_ink(c, (1, 1, 1), 3)))
        ctx.restore()
        ctx.rectangle(390, wy + 100, 150, 60); fill_ink(ctx, hexc('#d9cdb4'), 3)
        for i, x in enumerate((150, 930)):
            person(ctx, x, gy + 360, 380, '#5c7fa3' if i else '#7a4a6b', 'cap', 'strain', arms=(0.4 + 0.3*math.sin(lt*6 + i), -0.6), look=1 - 2*i)
    layer(ctx, cam, 1.0, mid)

def s_swamp(ctx, t, lt):
    gy = 1250
    k = sstep(lt/3)
    cam = (lerp(1.25, 1.05, k), 0, lerp(80, 0, k))
    layer(ctx, cam, 0.2, lambda: (day_sky(ctx), cloud(ctx, 150, 300, 1.2), cloud(ctx, 700, 200, 1.0)))
    def far():
        ctx.rectangle(-3000, gy - 160, 9000, 200)
        g = cairo.LinearGradient(0, gy - 160, 0, gy); g.add_color_stop_rgb(0, *hexc('#3f6f94')); g.add_color_stop_rgb(1, *hexc(LAKE))
        ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        ctx.set_source_rgba(1, 1, 1, 0.5); ctx.set_line_width(5)
        for j in range(10):
            xx = ((j*211 + t*25) % 1700) - 300; ctx.move_to(xx, gy - 100 + (j*29 % 70)); ctx.line_to(xx + 70, gy - 100 + (j*29 % 70)); ctx.stroke()
    layer(ctx, cam, 0.45, far)
    def mid():
        ctx.rectangle(-3000, gy, 9000, 3000); fill_ink(ctx, hexc('#6f7f4a'), 5)
        for j in range(9):
            ctx.save(); ctx.translate((j*157) % 1200 - 50, gy + 120 + (j*113 % 600)); ctx.scale(1, 0.3)
            ctx.arc(0, 0, 110, 0, 6.3); ctx.restore(); ctx.set_source_rgb(*hexc('#4f6f6a')); ctx.fill()
        wood_house(ctx, 80, gy + 60, 260, 240, '#b39270')
        wood_house(ctx, 640, gy + 40, 300, 280, '#a8876a')
        for x in (-20, 380, 560, 980): reeds(ctx, x, gy + 300 + (x % 7)*20, 5, t)
        person(ctx, 470, gy + 560, 400, '#3d6b52', 'cap', 'neutral', look=-1)
    layer(ctx, cam, 1.0, mid)

def s_mud(ctx, t, lt):
    gy = 1250
    cam = (1.06 + lt*0.02, 0, 100)
    layer(ctx, cam, 0.2, lambda: grey_sky(ctx))
    layer(ctx, cam, 0.45, lambda: [wood_house(ctx, -60 + i*300, gy, 240, 300, ['#b39270', '#9c8268', '#b8a080', '#a8876a'][i]) for i in range(4)])
    def mid():
        mud_ground(ctx, gy, t)
        plank_walk(ctx, -300, 1400, gy - 10)
        # wagon sunk to its axles
        wx = 430
        for xx in (wx - 150, wx + 150):
            ctx.arc(xx, gy + 330, 85, 0, 6.3); fill_ink(ctx, hexc('#8a6240'), 5)
            for k in range(6):
                a = k*math.pi/3; ctx.move_to(xx, gy + 330); ctx.line_to(xx + 80*math.cos(a), gy + 330 + 80*math.sin(a))
            ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ctx.rectangle(wx - 230, gy + 170, 460, 130); fill_ink(ctx, hexc('#a0703e'), 5)
        for k in range(3):
            rrect(ctx, wx - 200 + k*140, gy + 100, 110, 80, 8); fill_ink(ctx, hexc('#c9a06a'), 4)
        ctx.rectangle(wx - 320, gy + 330, 640, 300); ctx.set_source_rgb(*hexc(MUD)); ctx.fill()
        ctx.save(); ctx.translate(wx, gy + 330); ctx.scale(1, 0.14); ctx.arc(0, 0, 320, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc(MUD2), 4)
        ctx.move_to(wx + 230, gy + 230); ctx.line_to(wx + 330, gy + 250); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
        horse(ctx, wx + 360, gy + 400, 0.6, walk=lt*2.5, face=1)
        ctx.save(); ctx.translate(wx + 360, gy + 370); ctx.scale(1, 0.16); ctx.arc(0, 0, 150, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc(MUD2), 4)
        ctx.rectangle(wx + 210, gy + 370, 300, 120); ctx.set_source_rgb(*hexc(MUD)); ctx.fill()
        person(ctx, 250, gy + 560, 420, '#41506b', 'bowler', 'strain', arms=(0.5, -1.2), lean=-0.1, look=1)
        ctx.rectangle(100, gy + 460, 300, 300); ctx.set_source_rgb(*hexc(MUD)); ctx.fill()
        ctx.save(); ctx.translate(250, gy + 460); ctx.scale(1, 0.2); ctx.arc(0, 0, 120, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc(MUD2), 4)
        rain(ctx, t, 0.5)
    layer(ctx, cam, 1.0, mid)

def s_sick(ctx, t, lt):
    gy = 1300
    cam = (1.08 + lt*0.02, 0, 60)
    layer(ctx, cam, 0.2, lambda: grey_sky(ctx))
    def mid():
        for i in range(3): house(ctx, -120 + i*420, gy, 380, 640, ['#a8786a', '#9c8a72', '#b08a6a'][i], seed=i + 2)
        mud_ground(ctx, gy, t)
        for j, (px, py) in enumerate(((260, gy + 260), (760, gy + 360), (480, gy + 560))):
            ctx.save(); ctx.translate(px, py); ctx.scale(1, 0.3); ctx.arc(0, 0, 150, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#5b5a30'), 4)
            for w in range(2):
                ctx.set_source_rgba(0.62, 0.76, 0.23, 0.7); ctx.set_line_width(12); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
                ctx.move_to(px - 40 + w*80, py - 20)
                for k in range(1, 10): ctx.line_to(px - 40 + w*80 + 20*math.sin(k*0.9 + t*3 + j), py - 20 - k*30)
                ctx.stroke()
        # flies
        ctx.set_source_rgb(*INK)
        for k in range(10):
            ctx.arc(480 + 160*math.sin(t*3 + k), gy + 300 + 80*math.cos(t*4 + k*2), 6, 0, 6.3); ctx.fill()
        person(ctx, 830, gy + 470, 400, '#7a4a6b', 'bonnet', 'strain', look=-1, arms=(0.1, -0.4))
        person(ctx, 240, gy + 480, 400, '#41506b', 'cap', 'sniff', look=1)
    layer(ctx, cam, 1.0, mid)

def s_cholera(ctx, t, lt):
    gy = 1350
    cam = (1.05 + lt*0.025, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky(ctx, '#23264f', '#7a5f86', -600, 1500))
    def mid():
        for i in range(3): house(ctx, -60 + i*400, gy, 360, 700, ['#6a5a6a', '#5f5a66', '#6a5f5a'][i], lit=(i == 1), seed=i + 7)
        street(ctx, gy, '#4f4a52')
        # lamplighter-like quiet figure with lantern, head bowed
        def lantern(c, ex, ey, hh):
            c.move_to(ex, ey); c.line_to(ex, ey + 30); c.set_source_rgb(*INK); c.set_line_width(4); c.stroke()
            rrect(c, ex - 22, ey + 30, 44, 56, 8); fill_ink(c, hexc('#ffd27a'), 3)
            g = cairo.RadialGradient(ex, ey + 58, 10, ex, ey + 58, 200); g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.35); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
            c.set_source(g); c.arc(ex, ey + 58, 200, 0, 6.3); c.fill()
        person(ctx, 540, gy + 420, 440, '#3a3a48', 'bowler', 'bored', arms=(-0.1, -0.2), prop=lantern)
        ctx.set_source_rgba(1, 1, 1, 0.9)
        for k in range(30): ctx.arc((k*131) % 1080, (k*89) % 600, 2.5, 0, 6.3); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_plan(ctx, t, lt):
    # cross-section: pipe laid on old ground, soil buried over it, building raised to new level
    gy_old = 1350; rise = 230
    tl = T[5]
    u_pipe = sstep((lt - (char_t(5, "Lay") - tl))/0.8)
    u_soil = sstep((lt - (char_t(5, "bury") - tl))/0.9)
    u_lift = sstep((lt - (char_t(5, "raise") - tl))/1.2)
    cam = (1.02 + lt*0.02, 0, 120)
    layer(ctx, cam, 0.2, lambda: (day_sky(ctx), cloud(ctx, 120, 300, 1.0)))
    def mid():
        ctx.rectangle(-3000, gy_old, 9000, 3000)
        g = cairo.LinearGradient(0, gy_old, 0, gy_old + 700); g.add_color_stop_rgb(0, *hexc('#8a6a4a')); g.add_color_stop_rgb(1, *hexc('#5a4430'))
        ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        block(ctx, 560, gy_old, 420, 640, '#b0653f', rise*u_lift, seed=3, jacks=3, turn=lt*3)
        if u_pipe > 0:
            pe = lerp(-300, 560, u_pipe)
            pipe_section(ctx, -300, pe, gy_old - 80, 80)
            ctx.save(); ctx.translate(pe, gy_old - 80); ctx.scale(0.35, 1); ctx.arc(0, 0, 80, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#a2846a'), 5)
            ctx.save(); ctx.translate(pe, gy_old - 80); ctx.scale(0.35, 1); ctx.arc(0, 0, 52, 0, 6.3); ctx.restore(); ctx.set_source_rgb(*hexc('#2a201a')); ctx.fill()
        if u_soil > 0:
            ctx.rectangle(-300, gy_old - rise*u_soil, 860, rise*u_soil + 2)
            ctx.set_source_rgb(*hexc('#a9865e')); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
            ctx.set_source_rgba(0, 0, 0, 0.15)
            for k in range(20): ctx.arc(-250 + (k*97) % 800, gy_old - rise*u_soil*((k*37 % 100)/100), 6, 0, 6.3); ctx.fill()
        # Chesbrough in top hat, standing on whichever ground is under him
        gy_p = gy_old - rise*u_soil
        person(ctx, 240, gy_p, 470, '#2c2a40', 'topm', 'smile', arms=(-0.2, -2.0), look=1)
    layer(ctx, cam, 1.0, mid)

def s_jacks(ctx, t, lt):
    gy = 1500
    lift = 300 + 60*lt/4
    cam = (1.0 + lt*0.025, 0, 60)
    layer(ctx, cam, 0.2, lambda: day_sky(ctx))
    def mid():
        ctx.rectangle(-3000, gy, 9000, 3000); fill_ink(ctx, hexc('#8a6a4a'), 5)
        ctx.rectangle(-3000, gy - lift, 9000, lift + 2); ctx.set_source_rgb(*hexc('#2c2224')); ctx.fill()
        ctx.rectangle(-3000, -2000, 9000, gy - lift + 2000); fill_ink(ctx, hexc('#a65b3c'), 6)
        ctx.set_source_rgba(0, 0, 0, 0.15); ctx.set_line_width(3)
        for yy in range(int(gy - lift) - 1400, int(gy - lift), 40):
            ctx.move_to(-300, yy); ctx.line_to(1400, yy); ctx.stroke()
        ctx.rectangle(-3000, gy - lift - 50, 9000, 50); fill_ink(ctx, hexc('#7a5236'), 5)
        for k in range(4):
            jack(ctx, 140 + k*270, gy, gy - lift, 1.5, lt*3 + k*0.7)
        # two crouching workers turning the bars, inside the gap
        for i, x in enumerate((270, 810)):
            person(ctx, x, gy, 250, ['#5c7fa3', '#3d6b52'][i], 'cap', 'strain',
                   arms=(0.9 + 0.3*math.sin(lt*6 + i*1.5), -1.4 + 0.3*math.sin(lt*6 + i*1.5)), look=(1 if i == 0 else -1))
    layer(ctx, cam, 1.0, mid)

def s_lake(ctx, t, lt):
    gy = 1300
    lift = 120*sstep(lt/5)
    cam = (0.95 + lt*0.02, 0, 120)
    layer(ctx, cam, 0.2, lambda: (day_sky(ctx), cloud(ctx, 200, 250, 1.0), cloud(ctx, 800, 140, 0.8)))
    def mid():
        street(ctx, gy)
        cols = ['#b0653f', '#c9a06a', '#9c5a48', '#b88a5a', '#a8786a']
        for i in range(5):
            block(ctx, -330 + i*350, gy, 340, 820 + (i % 2)*120, cols[i], lift, seed=10 + i, jacks=2, turn=lt*3 + i)
        rnd = random.Random(8)
        for k in range(8):
            x = -60 + k*160
            person(ctx, x, gy + 330 + (k % 2)*50, 300, rnd.choice(['#5c7fa3', '#3d6b52', '#7a4a6b', '#41506b']), 'cap', 'strain',
                   arms=(0.6 + 0.4*math.sin(lt*6 + k), -1.0), lean=0.05)
    layer(ctx, cam, 1.0, mid)

def s_shops(ctx, t, lt):
    gy = 1400; lift = 150
    cam = (1.08 + lt*0.03, 0, 120)
    layer(ctx, cam, 0.2, lambda: day_sky(ctx))
    def mid():
        street(ctx, gy)
        block(ctx, 300, gy, 780, 760, '#b0653f', lift, seed=12, jacks=4, turn=lt*3, shop=True)
        # wooden ramp up to the raised shop floor
        ctx.move_to(20, gy); ctx.line_to(300, gy - lift); ctx.line_to(380, gy - lift); ctx.line_to(380, gy - lift + 24); ctx.line_to(60, gy + 24); ctx.close_path()
        fill_ink(ctx, hexc('#a0703e'), 4)
        # shoppers: one strolling up the ramp, two inside window
        u = (lt*0.18) % 1
        x = lerp(150, 330, u); y = gy - lift*clamp((x - 20)/280)
        def parcel(c, ex, ey, hh): rrect(c, ex - 22, ey - 5, 44, 40, 5); fill_ink(c, hexc('#d9b77a'), 3)
        person(ctx, x, y, 330, '#7a4a6b', 'bonnet', 'smile', run=lt*5, prop=parcel)
        person(ctx, 590, gy - lift - 40, 300, '#41506b', 'bowler', 'smile', legs_hidden=1, look=1)
        person(ctx, 820, gy - lift - 40, 300, '#c9665a', 'bonnet', 'smile', legs_hidden=1, look=-1)
        person(ctx, 700, gy + 380, 360, '#3d6b52', 'cap', 'strain', arms=(0.6 + 0.4*math.sin(lt*6), -1.0), look=-1)
    layer(ctx, cam, 1.0, mid)

def s_lucky(ctx, t, lt):
    gy = 1650
    cam = (1.15 + lt*0.04, 0, 0)
    layer(ctx, cam, 0.2, lambda: day_sky(ctx))
    def mid():
        house(ctx, -100, gy, 1280, 1840, '#b0653f', seed=21)
        street(ctx, gy)
        def glass(c, ex, ey, hh):
            c.move_to(ex, ey); c.line_to(ex + 50, ey - 10); c.set_source_rgb(*INK); c.set_line_width(8); c.stroke()
            c.arc(ex + 95, ey - 20, 50, 0, 6.3); fill_ink(c, hexc('#cfe6f5'), 6)
        person(ctx, 480, gy + 120, 700, '#2c2a40', 'topm', 'smile', arms=(-0.2, -1.35), prop=glass, look=1)
    layer(ctx, cam, 1.0, mid)

def s_steps(ctx, t, lt):
    gy = 1500
    n = 3 + int(lt/0.7)
    lift = n*38
    cam = (1.0 + lt*0.03, 0, 60)
    layer(ctx, cam, 0.2, lambda: day_sky(ctx))
    def mid():
        street(ctx, gy)
        block(ctx, 240, gy, 900, 1000, '#b0653f', lift, seed=4, jacks=0)
        rrect(ctx, 380, gy - lift - 230, 130, 220, 8); fill_ink(ctx, hexc('#4a3226'), 4)
        for k in range(n):
            w = 140 + 46*(n - k)
            ctx.rectangle(445 - w/2 - 0, gy - (k + 1)*38, w, 38); fill_ink(ctx, hexc('#9b8f80'), 3)
        # guest with a suitcase, climbing, stuck a few steps up
        c = min(n - 1, 3)
        def case(cc, ex, ey, hh): rrect(cc, ex - 30, ey, 60, 46, 6); fill_ink(cc, hexc('#7a4a2c'), 3)
        person(ctx, 140, gy + 0 - 0, 420, '#41506b', 'bowler', 'strain' if n > 5 else 'neutral', arms=(0.2, -0.3), prop=case, look=1)
    layer(ctx, cam, 1.0, mid)

def modern_car(ctx, x, gy, tilt=0.0, s=1.0):
    ctx.save(); ctx.translate(x - 300*s, gy); ctx.rotate(-tilt); ctx.translate(300*s, 0); ctx.scale(s, s)
    col = hexc('#3f8f8a')
    rrect(ctx, -300, -150, 600, 110, 30); fill_ink(ctx, col, 6)
    ctx.move_to(-170, -150); ctx.line_to(-110, -260); ctx.line_to(130, -260); ctx.line_to(190, -150); ctx.close_path(); fill_ink(ctx, col, 6)
    ctx.move_to(-140, -150); ctx.line_to(-95, -242); ctx.line_to(0, -242); ctx.line_to(0, -150); ctx.close_path(); fill_ink(ctx, hexc('#bcd8ea'), 4)
    ctx.move_to(20, -150); ctx.line_to(20, -242); ctx.line_to(115, -242); ctx.line_to(160, -150); ctx.close_path(); fill_ink(ctx, hexc('#bcd8ea'), 4)
    for wx in (-180, 180):
        ctx.arc(wx, -40, 60, 0, 6.3); fill_ink(ctx, hexc('#2a2a33'), 6)
        ctx.arc(wx, -40, 26, 0, 6.3); fill_ink(ctx, hexc('#c8ccd2'), 4)
    ctx.restore()

def s_tire(ctx, t, lt):
    gy = 1400
    u = sstep((lt - 1.0)/1.5)
    tilt = 0.12*u
    cam = (1.1 + lt*0.03, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#d9d2c4')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        ctx.set_source_rgba(*hexc('#c2b8a6'), 0.6)
        for i in range(-10, 30): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()
        ctx.rectangle(-2000, gy, 5000, 2000); fill_ink(ctx, hexc('#8d8478'), 5)
        modern_car(ctx, 540, gy, tilt)
        # jack under the right corner
        jy = gy - 20 - 600*math.sin(tilt)
        jack(ctx, 800, gy, jy, 0.8, lt*4*(1 if lt < 2.5 else 0))
        person(ctx, 870, gy + 260, 380, '#c9665a', 'cap', 'strain', arms=(0.4 + 0.4*math.sin(lt*6), -1.2), look=-1)
    layer(ctx, cam, 1.0, mid)

def s_thousand(ctx, t, lt):
    gy = 1450
    lift = 40 + 150*sstep(lt/4.5)
    cam = (0.98 + lt*0.03, 0, 100)
    layer(ctx, cam, 0.2, lambda: (day_sky(ctx), cloud(ctx, 160, 260, 1.0)))
    def mid():
        street(ctx, gy)
        block(ctx, 90, gy, 900, 1000, '#c9a06a', lift, seed=30, jacks=9, turn=lt*3)
        # a full glass of water on a window sill, not spilling
        wy = gy - lift - 620
        rrect(ctx, 500, wy, 60, 80, 6); fill_ink(ctx, hexc('#cfe6f5'), 3)
        ctx.rectangle(503, wy + 8, 54, 70); ctx.set_source_rgba(*hexc('#4f86a8'), 0.7); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_rollers(ctx, t, lt):
    gy = 1350
    cam = (1.0 + lt*0.03, 0, 100)
    hx = lerp(70, 250, lt/5)
    layer(ctx, cam, 0.2, lambda: (day_sky(ctx), cloud(ctx, 200, 200, 1.0)))
    layer(ctx, cam, 0.45, lambda: [house(ctx, -200 + i*380, gy - 250, 360, 600, ['#a8786a', '#9c8a72', '#b08a6a', '#a07060'][i], seed=40 + i) for i in range(4)])
    def mid():
        street(ctx, gy - 250, '#8d8478')
        # rails of the horse streetcar
        ctx.set_source_rgb(*hexc('#5a5a66'))
        for yy in (gy + 460, gy + 510): ctx.rectangle(-2000, yy, 5000, 10); ctx.fill()
        # house crossing on rollers
        for k in range(4):
            log_roller(ctx, hx + 20 + k*90, gy + 20, 28, -hx/28)
        ctx.rectangle(hx - 20, gy - 18, 340, 18); fill_ink(ctx, hexc('#8a6240'), 4)
        wood_house(ctx, hx, gy - 18, 300, 300, '#b39270')
        horse(ctx, hx + 520, gy + 60, 0.7, walk=lt*5)
        ctx.move_to(hx + 320, gy - 80); ctx.line_to(hx + 440, gy - 120); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        # waiting streetcar in front, bored passenger
        sx = 370
        rrect(ctx, sx - 260, gy + 180, 520, 280, 20); fill_ink(ctx, hexc('#c9a03a'), 6)
        ctx.rectangle(sx - 270, gy + 160, 540, 40); fill_ink(ctx, hexc('#7d2f2a'), 5)
        for k in range(3):
            ctx.rectangle(sx - 230 + k*160, gy + 220, 120, 110); fill_ink(ctx, hexc('#ffe2a1'), 4)
        ctx.save(); ctx.rectangle(sx - 230 + 160, gy + 220, 120, 110); ctx.clip()
        person(ctx, sx - 10, gy + 490, 300, '#41506b', 'bowler', 'bored', look=1)
        ctx.restore()
        ctx.rectangle(sx - 230 + 160, gy + 220, 120, 110); ctx.set_source_rgb(*INK); ctx.set_line_width(4); ctx.stroke()
        for wx in (sx - 160, sx + 160):
            ctx.arc(wx, gy + 475, 40, 0, 6.3); fill_ink(ctx, hexc('#2a2a33'), 5)
    layer(ctx, cam, 1.0, mid)

def s_sewer(ctx, t, lt):
    gy = 1000
    cam = (1.02 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: (day_sky(ctx, -600, 1000), cloud(ctx, 200, 260, 1.0)))
    def mid():
        for i in range(3): house(ctx, -60 + i*400, gy, 360, 620, ['#b0653f', '#c9a06a', '#9c5a48'][i], seed=50 + i)
        street(ctx, gy)
        ctx.rectangle(-3000, gy + 140, 9000, 3000)
        g = cairo.LinearGradient(0, gy + 140, 0, gy + 1200); g.add_color_stop_rgb(0, *hexc('#a9865e')); g.add_color_stop_rgb(1, *hexc('#6a5038'))
        ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        pipe_section(ctx, -300, 1400, gy + 420, 110, flow=lt, water=True)
        person(ctx, 280, gy, 330, '#7a4a6b', 'bonnet', 'smile', run=lt*5, look=1)
        person(ctx, 760, gy, 330, '#41506b', 'bowler', 'smile', look=-1)
    layer(ctx, cam, 1.0, mid)

def s_pullman(ctx, t, lt):
    gy = 1400
    cam = (1.0 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#23264f', '#7a5f86', -600, 1500)))
    def far():
        ctx.set_source_rgba(1, 1, 1, 0.9)
        for k in range(30): ctx.arc((k*131) % 1200 - 60, (k*89) % 700, 2.5, 0, 6.3); ctx.fill()
        ctx.arc(820, 400, 70, 0, 6.3); ctx.set_source_rgb(*hexc('#f4f1ea')); ctx.fill()
        ctx.move_to(-1500, gy - 100)
        for i in range(40): ctx.line_to(-1500 + i*120 - (lt*60 % 120), gy - 220 - 140*abs(math.sin((i + int(lt*60/120))*0.6)))
        ctx.line_to(3500, gy); ctx.line_to(-1500, gy); ctx.close_path(); fill_ink(ctx, hexc('#3a3d5a'), 4)
    layer(ctx, cam, 0.45, far)
    def mid():
        ctx.rectangle(-3000, gy, 9000, 3000); fill_ink(ctx, hexc('#4a4a5a'), 5)
        ctx.set_source_rgb(*hexc('#7a5a40'))
        for i in range(30): ctx.rectangle(-300 + i*80 - (lt*900 % 80), gy + 20, 40, 30); ctx.fill()
        ctx.rectangle(-3000, gy + 10, 9000, 12); ctx.set_source_rgb(*hexc('#9aa3ad')); ctx.fill()
        bob = 4*math.sin(t*18)
        ctx.save(); ctx.translate(0, bob)
        train_car(ctx, 90, gy + 20, 900, t)
        # sleepers in the bunks
        for k, (x, by) in enumerate(((560, gy - 425), (880, gy - 255))):
            ctx.save(); ctx.translate(x, by); ctx.rotate(-math.pi/2)
            person(ctx, 0, 0, 300, '#d8dfe8', None, 'bored', legs_hidden=1, arms=(0.35, -0.35))
            ctx.restore()
            rrect(ctx, x - 200, by - 40, 230, 70, 18); fill_ink(ctx, hexc('#7f9fc0'), 3)
        ctx.restore()
        # Zzz bubbles (shapes only)
        for k in range(3):
            ph = (lt*0.6 + k/3) % 1
            ctx.arc(250 + ph*60, gy - 470 - ph*200, 10 + ph*16, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.8*(1 - ph)); ctx.fill()
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_swamp), (T[2]-0.1, s_mud), (T[3]-0.1, s_sick), (T[4]-0.1, s_cholera),
         (T[5]-0.1, s_plan), (T[6]-0.1, s_jacks), (T[7]-0.1, s_lake), (T[8]-0.1, s_shops),
         (T[9]-0.1, s_lucky), (T[10]-0.1, s_steps), (T[11]-0.1, s_tire), (T[12]-0.1, s_thousand),
         (T[13]-0.1, s_rollers), (T[14]-0.1, s_sewer), (T[15]-0.1, s_pullman), (END, None)]

KICKS += [(T[2] - 0.1 + 0.3, 8), (T[6] + 0.4, 10), (T[7] + 0.3, 12), (T[11] - 0.1 + 1.6, 10)]
RUMBLE = [(T[7] - 0.1, T[8] - 0.2, 3)]
