# ---------------------------------------------------------------- story: The Walkie Scorchie (London, 2013)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)

FLASH_AT = [T[1] - 0.05]
KICKS = []
RUMBLE = []
GLASS = hexc('#7fb0d8'); BEAM = (1.0, 0.92, 0.55)

def sky_day(ctx, y0=-700, y1=1400): sky(ctx, '#3e7fd2', '#b8d0ec', y0, y1)
def sky_gold(ctx, y0=-700, y1=1400): sky(ctx, '#ffb86b', '#f6d9a8', y0, y1)

def sun(ctx, x, y, r=90, t=0.0):
    ctx.set_source_rgba(1, 0.85, 0.4, 0.35)
    ctx.arc(x, y, r*1.6 + 8*math.sin(t*3), 0, 6.3); ctx.fill()
    ctx.arc(x, y, r, 0, 6.3); fill_ink(ctx, hexc('#ffd24a'), 5)

def tower(ctx, cx, gy, h, s=1.0, glare=0.0, fins=0.0, screen=0.0, t=0.0):
    """wider at the top than the bottom, curved glass face"""
    bw, tw = 170*s, 300*s
    ctx.move_to(cx - bw, gy); ctx.curve_to(cx - bw - 10*s, gy - h*0.5, cx - tw, gy - h*0.8, cx - tw + 10*s, gy - h)
    ctx.curve_to(cx - tw*0.3, gy - h - 30*s, cx + tw*0.3, gy - h - 30*s, cx + tw - 10*s, gy - h)
    ctx.curve_to(cx + tw, gy - h*0.8, cx + bw + 10*s, gy - h*0.5, cx + bw, gy); ctx.close_path()
    g = cairo.LinearGradient(cx - tw, 0, cx + tw, 0)
    g.add_color_stop_rgb(0, *mixc(GLASS, (0.1, 0.1, 0.3), 0.35)); g.add_color_stop_rgb(0.5, *mixc(GLASS, (1, 1, 1), 0.25)); g.add_color_stop_rgb(1, *mixc(GLASS, (0.1, 0.1, 0.3), 0.3))
    ctx.set_source(g); ctx.fill_preserve()
    path = ctx.copy_path()
    ctx.save(); ctx.clip_preserve()
    # floor lines (curved like a bowl)
    ctx.set_source_rgba(0.15, 0.2, 0.35, 0.45); ctx.set_line_width(max(1.5, 3*s))
    for k in range(1, 37):
        y = gy - h*k/37
        ctx.move_to(cx - tw*1.2, y); ctx.curve_to(cx - tw*0.4, y + 18*s, cx + tw*0.4, y + 18*s, cx + tw*1.2, y); ctx.stroke()
    for k in range(-6, 7):
        ctx.move_to(cx + k*bw/6, gy); ctx.line_to(cx + k*tw/6, gy - h); ctx.stroke()
    if glare > 0:
        ctx.set_source_rgba(1, 0.97, 0.75, 0.85*glare)
        ctx.move_to(cx - tw*0.2, gy - h*0.95); ctx.curve_to(cx + tw*0.1, gy - h*0.7, cx + tw*0.05, gy - h*0.5, cx - tw*0.1, gy - h*0.35)
        ctx.line_to(cx + tw*0.15, gy - h*0.35); ctx.curve_to(cx + tw*0.3, gy - h*0.5, cx + tw*0.35, gy - h*0.7, cx + tw*0.15, gy - h*0.95); ctx.close_path(); ctx.fill()
    if fins > 0:
        ctx.set_source_rgba(0.85, 0.86, 0.88, fins); ctx.set_line_width(max(3, 9*s))
        for k in range(4, 34, 2):
            y = gy - h*k/37
            ctx.move_to(cx - tw*1.2, y); ctx.curve_to(cx - tw*0.4, y + 18*s, cx + tw*0.4, y + 18*s, cx + tw*1.2, y); ctx.stroke()
    if screen > 0:
        ctx.rectangle(cx - tw*1.2, gy - h*(0.15 + 0.8*screen), tw*2.4, h*0.8*screen)
        ctx.set_source_rgba(0.25, 0.27, 0.3, 0.8); ctx.fill()
        ctx.set_source_rgba(0.1, 0.1, 0.12, 0.6); ctx.set_line_width(3)
        for k in range(-12, 13):
            ctx.move_to(cx + k*tw/10, gy - h*0.15); ctx.line_to(cx + k*tw/10, gy - h*(0.15 + 0.8*screen)); ctx.stroke()
    ctx.restore()
    ctx.new_path(); ctx.append_path(path); ctx.set_source_rgb(*INK); ctx.set_line_width(max(3, 6*s)); ctx.stroke()
    # sky garden crown
    ctx.move_to(cx - tw + 10*s, gy - h); ctx.curve_to(cx - tw*0.3, gy - h - 30*s, cx + tw*0.3, gy - h - 30*s, cx + tw - 10*s, gy - h)
    ctx.line_to(cx + tw - 30*s, gy - h - 40*s); ctx.curve_to(cx + tw*0.3, gy - h - 60*s, cx - tw*0.3, gy - h - 60*s, cx - tw + 30*s, gy - h - 40*s)
    ctx.close_path(); fill_ink(ctx, hexc('#cfe3d0'), max(3, 5*s))

def beam(ctx, x0, x1, ytop, ybot, fx, fy, a=1.0):
    """light from a wide band on the facade converging to one spot"""
    if a <= 0: return
    g = cairo.LinearGradient(0, ytop, 0, fy)
    g.add_color_stop_rgba(0, *BEAM, 0.15*a); g.add_color_stop_rgba(1, *BEAM, 0.6*a)
    ctx.move_to(x0, ytop); ctx.line_to(x1, ybot); ctx.line_to(fx + 8, fy); ctx.line_to(fx - 8, fy); ctx.close_path()
    ctx.set_source(g); ctx.fill()
    hot_spot(ctx, fx, fy, a)

def hot_spot(ctx, x, y, a=1.0, r=110):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, 1, 1, 0.9, 0.95*a); g.add_color_stop_rgba(0.4, 1, 0.8, 0.3, 0.6*a); g.add_color_stop_rgba(1, 1, 0.5, 0.1, 0)
    ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.4); ctx.translate(-x, -y)
    ctx.arc(x, y, r, 0, 6.3); ctx.set_source(g); ctx.fill(); ctx.restore()

def heat(ctx, x, y, t, a=1.0, w=200, n=4):
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(n):
        xx = x - w/2 + k*w/(n - 1)
        ctx.move_to(xx, y)
        for j in range(1, 10): ctx.line_to(xx + 14*math.sin(j*0.9 + t*6 + k), y - j*22)
        ctx.set_source_rgba(1, 0.6, 0.2, 0.55*a); ctx.set_line_width(6); ctx.stroke()

def smoke(ctx, x, y, t, a=1.0):
    for k in range(5):
        ph = (t*0.7 + k/5) % 1
        ctx.arc(x + 30*math.sin(ph*5 + k), y - ph*260, 18 + ph*40, 0, 6.3)
        ctx.set_source_rgba(0.4, 0.4, 0.42, 0.55*a*(1 - ph)); ctx.fill()

def city(ctx, gy):
    cols = ['#c98a5a', '#d9cdb4', '#b7553f', '#e3cf9e', '#9aa3ad']
    for i in range(10):
        w = 140 + (i*41 % 70); h = 300 + (i*83 % 360)
        x = -700 + i*230
        ctx.rectangle(x, gy - h, w, h); fill_ink(ctx, hexc(cols[i % 5]), 4)
        for r in range(int(h//110)):
            for c in range(2):
                ctx.rectangle(x + 22 + c*(w - 70), gy - h + 30 + r*100, 26, 50); fill_ink(ctx, hexc('#3b4a63'), 2.5)

def jag(ctx, x, gy, s=1.0, melt=0.0, t=0.0):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    col = hexc('#1f3d5c')
    ctx.move_to(-320, -50); ctx.curve_to(-320, -120, -250, -140, -180, -140); ctx.line_to(-110, -220)
    ctx.curve_to(0, -240, 90, -235, 150, -150); ctx.line_to(290, -135); ctx.curve_to(330, -125, 340, -90, 330, -50); ctx.close_path()
    fill_ink(ctx, col, 6)
    ctx.move_to(-95, -205); ctx.curve_to(-20, -222, 60, -220, 120, -152); ctx.line_to(-150, -145); ctx.close_path(); fill_ink(ctx, hexc('#bcd8ea'), 4)
    ctx.move_to(5, -215); ctx.line_to(5, -148); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.rectangle(-330, -60, 670, 20); fill_ink(ctx, hexc('#c8ccd2'), 3)
    # wing mirror + badge, sagging with melt
    m = melt
    ctx.move_to(130, -150); ctx.curve_to(160, -160 + 40*m, 190, -150 + 60*m, 200, -130 + 70*m)
    ctx.curve_to(185, -110 + 80*m, 150, -120 + 50*m, 130, -130); ctx.close_path(); fill_ink(ctx, col, 4)
    if m > 0:
        ctx.set_source_rgb(*col)
        ctx.move_to(185, -125 + 70*m); ctx.curve_to(190, -100 + 80*m, 182, -80 + 100*m, 188, -70 + 110*m); ctx.set_line_width(10); ctx.stroke()
    ctx.arc(318, -95 + 25*m, 14, 0, 6.3); fill_ink(ctx, hexc('#d9d9d9'), 3)
    if m > 0:
        ctx.move_to(318, -85 + 25*m); ctx.line_to(320, -60 + 50*m); ctx.set_source_rgb(0.85, 0.85, 0.85); ctx.set_line_width(7); ctx.stroke()
    for wx in (-200, 200):
        ctx.arc(wx, -40, 62, 0, 6.3); fill_ink(ctx, hexc('#2a2a33'), 6)
        ctx.arc(wx, -40, 28, 0, 6.3); fill_ink(ctx, hexc('#c8ccd2'), 4)
    ctx.restore()

def shopfront(ctx, x, gy, col='#3d6b52'):
    ctx.rectangle(x - 300, gy - 700, 600, 700); fill_ink(ctx, hexc('#d9cdb4'), 5)
    ctx.rectangle(x - 300, gy - 700, 600, 120); fill_ink(ctx, hexc(col), 5)
    for k in range(5):
        ctx.move_to(x - 300 + k*120, gy - 580); ctx.line_to(x - 240 + k*120, gy - 520); ctx.line_to(x - 180 + k*120, gy - 580); ctx.close_path()
        fill_ink(ctx, hexc('#c9362c' if k % 2 else '#f4f1ea'), 3)
    ctx.rectangle(x - 260, gy - 480, 260, 300); fill_ink(ctx, hexc('#3b4a63'), 4)
    ctx.rectangle(x + 60, gy - 480, 180, 480); fill_ink(ctx, hexc('#6b4a33'), 5)
    ctx.arc(x + 210, gy - 240, 10, 0, 6.3); fill_ink(ctx, hexc('#e0b04a'), 2)
    # barber pole
    ctx.rectangle(x + 10, gy - 460, 34, 200); fill_ink(ctx, (1, 1, 1), 4)
    ctx.set_source_rgb(0.8, 0.15, 0.15); ctx.set_line_width(8)
    for k in range(5): ctx.move_to(x + 10, gy - 460 + k*40); ctx.line_to(x + 44, gy - 440 + k*40); ctx.stroke()

def pan(ctx, x, y, s=1.0, fry=0.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(150, 0); ctx.line_to(380, -20); ctx.set_source_rgb(*INK); ctx.set_line_width(26); ctx.stroke()
    ctx.save(); ctx.scale(1, 0.4); ctx.arc(0, 0, 170, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#2e2e34'), 6)
    ctx.save(); ctx.scale(1, 0.4); ctx.arc(0, 0, 140, 0, 6.3); ctx.restore(); ctx.set_source_rgb(*hexc('#4a4a52')); ctx.fill()
    if fry >= 0:
        ctx.save(); ctx.scale(1, 0.45)
        ctx.move_to(-90, 0)
        for k in range(1, 13):
            a = k*math.pi*2/12; r = 95 + 12*math.sin(k*2.3)
            ctx.line_to(r*math.cos(a), r*math.sin(a))
        ctx.close_path(); ctx.restore()
        ctx.set_source_rgba(*mixc((0.9, 0.95, 0.85), (1, 1, 1), fry), 0.6 + 0.4*fry); ctx.fill_preserve()
        if fry > 0.6:
            ctx.set_source_rgba(0.75, 0.5, 0.2, (fry - 0.6)*2); ctx.set_line_width(8); ctx.stroke()
        else: ctx.new_path()
        ctx.arc(-10, -6, 34, 0, 6.3); fill_ink(ctx, hexc('#f2b32a'), 3)
    ctx.restore()

def egg(ctx, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*0.8, s)
    ctx.arc(0, 0, 40, 0, 6.3); fill_ink(ctx, hexc('#f4eee0'), 4); ctx.restore()

def room(ctx):
    ctx.set_source_rgb(*hexc('#e8d7b4')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
    ctx.set_source_rgba(*hexc('#c7b28a'), 0.6)
    for i in range(-10, 30): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()
    ctx.rectangle(-1000, 1400, 3000, 1200); fill_ink(ctx, hexc('#8a5a36'))

# ---------------------------------------------------------------- shots
def s_hook(ctx, t, lt):
    gy = 1500
    cam = (1.05 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), sun(ctx, 950, 250, 80, t)))
    layer(ctx, cam, 0.45, lambda: city(ctx, gy - 60))
    def mid():
        street(ctx, gy)
        tower(ctx, 360, gy, 1150, 1.0, glare=1.0, t=t)
        u = clamp(lt/1.2)
        beam(ctx, 340, 420, gy - 1000, gy - 500, 820, gy + 160, u)
        jag(ctx, 820, gy + 220, 0.75, melt=clamp((lt - 1.5)/1.5), t=t)
        smoke(ctx, 900, gy + 80, t, clamp(lt - 1.2))
        heat(ctx, 820, gy + 60, t, u)
    layer(ctx, cam, 1.0, mid)

def s_setting(ctx, t, lt):
    gy = 1600
    k = sstep(lt/4.0)
    cam = (lerp(1.35, 1.0, k), 0, lerp(-450, 0, k))
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), cloud(ctx, 100, 300, 1.1), cloud(ctx, 760, 180, 0.9)))
    layer(ctx, cam, 0.45, lambda: city(ctx, gy - 60))
    def mid():
        street(ctx, gy)
        tower(ctx, 540, gy, 1350, 1.15, t=t)
        for i, (x, c, h) in enumerate([(180, '#41506b', 'bowler'), (880, '#c9665a', 'bonnet')]):
            person(ctx, x, gy + 280, 380, c, h, 'smile', look=1 if i == 0 else -1, arms=(-0.2, -2.6) if i == 0 else (2.6, 0.2))
    layer(ctx, cam, 1.0, mid)

def s_glass(ctx, t, lt):
    cam = (1.5 + lt*0.05, 0, -500)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), sun(ctx, 950, 200, 80, t)))
    def mid():
        tower(ctx, 540, 1900, 1800, 1.6, glare=0.5 + 0.3*math.sin(lt*2), t=t)
    layer(ctx, cam, 1.0, mid)

def s_low_sun(ctx, t, lt):
    gy = 1500
    cam = (1.05 + lt*0.03, 0, 0)
    u = sstep(lt/3.5)
    layer(ctx, cam, 0.2, lambda: (sky_gold(ctx), sun(ctx, lerp(1000, 900, u), lerp(200, 700, u), 90, t)))
    layer(ctx, cam, 0.45, lambda: city(ctx, gy - 60))
    def mid():
        street(ctx, gy)
        tower(ctx, 300, gy, 1150, 1.0, glare=u, t=t)
        ctx.set_source_rgba(1, 0.9, 0.5, 0.5*u); ctx.set_line_width(14); ctx.set_dash([30, 20])
        ctx.move_to(880, 760); ctx.line_to(440, 900); ctx.stroke(); ctx.set_dash([])
    layer(ctx, cam, 1.0, mid)

def s_bounce(ctx, t, lt):
    gy = 1500
    cam = (1.05 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky_gold(ctx), sun(ctx, 980, 600, 80, t)))
    def mid():
        street(ctx, gy)
        tower(ctx, 280, gy, 1150, 1.0, glare=1.0, t=t)
        n = 7
        for k in range(n):
            u = clamp((lt - 0.2 - k*0.12)/0.5)
            if u <= 0: continue
            sy = gy - 1050 + k*90
            hx = 280 + 120 - abs(k - 3)*10
            # incoming ray then reflected ray converging to one spot
            ctx.set_source_rgba(1, 0.9, 0.4, 0.8); ctx.set_line_width(8)
            ctx.move_to(980, 600 + (k - 3)*30); ctx.line_to(lerp(980, hx, min(1, u*2)), lerp(600 + (k - 3)*30, sy, min(1, u*2))); ctx.stroke()
            if u > 0.5:
                v = (u - 0.5)*2
                ctx.move_to(hx, sy); ctx.line_to(lerp(hx, 760, v), lerp(sy, gy + 140, v)); ctx.stroke()
        hot_spot(ctx, 760, gy + 140, clamp((lt - 1.4)/0.5))
    layer(ctx, cam, 1.0, mid)

def s_hot(ctx, t, lt):
    gy = 1300
    cam = (1.15 + lt*0.04, 0, 100)
    layer(ctx, cam, 0.2, lambda: sky_gold(ctx))
    def mid():
        street(ctx, gy)
        hot_spot(ctx, 540, gy + 300, 1.0, 260 + 20*math.sin(t*4))
        heat(ctx, 540, gy + 250, t, 1.0, 360, 6)
        # thermometer
        rrect(ctx, 860, 500, 80, 600, 40); fill_ink(ctx, (0.97, 0.97, 0.97), 5)
        lvl = clamp(0.2 + lt/3.0)
        ctx.rectangle(885, 1080 - 520*lvl, 30, 520*lvl); ctx.set_source_rgb(0.85, 0.15, 0.1); ctx.fill()
        ctx.arc(900, 1120, 70, 0, 6.3); fill_ink(ctx, hexc('#d9382a'), 5)
        person(ctx, 180, gy + 560, 400, '#5c7fa3', 'cap', 'strain', look=1)
    layer(ctx, cam, 1.0, mid)

def s_park(ctx, t, lt):
    gy = 1350
    cam = (1.08 + lt*0.035, 0, 0)
    u = sstep(lt/2.0)
    layer(ctx, cam, 0.2, lambda: sky_gold(ctx))
    layer(ctx, cam, 0.45, lambda: city(ctx, gy - 60))
    def mid():
        street(ctx, gy)
        hot_spot(ctx, 560, gy + 260, 0.9, 300)
        jag(ctx, lerp(-400, 560, u), gy + 320, 0.95, t=t)
        if lt > 2.1:
            person(ctx, 560 + 340 + (lt - 2.1)*220, gy + 520, 380, '#41506b', 'glasses', 'smile', run=lt*8, look=1)
    layer(ctx, cam, 1.0, mid)

def s_melt(ctx, t, lt):
    gy = 1400
    cam = (1.1 + lt*0.04, 0, 0)
    m = sstep((lt - 0.4)/1.6)
    layer(ctx, cam, 0.2, lambda: sky_gold(ctx))
    def mid():
        street(ctx, gy - 100)
        jag(ctx, 540, gy + 200, 1.25, melt=m, t=t)
        smoke(ctx, 780, gy - 20, t, m)
        person(ctx, 950, gy + 420, 440, '#41506b', 'glasses', 'shock' if lt > 1.2 else 'neutral', look=-1, arms=(2.5, -2.5) if lt > 1.2 else None)
    layer(ctx, cam, 1.0, mid)

def s_mat(ctx, t, lt):
    gy = 1500
    cam = (1.1 + lt*0.04, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky_gold(ctx))
    def mid():
        street(ctx, gy)
        shopfront(ctx, 540, gy)
        sc = clamp(lt/2.0)
        ctx.save(); ctx.translate(690, gy + 60); ctx.scale(1, 0.3)
        rrect(ctx, -130, -60, 260, 120, 12); ctx.restore(); fill_ink(ctx, mixc(hexc('#a0703e'), (0.15, 0.1, 0.08), sc*0.6), 4)
        ctx.save(); ctx.translate(700, gy + 62); ctx.scale(1, 0.3); ctx.arc(0, 0, 50*sc, 0, 6.3); ctx.restore(); ctx.set_source_rgb(0.1, 0.07, 0.05); ctx.fill()
        smoke(ctx, 700, gy + 40, t, sc)
        hot_spot(ctx, 700, gy + 70, 0.8, 160)
        person(ctx, 230, gy + 360, 400, '#7a4a6b', 'bowlerm', 'sniff', look=1)
    layer(ctx, cam, 1.0, mid)

def s_egg(ctx, t, lt):
    gy = 1250
    cam = (1.2 + lt*0.04, 0, 150)
    tc = 1.0
    layer(ctx, cam, 0.2, lambda: sky_gold(ctx))
    def mid():
        street(ctx, gy)
        hot_spot(ctx, 540, gy + 330, 1.0, 340)
        fry = clamp((lt - tc - 0.3)/1.5) if lt > tc else -1
        pan(ctx, 470, gy + 330, 1.2, fry)
        if lt < tc:
            egg(ctx, 470, lerp(gy - 300, gy + 280, (lt/tc)**2), 1.2)
        heat(ctx, 470, gy + 280, t, clamp(lt - tc), 220, 4)
        def mic(ctx2, ex, ey, hh):
            ctx2.move_to(ex, ey); ctx2.line_to(ex - 50, ey - 60); ctx2.set_source_rgb(*INK); ctx2.set_line_width(12); ctx2.stroke()
            ctx2.arc(ex - 60, ey - 74, 22, 0, 6.3); fill_ink(ctx2, hexc('#3a3a42'), 4)
        person(ctx, 900, gy + 620, 520, '#c9665a', None, 'smile' if fry > 0.5 else 'neutral', look=-1, arms=(-0.2, -1.0), prop=mic)
    layer(ctx, cam, 1.0, mid)

def s_lucky(ctx, t, lt):
    tu = T[11] - T[10]
    gy = 1450
    cam = (1.1 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky_gold(ctx))
    layer(ctx, cam, 0.45, lambda: city(ctx, gy - 60))
    def mid():
        street(ctx, gy)
        if lt < tu:
            cols = ['#41506b', '#7a4a6b', '#3d6b52']
            for i in range(3):
                person(ctx, 220 + i*320 + 30*math.sin(lt + i), gy + 430, 520, cols[i], ['glasses', 'bonnet', 'cap'][i], 'smile', run=lt*7 + i*2, look=0.5)
        else:
            # newspaper: drawing of the tower with flames
            u = sstep((lt - tu)/0.35)
            ctx.save(); ctx.translate(540, 1000); ctx.rotate(lerp(4, 0.06, u)); ctx.scale(u, u)
            ctx.rectangle(-360, -470, 720, 940); fill_ink(ctx, (0.96, 0.95, 0.9), 6)
            ctx.rectangle(-320, -430, 640, 90); ctx.set_source_rgb(0.15, 0.15, 0.15); ctx.fill()
            ctx.rectangle(-300, -300, 600, 480); fill_ink(ctx, hexc('#ffd27a'), 4)
            tower(ctx, -40, 160, 420, 0.42, glare=1)
            for k in range(5):
                fx = 60 + k*40; ctx.move_to(fx - 30, 170); ctx.curve_to(fx - 30, 100, fx, 80 - k*8, fx, 40 - k*8); ctx.curve_to(fx + 10, 90, fx + 30, 110, fx + 30, 170); ctx.close_path()
                fill_ink(ctx, hexc('#e0503a'), 3)
            ctx.set_source_rgba(0.3, 0.3, 0.3, 0.6); ctx.set_line_width(10)
            for r in range(5): ctx.move_to(-300, 230 + r*45); ctx.line_to(300 - (r % 2)*120, 230 + r*45); ctx.stroke()
            ctx.restore()
    layer(ctx, cam, 1.0, mid)

def s_magnify(ctx, t, lt):
    cam = (1.08 + lt*0.04, 0, 0)
    def mid():
        sky(ctx, '#3e7fd2', '#b8d0ec', -700, 1300)
        sun(ctx, 300, 250, 90, t)
        ctx.rectangle(-2000, 1350, 5000, 1500); fill_ink(ctx, hexc('#7fae55'), 5)
        # leaf on the grass
        ctx.save(); ctx.translate(560, 1460); ctx.rotate(-0.2); ctx.scale(1, 0.4)
        ctx.arc(0, 0, 120, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#4f7f3a'), 4)
        # light cone: big circle down to tiny dot
        u = sstep(lt/1.5)
        lx, ly = 560, 900
        ctx.move_to(lx - 220, ly); ctx.line_to(560 - 6, 1460); ctx.line_to(560 + 6, 1460); ctx.line_to(lx + 220, ly); ctx.close_path()
        ctx.set_source_rgba(*BEAM, 0.45*u); ctx.fill()
        hot_spot(ctx, 560, 1460, u, 70)
        smoke(ctx, 560, 1440, t, clamp(lt - 2.0))
        ctx.save(); ctx.translate(lx, ly); ctx.scale(1, 0.25); ctx.arc(0, 0, 230, 0, 6.3); ctx.restore()
        ctx.set_source_rgba(0.8, 0.92, 1, 0.5); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
        ctx.move_to(lx + 225, ly - 10); ctx.line_to(lx + 420, ly - 160); ctx.set_source_rgb(*hexc('#6b4a33')); ctx.set_line_width(36); ctx.stroke()
        person(ctx, 900, 1900, 560, '#5c7fa3', 'cap', 'smile', look=-1, legs_hidden=0)
    layer(ctx, cam, 1.0, mid)

def s_mirror(ctx, t, lt):
    gy = 1500
    k = sstep((lt - 1.0)/2.0)
    cam = (lerp(1.8, 1.0, k), lerp(-150, 0, k), lerp(-500, 0, k))
    layer(ctx, cam, 0.2, lambda: (sky_gold(ctx), sun(ctx, 980, 500, 80, t)))
    layer(ctx, cam, 0.45, lambda: city(ctx, gy - 60))
    def mid():
        street(ctx, gy)
        tower(ctx, 300, gy, 1300, 1.1, glare=1.0, t=t)
        beam(ctx, 280, 420, gy - 1150, gy - 450, 800, gy + 150, 1.0)
        person(ctx, 940, gy + 420, 360, '#3d6b52', 'cap', 'shock', look=-1)
    layer(ctx, cam, 1.0, mid)

def s_screen(ctx, t, lt):
    gy = 1500
    cam = (1.05 + lt*0.03, 0, 0)
    sc = sstep((lt - 1.4)/1.5)
    layer(ctx, cam, 0.2, lambda: (sky_gold(ctx), sun(ctx, 980, 600, 80, t)))
    def mid():
        street(ctx, gy)
        tower(ctx, 300, gy, 1150, 1.0, glare=1 - sc, screen=sc, t=t)
        beam(ctx, 280, 400, gy - 1000, gy - 500, 780, gy + 150, 1 - sc)
        jag(ctx, 850, gy + 250, 0.6, t=t)
        def wrench(ctx2, ex, ey, hh):
            ctx2.move_to(ex, ey); ctx2.line_to(ex + 40, ey - 70); ctx2.set_source_rgb(*hexc('#9aa3ad')); ctx2.set_line_width(14); ctx2.stroke()
        person(ctx, 620, gy + 500, 400, '#e07a2e', 'cap', 'smile', look=1, arms=(-0.2, -1.2), prop=wrench)
    layer(ctx, cam, 1.0, mid)

def s_fins(ctx, t, lt):
    gy = 1500
    cam = (1.05 + lt*0.03, 0, 0)
    f = sstep(lt/1.5)
    layer(ctx, cam, 0.2, lambda: (sky_day(ctx), sun(ctx, 980, 500, 80, t)))
    layer(ctx, cam, 0.45, lambda: city(ctx, gy - 60))
    def mid():
        street(ctx, gy)
        tower(ctx, 380, gy, 1250, 1.05, glare=0.2*(1 - f), fins=f, t=t)
        for i in range(3):
            person(ctx, 640 + i*150, gy + 380 + (i % 2)*40, 340, ['#41506b', '#c9665a', '#5c7fa3'][i], ['bowler', 'bonnet', 'cap'][i], 'smile', look=-1)
    layer(ctx, cam, 1.0, mid)

def s_vegas(ctx, t, lt):
    gy = 1050
    cam = (1.08 + lt*0.03, 0, 0)
    u = clamp((lt - 2.0)/1.0)
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#2f7fd8', '#ffd9a0', -700, 1300), sun(ctx, 900, 250, 90, t)))
    def mid():
        ctx.rectangle(-2000, gy, 5000, 2000); fill_ink(ctx, hexc('#e8dcc4'), 5)
        # curved hotel tower
        ctx.move_to(60, gy); ctx.curve_to(120, gy - 400, 120, gy - 700, 60, gy - 900); ctx.line_to(420, gy - 900)
        ctx.curve_to(500, gy - 700, 500, gy - 400, 420, gy); ctx.close_path(); fill_ink(ctx, hexc('#8fb6d8'), 6)
        ctx.set_source_rgba(0.15, 0.2, 0.35, 0.4); ctx.set_line_width(3)
        for k in range(1, 24): y = gy - k*38; ctx.move_to(60, y); ctx.curve_to(200, y + 14, 330, y + 14, 480, y); ctx.stroke()
        # palm trees
        for px in (560, 1040):
            ctx.move_to(px, gy + 40); ctx.curve_to(px + 20, gy - 200, px - 10, gy - 350, px + 10, gy - 480); ctx.set_source_rgb(*hexc('#8a6a44')); ctx.set_line_width(24); ctx.stroke()
            for a in range(6):
                ang = a*1.05
                ctx.move_to(px + 10, gy - 480); ctx.curve_to(px + 10 + 90*math.cos(ang), gy - 520 + 50*math.sin(ang), px + 10 + 160*math.cos(ang), gy - 470 + 60*math.sin(ang), px + 10 + 190*math.cos(ang), gy - 420 + 80*abs(math.sin(ang)))
                ctx.set_source_rgb(*hexc('#3f7f3a')); ctx.set_line_width(18); ctx.stroke()
        # pool
        ctx.save(); ctx.translate(760, gy + 350); ctx.scale(1, 0.32); rrect(ctx, -380, -300, 760, 600, 200); ctx.restore(); fill_ink(ctx, hexc('#4fb0d8'), 6)
        beam(ctx, 300, 420, gy - 800, gy - 300, 700, gy + 420, u)
        # loungers + guests
        for i, x in enumerate((560, 820)):
            ctx.move_to(x - 100, gy + 600); ctx.line_to(x + 100, gy + 600); ctx.line_to(x + 140, gy + 540); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
        person(ctx, 660, gy + 720, 380, '#e0503a', 'glasses', 'shock' if u > 0.5 else 'smile', look=-1, arms=(-2.5, 2.5) if u > 0.5 else None)
        person(ctx, 940, gy + 740, 380, '#3d6b52', 'bonnet', 'shock' if u > 0.5 else 'smile', look=-1, run=lt*12 if u > 0.5 else None)
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_setting), (T[2]-0.1, s_glass), (T[3]-0.1, s_low_sun), (T[4]-0.1, s_bounce),
         (T[5]-0.1, s_hot), (T[6]-0.1, s_park), (T[7]-0.1, s_melt), (T[8]-0.1, s_mat), (T[9]-0.1, s_egg),
         (T[10]-0.1, s_lucky), (T[12]-0.1, s_magnify), (T[13]-0.1, s_mirror), (T[14]-0.1, s_screen),
         (T[15]-0.1, s_fins), (T[16]-0.1, s_vegas), (END, None)]

KICKS += [(T[7] - 0.1 + 1.2, 18), (T[9] - 0.1 + 1.0, 10), (T[11] - 0.05, 14), (T[16] - 0.1 + 2.3, 12)]
RUMBLE = []
