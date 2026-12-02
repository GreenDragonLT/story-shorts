# ---------------------------------------------------------------- story: The Great Stink (1858)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)

FLASH_AT = [T[1] - 0.05]
KICKS = []
RUMBLE = []

RIVER_CLEAN = hexc('#4f7fa8'); RIVER_DIRTY = hexc('#6b5a2e')
STINK = hexc('#9fc23a')

def river(ctx, y, dirt, t, x0=-3000, x1=6000, depth=1600):
    c = mixc(RIVER_CLEAN, RIVER_DIRTY, dirt)
    ctx.rectangle(x0, y, x1-x0, depth)
    g = cairo.LinearGradient(0, y, 0, y+600); g.add_color_stop_rgb(0, *mixc(c, (1, 1, 1), 0.12)); g.add_color_stop_rgb(1, *mixc(c, (0.05, 0.05, 0.15), 0.35))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.35*(1-dirt) + 0.12); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(14):
        xx = ((k*197 + t*40) % 1600) - 300; yy = y + 40 + (k*61 % 400)
        ctx.move_to(xx, yy); ctx.line_to(xx+90, yy); ctx.stroke()
    if dirt > 0.4:  # floating muck blobs
        ctx.set_source_rgba(*hexc('#3d2f18'), clamp((dirt-0.4)*2))
        for k in range(9):
            xx = ((k*233 + t*25) % 1500) - 200; yy = y + 30 + (k*83 % 380)
            ctx.save(); ctx.translate(xx, yy); ctx.scale(1, 0.4); ctx.arc(0, 0, 22 + (k % 3)*8, 0, 6.3); ctx.restore(); ctx.fill()

def wisp(ctx, x, y, L, t, a=1.0, w=12, seed=0):
    if a <= 0: return
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for lw_, col in ((w+8, INK), (w, STINK)):
        ctx.set_source_rgba(*col, a*0.9); ctx.set_line_width(lw_)
        ctx.move_to(x, y)
        for k in range(1, 13):
            ctx.line_to(x + 28*math.sin(k*0.8 + t*3 + seed), y - k*L/12)
        ctx.stroke()

def parliament(ctx, x, gy, s=1.0):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    stone = '#d8c08a'
    # long body
    ctx.rectangle(-700, -420, 1100, 420); fill_ink(ctx, hexc(stone), 5)
    ctx.set_source_rgba(0.15, 0.12, 0.3, 0.15); ctx.rectangle(-700, -420, 1100, 60); ctx.fill()
    for i in range(14):  # gothic windows + pinnacles
        wx = -670 + i*78
        ctx.move_to(wx, -120); ctx.line_to(wx, -300); ctx.line_to(wx+20, -330); ctx.line_to(wx+40, -300); ctx.line_to(wx+40, -120); ctx.close_path()
        fill_ink(ctx, hexc('#3b4a63'), 3)
        ctx.move_to(wx-14, -420); ctx.line_to(wx-6, -470); ctx.line_to(wx+2, -420); ctx.close_path(); fill_ink(ctx, hexc(stone), 3)
    ctx.rectangle(-700, -60, 1100, 60); fill_ink(ctx, hexc('#b8a274'), 4)
    # big square tower (left)
    ctx.rectangle(-860, -820, 220, 820); fill_ink(ctx, hexc(stone), 5)
    ctx.move_to(-880, -820); ctx.line_to(-750, -900); ctx.line_to(-620, -820); ctx.close_path(); fill_ink(ctx, hexc('#4b5a66'), 4)
    for r in range(4): ctx.rectangle(-800, -760 + r*170, 100, 110); fill_ink(ctx, hexc('#3b4a63'), 3)
    # clock tower (right)
    tx = 500
    ctx.rectangle(tx-90, -1250, 180, 1250); fill_ink(ctx, hexc(stone), 5)
    ctx.set_source_rgba(0.15, 0.12, 0.3, 0.18); ctx.rectangle(tx+50, -1250, 40, 1250); ctx.fill()
    ctx.rectangle(tx-110, -1300, 220, 60); fill_ink(ctx, hexc('#c4ab76'), 4)
    ctx.arc(tx, -1150, 70, 0, 6.3); fill_ink(ctx, hexc('#f2ead0'), 5)
    ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.move_to(tx, -1150); ctx.line_to(tx, -1200); ctx.move_to(tx, -1150); ctx.line_to(tx+35, -1150); ctx.stroke()
    ctx.move_to(tx-115, -1300); ctx.line_to(tx, -1560); ctx.line_to(tx+115, -1300); ctx.close_path(); fill_ink(ctx, hexc('#4b5a66'), 5)
    ctx.move_to(tx, -1560); ctx.line_to(tx, -1640); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    for r in range(6): ctx.rectangle(tx-30, -1000 + r*150, 60, 90); fill_ink(ctx, hexc('#3b4a63'), 3)
    ctx.restore()

def embank(ctx, y, x0=-3000, x1=6000):
    ctx.rectangle(x0, y-40, x1-x0, 60); fill_ink(ctx, hexc('#9b9282'), 4)
    ctx.set_source_rgba(0, 0, 0, 0.15)
    for i in range(int(x0), int(x1), 80): ctx.rectangle(i, y-30, 4, 40); ctx.fill()

def kerchief(ctx2, ex, ey, hh):
    rrect(ctx2, ex-hh*0.05, ey-hh*0.05, hh*0.45, hh*0.35, hh*0.06); fill_ink(ctx2, hexc('#f4f1ea'), max(3, hh*0.05), PLUM)

def suitcase(ctx2, ex, ey, hh):
    rrect(ctx2, ex-hh*0.35, ey, hh*0.7, hh*0.5, hh*0.06); fill_ink(ctx2, hexc('#7a4a2c'), max(3, hh*0.05), PLUM)

def sky_day(): pass

def bg_room(ctx, wall='#6b8a6a'):
    ctx.set_source_rgb(*hexc(wall)); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
    ctx.set_source_rgba(0, 0, 0, 0.12)
    for i in range(-10, 30): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()

# ---------------------------------------------------------------- shots
def s_hook(ctx, t, lt):
    gy = 1250
    cam = (1.05 + lt*0.03, -40 - lt*60, 0)
    layer(ctx, cam, 0.2, lambda: sky(ctx, '#3e7fd2', '#d9d4a8', -400, 1300))
    def mid():
        parliament(ctx, 640, gy, 0.75)
        for k in range(6): wisp(ctx, -300 + k*280, gy+520, 700, t, 0.85, seed=k)
        river(ctx, gy+380, 0.9, t)
        embank(ctx, gy+380)
        street(ctx, gy, '#a09684', -3000, 6000)
        ctx.rectangle(-3000, gy+20, 9000, 340); fill_ink(ctx, hexc('#a09684'), 3)
        for i, (hat, coat) in enumerate([('top', '#2d3142'), ('topm', '#3d2d42'), ('bowlerm', '#2d4238'), ('top', '#42302d')]):
            x = 760 - i*170 - lt*(380 + i*15)
            shadow(ctx, x, gy+250, 55)
            person(ctx, x, gy+250, 330, coat, hat, 'scared', run=lt*13 + i*1.3, lean=-0.15,
                   arms=(-0.6 + 0.6*math.sin(lt*13 + i), 2.6) if i % 2 else None, prop=suitcase if i % 2 == 0 else kerchief)
    layer(ctx, cam, 1.0, mid)

def s_setting(ctx, t, lt):
    gy = 1150
    k = sstep(lt/4.5)
    cam = (lerp(1.35, 1.0, k), lerp(-260, 0, k), lerp(260, 0, k))
    layer(ctx, cam, 0.15, lambda: (sky(ctx, '#3e7fd2', '#b8d0ec', -600, 1300), cloud(ctx, 100, 200, 1.2), cloud(ctx, 760, 120, 0.9)))
    def far():
        for kk in range(-6, 14):
            ctx.rectangle(kk*160 - 300, gy - 260 - (kk*53 % 140), 150, 300); fill_ink(ctx, hexc('#a9bad1'), 3)
        ctx.arc(250, gy-380, 110, math.pi, 2*math.pi); fill_ink(ctx, hexc('#a9bad1'), 3)  # dome on skyline
    layer(ctx, cam, 0.4, far)
    def mid():
        parliament(ctx, 560, gy, 0.6)
        river(ctx, gy+40, 0.15, t)
        # boats
        for i in range(3):
            bx = (-200 + i*480 + lt*35*(1 if i % 2 else -1)); by = gy + 260 + i*140
            ctx.move_to(bx-110, by-30); ctx.line_to(bx+110, by-30); ctx.line_to(bx+80, by+20); ctx.line_to(bx-80, by+20); ctx.close_path(); fill_ink(ctx, hexc('#7a4a2c'), 4)
            ctx.move_to(bx, by-30); ctx.line_to(bx, by-200); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
            ctx.move_to(bx+4, by-190); ctx.line_to(bx+90, by-50); ctx.line_to(bx+4, by-50); ctx.close_path(); fill_ink(ctx, hexc('#f1e8d2'), 4)
        # crowded bridge in foreground
        ctx.rectangle(-1000, gy+760, 3200, 70); fill_ink(ctx, hexc('#9b9282'), 5)
        for a in range(-3, 6):
            ctx.arc(a*360 + 180, gy+830+160, 160, math.pi, 2*math.pi); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
        cols = ['#41506b', '#7a4a6b', '#3d6b52', '#a65b3c', '#5c7fa3', '#c9665a']
        hats = ['cap', 'bonnet', 'bowler', 'top', 'cap', 'bonnet']
        for i in range(11):
            x = -150 + i*125 + ((lt*50*(1 if i % 2 else -1)) % 125)
            person(ctx, x, gy+770, 190, cols[i % 6], hats[i % 6], 'smile' if i % 3 == 0 else 'neutral', run=lt*6 + i, lean=0.02)
    layer(ctx, cam, 1.0, mid)

def s_pipes(ctx, t, lt):
    gy = 1000
    dirt = sstep(lt/4.5)
    cam = (1.02 + lt*0.03, 0, 60)
    layer(ctx, cam, 0.2, lambda: sky(ctx, '#3e7fd2', '#b8d0ec', -600, 1100))
    def mid():
        cols = ['#a85a45', '#e6d3a8', '#c99a4a', '#b8683f']
        for k in range(4): house(ctx, -40 + k*290, gy, 280, 560 + (k*53 % 140), cols[k % 4], seed=k+90)
        # ground cutaway
        ctx.rectangle(-1000, gy, 3200, 900); fill_ink(ctx, hexc('#6b5440'), 5)
        ctx.set_source_rgba(0, 0, 0, 0.12)
        for i in range(40): ctx.arc((i*137) % 1300 - 100, gy + 60 + (i*71 % 700), 10 + i % 3*6, 0, 6.3); ctx.fill()
        street(ctx, gy, '#8d8478', -1000, 2200) if False else None
        river(ctx, gy+900, dirt*0.9, t, depth=900)
        for k in range(4):
            px = 60 + k*290
            # cesspit
            rrect(ctx, px-60, gy+120, 120, 160, 20); fill_ink(ctx, hexc('#4a3a22'), 4)
            ctx.set_source_rgb(*INK); ctx.set_line_width(34)
            ctx.move_to(px, gy-40); ctx.line_to(px, gy+120); ctx.move_to(px, gy+280); ctx.line_to(px, gy+500 + k*60); ctx.line_to(px + 180, gy+880); ctx.stroke()
            ctx.set_source_rgb(*hexc('#7d8790')); ctx.set_line_width(22)
            ctx.move_to(px, gy-40); ctx.line_to(px, gy+120); ctx.move_to(px, gy+280); ctx.line_to(px, gy+500 + k*60); ctx.line_to(px + 180, gy+880); ctx.stroke()
            # blobs travelling down
            for j in range(2):
                u = (lt*0.6 + j*0.5 + k*0.23) % 1
                if u < 0.5: bx, by = px, lerp(gy+280, gy+500+k*60, u/0.5)
                else: bx, by = lerp(px, px+180, (u-0.5)/0.5), lerp(gy+500+k*60, gy+880, (u-0.5)/0.5)
                ctx.set_source_rgb(*hexc('#4a3412')); ctx.arc(bx, by, 11, 0, 6.3); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_drink(ctx, t, lt):
    gy = 1250
    cam = (1.2 + lt*0.05, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky(ctx, '#3e7fd2', '#b8d0ec', -600, 1300))
    def mid():
        river(ctx, gy+60, 0.9, t)
        embank(ctx, gy+60)
        ctx.rectangle(-1000, gy-200, 3200, 220); fill_ink(ctx, hexc('#a09684'), 4)
        def cup(ctx2, ex, ey, hh):
            ctx2.move_to(ex-26, ey-46); ctx2.line_to(ex+26, ey-46); ctx2.line_to(ex+18, ey+8); ctx2.line_to(ex-18, ey+8); ctx2.close_path(); fill_ink(ctx2, hexc('#e9e4d8'), 4)
            ctx2.rectangle(ex-22, ey-42, 44, 10); ctx2.set_source_rgb(*hexc('#6b5a2e')); ctx2.fill()
        person(ctx, 560, gy+20, 620, '#5c7fa3', 'cap', 'smile', arms=(-0.3, -2.75), prop=cup, blink=(lt > 0.8 and lt < 0.95))
        # bucket
        ctx.move_to(220, gy-70); ctx.line_to(330, gy-70); ctx.line_to(315, gy+20); ctx.line_to(235, gy+20); ctx.close_path(); fill_ink(ctx, hexc('#9aa3ad'), 4)
        ctx.rectangle(230, gy-68, 90, 14); ctx.set_source_rgb(*hexc('#6b5a2e')); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_heat(ctx, t, lt):
    gy = 1300
    heat = sstep(lt/2.5)
    cam = (1.05 + lt*0.04, 0, 0)
    def skyf():
        sky(ctx, '#ffb86b', '#f6d9a8', -600, 1300)
        r = 160 + 60*heat
        g = cairo.RadialGradient(780, 380, r*0.5, 780, 380, r*2.2); g.add_color_stop_rgba(0, 1, 0.9, 0.5, 0.7); g.add_color_stop_rgba(1, 1, 0.9, 0.5, 0)
        ctx.set_source(g); ctx.arc(780, 380, r*2.2, 0, 6.3); ctx.fill()
        ctx.arc(780, 380, r, 0, 6.3); fill_ink(ctx, hexc('#ffd36a'), 5)
    layer(ctx, cam, 0.2, skyf)
    def mid():
        river(ctx, gy, 0.95, t)
        # bubbles
        for k in range(12):
            ph = (lt*1.3 + k*0.37) % 1
            bx = 60 + (k*97 % 960); by = gy + 80 + (k*53 % 500)
            ctx.arc(bx, by, 10 + 22*ph, 0, 6.3); ctx.set_source_rgba(*hexc('#8a7a3e'), 1 - ph); ctx.fill_preserve()
            ctx.set_source_rgba(*INK, 1 - ph); ctx.set_line_width(4); ctx.stroke()
        for k in range(5): wisp(ctx, 100 + k*220, gy+40, 300 + 400*heat, t, heat, seed=k*2)
        # thermometer
        rrect(ctx, 120, 300, 90, 620, 45); fill_ink(ctx, hexc('#f4f1ea'), 6)
        ctx.arc(165, 930, 75, 0, 6.3); fill_ink(ctx, hexc('#d6402e'), 6)
        lvl = lerp(150, 560, heat)
        rrect(ctx, 145, 900 - lvl, 40, lvl, 20); ctx.set_source_rgb(*hexc('#d6402e')); ctx.fill()
        ctx.set_source_rgb(*INK); ctx.set_line_width(4)
        for j in range(8): ctx.move_to(195, 380 + j*65); ctx.line_to(210, 380 + j*65); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def chamber(ctx, curtain_wet=0.0, t=0.0, leak=0.0):
    bg_room(ctx, '#7a6a4e')
    # tall gothic windows with curtains
    for wx in (90, 400, 710):
        ctx.move_to(wx, 1000); ctx.line_to(wx, 300); ctx.line_to(wx+140, 160); ctx.line_to(wx+280, 300); ctx.line_to(wx+280, 1000); ctx.close_path()
        fill_ink(ctx, hexc('#9fc0d8'), 6)
        for s in (0, 1):
            cx0 = wx + s*150
            col = mixc(hexc('#a8333a'), hexc('#e8e2d0'), curtain_wet*0.6)
            ctx.move_to(cx0, 280)
            for j in range(6): ctx.line_to(cx0 + j*26 + 13, 300 + (j % 2)*20)
            ctx.line_to(cx0 + 130, 1010); ctx.line_to(cx0, 1010); ctx.close_path(); fill_ink(ctx, col, 4)
            ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(5)
            for j in range(1, 5): ctx.move_to(cx0 + j*26, 310); ctx.line_to(cx0 + j*26, 1000); ctx.stroke()
            if curtain_wet > 0:
                for j in range(4):
                    ph = (t*1.5 + j*0.25 + s*0.1) % 1
                    ctx.set_source_rgba(0.95, 0.97, 1, curtain_wet); ctx.arc(cx0 + 20 + j*30, 1010 + ph*200, 7, 0, 6.3); ctx.fill()
        if leak > 0:
            for k in range(2): wisp(ctx, wx + 80 + k*120, 1000, 700*leak, t, clamp(leak*2), seed=wx + k)
    # green benches
    ctx.rectangle(-1000, 1350, 3000, 700); fill_ink(ctx, hexc('#5a3a26'), 5)

def s_curtains(ctx, t, lt):
    cam = (1.0 + lt*0.04, 0, 0)
    wet = sstep((lt - 1.0)/1.6)
    def mid():
        chamber(ctx, wet, t)
        # worker on ladder sloshing a bucket
        ctx.set_source_rgb(*INK); ctx.set_line_width(9)
        for xx in (560, 620): ctx.move_to(xx-40, 1400); ctx.line_to(xx, 600); ctx.stroke()
        for j in range(9): ctx.move_to(522 + j*4.5, 1400 - j*90); ctx.line_to(582 + j*4.5, 1400 - j*90); ctx.stroke()
        def bucket(ctx2, ex, ey, hh):
            ctx2.save(); ctx2.translate(ex, ey); ctx2.rotate(-0.9 + 0.3*math.sin(lt*6))
            ctx2.move_to(-30, -30); ctx2.line_to(30, -30); ctx2.line_to(22, 30); ctx2.line_to(-22, 30); ctx2.close_path(); fill_ink(ctx2, hexc('#9aa3ad'), 4)
            ctx2.restore()
            if lt > 0.8:
                ctx2.set_source_rgba(0.9, 0.95, 1, 0.8)
                for k in range(5): ctx2.arc(ex - 40 - k*22, ey - 10 + k*14 + 10*math.sin(lt*8 + k), 9, 0, 6.3); ctx2.fill()
        person(ctx, 590, 900, 420, '#a65b3c', 'cap', 'stern', arms=(-0.5, -2.2), prop=bucket, look=-1)
        # MPs on bench
        for i, (x, hat) in enumerate([(160, 'top'), (420, 'topm'), (860, 'bowlerm')]):
            person(ctx, x, 1700, 520, ['#2d3142', '#3d2d42', '#2d4238'][i], hat, 'sniff', legs_hidden=1, look=0.5)
        ctx.rectangle(-1000, 1520, 3000, 500); fill_ink(ctx, hexc('#3f6b4a'), 5)
        ctx.rectangle(-1000, 1520, 3000, 40); fill_ink(ctx, hexc('#2f5238'), 4)
    layer(ctx, cam, 1.0, mid)

def s_fail(ctx, t, lt):
    cam = (1.06 + lt*0.04, 0, 0)
    leak = sstep(lt/1.2)
    ru = char_t(6, "Lawmakers") - T[6]
    def mid():
        chamber(ctx, 1.0, t, leak)
        ctx.rectangle(-1000, 1520, 3000, 500); fill_ink(ctx, hexc('#3f6b4a'), 5)
        for i, (x0, hat, coat) in enumerate([(200, 'top', '#2d3142'), (500, 'topm', '#3d2d42'), (820, 'bowlerm', '#2d4238')]):
            if lt < ru:
                person(ctx, x0, 1700, 520, coat, hat, 'shock', legs_hidden=1)
            else:
                u = lt - ru
                x = x0 - u*(700 + i*60)
                shadow(ctx, x, 1750, 60)
                person(ctx, x, 1750, 560, coat, hat, 'scared', run=u*13 + i, lean=-0.15, arms=(0.5*math.sin(u*13), -2.75), prop=kerchief)
    layer(ctx, cam, 1.0, mid)

def s_move(ctx, t, lt):
    gy = 1450
    cam = (1.1 + lt*0.04, lt*120, 0)
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#3e7fd2', '#b8d0ec', -600, 1500), cloud(ctx, 300, 300, 1.0)))
    def far():
        ctx.move_to(-2000, gy-150)
        for i in range(30): ctx.line_to(-2000 + i*200, gy - 150 - 120*math.sin(i*0.7)**2)
        ctx.line_to(4000, gy); ctx.line_to(-2000, gy); ctx.close_path(); fill_ink(ctx, hexc('#8fb07a'), 4)
    layer(ctx, cam, 0.5, far)
    def mid():
        ctx.rectangle(-2000, gy, 6000, 900); fill_ink(ctx, hexc('#b89a6a'), 5)
        x = 300 + lt*260
        # cart with a throne and papers
        for wx in (x-120, x+120):
            ctx.arc(wx, gy-10, 70, 0, 6.3); fill_ink(ctx, hexc('#7a4a2c'), 6)
            ctx.set_source_rgb(*INK); ctx.set_line_width(5)
            for a in range(4): ctx.move_to(wx, gy-10); ctx.line_to(wx + 60*math.cos(a*0.785 + lt*3), gy-10 + 60*math.sin(a*0.785 + lt*3)); ctx.stroke()
        ctx.rectangle(x-200, gy-150, 400, 90); fill_ink(ctx, hexc('#a0703e'), 5)
        ctx.rectangle(x-80, gy-420, 160, 270); fill_ink(ctx, hexc('#7a2f3a'), 5)
        ctx.rectangle(x-110, gy-470, 220, 60); fill_ink(ctx, hexc('#d9b45a'), 4)
        for k in range(3): ctx.rectangle(x+100, gy-190 - k*30, 90, 26); fill_ink(ctx, hexc('#f1e8d2'), 3)
        for i, (dx, hat, coat) in enumerate([(-330, 'top', '#2d3142'), (-450, 'topm', '#3d2d42')]):
            person(ctx, x + dx, gy+40, 360, coat, hat, 'strain', run=lt*7 + i*2, lean=0.25, arms=(1.4, 1.0))
        # direction signpost
        ctx.rectangle(980, gy-420, 24, 420); fill_ink(ctx, hexc('#7a4a2c'), 4)
        ctx.move_to(900, gy-400); ctx.line_to(1150, gy-400); ctx.line_to(1200, gy-350); ctx.line_to(1150, gy-300); ctx.line_to(900, gy-300); ctx.close_path(); fill_ink(ctx, hexc('#e6d3a8'), 4)
    layer(ctx, cam, 1.0, mid)

def s_lime(ctx, t, lt):
    gy = 1100
    cam = (1.15 + lt*0.04, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky(ctx, '#3e7fd2', '#d9d4a8', -600, 1300))
    def mid():
        river(ctx, gy, 0.9, t)
        for k in range(4): wisp(ctx, 120 + k*260, gy+60, 500, t, 0.7, seed=k)
        bx = 520; by = gy + 120 + 10*math.sin(t*2)
        ctx.move_to(bx-380, by-60); ctx.line_to(bx+380, by-60); ctx.line_to(bx+300, by+80); ctx.line_to(bx-300, by+80); ctx.close_path(); fill_ink(ctx, hexc('#6a4a2c'), 6)
        ctx.rectangle(bx-380, by-80, 760, 30); fill_ink(ctx, hexc('#8a6a44'), 4)
        for k in range(3): rrect(ctx, bx+80 + k*90, by-170, 80, 100, 14); fill_ink(ctx, hexc('#e9e4d8'), 4)
        def sack(ctx2, ex, ey, hh):
            ctx2.save(); ctx2.translate(ex, ey); ctx2.rotate(-0.8 + 0.4*math.sin(lt*4))
            rrect(ctx2, -40, -60, 80, 100, 16); fill_ink(ctx2, hexc('#e9e4d8'), 4); ctx2.restore()
        person(ctx, bx-120, by-60, 380, '#41506b', 'cap', 'stern', arms=(-0.4, -1.6), prop=sack, look=-1)
        # white powder clouds splashing
        for k in range(6):
            ph = (lt*0.8 + k/6) % 1
            ctx.arc(bx-320 - ph*200 + k*20, by + 40 - ph*120, 30 + ph*90, 0, 6.3); ctx.set_source_rgba(0.97, 0.97, 0.95, 0.75*(1-ph)); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_lucky(ctx, t, lt):
    tu = T[10] - T[9]
    cam = (1.12 + lt*0.03, 0, 0)
    unl = lt > tu
    def mid():
        bg_room(ctx, '#7a6a4e')
        # window with the river behind, stink pouring in
        ctx.rectangle(140, 220, 800, 700); fill_ink(ctx, hexc('#c9b98a'), 6)
        ctx.save(); rrect(ctx, 170, 250, 740, 640, 0); ctx.clip()
        sky(ctx, '#3e7fd2', '#d9d4a8', 250, 900); river(ctx, 640, 0.9, t)
        ctx.restore()
        for k in range(4): wisp(ctx, 260 + k*170, 900, 600 if not unl else 900, t, 0.8 if not unl else 1.0, w=14 if not unl else 22, seed=k)
        ctx.rectangle(-1000, 1350, 3000, 700); fill_ink(ctx, hexc('#3f6b4a'), 5)
        faces = ['sniff', 'sniff', 'sniff'] if not unl else ['strain', 'shock', 'strain']
        for i, (x, hat) in enumerate([(200, 'top'), (540, 'topm'), (880, 'bowlerm')]):
            person(ctx, x, 1700, 560, ['#2d3142', '#3d2d42', '#2d4238'][i], hat, faces[i], legs_hidden=1, lean=0.04*math.sin(t*2 + i))
        if unl:  # sickly green tint grows
            ctx.set_source_rgba(*STINK, 0.18*clamp((lt - tu)/1.5)); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def s_trash(ctx, t, lt):
    gy = 1400
    cam = (1.1 + lt*0.035, 0, 0)
    tg = char_t(11, "into gas") - T[11]
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#ffb86b', '#f6d9a8', -600, 1500), ctx.arc(850, 300, 120, 0, 6.3), fill_ink(ctx, hexc('#ffd36a'), 5)))
    def mid():
        ctx.rectangle(-1000, gy-700, 3000, 700); fill_ink(ctx, hexc('#b8683f'), 5)
        ctx.set_source_rgba(0, 0, 0, 0.12)
        for r in range(10):
            for c in range(14): ctx.rectangle(c*90 - 60 + (r % 2)*45, gy - 700 + r*70, 84, 64); ctx.fill()
        ctx.rectangle(-1000, gy, 3000, 900); fill_ink(ctx, hexc('#8d8478'), 5)
        cx = 420
        # can body
        ctx.move_to(cx-200, gy-560); ctx.line_to(cx+200, gy-560); ctx.line_to(cx+170, gy); ctx.line_to(cx-170, gy); ctx.close_path(); fill_ink(ctx, hexc('#8a9099'), 6)
        ctx.set_source_rgba(0, 0, 0, 0.2); ctx.set_line_width(6)
        for j in range(1, 5): ctx.move_to(cx-200 + j*80, gy-540); ctx.line_to(cx-170 + j*68, gy-20); ctx.stroke()
        # rattling lid
        lift = 0 if lt < tg - 1 else 40 + 25*abs(math.sin(lt*12))
        ctx.save(); ctx.translate(cx, gy-570 - lift); ctx.rotate(0.08*math.sin(lt*12) if lift else 0)
        ctx.save(); ctx.scale(1, 0.18); ctx.arc(0, 0, 230, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#9aa3ad'), 6)
        rrect(ctx, -40, -60, 80, 40, 12); fill_ink(ctx, hexc('#9aa3ad'), 5)
        ctx.restore()
        # little bacteria critters dancing on the rim
        for k in range(5):
            bx = cx - 160 + k*80; by = gy - 590 - lift*0.5 + 14*math.sin(lt*10 + k)
            ctx.arc(bx, by, 26, 0, 6.3); fill_ink(ctx, hexc('#7fbf3a'), 4)
            ctx.set_source_rgb(*INK); ctx.arc(bx-8, by-4, 4, 0, 6.3); ctx.fill(); ctx.arc(bx+8, by-4, 4, 0, 6.3); ctx.fill()
        if lt > tg - 1:
            for k in range(3): wisp(ctx, cx - 120 + k*120, gy-600, 600, t, clamp((lt - tg + 1)*2), w=16, seed=k)
        person(ctx, 860, gy+60, 560, '#7a4a6b', 'bonnet', 'strain' if lt > tg - 1 else 'neutral', arms=(-0.3, -2.75) if lt > tg - 1 else None, prop=kerchief if lt > tg - 1 else None, look=-1)
    layer(ctx, cam, 1.0, mid)

def s_bigtrash(ctx, t, lt):
    gy = 1150
    k = sstep(lt/2.2)
    cam = (lerp(1.6, 0.95, k), 0, lerp(-200, 0, k))
    layer(ctx, cam, 0.2, lambda: sky(ctx, '#ffb86b', '#f6d9a8', -900, 1300))
    def mid():
        cols = ['#a85a45', '#e6d3a8', '#c99a4a', '#b8683f']
        for j in range(-3, 6): house(ctx, j*300, gy, 290, 560 + (j*53 % 160), cols[j % 4], seed=j+120)
        river(ctx, gy+40, 0.95, t)
        ctx.rectangle(-1000, gy+700, 3000, 900); fill_ink(ctx, hexc('#a09684'), 5)
        # giant can lid hovering over the river
        lid_y = gy - 200 - 30*abs(math.sin(lt*6))
        ctx.save(); ctx.translate(540, lid_y); ctx.rotate(0.05*math.sin(lt*6))
        ctx.save(); ctx.scale(1, 0.14); ctx.arc(0, 0, 900, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#9aa3ad'), 8)
        rrect(ctx, -80, -90, 160, 60, 16); fill_ink(ctx, hexc('#9aa3ad'), 6)
        ctx.restore()
        for j in range(8): wisp(ctx, -200 + j*190, gy+200, 1300, t, 0.95, w=26, seed=j)
    layer(ctx, cam, 1.0, mid)

def s_sad(ctx, t, lt):
    gy = 1350
    cam = (1.0 + lt*0.025, 0, 0)
    def skyf():
        sky(ctx, '#23264f', '#7a5f86', -600, 1400)
        for i in range(30):
            ctx.set_source_rgba(1, 1, 0.9, 0.8); ctx.arc((i*173) % 1080, (i*97) % 800, 3, 0, 6.3); ctx.fill()
    layer(ctx, cam, 0.2, skyf)
    def mid():
        cols = ['#5d4652', '#7d7684', '#6b5f58', '#6a4e4c']
        for k in range(-2, 5): house(ctx, k*330, gy, 320, 600 + (k*53 % 160), cols[k % 4], lit=(k % 2 == 0), seed=k+60)
        street(ctx, gy, '#5d5868')
        # old street water pump, still
        px = 540
        rrect(ctx, px-45, gy-420, 90, 440, 20); fill_ink(ctx, hexc('#2f3a4a'), 5)
        ctx.arc(px, gy-430, 55, math.pi, 2*math.pi); ctx.close_path(); fill_ink(ctx, hexc('#2f3a4a'), 5)
        ctx.move_to(px+45, gy-300); ctx.line_to(px+150, gy-280); ctx.set_source_rgb(*INK); ctx.set_line_width(22); ctx.stroke()
        ctx.move_to(px-30, gy-360); ctx.line_to(px-170, gy-470); ctx.set_source_rgb(*INK); ctx.set_line_width(18); ctx.stroke()
        ctx.move_to(px+150, gy-280); ctx.line_to(px+150, gy-200); ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke()
        # lamp light
        g = cairo.RadialGradient(860, gy-540, 10, 860, gy-540, 280); g.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.55); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
        ctx.set_source(g); ctx.arc(860, gy-540, 280, 0, 6.3); ctx.fill()
        ctx.rectangle(850, gy-520, 20, 540); fill_ink(ctx, hexc('#2a2a33'), 4)
        rrect(ctx, 825, gy-580, 70, 70, 10); fill_ink(ctx, hexc('#ffd27a'), 4)
        # a single bunch of flowers at the pump
        for k in range(3):
            ctx.arc(px - 40 + k*30, gy+10, 16, 0, 6.3); fill_ink(ctx, hexc(['#e8e2d0', '#c9665a', '#e8e2d0'][k]), 3)
    layer(ctx, cam, 1.0, mid)

def s_plan(ctx, t, lt):
    tb = char_t(14, "Engineer") - T[14]
    if lt < tb - 0.1:
        cam = (1.1 + lt*0.04, 0, 0)
        def mid():
            bg_room(ctx, '#7a6a4e')
            ctx.rectangle(-200, 1250, 1480, 900); fill_ink(ctx, hexc('#5a3a26'), 6)
            ctx.save(); ctx.translate(500, 1200); ctx.rotate(-0.04)
            ctx.rectangle(-300, -420, 520, 420); fill_ink(ctx, hexc('#f1e8d2'), 5)
            ctx.set_source_rgba(*INK, 0.6); ctx.set_line_width(5)
            for i in range(7): ctx.move_to(-250, -370 + i*48); ctx.line_to(-250 + 300 + (i*53 % 120), -370 + i*48); ctx.stroke()
            ts2 = 1.3
            if lt > ts2:  # red wax seal stamped
                a = clamp((lt - ts2)*6)
                ctx.arc(110, -90, 60, 0, 6.3); ctx.set_source_rgba(*hexc('#b8302a'), a); ctx.fill_preserve(); ctx.set_source_rgba(*INK, a); ctx.set_line_width(5); ctx.stroke()
            ctx.restore()
            ar = -1.3 if lt < 1.3 else -0.2
            def stamp(ctx2, ex, ey, hh):
                ctx2.rectangle(ex-14, ey-60, 28, 70); fill_ink(ctx2, hexc('#7a4a2c'), 4)
                rrect(ctx2, ex-40, ey+5, 80, 40, 8); fill_ink(ctx2, hexc('#b8302a'), 4)
            person(ctx, 860, 1650, 760, '#2d3142', 'topm', 'stern', arms=(0.2, ar), legs_hidden=1, look=-1, prop=stamp)
        layer(ctx, cam, 1.0, mid)
        return
    l2 = lt - tb + 0.1
    cam = (1.0 + l2*0.05, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#3a2a24')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        # brick tunnel in perspective: concentric rings
        for r in range(9, 0, -1):
            rad = 120 + r*95
            ctx.arc(540, 900, rad, 0, 6.3)
            fill_ink(ctx, mixc(hexc('#a85a45'), hexc('#3a2a24'), 1 - r/9*0.85), 4)
            ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(3)
            for a in range(24):
                an = a*math.pi/12 + r*0.13
                ctx.move_to(540 + math.cos(an)*(rad - 95), 900 + math.sin(an)*(rad - 95)); ctx.line_to(540 + math.cos(an)*rad, 900 + math.sin(an)*rad); ctx.stroke()
        ctx.arc(540, 900, 120, 0, 6.3); ctx.set_source_rgb(0.05, 0.03, 0.03); ctx.fill()
        ctx.rectangle(-1000, 1500, 3000, 900); fill_ink(ctx, hexc('#6b5440'), 5)
        def brick(ctx2, ex, ey, hh):
            ctx2.rectangle(ex-30, ey-22, 60, 30); fill_ink(ctx2, hexc('#b8683f'), 4)
        for i in range(3):
            x = 120 + i*150 + ((l2*120) % 150)
            person(ctx, x, 1560, 320, ['#41506b', '#a65b3c', '#5c7fa3'][i], 'cap', 'strain', run=l2*8 + i, arms=(0.2, -1.4), prop=brick)
        def plans(ctx2, ex, ey, hh):
            ctx2.save(); ctx2.translate(ex, ey); ctx2.rotate(-0.2); ctx2.rectangle(-10, -70, 130, 90); fill_ink(ctx2, hexc('#2f5e9e'), 4); ctx2.restore()
        person(ctx, 860, 1700, 640, '#3d3a46', 'bowlerm', 'smile', arms=(-0.2, -1.3), prop=plans, look=-1)
    layer(ctx, cam, 1.0, mid)

def s_double(ctx, t, lt):
    td = char_t(15, "and then doubled") - T[15]
    tl = char_t(15, "London is") - T[15]
    gy = 820
    k = sstep((lt - tl + 0.3)/1.2)
    cam = (lerp(1.08, 1.0, k) + lt*0.02, 0, lerp(0, -150, k))
    def skyf():
        g = mixc(hexc('#3e7fd2'), hexc('#ffb86b'), k)
        sky(ctx, '#3e7fd2', '#b8d0ec', -600, 900) if k < 0.5 else sky(ctx, '#ffb86b', '#f6d9a8', -600, 900)
    layer(ctx, cam, 0.2, skyf)
    def mid():
        cols = ['#a85a45', '#e6d3a8', '#c99a4a', '#b8683f']
        for j in range(-2, 5): house(ctx, j*300, gy, 290, 520 + (j*53 % 160), cols[j % 4], seed=j+140)
        if k > 0:  # a modern tower block rises behind - the city kept growing
            hgt = 900*k
            ctx.rectangle(560, gy - 520 - hgt, 260, hgt); fill_ink(ctx, hexc('#b8b2a6'), 5)
            for r in range(int(hgt // 90)):
                for c in range(3): ctx.rectangle(585 + c*80, gy - 600 - r*90, 50, 50); fill_ink(ctx, hexc('#ffd27a') if (r + c) % 3 == 0 else hexc('#3b4a63'), 3)
            for j in range(-2, 5): house(ctx, j*300, gy, 290, 520 + (j*53 % 160), cols[j % 4], seed=j+140) if j in (1, 2) else None
        street(ctx, gy, '#8d8478')
        ctx.rectangle(-1000, gy+22, 3000, 1400); fill_ink(ctx, hexc('#6b5440'), 5)
        # pipe cross-section
        cx, cy = 540, gy + 560
        small = 150
        grow = sstep((lt - td)/0.5)
        rad = small*(1 + grow)
        ctx.arc(cx, cy, rad + 34, 0, 6.3); fill_ink(ctx, hexc('#a85a45'), 6)
        ctx.arc(cx, cy, rad, 0, 6.3); fill_ink(ctx, hexc('#2a1d18'), 5)
        # water flowing in the bottom
        lvl = rad*(0.45 + 0.15*k)
        ctx.save(); ctx.arc(cx, cy, rad - 3, 0, 6.3); ctx.clip()
        ctx.rectangle(cx - rad, cy + rad - lvl, 2*rad, lvl); ctx.set_source_rgb(*hexc('#6b5a2e')); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.3); ctx.set_line_width(5)
        for j in range(4): xx = cx - rad + ((j*90 + t*120) % (2*rad)); ctx.move_to(xx, cy + rad - lvl + 12); ctx.line_to(xx + 50, cy + rad - lvl + 12); ctx.stroke()
        ctx.restore()
        if lt < td + 0.3:  # dashed outline of the "needed" size
            ctx.set_dash([18, 14]); ctx.set_source_rgb(1, 1, 1); ctx.set_line_width(6); ctx.arc(cx, cy, small, 0, 6.3); ctx.stroke(); ctx.set_dash([])
        def ruler(ctx2, ex, ey, hh):
            ctx2.save(); ctx2.translate(ex, ey); ctx2.rotate(-0.6); ctx2.rectangle(-10, -150, 26, 170); fill_ink(ctx2, hexc('#f2d06b'), 4); ctx2.restore()
        person(ctx, 900, gy + 20, 420, '#3d3a46', 'bowlerm', 'smile' if lt > td else 'neutral', arms=(-0.2, -1.2), prop=ruler, look=-1)
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_setting), (T[2]-0.1, s_pipes), (T[3]-0.1, s_drink), (T[4]-0.1, s_heat),
         (T[5]-0.1, s_curtains), (T[6]-0.1, s_fail), (T[7]-0.1, s_move), (T[8]-0.1, s_lime),
         (T[9]-0.1, s_lucky), (T[11]-0.1, s_trash), (T[12]-0.1, s_bigtrash), (T[13]-0.1, s_sad),
         (T[14]-0.1, s_plan), (T[15]-0.1, s_double), (END, None)]

KICKS += [(T[6]-0.05, 14), (char_t(6, "Lawmakers") - 0.03, 12), (T[8]+0.3, 10), (T[10]-0.05, 16),
          (char_t(11, "into gas") - 0.6, 9), (T[12]+0.1, 18), (T[14]-0.1+1.3, 20), (char_t(15, "and then doubled") - 0.03, 18)]
RUMBLE = [(T[11]-0.1+0.6, T[11]-0.1+5.0, 3), (T[12]-0.1, T[13]-0.1, 6)]
