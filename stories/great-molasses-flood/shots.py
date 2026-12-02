# ---------------------------------------------------------------- shots
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    """approx time of a word inside line i (by character position)"""
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)

FLASH_AT = [T[1] - 0.05]
KICKS = []  # (time, amp)

def s_hook(ctx, t, lt):
    gy = 1350
    cam = (1.05 + lt*0.02, -60 + lt*330, 0)
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#3e7fd2', '#b8d0ec', -400, 1300), cloud(ctx, 200, 300, 1.3), cloud(ctx, 900, 200, 1.0)))
    def far():
        for k in range(-3, 14):
            ctx.rectangle(k*260, gy-760-(k*37 % 90), 230, 800); fill_ink(ctx, hexc('#9fb2cc'), 3)
    layer(ctx, cam, 0.45, far)
    def mid():
        cols = ['#a85a45', '#e6d3a8', '#c99a4a', '#b8683f']
        for k in range(-3, 12):
            house(ctx, k*330, gy, 320, 620 + (k*53 % 160), cols[k % 4], seed=k)
        street(ctx, gy)
        wf = 60 + lt*335
        for i, (px, coat, hat) in enumerate([(380, '#41506b', 'cap'), (560, '#7a4a6b', 'bonnet'), (720, '#3d6b52', 'bowler')]):
            x = px + lt*(345 + i*10)
            shadow(ctx, x, gy+70, 60)
            person(ctx, x, gy+70, 330, coat, hat, 'scared', run=lt*13 + i*1.7, lean=0.18)
        molasses_wave(ctx, wf, gy+90, 520, t)
        # flying hat
        hx = 300 + lt*420; hy = gy - 200 - 160*math.sin(min(lt, 3)*1.1)
        ctx.save(); ctx.translate(hx, hy); ctx.rotate(lt*4)
        ctx.save(); ctx.scale(1, 0.25); ctx.arc(0, 0, 50, 0, 2*math.pi); ctx.restore(); fill_ink(ctx, hexc('#2c2a2e'), 4)
        ctx.arc(0, -4, 32, math.pi, 2*math.pi); ctx.close_path(); fill_ink(ctx, hexc('#2c2a2e'), 4); ctx.restore()
    layer(ctx, cam, 1.0, mid)

def s_establish(ctx, t, lt):
    gy = 1500
    k = sstep(lt/5.0)
    cam = (1.25 - 0.2*k, 0, lerp(250, -420, k))
    layer(ctx, cam, 0.15, lambda: (sky(ctx, '#3e7fd2', '#b8d0ec', -1200, 1500), cloud(ctx, 100, -200, 1.2), cloud(ctx, 800, -50, 0.9)))
    def far():
        for kk in range(-4, 10): ctx.rectangle(kk*220-200, gy-650-(kk*41 % 120), 200, 700); fill_ink(ctx, hexc('#a9bad1'), 3)
    layer(ctx, cam, 0.35, far)
    layer(ctx, cam, 0.7, lambda: tank(ctx, 540, gy-80, 760, 1180))
    def near():
        trestle(ctx, -1200, 2400, gy-560)
        train(ctx, -900 + lt*260, gy-600)
        cols = ['#a85a45', '#e6d3a8', '#c99a4a', '#b8683f', '#a85a45']
        for i, x in enumerate([-500, -160, 760, 1080]):
            house(ctx, x, gy, 330, 560 + (i*70 % 150), cols[i], snow=1.0, seed=i+20)
        street(ctx, gy)
        for i in range(2):
            x = 300 + i*260 + lt*40*(1 if i else -1)
            person(ctx, x, gy+80, 230, ['#41506b', '#7a4a6b'][i], ['cap', 'bonnet'][i], 'neutral', run=lt*6+i, lean=0.03)
    layer(ctx, cam, 1.0, near)

def s_test(ctx, t, lt):
    gy = 1650; dur = T[3]-T[2]; tj = char_t(2, "Just") - T[2]
    k = sstep((lt - tj + 0.3)/0.8)
    cam = (lerp(1.0, 1.55, k), 0, lerp(-80, 260, k))
    layer(ctx, cam, 0.2, lambda: sky(ctx, '#3e7fd2', '#b8d0ec', -600, 1500))
    def mid():
        street(ctx, gy)
        lvl = min(lt/1.2, 1)*26
        tank(ctx, 540, gy, 820, 1250, cut=True, fill_level=lvl, fill_col='#6fa6d8')
        # ladder + builder pouring
        ctx.set_source_rgb(*INK); ctx.set_line_width(8)
        for xx in (960, 1010): ctx.move_to(xx, gy); ctx.line_to(xx, gy-1300); ctx.stroke()
        for yy in range(int(gy-40), int(gy-1300), -70): ctx.move_to(960, yy); ctx.line_to(1010, yy); ctx.stroke()
        if lt < 1.3:
            ctx.set_source_rgba(*hexc('#6fa6d8'), 0.9); ctx.rectangle(880, gy-1230, 18, 1220); ctx.fill()
        person(ctx, 985, gy-1200, 260, '#6b5a3d', 'bowler', 'smile' if lt > tj else 'neutral', arms=(0.0, -2.0))
        # bucket
        ctx.save(); ctx.translate(905, gy-1290); ctx.rotate(-1.9 if lt < 1.3 else -0.4)
        ctx.move_to(-30, -30); ctx.line_to(30, -30); ctx.line_to(22, 30); ctx.line_to(-22, 30); ctx.close_path(); fill_ink(ctx, hexc('#9aa3ad'), 4); ctx.restore()
        # ruler showing 6 inches
        if lt > tj - 0.2:
            a = clamp((lt - tj + 0.2)*4)
            ctx.save(); ctx.translate(250, gy-10)
            ctx.rectangle(0, -120, 30, 120); ctx.set_source_rgba(*hexc('#f2d06b'), a); ctx.fill_preserve(); ctx.set_source_rgba(*INK, a); ctx.set_line_width(4); ctx.stroke()
            for j in range(6): ctx.move_to(0, -20*j); ctx.line_to(14, -20*j); ctx.stroke()
            ctx.restore()
    layer(ctx, cam, 1.0, mid)

def s_leak(ctx, t, lt):
    gy = 1900
    cam = (1.0 + lt*0.04, 0, -120)
    layer(ctx, cam, 0.2, lambda: sky(ctx, '#3e7fd2', '#b8d0ec', -600, 1500))
    def mid():
        tp = char_t(3, "So they") - T[3]
        paint = sstep((lt - tp)/1.6)
        tank(ctx, 540, gy, 1500, 2000, streaks=min(lt/1.2, 1), paint=paint)
        # ladder + painter
        x = 300 + 500*paint
        ctx.set_source_rgb(*INK); ctx.set_line_width(9)
        for xx in (x-30, x+30): ctx.move_to(xx-60, gy); ctx.line_to(xx, gy-1000); ctx.stroke()
        for j in range(12): yy = gy - 80*j; off = -60*(1 - j/12.5); ctx.move_to(x-30+off, yy); ctx.line_to(x+30+off, yy); ctx.stroke()
        def roller(ctx2, ex, ey, hh):
            ctx2.move_to(ex, ey); ctx2.line_to(ex-10, ey-hh*0.9); ctx2.set_source_rgb(*INK); ctx2.set_line_width(5); ctx2.stroke()
            rrect(ctx2, ex-60, ey-hh*0.9-30, 100, 36, 12); fill_ink(ctx2, hexc('#5a3a22'), 4)
        person(ctx, x, gy-560, 330, '#a65b3c', 'cap', 'neutral', arms=(0.3, -2.4 + 0.5*math.sin(lt*9)), prop=roller, look=-1)
    layer(ctx, cam, 1.0, mid)

def s_kids(ctx, t, lt):
    gy = 1500
    cam = (1.08 + lt*0.05, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky(ctx, '#3e7fd2', '#b8d0ec', -600, 1500))
    def mid():
        street(ctx, gy)
        tank(ctx, 540, gy-30, 1700, 2600, paint=1.0)
        # spigot drips
        for i, x in enumerate([330, 750]):
            ctx.rectangle(x-14, gy-560, 28, 40); fill_ink(ctx, hexc('#3a2a20'), 4)
            for k in range(3):
                ph = (lt*1.2 + k/3 + i*0.4) % 1
                ctx.save(); ctx.translate(x, gy-510 + ph*240); ctx.scale(1, 1.4)
                ctx.arc(0, 0, 12, 0, 2*math.pi); ctx.restore(); fill_ink(ctx, hexc('#3a1c0a'), 3)
        def cup(ctx2, ex, ey, hh):
            ctx2.move_to(ex-28, ey-50); ctx2.line_to(ex+28, ey-50); ctx2.line_to(ex+20, ey+10); ctx2.line_to(ex-20, ey+10); ctx2.close_path(); fill_ink(ctx2, hexc('#e9e4d8'), 4)
        person(ctx, 290, gy+60, 320, '#5c7fa3', 'cap', 'smile', arms=(0.3, -2.6), prop=cup, blink=(int(lt*10) % 17 == 0))
        person(ctx, 790, gy+60, 300, '#c9665a', 'bonnet', 'smile', arms=(0.3, -2.6), prop=cup)
    layer(ctx, cam, 1.0, mid)

def s_warm(ctx, t, lt):
    gy = 1500; dur = T[6]-T[5]
    warm = sstep(lt/1.6)
    tg = char_t(5, "The steel") - T[5]
    bul = 12*sstep((lt-tg)/0.8) + (6*math.sin(lt*40)*clamp((lt-tg)*2) if lt > tg else 0)
    cam = (0.9 + lt*0.03, -40, -100)
    top = mixc(hexc('#9fb0c4'), hexc('#3e7fd2'), warm); hor = mixc(hexc('#dfe5ec'), hexc('#b8d0ec'), warm)
    def skyf():
        g = cairo.LinearGradient(0, -600, 0, 1500); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *hor)
        ctx.set_source(g); ctx.rectangle(-4000, -4000, 9000, 9000); ctx.fill()
        ctx.set_source_rgba(1, 0.86, 0.45, warm); ctx.arc(860, 200, 90, 0, 2*math.pi); ctx.fill()
        ctx.set_source_rgba(*INK, warm); ctx.set_line_width(4); ctx.arc(860, 200, 90, 0, 2*math.pi); ctx.stroke()
    layer(ctx, cam, 0.2, skyf)
    def mid():
        # sea + ship at left
        ctx.rectangle(-2000, gy-40, 2200, 600); fill_ink(ctx, hexc('#4f7fa8'), 4)
        ctx.move_to(-420, gy-60); ctx.line_to(140, gy-60); ctx.line_to(80, gy+40); ctx.line_to(-380, gy+40); ctx.close_path(); fill_ink(ctx, hexc('#2f3a4a'), 5)
        ctx.rectangle(-200, gy-200, 120, 140); fill_ink(ctx, hexc('#e6d3a8'), 4)
        ctx.rectangle(-150, gy-300, 40, 100); fill_ink(ctx, hexc('#a85a45'), 4)
        ctx.rectangle(200, gy-40, 2000, 600); fill_ink(ctx, hexc('#8d8478'), 4)
        tank(ctx, 640, gy, 760, 1150, paint=1.0, bulge=bul)
        # pipe
        ctx.set_source_rgb(*INK); ctx.set_line_width(30)
        ctx.move_to(60, gy-80); ctx.line_to(140, gy-80); ctx.line_to(140, gy-1240); ctx.line_to(400, gy-1240); ctx.stroke()
        ctx.set_source_rgb(*hexc('#6a6f78')); ctx.set_line_width(20)
        ctx.move_to(60, gy-80); ctx.line_to(140, gy-80); ctx.line_to(140, gy-1240); ctx.line_to(400, gy-1240); ctx.stroke()
        tp = char_t(5, "A fresh") - T[5]
        if lt > tp:
            for k in range(4):
                u = ((lt - tp)*0.7 + k/4) % 1
                L = 80 + 1160 + 260; d = u*L
                if d < 80: px, py = 60+d, gy-80
                elif d < 1240: px, py = 140, gy-80-(d-80)
                else: px, py = 140+(d-1240), gy-1240
                ctx.set_source_rgb(*hexc('#3a1c0a')); ctx.arc(px, py, 16, 0, 2*math.pi); ctx.fill()
        if lt > tg:  # creak lines
            ctx.set_source_rgb(*INK); ctx.set_line_width(6)
            for s in (-1, 1):
                for j in range(3):
                    xx = 640 + s*(410 + bul + j*30); yy = gy - 500 + j*60
                    ctx.move_to(xx, yy); ctx.line_to(xx + s*40, yy - 20); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_rivets(ctx, t, lt):
    cam = (1.0 + lt*0.05, 0, 0)
    tp = char_t(6, "the rivets") - T[6]
    def mid():
        g = cairo.LinearGradient(0, 0, 1080, 0); c = hexc('#5a3a22')
        g.add_color_stop_rgb(0, *mixc(c, (1, 1, 1), 0.1)); g.add_color_stop_rgb(1, *mixc(c, (0.1, 0.1, 0.25), 0.4))
        ctx.set_source(g); ctx.rectangle(-500, -500, 2100, 3000); ctx.fill()
        # seam
        ctx.rectangle(-500, 900, 2100, 120); fill_ink(ctx, hexc('#4c301c'), 6)
        for j in range(9):
            x = 60 + j*125
            popped = lt - (tp + j*0.12)
            if popped < 0:
                ctx.arc(x, 960, 26, 0, 2*math.pi); fill_ink(ctx, hexc('#8a7562'), 5)
            else:
                # hole + spurt + flying rivet
                ctx.arc(x, 960, 22, 0, 2*math.pi); ctx.set_source_rgb(0.05, 0.03, 0.02); ctx.fill()
                L = min(popped*1600, 700)
                ctx.move_to(x-16, 960); ctx.curve_to(x-30, 960+L*0.4, x+40, 960+L*0.7, x+20*(j % 2*2-1), 960+L)
                ctx.set_source_rgb(*hexc('#3a1c0a')); ctx.set_line_width(30); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.stroke()
                rx = x + popped*700*((j % 3)-1); ry = 960 - popped*2400 + popped*popped*1500
                ctx.arc(rx, ry, 24, 0, 2*math.pi); fill_ink(ctx, hexc('#8a7562'), 5)
                if popped < 0.12:
                    ctx.set_source_rgba(1, 0.9, 0.6, 0.9*(1-popped/0.12))
                    for a in range(8):
                        ctx.move_to(x, 960); ctx.line_to(x + math.cos(a*0.785)*90, 960 + math.sin(a*0.785)*90)
                    ctx.set_line_width(10); ctx.stroke()
        # crack
        cr = clamp((lt - tp)/1.4)
        if cr > 0:
            ctx.set_source_rgb(0.05, 0.03, 0.02); ctx.set_line_width(14)
            ctx.move_to(540, 1020)
            for k in range(int(cr*10)): ctx.line_to(540 + (k % 2*2-1)*40, 1020 + k*90)
            ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_wave_front(ctx, t, lt):
    # one-point perspective street, wave approaching camera
    vx, vy = 540, 820
    cam = (1.0 + lt*0.04, 0, 0)
    def all_():
        sky(ctx, '#3e7fd2', '#b8d0ec', -200, 900)
        # street floor
        ctx.move_to(-600, 2200); ctx.line_to(vx-30, vy); ctx.line_to(vx+30, vy); ctx.line_to(1680, 2200); ctx.close_path(); fill_ink(ctx, hexc('#8d8478'), 4)
        # facades on both sides
        cols = ['#a85a45', '#e6d3a8', '#c99a4a', '#b8683f']
        for s in (-1, 1):
            for k in range(6, -1, -1):
                z0 = 0.18 + k*0.17; z1 = z0 + 0.17
                def P(z, hgt):
                    x = vx + s*(80 + 900*z*1.4)*1.0; y = vy + (1400*z) - hgt*z*1.4
                    return x, y
                x0 = vx + s*(30 + 1000*z0); x1 = vx + s*(30 + 1000*z1)
                yb0 = vy + 1380*z0; yb1 = vy + 1380*z1
                ht0 = 1500*z0; ht1 = 1500*z1
                ctx.move_to(x0, yb0); ctx.line_to(x1, yb1); ctx.line_to(x1, yb1-ht1); ctx.line_to(x0, yb0-ht0); ctx.close_path()
                fill_ink(ctx, mixc(hexc(cols[(k + (s > 0)) % 4]), (0.6, 0.65, 0.8), 0.35 - 0.04*k), 4)
                for r in range(3):
                    for c in range(2):
                        u0 = 0.2 + c*0.4; u1 = u0 + 0.2; v0 = 0.25 + r*0.25; v1 = v0 + 0.13
                        pts = []
                        for (u, v) in ((u0, v0), (u1, v0), (u1, v1), (u0, v1)):
                            xb = lerp(x0, x1, u); yb = lerp(yb0, yb1, u); hh = lerp(ht0, ht1, u)
                            pts.append((xb, yb - hh*(1 - v)))
                        ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.close_path(); fill_ink(ctx, hexc('#3b4a63'), 2.5)
        # wave band
        z = 0.15 + lt*0.22
        yb = vy + 1380*z + 60; hgt = 900*z + 120
        ctx.move_to(-800, yb)
        for i in range(41):
            x = lerp(-800, 1900, i/40); ctx.line_to(x, yb - hgt*(0.9 + 0.1*math.sin(i*1.3 + t*6)))
        ctx.line_to(1900, yb); ctx.line_to(1900, 3000); ctx.line_to(-800, 3000); ctx.close_path()
        g = cairo.LinearGradient(0, yb-hgt, 0, yb+400); g.add_color_stop_rgb(0, *hexc('#6b3412')); g.add_color_stop_rgb(1, *hexc('#2a1206'))
        ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        ctx.set_source_rgba(*hexc('#c98a4a'), 0.7); ctx.set_line_width(8)
        for i in range(6):
            x = (i*230 + t*50) % 1500 - 200; ctx.move_to(x, yb - hgt*0.8); ctx.line_to(x + 120, yb - hgt*0.83); ctx.stroke()
        # people running toward camera, in front of wave
        for i, (px, coat, hat) in enumerate([(380, '#41506b', 'cap'), (700, '#3d6b52', 'bowler')]):
            zz = z + 0.22 + i*0.06
            x = vx + (px - vx)*zz*1.6; y = vy + 1380*zz + 60
            if y < 2300:
                person(ctx, x, y, 900*zz, coat, hat, 'scared', run=lt*14 + i, lean=0.0)
    layer(ctx, cam, 1.0, all_)

def s_firehouse(ctx, t, lt):
    gy = 1550
    tb = char_t(8, "and bent") - T[8]
    k = sstep((lt - tb + 0.4)/0.8)
    cam = (1.12 + lt*0.03, lerp(-60, 260, k), lerp(0, -320, k))
    layer(ctx, cam, 0.2, lambda: sky(ctx, '#3e7fd2', '#b8d0ec', -900, 1500))
    def mid():
        push = sstep(lt/1.4)
        bend = sstep((lt - tb)/0.6)
        trestle(ctx, -800, 2600, gy-760, bend=bend, bend_x=1250)
        train(ctx, 900, gy-800 + 40*bend)
        ctx.save(); ctx.translate(380 + push*260, gy); ctx.rotate(push*0.06)
        ctx.rectangle(-260, -560, 520, 560); fill_ink(ctx, hexc('#b23b2e'))
        ctx.rectangle(-280, -600, 560, 50); fill_ink(ctx, hexc('#e6d3a8'), 4)
        rrect(ctx, -150, -330, 300, 330, 20); fill_ink(ctx, hexc('#4a3226'), 4)
        for x in (-200, 130):
            ctx.rectangle(x, -500, 70, 100); fill_ink(ctx, hexc('#3b4a63'), 3.5)
        # bell
        ctx.arc(0, -470, 30, math.pi, 2*math.pi); ctx.close_path(); fill_ink(ctx, hexc('#e0b040'), 3.5)
        ctx.restore()
        street(ctx, gy)
        molasses_wave(ctx, 60 + push*300, gy+40, 420, t)
    layer(ctx, cam, 1.0, mid)

def s_lucky(ctx, t, lt):
    tu = T[10] - T[9]
    cam = (1.15 + lt*0.03, 0, 0)
    unl = lt > tu
    def bg():
        ctx.set_source_rgb(*hexc('#e8d7b4')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        ctx.set_source_rgba(*hexc('#c7b28a'), 0.6)
        for i in range(-10, 30): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()
    layer(ctx, cam, 0.3, bg)
    def mid():
        ctx.rectangle(-1000, 1350, 3000, 1200); fill_ink(ctx, hexc('#8a5a36'))
        # plate with pancake
        ctx.save(); ctx.translate(560, 1330); ctx.scale(1, 0.3); ctx.arc(0, 0, 190, 0, 2*math.pi); ctx.restore(); fill_ink(ctx, hexc('#f4f1ea'), 4)
        ctx.save(); ctx.translate(560, 1300); ctx.scale(1, 0.35); ctx.arc(0, 0, 140, 0, 2*math.pi); ctx.restore(); fill_ink(ctx, hexc('#d9a35a'), 4)
        # spoon with slow drip
        ctx.save(); ctx.translate(560, 820)
        ctx.move_to(0, 0); ctx.line_to(-360, -260); ctx.set_source_rgb(*INK); ctx.set_line_width(22); ctx.stroke()
        ctx.move_to(0, 0); ctx.line_to(-360, -260); ctx.set_source_rgb(*hexc('#c8ccd2')); ctx.set_line_width(12); ctx.stroke()
        ctx.save(); ctx.scale(1, 0.55); ctx.arc(0, 0, 60, 0, 2*math.pi); ctx.restore(); fill_ink(ctx, hexc('#c8ccd2'), 5)
        L = 40 + min(lt, tu)*70
        ctx.move_to(-14, 20); ctx.curve_to(-10, 20+L*0.6, -4, 20+L, 0, 20+L); ctx.curve_to(4, 20+L, 10, 20+L*0.6, 14, 20)
        ctx.close_path(); ctx.arc(0, 30+L, 22, 0, 2*math.pi); fill_ink(ctx, hexc('#3a1c0a'), 4)
        ctx.restore()
        person(ctx, 870, 1700, 760, '#5c7fa3', 'cap', 'shock' if unl else 'bored', arms=(0.1, -0.1), look=-1 if not unl else 0, legs_hidden=1)
        if unl:
            u = lt - tu
            fall = sstep(u/max(0.5, (char_t(10, 'at once') - T[10]) - 0.05))
            ctx.save(); ctx.translate(0, -2200 + fall*3600)
            ctx.move_to(-600, -2000); ctx.line_to(1700, -2000); ctx.line_to(1700, 0)
            for i in range(21):
                x = lerp(1700, -600, i/20); ctx.line_to(x, 60*math.sin(i*1.7 + t*4) + (60 if i % 3 == 0 else 0))
            ctx.close_path()
            g = cairo.LinearGradient(0, -900, 0, 100); g.add_color_stop_rgb(0, *hexc('#2a1206')); g.add_color_stop_rgb(1, *hexc('#6b3412'))
            ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
            ctx.restore()
            # shadow on table
            ctx.set_source_rgba(0.05, 0.02, 0.1, 0.35*clamp(u*2)); ctx.rectangle(-1000, -1000, 3000, 4000); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def jar(ctx, x, gy, s, tilt=0.0, ooze=0.0, ooze_dir=1):
    ctx.save(); ctx.translate(x, gy); ctx.rotate(tilt); ctx.scale(s, s)
    rrect(ctx, -110, -300, 220, 300, 40); ctx.set_source_rgb(*hexc('#d68b1f')); ctx.fill_preserve()
    ctx.set_source_rgb(*INK); ctx.set_line_width(6/s if s < 1 else 6); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.35); rrect(ctx, -80, -270, 30, 200, 15); ctx.fill()
    ctx.rectangle(-85, -330, 170, 34); ctx.set_source_rgb(*hexc('#c9b07a')); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.stroke()
    ctx.restore()

def s_honey(ctx, t, lt):
    cam = (1.1 + lt*0.04, 0, 0)
    def bg():
        ctx.set_source_rgb(*hexc('#e8d7b4')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        ctx.set_source_rgba(*hexc('#c7b28a'), 0.6)
        for i in range(-10, 30): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()
    layer(ctx, cam, 0.3, bg)
    def mid():
        ctx.rectangle(-1000, 1250, 3000, 1300); fill_ink(ctx, hexc('#8a5a36'))
        tip = sstep((lt - 0.8)/0.5)
        # ooze puddle (barely)
        oz = clamp((lt - 1.3)/2)*60
        if oz > 0:
            ctx.save(); ctx.translate(370 + 180, 1262); ctx.scale(1, 0.25); ctx.arc(0, 0, 40 + oz, 0, 2*math.pi); ctx.restore(); fill_ink(ctx, hexc('#d68b1f'), 4)
        jar(ctx, 300 + tip*60, 1255, 1.2, tilt=tip*math.pi/2)
        person(ctx, 880, 1580, 640, '#7a4a6b', 'bonnet', 'bored' if lt > 2 else 'neutral', look=-1, legs_hidden=1)
    layer(ctx, cam, 1.0, mid)

def s_bigjar(ctx, t, lt):
    tw = char_t(12, "All that") - T[12]
    tf = char_t(12, "and the front") - T[12]
    g_ = sstep(lt/1.2)
    cam = (lerp(1.2, 0.85, g_), 0, lerp(0, -300, g_))
    layer(ctx, cam, 0.2, lambda: sky(ctx, '#3e7fd2', '#b8d0ec', -800, 1500))
    def mid():
        gy = 1500
        street(ctx, gy)
        s = lerp(1.0, 5.2, g_)
        # front running
        if lt > tf:
            run = (lt - tf)
            fx = 760 + run*900
            ctx.move_to(300, gy+6); ctx.line_to(300, gy - 380); ctx.curve_to(fx-200, gy-300, fx-100, gy-120, fx, gy+6); ctx.close_path()
            fill_ink(ctx, hexc('#d68b1f'), 5)
            ctx.set_source_rgb(*INK); ctx.set_line_width(7)
            for i in range(4):
                yy = gy - 60 - i*55; ctx.move_to(fx - 260 - i*60, yy); ctx.line_to(fx - 120 - i*60, yy); ctx.stroke()
        jar(ctx, 200, gy, s, tilt=0.0)
        if lt > tw:
            a = clamp((lt - tw)*3)
            for i in range(3):
                x = -60 + i*140; y0 = gy - 1500 + ((lt*600 + i*200) % 400)
                ctx.set_source_rgba(*hexc('#e04a3a'), a)
                ctx.rectangle(x-18, y0, 36, 160); ctx.fill()
                ctx.move_to(x-50, y0+160); ctx.line_to(x+50, y0+160); ctx.line_to(x, y0+240); ctx.close_path(); ctx.fill_preserve()
                ctx.set_source_rgba(*INK, a); ctx.set_line_width(5); ctx.stroke()
        person(ctx, 1000, gy+80, 200, '#41506b', 'cap', 'scared' if lt > tf else 'shock', look=-1)
    layer(ctx, cam, 1.0, mid)

def s_cold(ctx, t, lt):
    ts_ = char_t(13, "Anyone") - T[13]
    if lt < ts_ - 0.3:
        # fridge
        cam = (1.1 + lt*0.05, 0, 0)
        def mid():
            ctx.set_source_rgb(*hexc('#3d4a73')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
            rrect(ctx, 140, 300, 800, 1500, 30); fill_ink(ctx, hexc('#dfe8ef'), 7)
            rrect(ctx, 200, 360, 680, 1380, 20); fill_ink(ctx, hexc('#bcd8ea'), 5)
            for y in (760, 1180): ctx.rectangle(200, y, 680, 18); fill_ink(ctx, hexc('#f4f8fb'), 4)
            jar(ctx, 540, 1180, 1.25)
            # spoon standing upright, stuck
            ctx.save(); ctx.translate(560, 820); ctx.rotate(0.15 + 0.02*math.sin(lt*3))
            ctx.move_to(0, 0); ctx.line_to(0, -420); ctx.set_source_rgb(*INK); ctx.set_line_width(24); ctx.stroke()
            ctx.move_to(0, 0); ctx.line_to(0, -420); ctx.set_source_rgb(*hexc('#c8ccd2')); ctx.set_line_width(13); ctx.stroke()
            ctx.restore()
            ctx.set_source_rgba(1, 1, 1, 0.7)
            for i in range(7):
                ph = (lt*0.4 + i/7) % 1; x = 260 + i*95; y = 1700 - ph*1200
                ctx.arc(x, y, 6, 0, 2*math.pi); ctx.fill()
        layer(ctx, cam, 1.0, mid)
        return
    l2 = lt - ts_ + 0.3
    gy = 1500
    cam = (1.2 + l2*0.04, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky(ctx, '#3b3f7a', '#c98f8f', -600, 1500))
    def mid():
        cols = ['#7d4f52', '#a59a8a', '#8f7a5a', '#86594a']
        for k in range(-2, 5): house(ctx, k*330, gy, 320, 640 + (k*53 % 160), cols[k % 4], lit=True, seed=k+40)
        street(ctx, gy, '#5d5868')
        person(ctx, 540, gy+260, 560, '#41506b', 'cap', 'strain', arms=(-2.3 + 0.35*math.sin(l2*6), 2.3 + 0.35*math.sin(l2*6+1)), lean=0.05*math.sin(l2*6))
        ctx.rectangle(-1000, gy+80, 3000, 1000)
        g = cairo.LinearGradient(0, gy+80, 0, gy+500); g.add_color_stop_rgb(0, *hexc('#5a2c12')); g.add_color_stop_rgb(1, *hexc('#1e0c05'))
        ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        ctx.set_source_rgba(*hexc('#b07b4a'), 0.6); ctx.set_line_width(6)
        for i in range(5): x = i*230 - 40; ctx.move_to(x, gy+130); ctx.line_to(x+120, gy+124); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_quiet(ctx, t, lt):
    gy = 1450
    cam = (1.0 + lt*0.025, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#23264f', '#7a5f86', -600, 1500), [ctx.set_source_rgba(1, 1, 0.9, 0.8) or ctx.arc((i*173) % 1080, (i*97) % 700, 3, 0, 6.3) or ctx.fill() for i in range(30)]))
    def mid():
        trestle(ctx, -800, 2000, gy-700, bend=1.0, bend_x=700)
        cols = ['#5d4652', '#7d7684', '#6b5f58', '#6a4e4c']
        for k in range(-2, 5): house(ctx, k*330, gy, 320, 600 + (k*53 % 160), cols[k % 4], lit=(k % 2 == 0), seed=k+60)
        # lamp post
        ctx.rectangle(820, gy-520, 20, 600); fill_ink(ctx, hexc('#2a2a33'), 4)
        g = cairo.RadialGradient(830, gy-540, 10, 830, gy-540, 260); g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.6); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
        ctx.set_source(g); ctx.arc(830, gy-540, 260, 0, 6.3); ctx.fill()
        rrect(ctx, 795, gy-580, 70, 70, 10); fill_ink(ctx, hexc('#ffd27a'), 4)
        ctx.rectangle(-1000, gy+20, 3000, 1000)
        g = cairo.LinearGradient(0, gy+20, 0, gy+500); g.add_color_stop_rgb(0, *hexc('#4a2410')); g.add_color_stop_rgb(1, *hexc('#170903'))
        ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        ctx.set_source_rgba(1, 0.85, 0.5, 0.25); ctx.rectangle(780, gy+30, 100, 400); ctx.fill()
        # lone hat
        ctx.save(); ctx.translate(420 + lt*8, gy+120); ctx.rotate(-0.2)
        ctx.save(); ctx.scale(1, 0.25); ctx.arc(0, 0, 56, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#2c2a2e'), 4)
        ctx.arc(0, -4, 36, math.pi, 2*math.pi); ctx.close_path(); fill_ink(ctx, hexc('#2c2a2e'), 4); ctx.restore()
    layer(ctx, cam, 1.0, mid)

def s_court(ctx, t, lt):
    ta = char_t(15, "After that") - T[15]
    if lt < ta - 0.1:
        cam = (1.1 + lt*0.04, 0, 0)
        def mid():
            ctx.set_source_rgb(*hexc('#6b4a33')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
            ctx.set_source_rgba(0, 0, 0, 0.12)
            for i in range(-10, 20): ctx.rectangle(i*140, -2000, 8, 6000); ctx.fill()
            # flag-free seal
            ctx.arc(540, 520, 160, 0, 6.3); fill_ink(ctx, hexc('#d9b45a'), 6)
            ctx.arc(540, 520, 110, 0, 6.3); fill_ink(ctx, hexc('#c49a3e'), 4)
            person(ctx, 540, 1500, 800, '#1d1b22', None, 'stern', arms=(0.2, -2.0 if lt < 0.9 else -0.6), legs_hidden=1, skin='#ead2b8')
            ctx.rectangle(-200, 1150, 1480, 900); fill_ink(ctx, hexc('#5a3a26'), 6)
            ctx.rectangle(-200, 1150, 1480, 60); fill_ink(ctx, hexc('#7a5236'), 5)
            # gavel
            a = -1.2 if lt < 0.9 else 0.0
            ctx.save(); ctx.translate(760, 1150); ctx.rotate(a)
            ctx.rectangle(-8, -230, 16, 230); fill_ink(ctx, hexc('#8a5a36'), 4)
            rrect(ctx, -50, -270, 100, 60, 10); fill_ink(ctx, hexc('#6b3f24'), 4)
            ctx.restore()
            if lt >= 0.9 and lt < 1.2:
                ctx.set_source_rgb(*INK); ctx.set_line_width(8)
                for k in range(5): an = math.pi + k*math.pi/4; ctx.move_to(800 + math.cos(an)*120, 1150 + math.sin(an)*60); ctx.line_to(800 + math.cos(an)*200, 1150 + math.sin(an)*100); ctx.stroke()
        layer(ctx, cam, 1.0, mid)
        return
    l2 = lt - ta + 0.1
    ts2 = char_t(15, "sign off") - T[15] - ta + 0.1
    cam = (1.08 + l2*0.04, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#e8d7b4')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        ctx.rectangle(-200, 1250, 1480, 900); fill_ink(ctx, hexc('#8a5a36'), 6)
        # blueprint
        ctx.save(); ctx.translate(540, 1200); ctx.rotate(-0.05)
        ctx.rectangle(-330, -420, 520, 400); fill_ink(ctx, hexc('#2f5e9e'), 5)
        ctx.set_source_rgb(0.9, 0.95, 1); ctx.set_line_width(4)
        ctx.rectangle(-260, -360, 160, 280); ctx.stroke()
        for i in range(6):
            ctx.move_to(-60, -340 + i*45); ctx.line_to(-60 + 40 + (i*37 % 120), -340 + i*45); ctx.stroke()
        if l2 > ts2:
            a = clamp((l2 - ts2)*5)
            ctx.set_source_rgba(*hexc('#39b54a'), a); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(-120, -160); ctx.line_to(-40, -80); ctx.line_to(140, -320); ctx.stroke()
        ctx.restore()
        person(ctx, 860, 1620, 700, '#5b6b7a', 'glasses', 'smile' if l2 > ts2 else 'neutral', arms=(0.2, -1.2), look=-1, legs_hidden=1)
    layer(ctx, cam, 1.0, mid)

def s_summer(ctx, t, lt):
    gy = 1500
    cam = (1.15 + lt*0.035, 0, 0)
    tsn = char_t(16, "smells") - T[16]
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#ffc47c', '#8a6f8a', -600, 1500)[0] if False else sky(ctx, '#ffb86b', '#f6d9a8', -600, 1500),
                                   ctx.set_source_rgba(1, 0.92, 0.7, 1) or ctx.arc(180, 760, 110, 0, 6.3) or ctx.fill()))
    def mid():
        cols = ['#a85a45', '#e6d3a8', '#c99a4a', '#b8683f']
        for k in range(-2, 5): house(ctx, k*330, gy, 320, 620 + (k*53 % 160), cols[k % 4], seed=k+80)
        street(ctx, gy)
        # tree
        ctx.rectangle(160, gy-420, 40, 440); fill_ink(ctx, hexc('#6b4a33'), 4)
        for dx, dy, r in [(0, -520, 160), (-110, -430, 110), (120, -430, 120)]:
            ctx.arc(180+dx, gy+dy, r, 0, 6.3); fill_ink(ctx, hexc('#5f8f3e'), 5)
        x = 300 + min(lt, tsn)*120
        face = 'sniff' if lt > tsn else 'neutral'
        if lt > tsn + 1.2: face = 'smile'
        person(ctx, x, gy+100, 520, '#3d6b52', 'bowler', face, run=None if lt > tsn else lt*8, lean=-0.08 if lt > tsn else 0.03,
               blink=(lt > tsn and lt < tsn + 1.2))
        # sweet smell wisps
        a = clamp((lt - tsn + 0.5)*1.5)
        ctx.set_source_rgba(*hexc('#c46a2a'), 0.8*a); ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(3):
            bx = 760 + i*90; ctx.move_to(bx, gy+80)
            for k in range(1, 13): ctx.line_to(bx + 30*math.sin(k*0.9 + lt*3 + i), gy + 80 - k*45)
            ctx.stroke()
    layer(ctx, cam, 1.0, mid)

SHOTS = [
    (0.0, s_hook), (T[1]-0.05, s_establish), (T[2]-0.1, s_test), (T[3]-0.1, s_leak), (T[4]-0.1, s_kids),
    (T[5]-0.1, s_warm), (T[6]-0.1, s_rivets), (T[7]-0.1, s_wave_front), (T[8]-0.1, s_firehouse),
    (T[9]-0.1, s_lucky), (T[11]-0.1, s_honey), (T[12]-0.1, s_bigjar), (T[13]-0.1, s_cold),
    (T[14]-0.1, s_quiet), (T[15]-0.1, s_court), (T[16]-0.1, s_summer), (END, None)]

# impacts
for j in range(9): KICKS.append((char_t(6, "the rivets") - 0.03 + j*0.12, 16 if j < 3 else 9))
KICKS += [(char_t(5, "The steel") + 0.1, 10), (T[8] - 0.05, 22), (char_t(8, "and bent") - 0.03, 18),
          (char_t(10, "at once") - 0.05, 26), (T[14] + 0.0 + 0.85, 0), (T[15] - 0.1 + 0.88, 20), (char_t(15, "sign off") - 0.03, 12)]


RUMBLE = [(T[7]-0.1, T[9]-0.1, 5)]
