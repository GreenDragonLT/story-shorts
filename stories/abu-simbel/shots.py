# ---------------------------------------------------------------- story: Moving Abu Simbel (Egypt, 1964-1968)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)

FLASH_AT = [T[1] - 0.05]
KICKS = []
RUMBLE = []
STONE = hexc('#d9a86c'); STONE_L = hexc('#ebc690'); STONE_D = hexc('#b07a46')
SAND = '#e6c98f'

def dsky(ctx, y0=-600, y1=1500):
    sky(ctx, '#4a8fd6', '#f2dcae', y0, y1)

def sand_ground(ctx, gy, x0=-3000, x1=6000):
    ctx.rectangle(x0, gy, x1-x0, 4000)
    g = cairo.LinearGradient(0, gy, 0, gy+900); g.add_color_stop_rgb(0, *hexc(SAND)); g.add_color_stop_rgb(1, *hexc('#c9a76a'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgba(0.45, 0.33, 0.18, 0.16)
    for k in range(60): ctx.arc(x0 + 300 + (k*173) % 2400, gy + 40 + (k*97 % 700), 5, 0, 6.3); ctx.fill()

def water(ctx, level, t, x0=-3000, x1=6000, a=1.0):
    ctx.rectangle(x0, level, x1-x0, 4000)
    g = cairo.LinearGradient(0, level, 0, level+900); g.add_color_stop_rgba(0, *hexc('#3f86b8'), a); g.add_color_stop_rgba(1, *hexc('#1f4f7a'), a)
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgba(*INK, a); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgba(1, 1, 1, 0.45*a); ctx.set_line_width(6); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(14):
        xx = x0 + 200 + ((k*233 + t*40) % (x1-x0-400)); yy = level + 30 + (k*53 % 160)
        if xx < -300 or xx > 1400: continue
        ctx.move_to(xx, yy); ctx.line_to(xx + 70, yy); ctx.stroke()

def palm(ctx, x, gy, h, t=0.0):
    ctx.move_to(x-12, gy); ctx.curve_to(x-10, gy-h*0.5, x+15, gy-h*0.8, x+20, gy-h); ctx.line_to(x+36, gy-h)
    ctx.curve_to(x+28, gy-h*0.8, x+10, gy-h*0.5, x+14, gy); ctx.close_path(); fill_ink(ctx, hexc('#8a6440'), 4)
    tx, ty = x+28, gy-h
    for k in range(6):
        a = -math.pi/2 + (k-2.5)*0.55 + 0.04*math.sin(t*2 + k)
        ex, ey = tx + math.cos(a)*h*0.45, ty + math.sin(a)*h*0.3 + h*0.12
        mx, my = tx + math.cos(a)*h*0.25, ty + math.sin(a)*h*0.3 - h*0.06
        ctx.move_to(tx, ty); ctx.curve_to(mx, my - 18, ex, ey - 10, ex, ey); ctx.curve_to(ex - 10, ey + 6, mx, my + 18, tx, ty + 4)
        ctx.close_path(); fill_ink(ctx, hexc('#4f8a3a'), 3.5)

def face(ctx, cx, cy, s, col=STONE, lit=0.0):
    """carved pharaoh head: nemes headdress, crown, calm face. s = face half-height-ish"""
    c = mixc(col, hexc('#ffd27a'), lit)
    # nemes flaps
    ctx.move_to(cx - 0.75*s, cy - 0.85*s); ctx.line_to(cx + 0.75*s, cy - 0.85*s)
    ctx.line_to(cx + 1.15*s, cy + 1.0*s); ctx.line_to(cx - 1.15*s, cy + 1.0*s); ctx.close_path()
    fill_ink(ctx, mixc(c, hexc('#7a5230'), 0.25), max(3, s*0.06))
    ctx.set_source_rgba(0.3, 0.18, 0.08, 0.35); ctx.set_line_width(max(2, s*0.05))
    for k in range(1, 7):
        yy = cy - 0.85*s + k*0.26*s; ww = 0.75*s + (yy - (cy - 0.85*s))/(1.85*s)*0.4*s
        ctx.move_to(cx - ww, yy); ctx.line_to(cx - 0.5*s, yy); ctx.move_to(cx + 0.5*s, yy); ctx.line_to(cx + ww, yy); ctx.stroke()
    # crown
    ctx.move_to(cx - 0.42*s, cy - 0.8*s); ctx.curve_to(cx - 0.45*s, cy - 1.5*s, cx - 0.2*s, cy - 1.75*s, cx, cy - 1.75*s)
    ctx.curve_to(cx + 0.2*s, cy - 1.75*s, cx + 0.45*s, cy - 1.5*s, cx + 0.42*s, cy - 0.8*s); ctx.close_path()
    fill_ink(ctx, mixc(c, (1, 1, 1), 0.12), max(3, s*0.06))
    # beard
    rrect(ctx, cx - 0.12*s, cy + 0.55*s, 0.24*s, 0.5*s, 0.08*s); fill_ink(ctx, mixc(c, hexc('#7a5230'), 0.3), max(2.5, s*0.05))
    # face
    ctx.save(); ctx.translate(cx, cy); ctx.scale(0.55*s, 0.68*s); ctx.arc(0, 0, 1, 0, 2*math.pi); ctx.restore()
    fill_ink(ctx, mixc(c, (1, 1, 1), 0.1), max(3, s*0.06))
    ctx.set_source_rgb(*hexc('#4a2e1a')); ctx.set_line_width(max(2, s*0.045)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for sd in (-1, 1):
        ex = cx + sd*0.22*s; ey = cy - 0.1*s
        ctx.move_to(ex - 0.13*s, ey); ctx.curve_to(ex - 0.05*s, ey - 0.08*s, ex + 0.05*s, ey - 0.08*s, ex + 0.13*s, ey)
        ctx.curve_to(ex + 0.05*s, ey + 0.06*s, ex - 0.05*s, ey + 0.06*s, ex - 0.13*s, ey); ctx.stroke()
        ctx.arc(ex, ey - 0.01*s, 0.035*s, 0, 6.3); ctx.fill()
        ctx.move_to(ex - 0.15*s, ey - 0.16*s); ctx.curve_to(ex - 0.05*s, ey - 0.21*s, ex + 0.05*s, ey - 0.21*s, ex + 0.15*s, ey - 0.15*s); ctx.stroke()
    ctx.move_to(cx, cy - 0.05*s); ctx.line_to(cx - 0.07*s, cy + 0.22*s); ctx.line_to(cx + 0.06*s, cy + 0.24*s); ctx.stroke()
    ctx.move_to(cx - 0.15*s, cy + 0.38*s); ctx.curve_to(cx - 0.05*s, cy + 0.43*s, cx + 0.05*s, cy + 0.43*s, cx + 0.15*s, cy + 0.38*s); ctx.stroke()

def colossus(ctx, x, gy, hgt, lit=0.0, col=STONE):
    u = hgt/10.0
    c = mixc(col, hexc('#ffd27a'), lit)
    lw = max(3, u*0.12)
    ctx.save(); ctx.translate(x, gy)
    rrect(ctx, -1.9*u, -6.0*u, 3.8*u, 5.0*u, 0.2*u); fill_ink(ctx, mixc(c, STONE_D, 0.45), lw)        # throne
    ctx.rectangle(-1.8*u, -1.0*u, 3.6*u, 1.0*u); fill_ink(ctx, mixc(c, STONE_D, 0.3), lw)              # pedestal
    for sx in (-1.05, 0.15):
        ctx.rectangle(sx*u, -4.1*u, 0.9*u, 3.1*u); fill_ink(ctx, c, lw)                               # shins
        ctx.save(); ctx.translate((sx + 0.5)*u, -1.05*u); ctx.scale(1, 0.4); ctx.arc(0, 0, 0.55*u, math.pi, 2*math.pi); ctx.restore(); fill_ink(ctx, c, lw)
    rrect(ctx, -1.2*u, -4.9*u, 2.4*u, 1.0*u, 0.2*u); fill_ink(ctx, c, lw)                             # lap
    ctx.move_to(-1.0*u, -4.8*u); ctx.line_to(1.0*u, -4.8*u); ctx.line_to(1.3*u, -7.3*u); ctx.line_to(-1.3*u, -7.3*u); ctx.close_path()
    fill_ink(ctx, c, lw)                                                                             # torso
    ctx.set_source_rgba(0.3, 0.18, 0.08, 0.3); ctx.set_line_width(lw*0.7)
    ctx.move_to(-0.9*u, -6.6*u); ctx.curve_to(-0.3*u, -6.3*u, 0.3*u, -6.3*u, 0.9*u, -6.6*u); ctx.stroke()  # collar
    for sd in (-1, 1):                                                                               # arms resting on knees
        ctx.move_to(sd*1.3*u, -7.1*u); ctx.line_to(sd*1.45*u, -5.4*u); ctx.line_to(sd*0.75*u, -4.5*u)
        ctx.set_source_rgb(*INK); ctx.set_line_width(0.62*u); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke_preserve()
        ctx.set_source_rgb(*c); ctx.set_line_width(0.62*u - 2*lw); ctx.stroke()
    face(ctx, 0, -8.15*u, 0.95*u, col, lit)
    ctx.restore()

def facade(ctx, cx, gy, s=1.0, lit=0.0, grid=0.0, door_glow=0.0, cliff=True):
    """the Great Temple front cut into a cliff: four seated colossi and a door"""
    if cliff:
        ctx.move_to(cx - 900*s, gy); ctx.line_to(cx - 760*s, gy - 760*s); ctx.line_to(cx - 400*s, gy - 900*s); ctx.line_to(cx + 300*s, gy - 930*s)
        ctx.line_to(cx + 780*s, gy - 800*s); ctx.line_to(cx + 940*s, gy); ctx.close_path()
        g = cairo.LinearGradient(0, gy - 930*s, 0, gy); g.add_color_stop_rgb(0, *hexc('#d39a5c')); g.add_color_stop_rgb(1, *hexc('#a8703e'))
        ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ctx.set_source_rgba(0.3, 0.15, 0.05, 0.2); ctx.set_line_width(4)
        for k in range(8):
            xx = cx + (-820 + k*230)*s; ctx.move_to(xx, gy - 700*s); ctx.line_to(xx + 40*s, gy - 400*s); ctx.stroke()
    # carved recess
    ctx.move_to(cx - 470*s, gy); ctx.line_to(cx - 440*s, gy - 720*s); ctx.line_to(cx + 440*s, gy - 720*s); ctx.line_to(cx + 470*s, gy); ctx.close_path()
    fill_ink(ctx, mixc(STONE, STONE_D, 0.25), 5)
    # top frieze bumps
    for k in range(15):
        ctx.arc(cx + (-400 + k*57)*s, gy - 735*s, 16*s, math.pi, 2*math.pi); fill_ink(ctx, STONE_L, 3)
    # door
    rrect(ctx, cx - 45*s, gy - 230*s, 90*s, 230*s, 6*s); fill_ink(ctx, mixc(hexc('#2a1a12'), hexc('#ffcf6a'), door_glow), 5)
    for x in (-330, -140, 140, 330):
        colossus(ctx, cx + x*s, gy, 640*s, lit)
    if grid > 0:
        ctx.set_source_rgba(0.55, 0.12, 0.08, 0.7*grid); ctx.set_line_width(4)
        for k in range(1, 9):
            yy = gy - k*85*s; ctx.move_to(cx - 455*s, yy); ctx.line_to(cx + 455*s, yy)
        for k in range(-5, 6):
            xx = cx + k*88*s; ctx.move_to(xx, gy); ctx.line_to(xx, gy - 720*s)
        ctx.stroke()

def marks(ctx, x, y, n, s=1.0):
    ctx.set_source_rgb(*hexc('#b8322a')); ctx.set_line_width(7*s); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(n):
        ctx.move_to(x + k*16*s, y); ctx.line_to(x + k*16*s, y + 34*s); ctx.stroke()

def block(ctx, x, y, w, h, n=1, col=STONE):
    """y = top. a cut stone block with painted tally marks"""
    ctx.rectangle(x, y, w, h)
    g = cairo.LinearGradient(x, y, x + w, y + h); g.add_color_stop_rgb(0, *mixc(col, (1, 1, 1), 0.12)); g.add_color_stop_rgb(1, *mixc(col, (0.1, 0.1, 0.25), 0.25))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.set_source_rgba(0.3, 0.15, 0.05, 0.2); ctx.set_line_width(3)
    ctx.move_to(x + w*0.2, y + h*0.3); ctx.line_to(x + w*0.45, y + h*0.35); ctx.stroke()
    if n: marks(ctx, x + w*0.5 - n*8, y + h*0.5 - 17, n)

def face_block(ctx, x, y, w, h, n=3):
    """big hanging block carrying a carved face. (x, y) = top centre"""
    ctx.save(); ctx.rectangle(x - w/2, y, w, h); ctx.clip()
    ctx.set_source_rgb(*mixc(STONE, STONE_D, 0.2)); ctx.paint()
    face(ctx, x, y + h*0.62, h*0.42)
    ctx.restore()
    ctx.rectangle(x - w/2, y, w, h); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    marks(ctx, x + w/2 - 70, y + 20, n, 0.8)

def crane(ctx, bx, gy, ht, tip_x, hook_y):
    """tower crane: tower at bx from gy up ht, boom to tip_x; cable to hook_y; returns hook pos"""
    top = gy - ht
    for xx in (bx - 30, bx + 30):
        ctx.move_to(xx, gy); ctx.line_to(xx, top)
    ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke()
    for xx in (bx - 30, bx + 30):
        ctx.move_to(xx, gy); ctx.line_to(xx, top)
    ctx.set_source_rgb(*hexc('#e0b030')); ctx.set_line_width(7); ctx.stroke()
    ctx.set_source_rgb(*hexc('#8a6a20')); ctx.set_line_width(4)
    yy = gy
    while yy > top + 60:
        ctx.move_to(bx - 30, yy); ctx.line_to(bx + 30, yy - 60); ctx.stroke(); yy -= 60
    # boom
    ctx.move_to(bx + 120, top); ctx.line_to(tip_x, top); ctx.move_to(bx, top - 90); ctx.line_to(tip_x, top - 10)
    ctx.set_source_rgb(*INK); ctx.set_line_width(14); ctx.stroke()
    ctx.move_to(bx + 120, top); ctx.line_to(tip_x, top); ctx.set_source_rgb(*hexc('#e0b030')); ctx.set_line_width(7); ctx.stroke()
    ctx.move_to(bx, top - 90); ctx.line_to(bx, top); ctx.set_source_rgb(*INK); ctx.set_line_width(10); ctx.stroke()
    rrect(ctx, bx + 40, top - 70, 120, 70, 8); fill_ink(ctx, hexc('#7d7f86'), 4)                     # counterweight
    rrect(ctx, bx - 50, top + 10, 90, 80, 8); fill_ink(ctx, hexc('#e0b030'), 4)                      # cab
    ctx.rectangle(bx - 38, top + 22, 50, 36); fill_ink(ctx, hexc('#9fc0d8'), 3)
    ctx.move_to(tip_x, top); ctx.line_to(tip_x, hook_y); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    return tip_x, hook_y

def pharaoh(ctx, x, gy, ht, face_='smile', **kw):
    person(ctx, x, gy, ht, '#efe3c0', None, face_, **kw)
    hh = ht/3.5; hw = hh*1.06
    hy = gy - 1.45*hh - 1.05*hh - 0.48*hh
    ctx.save(); ctx.translate(x, gy); ctx.rotate(kw.get('lean', 0.0)); ctx.translate(-x, -gy)
    lw = max(3, hh*0.07)
    for sd in (-1, 1):   # lappets beside the face
        ctx.move_to(sd*hw*0.42 + x, hy - hh*0.25); ctx.line_to(sd*hw*0.68 + x, hy - hh*0.25)
        ctx.line_to(sd*hw*0.62 + x, hy + hh*0.75); ctx.line_to(sd*hw*0.44 + x, hy + hh*0.75); ctx.close_path()
        fill_ink(ctx, hexc('#2f5fa8'), lw, PLUM)
        ctx.set_source_rgb(*hexc('#f2c230')); ctx.set_line_width(hh*0.05)
        for k in range(1, 4):
            yy = hy - hh*0.25 + k*hh*0.25; ctx.move_to(sd*hw*0.45 + x, yy); ctx.line_to(sd*hw*0.65 + x, yy); ctx.stroke()
    ctx.move_to(x - hw*0.55, hy - hh*0.2); ctx.curve_to(x - hw*0.55, hy - hh*0.8, x + hw*0.55, hy - hh*0.8, x + hw*0.55, hy - hh*0.2)
    ctx.close_path(); fill_ink(ctx, hexc('#2f5fa8'), lw, PLUM)
    ctx.set_source_rgb(*hexc('#f2c230')); ctx.set_line_width(hh*0.05)
    for k in range(3):
        ctx.move_to(x - hw*0.5 + k*0.02*hw, hy - hh*0.28 - k*hh*0.14); ctx.line_to(x + hw*0.5 - k*0.02*hw, hy - hh*0.28 - k*hh*0.14); ctx.stroke()
    ctx.arc(x, hy - hh*0.62, hh*0.08, 0, 6.3); ctx.set_source_rgb(*hexc('#f2c230')); ctx.fill()   # cobra dot
    # gold collar
    ctx.save(); ctx.translate(x, gy - 1.45*hh - 1.05*hh + hh*0.12); ctx.scale(1, 0.4)
    ctx.arc(0, 0, hh*0.38, 0, math.pi); ctx.restore(); fill_ink(ctx, hexc('#f2c230'), lw*0.7, PLUM)
    ctx.restore()

def hardhat(ctx, x, gy, ht, face_='neutral', coat='#e07a2e', **kw):
    person(ctx, x, gy, ht, coat, None, face_, **kw)
    hh = ht/3.5
    hy = gy - 1.45*hh - 1.05*hh - 0.48*hh
    ctx.save(); ctx.translate(x, gy); ctx.rotate(kw.get('lean', 0.0)); ctx.translate(-x, -gy)
    ctx.arc(x, hy - hh*0.18, hh*0.56, math.pi, 2*math.pi); ctx.close_path(); fill_ink(ctx, hexc('#f4f1ea'), max(3, hh*0.07), PLUM)
    ctx.rectangle(x - hh*0.7, hy - hh*0.2, hh*1.4, hh*0.1); fill_ink(ctx, hexc('#f4f1ea'), max(3, hh*0.05), PLUM)
    ctx.restore()

def sun(ctx, x, y, r, a=1.0):
    for k in range(4, 0, -1):
        ctx.arc(x, y, r*(1 + k*0.35), 0, 6.3); ctx.set_source_rgba(1, 0.85, 0.45, 0.12*a); ctx.fill()
    ctx.arc(x, y, r, 0, 6.3); ctx.set_source_rgba(1, 0.86, 0.4, a); ctx.fill_preserve(); ctx.set_source_rgba(*INK, a); ctx.set_line_width(5); ctx.stroke()

# ---------------------------------------------------------------- shots
def s_hook(ctx, t, lt):
    gy = 1450
    cam = (1.05 + lt*0.03, 0, -40)
    layer(ctx, cam, 0.2, lambda: (dsky(ctx), cloud(ctx, 120, 300, 1.0), cloud(ctx, 720, 180, 0.8)))
    def mid():
        sand_ground(ctx, gy)
        hy = lerp(980, 640, sstep(lt/6.5)); sway = 12*math.sin(lt*1.7)
        crane(ctx, 900, gy, 1300, 440 + sway, hy)
        ctx.move_to(440 + sway, hy); ctx.line_to(330 + sway, hy + 70); ctx.move_to(440 + sway, hy); ctx.line_to(550 + sway, hy + 70)
        ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        face_block(ctx, 440 + sway, hy + 70, 340, 330, 3)
        for k in range(4): block(ctx, 90 + k*170, gy + 40 - 0, 150, 110, k + 1)
        hardhat(ctx, 200, gy + 300, 330, 'smile', arms=(-0.2, -2.4), look=1)
        hardhat(ctx, 680, gy + 300, 330, 'shock', arms=(0.3, -2.6), look=-1, coat='#3f7fae')
    layer(ctx, cam, 1.0, mid)

def s_setting(ctx, t, lt):
    gy = 1150
    k = sstep(lt/5.5)
    cam = (lerp(1.2, 1.0, k), lerp(40, 0, k), lerp(-120, 0, k))
    layer(ctx, cam, 0.2, lambda: (dsky(ctx), cloud(ctx, 120, 230, 0.9), sun(ctx, 880, 250, 70)))
    def mid():
        ctx.rectangle(-2000, gy, 6000, 3000); fill_ink(ctx, hexc(SAND), 5)
        water(ctx, 1560, t)
        facade(ctx, 600, gy, 0.85)
        palm(ctx, 920, 1520, 300, t)
        pharaoh(ctx, 245, 1520, 380, 'smile', arms=(-0.2, -2.0), look=1)
    layer(ctx, cam, 1.0, mid)

def sanctuary_xsec(ctx, t, prog, gy=1250, people=False):
    """cross-section: sunrise beam travelling down the corridor to the statues at the back"""
    sky(ctx, '#ffb86b', '#f6d9a8', 200, gy)
    sun(ctx, 100, gy - 60 - 40*prog, 60)
    ctx.rectangle(-2000, gy, 6000, 3000); fill_ink(ctx, hexc(SAND), 5)
    # rock mass
    ctx.move_to(300, gy); ctx.line_to(330, 520); ctx.line_to(600, 380); ctx.line_to(1500, 360); ctx.line_to(1500, gy); ctx.close_path()
    g = cairo.LinearGradient(0, 360, 0, gy + 400); g.add_color_stop_rgb(0, *hexc('#c88c52')); g.add_color_stop_rgb(1, *hexc('#8a5a32'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.rectangle(300, gy, 1200, 3000); ctx.set_source_rgb(*hexc('#8a5a32')); ctx.fill()
    # corridor
    ctx.rectangle(330, gy - 260, 640, 260); fill_ink(ctx, hexc('#2c1c14'), 5)
    # beam
    fx = lerp(330, 960, sstep(prog))
    ctx.move_to(140, gy - 90 - 40*prog); ctx.line_to(330, gy - 240); ctx.line_to(fx, gy - 200); ctx.line_to(fx, gy - 10); ctx.line_to(330, gy - 10); ctx.close_path()
    gb = cairo.LinearGradient(140, 0, 1030, 0); gb.add_color_stop_rgba(0, 1, 0.9, 0.5, 0.75); gb.add_color_stop_rgba(1, 1, 0.8, 0.35, 0.45)
    ctx.set_source(gb); ctx.fill()
    for k, x in enumerate((800, 855, 910)):
        lit = clamp((fx - x + 40)/60)
        colossus(ctx, x, gy - 5, 200, lit)
    # little doorway statues outside
    colossus(ctx, 250, gy, 300)
    if people:
        for i, x in enumerate((520, 640)):
            person(ctx, x, gy - 8, 170, ['#5c7fa3', '#c9665a'][i], ['cap', 'bonnet'][i], 'smile', look=1)

def s_sunrise(ctx, t, lt):
    cam = (1.0 + lt*0.04, 0, 0)
    layer(ctx, cam, 1.0, lambda: sanctuary_xsec(ctx, t, clamp((lt - 0.3)/2.6)))

def s_dam(ctx, t, lt):
    gy = 1300
    cam = (1.05 + lt*0.04, 0, 0)
    layer(ctx, cam, 0.2, lambda: (dsky(ctx), cloud(ctx, 700, 260, 1.0)))
    def mid():
        k = sstep(lt/1.3)
        water(ctx, lerp(1420, 1100, k), t, -3000, 560)                 # reservoir behind dam
        water(ctx, 1480, t, 520, 6000)                                  # river below
        sand_ground(ctx, 1600)
        top = lerp(1600, 1000, k)
        ctx.move_to(420, 1600); ctx.line_to(470, top); ctx.line_to(600, top); ctx.line_to(760, 1600); ctx.close_path()
        g = cairo.LinearGradient(420, 0, 760, 0); g.add_color_stop_rgb(0, *hexc('#c9c6bd')); g.add_color_stop_rgb(1, *hexc('#8f8c86'))
        ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
        ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(4)
        yy = 1550
        while yy > top + 30:
            ctx.move_to(440 + (1600 - yy)*0.06, yy); ctx.line_to(740 - (1600 - yy)*0.26, yy); ctx.stroke(); yy -= 90
        hardhat(ctx, 860, 1720, 330, 'smile', arms=(-0.2, -2.3), look=-1)
    layer(ctx, cam, 1.0, mid)

def s_flood(ctx, t, lt):
    gy = 1300
    cam = (1.04 + lt*0.035, 0, 0)
    layer(ctx, cam, 0.2, lambda: (dsky(ctx), cloud(ctx, 160, 260, 0.9)))
    def mid():
        ctx.rectangle(-2000, gy, 6000, 3000); fill_ink(ctx, hexc(SAND), 5)
        facade(ctx, 540, gy, 0.85)
        lvl = lerp(1700, 640, sstep((lt - 0.2)/3.0))
        water(ctx, lvl, t, a=0.82)
        rnd = random.Random(2)
        for k in range(12):
            ph = (lt*0.8 + rnd.random()) % 1
            by = lerp(1800, lvl + 30, ph)
            if by > lvl + 20:
                ctx.arc(150 + rnd.random()*800, by, 8 + rnd.random()*8, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.55); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def coin(ctx, x, y, r=22):
    ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.9); ctx.arc(0, 0, r, 0, 6.3); ctx.restore(); fill_ink(ctx, hexc('#f2c230'), 4)
    ctx.arc(x, y, r*0.5, 0, 6.3); ctx.set_source_rgba(0.6, 0.4, 0.1, 0.5); ctx.set_line_width(3); ctx.stroke()

def s_countries(ctx, t, lt):
    cam = (1.0 + lt*0.02, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#e8d7b4')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        ctx.set_source_rgba(*hexc('#c7b28a'), 0.6)
        for i in range(-10, 30): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()
        ctx.rectangle(-1000, 1500, 3000, 1200); fill_ink(ctx, hexc('#8a5a36'))
        # money chest
        rrect(ctx, 380, 1280, 320, 240, 16); fill_ink(ctx, hexc('#9a5e2e'), 6)
        ctx.rectangle(380, 1350, 320, 22); fill_ink(ctx, hexc('#e0b030'), 4)
        for k in range(7): coin(ctx, 410 + k*42, 1278 - (k % 2)*16, 20)
        ppl = [(140, '#41506b', 'cap', '#f3e3cf'), (300, '#3d6b52', 'bonnet', '#c68e5e'),
               (780, '#a65b3c', 'bowler', '#8d5a3b'), (940, '#7a4a6b', None, '#f0d2b0')]
        for i, (x, coat, hat, skin) in enumerate(ppl):
            sd = 1 if x < 540 else -1
            ph = (lt*0.9 + i*0.27) % 1
            arm = -2.4 + 1.2*clamp(ph*3)
            person(ctx, x, 1680, 400, coat, hat, 'smile', skin=skin, arms=(0.2, arm) if sd > 0 else (-arm, -0.2), look=sd)
            if ph < 0.75:
                u = ph/0.75
                sx, sy = x + sd*70, 1440; ex, ey = 540 + sd*40*(i % 2), 1290
                coin(ctx, lerp(sx, ex, u), lerp(sy, ey, u) - 260*math.sin(math.pi*u), 18)
    layer(ctx, cam, 1.0, mid)

def saw(ctx, x0, x1, y):
    ctx.move_to(x0, y); ctx.line_to(x1, y); ctx.set_source_rgb(*INK); ctx.set_line_width(22); ctx.stroke()
    ctx.move_to(x0, y); ctx.line_to(x1, y); ctx.set_source_rgb(*hexc('#c8ccd2')); ctx.set_line_width(12); ctx.stroke()
    for xx in (x0, x1):
        rrect(ctx, xx - 16, y - 34, 32, 68, 8); fill_ink(ctx, hexc('#7a4a2c'), 4)

def s_saw(ctx, t, lt):
    cam = (1.0 + lt*0.015, 0, 0)
    layer(ctx, cam, 0.2, lambda: dsky(ctx))
    def mid():
        gy = 2560
        ctx.rectangle(-500, 700, 2100, 2000); fill_ink(ctx, hexc('#b07a46'), 5)     # cliff behind statue
        colossus(ctx, 540, gy, 2200)
        # pre-marked grid
        ctx.set_source_rgba(0.6, 0.12, 0.08, 0.6); ctx.set_line_width(5)
        for yy in (600, 1020, 1440):
            ctx.move_to(240, yy); ctx.line_to(840, yy)
        for xx in (380, 540, 700):
            ctx.move_to(xx, 300); ctx.line_to(xx, 1440)
        ctx.stroke()
        # the cut being made at y=1250
        prog = clamp(lt/3.6)
        ctx.move_to(250, 1440); ctx.line_to(lerp(250, 830, prog), 1440); ctx.set_source_rgb(*hexc('#1d120c')); ctx.set_line_width(10); ctx.stroke()
        marks(ctx, 430, 1300, 2); marks(ctx, 600, 1300, 3)
        # scaffold
        ctx.rectangle(-200, 1640, 1500, 40); fill_ink(ctx, hexc('#a0703e'), 5)
        for xx in (60, 1020):
            ctx.rectangle(xx - 12, 1680, 24, 400); fill_ink(ctx, hexc('#7a4a2c'), 4)
        off = 70*math.sin(lt*7)
        hardhat(ctx, 170 + off*0.3, 1640, 400, 'strain', arms=(0.2, -1.55), look=1, lean=0.05*math.sin(lt*7))
        hardhat(ctx, 910 + off*0.3, 1640, 400, 'strain', arms=(1.55, -0.2), look=-1, coat='#3f7fae', lean=0.05*math.sin(lt*7))
        saw(ctx, 255 + off, 825 + off, 1440)
        rnd = random.Random(5)
        for k in range(14):
            ph = (lt*1.3 + rnd.random()) % 1
            ctx.arc(lerp(250, 830, prog) + rnd.uniform(-40, 40), 1450 + ph*190, 5, 0, 6.3)
            ctx.set_source_rgba(*hexc('#e8c690'), 1 - ph); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def hill(ctx, top_y, edge_x, base_y, base_x):
    ctx.move_to(base_x, base_y); ctx.curve_to(base_x + 60, base_y - 400, edge_x - 80, top_y + 200, edge_x, top_y)
    ctx.line_to(3000, top_y); ctx.line_to(3000, base_y + 3000); ctx.line_to(base_x, base_y + 3000); ctx.close_path()
    g = cairo.LinearGradient(0, top_y, 0, base_y); g.add_color_stop_rgb(0, *hexc('#d6a868')); g.add_color_stop_rgb(1, *hexc('#a8703e'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()

def s_lift(ctx, t, lt):
    u = sstep(lt/3.3)
    by = lerp(1520, 260, u)
    cam = (1.0 + lt*0.02, 0, lerp(380, -240, u))
    layer(ctx, cam, 0.35, lambda: (sky(ctx, '#4a8fd6', '#f2dcae', -1400, 1800), cloud(ctx, 120, -300, 1.0), cloud(ctx, 760, 500, 0.8)))
    def mid():
        sand_ground(ctx, 1700)
        water(ctx, 1760, t, -3000, 300)
        hill(ctx, 520, 640, 1700, 430)
        sw = 10*math.sin(lt*2)
        crane(ctx, 800, 520, 950, 260 + sw, by)
        block(ctx, 260 + sw - 110, by + 10, 220, 160, 4)
        hardhat(ctx, 690, 520, 260, 'smile', arms=(-0.2, -2.5), look=-1)
    layer(ctx, cam, 1.0, mid)

def s_swallow(ctx, t, lt):
    cam = (1.0 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: (dsky(ctx), cloud(ctx, 700, 250, 0.9)))
    def mid():
        # plateau with stacked blocks at top right
        hill(ctx, 820, 560, 1650, 300)
        for r in range(2):
            for c in range(3):
                block(ctx, 640 + c*130, 820 - 100 - r*100, 120, 100, 0)
        # old site: scarred cliff low left
        ctx.move_to(-300, 1650); ctx.line_to(-300, 1120); ctx.line_to(260, 1180); ctx.line_to(330, 1650); ctx.close_path(); fill_ink(ctx, hexc('#a8703e'), 5)
        ctx.rectangle(20, 1300, 220, 350); fill_ink(ctx, hexc('#7a4a2c'), 4)            # empty carved niche
        lvl = lerp(1700, 1080, sstep((lt - 0.2)/2.0))
        water(ctx, lvl, t, -3000, 6000)
        hardhat(ctx, 560 + 0, 820, 240, 'neutral', look=-1)
    layer(ctx, cam, 1.0, mid)

def s_lucky(ctx, t, lt):
    gy = 1150
    cam = (1.08 + lt*0.04, 0, 0)
    layer(ctx, cam, 0.2, lambda: dsky(ctx))
    def mid():
        sand_ground(ctx, gy)
        for r in range(3):
            for c in range(4):
                block(ctx, 60 + c*230 + (r % 2)*30, gy + 170 + r*180, 190, 135, (r*4 + c) % 5 + 1)
        def board(ctx2, ex, ey, hh):
            ctx2.rectangle(ex - 10, ey - 90, 90, 120); fill_ink(ctx2, hexc('#a0703e'), 4)
            ctx2.rectangle(ex + 2, ey - 78, 66, 96); fill_ink(ctx2, (0.97, 0.96, 0.92), 3)
            marks(ctx2, ex + 12, ey - 60, 3, 0.7); marks(ctx2, ex + 12, ey - 14, 2, 0.7)
        x = lerp(180, 800, clamp(lt/2.4))
        hardhat(ctx, x, gy + 120, 330, 'smile', run=lt*8, arms=(-0.2, -1.2), prop=board, look=1)
    layer(ctx, cam, 1.0, mid)

def dome(ctx, cx, gy, w, h, cover=0.0):
    if h <= 2: return
    ctx.save(); ctx.translate(cx, gy); ctx.scale(w/2, h); ctx.arc(0, 0, 1, math.pi, 2*math.pi); ctx.restore(); ctx.close_path()
    fill_ink(ctx, mixc(hexc('#b9b6ad'), hexc('#c8925a'), cover), 6)
    ctx.set_source_rgba(0, 0, 0, 0.25*(1 - cover)); ctx.set_line_width(5)
    for k in range(1, 6):
        a = math.pi + k*math.pi/6
        ctx.move_to(cx, gy); ctx.line_to(cx + math.cos(a)*w/2, gy + math.sin(a)*h)
    ctx.stroke()

def s_unlucky(ctx, t, lt):
    gy = 1250
    tb = char_t(10, "So they") - T[10] + 0.1
    cam = (1.05 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: (dsky(ctx), cloud(ctx, 160, 300, 0.9)))
    def mid():
        sand_ground(ctx, gy)
        for c in range(3): block(ctx, 60 + c*130, gy - 100, 120, 100, c + 1)
        g = sstep((lt - tb)/1.6)
        dome(ctx, 620, gy + 10, 600, 520*g, clamp((lt - tb - 1.4)/1.0))
        if g > 0.99:
            # rock face on the new mountain front
            a = clamp((lt - tb - 1.6)/0.6)
            ctx.save(); ctx.translate(620, gy + 10); ctx.scale(300, 520); ctx.arc(0, 0, 1, math.pi, 2*math.pi); ctx.restore(); ctx.close_path()
            ctx.set_source_rgba(*hexc('#c8925a'), a); ctx.fill()
        hardhat(ctx, 180, gy + 400, 360, 'shock' if lt < tb + 0.4 else 'smile', arms=(0.3, -2.7) if lt < tb else (-0.2, -1.4), look=1)
    layer(ctx, cam, 1.0, mid)

BRICK_COLS = ['#d9473a', '#3f7fd2', '#f2c230', '#3d9b52', '#e07a2e']
def brick(ctx, x, y, w, h, col):
    rrect(ctx, x, y, w, h, 6); fill_ink(ctx, hexc(col), 4)
    for k in range(2):
        rrect(ctx, x + w*0.2 + k*w*0.4, y - 10, w*0.2, 12, 3); fill_ink(ctx, hexc(col), 3)

def s_lego(ctx, t, lt):
    cam = (1.12 + lt*0.035, 0, 60)
    def mid():
        ctx.set_source_rgb(*hexc('#e8d7b4')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        ctx.set_source_rgba(*hexc('#c7b28a'), 0.6)
        for i in range(-10, 30): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()
        person(ctx, 830, 1560, 520, '#5c7fa3', 'glasses', 'smile', legs_hidden=1, look=-1, arms=(0.2, -0.3))
        ctx.rectangle(-1000, 1300, 3000, 1200); fill_ink(ctx, hexc('#8a5a36'))
        bw, bh = 76, 46
        cells = []
        for r in range(5):
            for c in range(4):
                if r == 4 and c in (1, 2): continue
                cells.append((c, r))
        n = len(cells)
        for i, (c, r) in enumerate(cells):
            sx = 100 + c*bw; sy = 1300 - (r + 1)*bh
            ex = sx + 300; ey = sy
            u = clamp((lt - 0.8 - i*0.11)/0.45)
            x = lerp(sx, ex, sstep(u)); y = lerp(sy, ey, sstep(u)) - 150*math.sin(math.pi*u)
            brick(ctx, x, y, bw - 4, bh - 4, BRICK_COLS[(c + r) % 5])
    layer(ctx, cam, 1.0, mid)

def s_seams(ctx, t, lt):
    cam = (1.0 + lt*0.03, 0, 0)
    j = sstep(lt/1.8)
    gap = lerp(140, 0, j)
    def mid():
        ctx.set_source_rgb(*hexc('#b07a46')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        cx, cy, s = 540, 1020, 420
        quads = [(-1, -1), (1, -1), (-1, 1), (1, 1)]
        for qx, qy in quads:
            ctx.save()
            ctx.translate(qx*gap, qy*gap*0.8)
            x0 = cx - 520 if qx < 0 else cx; y0 = cy - 760 if qy < 0 else cy
            ctx.rectangle(x0, y0, 520, 760 if qy < 0 else 700); ctx.clip()
            ctx.set_source_rgb(*mixc(STONE, STONE_D, 0.15)); ctx.paint()
            face(ctx, cx, cy, s)
            ctx.restore()
            ctx.save(); ctx.translate(qx*gap, qy*gap*0.8)
            ctx.rectangle(x0, y0, 520, 760 if qy < 0 else 700)
            ctx.set_source_rgba(*INK, lerp(1.0, 0.25, clamp((lt - 1.8)/1.2))); ctx.set_line_width(lerp(8, 3, clamp((lt - 1.8)/1.2))); ctx.stroke()
            ctx.restore()
    layer(ctx, cam, 1.0, mid)

def s_opened(ctx, t, lt):
    gy = 1180
    cam = (1.05 + lt*0.035, 0, 40)
    layer(ctx, cam, 0.2, lambda: (dsky(ctx), cloud(ctx, 140, 260, 1.0), cloud(ctx, 760, 180, 0.8)))
    def mid():
        ctx.rectangle(-2000, gy, 6000, 3000); fill_ink(ctx, hexc(SAND), 5)
        water(ctx, 1560, t)
        facade(ctx, 540, gy, 0.78)
        for i, (x0, coat, hat) in enumerate([(120, '#41506b', 'cap'), (250, '#c9665a', 'bonnet')]):
            x = x0 + lt*45
            person(ctx, x, 1470, 240, coat, hat, 'smile', run=lt*6 + i, look=1)
        def camprop(ctx2, ex, ey, hh):
            rrect(ctx2, ex - 30, ey - 50, 60, 40, 6); fill_ink(ctx2, hexc('#3a3a42'), 3)
            ctx2.arc(ex - 30, ey - 30, 12, 0, 6.3); fill_ink(ctx2, hexc('#9fc0d8'), 3)
        person(ctx, 900, 1470, 240, '#3d6b52', 'glasses', 'smile', arms=(-0.2, -2.0), prop=camprop, look=-1)
        if int(lt*2.2) % 3 == 2:
            ctx.arc(815, 1290, 28, 0, 6.3); ctx.set_source_rgba(1, 1, 1, 0.7); ctx.fill()
    layer(ctx, cam, 1.0, mid)

def icon(ctx, kind, x, y, s):
    if s <= 0.01: return
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.arc(0, 0, 80, 0, 6.3); fill_ink(ctx, (0.98, 0.96, 0.9), 5)
    if kind == 'pyramid':
        ctx.move_to(-55, 35); ctx.line_to(0, -45); ctx.line_to(55, 35); ctx.close_path(); fill_ink(ctx, STONE, 4)
    elif kind == 'temple':
        ctx.rectangle(-50, -30, 100, 65); fill_ink(ctx, STONE, 4)
        for k in range(4): ctx.arc(-36 + k*24, -5, 8, 0, 6.3); fill_ink(ctx, STONE_D, 2)
    elif kind == 'tree':
        ctx.rectangle(-8, 0, 16, 40); fill_ink(ctx, hexc('#7a4a2c'), 3)
        ctx.arc(0, -15, 38, 0, 6.3); fill_ink(ctx, hexc('#4f8a3a'), 4)
    elif kind == 'mount':
        ctx.move_to(-60, 40); ctx.line_to(-15, -40); ctx.line_to(10, 0); ctx.line_to(25, -20); ctx.line_to(60, 40); ctx.close_path(); fill_ink(ctx, hexc('#7d8a9a'), 4)
        ctx.move_to(-27, -18); ctx.line_to(-15, -40); ctx.line_to(-3, -18); ctx.close_path(); fill_ink(ctx, (1, 1, 1), 3)
    elif kind == 'wall':
        ctx.move_to(-60, 30); ctx.curve_to(-20, -10, 20, 30, 60, -10); ctx.set_source_rgb(*INK); ctx.set_line_width(22); ctx.stroke()
        ctx.move_to(-60, 30); ctx.curve_to(-20, -10, 20, 30, 60, -10); ctx.set_source_rgb(*hexc('#b9a27a')); ctx.set_line_width(12); ctx.stroke()
    elif kind == 'castle':
        ctx.rectangle(-45, -20, 90, 55); fill_ink(ctx, hexc('#a9a39a'), 4)
        for k in range(3): ctx.rectangle(-45 + k*35, -38, 20, 20); fill_ink(ctx, hexc('#a9a39a'), 3)
    ctx.restore()

def s_heritage(ctx, t, lt):
    cam = (1.0 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: sky(ctx, '#23264f', '#7a5f86', -400, 1900))
    def mid():
        cx, cy, r = 540, 900, 300
        ctx.arc(cx, cy, r, 0, 6.3); fill_ink(ctx, hexc('#3f86b8'), 6)
        ctx.save(); ctx.arc(cx, cy, r - 3, 0, 6.3); ctx.clip()
        for k in range(5):
            x = ((k*260 + t*60) % 1300) - 400 + cx - 340; y = cy - 160 + (k*97 % 320)
            ctx.save(); ctx.translate(x, y); ctx.scale(1.3, 0.8); ctx.arc(0, 0, 70 + (k*31 % 40), 0, 6.3); ctx.restore()
            fill_ink(ctx, hexc('#6fae55'), 4)
        ctx.restore()
        ctx.set_source_rgba(1, 1, 1, 0.25); ctx.arc(cx - 110, cy - 120, 60, 0, 6.3); ctx.fill()
        kinds = ['temple', 'pyramid', 'tree', 'mount', 'wall', 'castle']
        for i, kd in enumerate(kinds):
            a = -math.pi/2 + i*2*math.pi/6
            pop_ = clamp((lt - 0.2 - i*0.45)/0.3)
            sc = sstep(pop_)*(1 + 0.15*math.sin(math.pi*pop_))
            icon(ctx, kd, cx + math.cos(a)*420, cy + math.sin(a)*420, sc)
        person(ctx, 240, 1800, 340, '#c9665a', 'bonnet', 'smile', arms=(-0.2, -2.4), look=1)
        person(ctx, 840, 1800, 340, '#41506b', 'cap', 'smile', arms=(2.4, 0.2), look=-1)
    layer(ctx, cam, 1.0, mid)

def s_end(ctx, t, lt):
    cam = (1.04 + lt*0.015, 0, 40)
    def mid():
        ctx.set_source_rgb(*hexc('#2c1c14')); ctx.paint()
        ctx.rectangle(-200, 1250, 1500, 1000); fill_ink(ctx, hexc('#5a3a24'), 5)
        a = sstep(clamp((lt - 0.4)/2.0))
        for k, x in enumerate((235, 435, 645, 845)):
            colossus(ctx, x, 1250, 520, lit=0.75*a)
        ctx.move_to(-100, 200); ctx.line_to(80, 120); ctx.line_to(1000, 1250); ctx.line_to(160, 1250); ctx.close_path()
        gb = cairo.LinearGradient(0, 150, 600, 1250); gb.add_color_stop_rgba(0, 1, 0.9, 0.55, 0.65*a); gb.add_color_stop_rgba(1, 1, 0.8, 0.35, 0.25*a)
        ctx.set_source(gb); ctx.fill()
        rnd = random.Random(8)
        for k in range(22):
            x = 150 + rnd.random()*750 + 20*math.sin(t + k); y = 300 + ((rnd.random()*900 + lt*30) % 900)
            ctx.arc(x, y, 3 + rnd.random()*3, 0, 6.3); ctx.set_source_rgba(1, 0.95, 0.75, 0.7*a); ctx.fill()
        for i, (x, coat, hat) in enumerate([(240, '#41506b', 'cap'), (540, '#c9665a', 'bonnet'), (840, '#3d6b52', None)]):
            person(ctx, x, 2110, 540, coat, hat, 'smile' if a > 0.3 else 'neutral', look=0)
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_setting), (T[2]-0.1, s_sunrise), (T[3]-0.1, s_dam), (T[4]-0.1, s_flood),
         (T[5]-0.1, s_countries), (T[6]-0.1, s_saw), (T[7]-0.1, s_lift), (T[8]-0.1, s_swallow),
         (T[9]-0.1, s_lucky), (T[10]-0.1, s_unlucky), (T[11]-0.1, s_lego), (T[12]-0.1, s_seams),
         (T[13]-0.1, s_opened), (T[14]-0.1, s_heritage), (T[15]-0.1, s_end), (END, None)]

_dam = T[3] - 0.1 + 1.3
_seam = T[12] - 0.1 + 1.8
KICKS += [(_dam, 14), (_seam, 16), (T[7] - 0.1 + 3.3, 8)]
RUMBLE = [(T[4] - 0.1 + 0.2, T[4] - 0.1 + 3.2, 3)]
