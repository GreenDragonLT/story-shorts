# ---------------------------------------------------------------- story: The Space Telescope That Needed Glasses (Hubble, 1990)
T = [ts(i) for i in range(len(TIM))]
def char_t(i, word):
    d = TIM[i]; txt = d["text"]; k = txt.find(word)
    return d["start"] + (d["end"]-d["start"])*k/len(txt)

FLASH_AT = [T[1] - 0.05]
KICKS = []
RUMBLE = []

SILVER = hexc('#c9ced6'); GOLDF = hexc('#d9a441'); PANEL = hexc('#2f4f9a')

# ---------------------------------------------------------------- helpers
def blurred(ctx, fn, amt):
    """draw fn, smeared over a ring of offsets (amt px)"""
    if amt <= 0.5:
        fn(); return
    ctx.push_group(); fn(); pat = ctx.pop_group()
    offs = [(0, 0)] + [(amt*math.cos(k*2*math.pi/8), amt*math.sin(k*2*math.pi/8)) for k in range(8)]
    for i, (dx, dy) in enumerate(offs):
        ctx.save(); ctx.translate(dx, dy); ctx.set_source(pat); ctx.paint_with_alpha(1.0/(i+1)); ctx.restore()

def space_sky(ctx, seed=1):
    sky(ctx, '#05071a', '#1b2350', -1500, 2600)
    rnd = random.Random(seed)
    for k in range(260):
        x = rnd.uniform(-1500, 2600); y = rnd.uniform(-1600, 3400); r = rnd.choice((2, 2, 3, 4))
        ctx.arc(x, y, r, 0, 6.3); ctx.set_source_rgba(1, 1, 0.95, rnd.uniform(0.4, 0.95)); ctx.fill()

def earth(ctx, cx, top, R=2600, t=0.0):
    cy = top + R
    g = cairo.RadialGradient(cx, cy, R*0.97, cx, cy, R*1.06)
    g.add_color_stop_rgba(0, 0.45, 0.7, 1, 0.8); g.add_color_stop_rgba(1, 0.45, 0.7, 1, 0)
    ctx.set_source(g); ctx.arc(cx, cy, R*1.06, 0, 6.3); ctx.fill()
    ctx.arc(cx, cy, R, 0, 6.3)
    g = cairo.LinearGradient(0, top, 0, top + 900); g.add_color_stop_rgb(0, *hexc('#3f8fd8')); g.add_color_stop_rgb(1, *hexc('#1d4f9a'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.save(); ctx.arc(cx, cy, R - 3, 0, 6.3); ctx.clip()
    for k in range(7):
        x = ((k*430 + t*25) % 3000) - 900; y = top + 120 + (k*137 % 400)
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.4); ctx.arc(0, 0, 160 + (k*53 % 120), 0, 6.3); ctx.restore()
        fill_ink(ctx, hexc('#5f9f55'), 4)
    for k in range(9):
        x = ((k*330 + t*45 + 200) % 3000) - 900; y = top + 60 + (k*97 % 500)
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.3); ctx.arc(0, 0, 120 + (k*41 % 90), 0, 6.3); ctx.restore()
        ctx.set_source_rgba(1, 1, 1, 0.75); ctx.fill()
    ctx.restore()

def telescope(ctx, x, y, s=1.0, rot=0.0, door=0.55, bay=False, panels=1.0):
    """Hubble, side view, aperture to the right"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    if not bay and panels > 0.02:
        # solar arrays (behind)
        ctx.save(); ctx.translate(-120, 0); ctx.scale(1, panels); ctx.translate(120, 0)
        ctx.set_source_rgb(*INK); ctx.set_line_width(10)
        ctx.move_to(-120, -110); ctx.line_to(-120, -235); ctx.move_to(-120, 110); ctx.line_to(-120, 235); ctx.stroke()
        for sy in (-1, 1):
            y0 = -330 if sy < 0 else 230
            ctx.rectangle(-330, y0, 420, 100); fill_ink(ctx, PANEL, 6)
            ctx.set_source_rgba(0.85, 0.75, 0.4, 0.8); ctx.set_line_width(3)
            for k in range(1, 7): ctx.move_to(-330 + k*60, y0); ctx.line_to(-330 + k*60, y0 + 100)
            ctx.move_to(-330, y0 + 50); ctx.line_to(90, y0 + 50); ctx.stroke()
        ctx.restore()
    # aft shroud
    rrect(ctx, -430, -125, 210, 250, 22)
    g = cairo.LinearGradient(0, -125, 0, 125); g.add_color_stop_rgb(0, *mixc(SILVER, (1, 1, 1), 0.4)); g.add_color_stop_rgb(1, *mixc(SILVER, (0.1, 0.1, 0.3), 0.35))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(3)
    for k in range(1, 4): ctx.move_to(-430 + k*52, -120); ctx.line_to(-430 + k*52, 120); ctx.stroke()
    # main tube
    rrect(ctx, -230, -108, 500, 216, 14)
    g = cairo.LinearGradient(0, -108, 0, 108); g.add_color_stop_rgb(0, 0.97, 0.97, 0.99); g.add_color_stop_rgb(0.5, *SILVER); g.add_color_stop_rgb(1, *mixc(SILVER, (0.1, 0.1, 0.3), 0.4))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.set_source_rgba(0, 0, 0, 0.18); ctx.set_line_width(3)
    for k in range(1, 6): ctx.move_to(-230 + k*85, -104); ctx.line_to(-230 + k*85, 104); ctx.stroke()
    # gold handrails
    ctx.set_source_rgb(*GOLDF); ctx.set_line_width(6)
    ctx.move_to(-200, -70); ctx.line_to(230, -70); ctx.stroke()
    # aperture opening + door hinged on top
    ctx.save(); ctx.translate(270, 0); ctx.scale(0.25, 1); ctx.arc(0, 0, 106, 0, 6.3); ctx.restore()
    ctx.set_source_rgb(*hexc('#14162a')); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.save(); ctx.translate(270, -108); ctx.rotate(-door*1.9)
    rrect(ctx, -10, 0, 24, 216, 8); fill_ink(ctx, mixc(SILVER, (1, 1, 1), 0.3), 5)
    ctx.restore()
    ctx.restore()

def star(ctx, x, y, r, blur=0.0, col=(1, 0.97, 0.8)):
    if blur > 0:
        R = r*(2 + 7*blur)
        g = cairo.RadialGradient(x, y, 0, x, y, R)
        g.add_color_stop_rgba(0, *col, 0.65*blur); g.add_color_stop_rgba(0.5, *col, 0.3*blur); g.add_color_stop_rgba(1, *col, 0)
        ctx.set_source(g); ctx.arc(x, y, R, 0, 6.3); ctx.fill()
        ctx.set_line_width(max(2, r*0.18))
        for k in (0.45, 0.7):
            ctx.arc(x, y, R*k, 0, 6.3); ctx.set_source_rgba(*col, 0.35*blur); ctx.stroke()
    sharp = 1 - blur
    if sharp > 0:
        ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.set_source_rgba(*col, sharp); ctx.set_line_width(max(2, r*0.22))
        L = r*3.2
        ctx.move_to(x - L, y); ctx.line_to(x + L, y); ctx.move_to(x, y - L); ctx.line_to(x, y + L); ctx.stroke()
    ctx.arc(x, y, r*(1 - 0.4*blur), 0, 6.3); ctx.set_source_rgba(1, 1, 1, 1 - 0.5*blur); ctx.fill()

def mirror_face(ctx, x, y, r, glint=0.0):
    ctx.arc(x, y, r + 26, 0, 6.3); fill_ink(ctx, hexc('#8b8f99'), 6)
    ctx.arc(x, y, r, 0, 6.3)
    g = cairo.RadialGradient(x - r*0.3, y - r*0.3, r*0.1, x, y, r)
    g.add_color_stop_rgb(0, 0.96, 0.97, 1.0); g.add_color_stop_rgb(0.6, *hexc('#b7c3d6')); g.add_color_stop_rgb(1, *hexc('#7d8ba6'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.save(); ctx.arc(x, y, r, 0, 6.3); ctx.clip()
    gx = x - r*1.6 + glint*r*3.2
    ctx.move_to(gx - 60, y - r*1.2); ctx.line_to(gx + 20, y - r*1.2); ctx.line_to(gx + 20 - r*0.8, y + r*1.2); ctx.line_to(gx - 60 - r*0.8, y + r*1.2); ctx.close_path()
    ctx.set_source_rgba(1, 1, 1, 0.55); ctx.fill()
    ctx.restore()
    ctx.arc(x, y, r*0.2, 0, 6.3); fill_ink(ctx, hexc('#2a2d3a'), 5)

def mirror_side(ctx, x, y, w, depth, flat=0.0, ghost=False):
    """cross-section of the mirror, concave top. flat>0 makes the edges too flat"""
    def top(u): return y - depth*(u*u) + flat*depth*0.9*max(0, abs(u) - 0.45)**2/0.3
    n = 60
    ctx.move_to(x - w/2, y + 90)
    for i in range(n + 1):
        u = -1 + 2*i/n; ctx.line_to(x + u*w/2, top(u))
    ctx.line_to(x + w/2, y + 90); ctx.close_path()
    g = cairo.LinearGradient(0, y - depth, 0, y + 90); g.add_color_stop_rgb(0, *hexc('#c7d3e6')); g.add_color_stop_rgb(1, *hexc('#7d8ba6'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    # shiny coat
    ctx.set_source_rgb(0.97, 0.98, 1); ctx.set_line_width(6)
    for i in range(n + 1):
        u = -1 + 2*i/n
        (ctx.move_to if i == 0 else ctx.line_to)(x + u*w/2, top(u) + 6)
    ctx.stroke()
    if ghost:
        ctx.set_dash([18, 14]); ctx.set_source_rgb(*hexc('#3fbf5a')); ctx.set_line_width(7)
        for i in range(n + 1):
            u = -1 + 2*i/n
            (ctx.move_to if i == 0 else ctx.line_to)(x + u*w/2, y - depth*u*u - 6)
        ctx.stroke(); ctx.set_dash([])
    return top

def tech(ctx, x, gy, ht, face='neutral', **kw):
    hh = ht/3.5
    hy = gy - 2.98*hh
    ctx.save(); ctx.translate(x, gy); ctx.rotate(kw.get('lean', 0.0)); ctx.translate(-x, -gy)
    ctx.save(); ctx.translate(x, hy - hh*0.05); ctx.scale(1, 1.02); ctx.arc(0, 0, hh*0.72, 0, 6.3); ctx.restore()
    fill_ink(ctx, hexc('#f4f6f8'), max(3, hh*0.07), PLUM)
    ctx.restore()
    person(ctx, x, gy, ht, '#eef1f4', None, face, **kw)

def astronaut(ctx, x, gy, ht, face='smile', **kw):
    hh = ht/3.5
    neck = gy - 2.5*hh; hy = gy - 2.98*hh
    ctx.save(); ctx.translate(x, gy); ctx.rotate(kw.get('lean', 0.0)); ctx.translate(-x, -gy)
    rrect(ctx, x - hh*0.6, neck - hh*0.1, hh*1.2, hh*1.15, hh*0.15); fill_ink(ctx, hexc('#e6e8ec'), max(3, hh*0.07), PLUM)
    ctx.restore()
    person(ctx, x, gy, ht, '#f7f7f7', None, face, **kw)
    ctx.save(); ctx.translate(x, gy); ctx.rotate(kw.get('lean', 0.0)); ctx.translate(-x, -gy)
    ctx.arc(x, hy, hh*0.78, 0, 6.3); ctx.set_source_rgba(0.8, 0.9, 1, 0.18); ctx.fill_preserve()
    ctx.set_source_rgb(*PLUM); ctx.set_line_width(max(3, hh*0.07)); ctx.stroke()
    ctx.arc(x, hy, hh*0.78, 0, 6.3); ctx.set_source_rgb(0.97, 0.97, 0.97); ctx.set_line_width(max(2, hh*0.03)); ctx.stroke()
    ctx.arc(x - hh*0.25, hy - hh*0.35, hh*0.22, math.pi*1.1, math.pi*1.6); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.set_line_width(hh*0.06); ctx.stroke()
    ctx.restore()

def null_tool(ctx, x, y, s=1.0, off=0.0, glow=0.0):
    """test tool: a tall tube on a tripod frame; lens 2 can slip by `off`"""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.set_source_rgb(*INK); ctx.set_line_width(14)
    ctx.move_to(-60, 160); ctx.line_to(-170, 520); ctx.move_to(60, 160); ctx.line_to(170, 520); ctx.stroke()
    ctx.set_source_rgb(*hexc('#6b7280')); ctx.set_line_width(7)
    ctx.move_to(-60, 160); ctx.line_to(-170, 520); ctx.move_to(60, 160); ctx.line_to(170, 520); ctx.stroke()
    rrect(ctx, -60, -260, 120, 440, 14); fill_ink(ctx, hexc('#3d4a5c'), 6)
    rrect(ctx, -80, -300, 160, 50, 10); fill_ink(ctx, hexc('#59667a'), 5)
    rrect(ctx, -80, 150, 160, 40, 10); fill_ink(ctx, hexc('#59667a'), 5)
    # lamp on side
    ctx.arc(95, -200, 26, 0, 6.3); fill_ink(ctx, mixc(hexc('#2c6b3a'), hexc('#5dff7a'), glow), 4)
    ctx.restore()

def lens(ctx, x, y, w, h=34):
    ctx.move_to(x - w/2, y); ctx.curve_to(x - w/4, y - h, x + w/4, y - h, x + w/2, y)
    ctx.curve_to(x + w/4, y + h, x - w/4, y + h, x - w/2, y); ctx.close_path()
    ctx.set_source_rgba(0.75, 0.9, 1, 0.85); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    ctx.move_to(x - w*0.3, y - h*0.25); ctx.line_to(x + w*0.1, y - h*0.45); ctx.set_source_rgba(1, 1, 1, 0.9); ctx.set_line_width(4); ctx.stroke()

def shuttle(ctx, x, y, s=1.0, rot=0.0, bay=0.0, cargo=None):
    """orbiter side view, nose to the right. bay 0..1 opens the doors"""
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(s, s)
    # tail fin
    ctx.move_to(-430, -60); ctx.line_to(-470, -280); ctx.line_to(-400, -280); ctx.line_to(-300, -60); ctx.close_path(); fill_ink(ctx, (0.96, 0.96, 0.97), 6)
    # engines
    for ey in (-30, 20, 60):
        ctx.move_to(-450, ey - 18); ctx.line_to(-520, ey - 32); ctx.line_to(-520, ey + 32); ctx.line_to(-450, ey + 18); ctx.close_path(); fill_ink(ctx, hexc('#6b6f78'), 4)
    # wing
    ctx.move_to(-420, 70); ctx.line_to(80, 70); ctx.line_to(-380, 150); ctx.close_path(); fill_ink(ctx, hexc('#9aa0aa'), 5)
    if bay > 0 and cargo: cargo()
    # fuselage
    ctx.move_to(-460, -60); ctx.line_to(300, -60); ctx.curve_to(400, -60, 470, -10, 480, 20)
    ctx.curve_to(470, 60, 400, 90, 300, 90); ctx.line_to(-460, 90); ctx.close_path(); fill_ink(ctx, (0.97, 0.97, 0.98), 6)
    ctx.move_to(-460, 60); ctx.line_to(360, 60); ctx.curve_to(420, 60, 460, 50, 478, 30); ctx.curve_to(470, 70, 400, 90, 300, 90); ctx.line_to(-460, 90); ctx.close_path(); fill_ink(ctx, hexc('#2a2a30'), 4)
    ctx.move_to(440, -15); ctx.curve_to(465, 0, 478, 12, 480, 20); ctx.curve_to(470, 45, 455, 55, 440, 58); ctx.close_path(); fill_ink(ctx, hexc('#2a2a30'), 4)
    for k in range(3):
        ctx.move_to(330 + k*32, -42); ctx.line_to(356 + k*32, -42); ctx.line_to(352 + k*32, -20); ctx.line_to(326 + k*32, -20); ctx.close_path(); fill_ink(ctx, hexc('#1e2530'), 3)
    # payload bay doors
    if bay > 0:
        for side, hx in ((-1, -280), (1, 260)):
            pass
        ctx.rectangle(-290, -66, 560, 14); fill_ink(ctx, hexc('#3a3f4a'), 4)
    else:
        ctx.set_source_rgba(0, 0, 0, 0.3); ctx.set_line_width(3); ctx.move_to(-290, -45); ctx.line_to(270, -45); ctx.stroke()
    ctx.restore()

def costar(ctx, x, gy, s=1.0, shine=0.0):
    """fridge-sized box with little mirror arms"""
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    rrect(ctx, -120, -440, 240, 440, 16)
    g = cairo.LinearGradient(-120, 0, 120, 0); g.add_color_stop_rgb(0, 0.95, 0.96, 0.98); g.add_color_stop_rgb(1, *hexc('#a9b1bf'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    ctx.set_source_rgba(0, 0, 0, 0.25); ctx.set_line_width(3)
    for k in range(1, 4): ctx.move_to(-115, -440 + k*110); ctx.line_to(115, -440 + k*110); ctx.stroke()
    ctx.set_source_rgb(*GOLDF); ctx.set_line_width(8)
    ctx.move_to(-90, -380); ctx.line_to(-90, -300); ctx.stroke()
    # arms holding two round mirrors on top: the "glasses"
    for sx in (-1, 1):
        ctx.move_to(sx*40, -440); ctx.line_to(sx*70, -520); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
        ctx.arc(sx*70, -540, 44, 0, 6.3)
        g = cairo.RadialGradient(sx*70 - 12, -552, 4, sx*70, -540, 44); g.add_color_stop_rgb(0, 1, 1, 1); g.add_color_stop_rgb(1, *hexc('#8fb4d9'))
        ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(7); ctx.stroke()
    ctx.move_to(-26, -540); ctx.curve_to(-10, -560, 10, -560, 26, -540); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    if shine > 0:
        ctx.set_source_rgba(1, 1, 1, shine)
        for sx in (-1, 1):
            ctx.move_to(sx*70 - 8, -600); ctx.line_to(sx*70 + 8, -600); ctx.line_to(sx*70, -640); ctx.close_path(); ctx.fill()
    ctx.restore()

def fridge(ctx, x, gy, s=1.0):
    ctx.save(); ctx.translate(x, gy); ctx.scale(s, s)
    rrect(ctx, -115, -460, 230, 460, 22); fill_ink(ctx, hexc('#e9eef2'), 6)
    ctx.move_to(-115, -300); ctx.line_to(115, -300); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    for y0, y1 in ((-430, -340), (-260, -120)):
        rrect(ctx, 80, y0, 16, y1 - y0, 6); fill_ink(ctx, hexc('#9aa3ad'), 3)
    for k, c in enumerate(('#e0503a', '#3f7fd2', '#f2c230')):
        ctx.arc(-60 + k*40, -220 + (k % 2)*30, 14, 0, 6.3); fill_ink(ctx, hexc(c), 3)
    ctx.restore()

def clean_room(ctx, fy):
    ctx.rectangle(-2000, -2000, 5000, fy + 2000); ctx.set_source_rgb(*hexc('#e8eef3')); ctx.fill()
    ctx.set_source_rgba(0.2, 0.3, 0.5, 0.12); ctx.set_line_width(4)
    for i in range(-10, 25): ctx.move_to(i*180, -2000); ctx.line_to(i*180, fy); ctx.stroke()
    ctx.move_to(-2000, fy - 700); ctx.line_to(3000, fy - 700); ctx.stroke()
    for i in range(-6, 14):
        rrect(ctx, i*360 + 40, -300, 280, 60, 10); ctx.set_source_rgba(1, 1, 0.92, 0.9); ctx.fill()
    ctx.rectangle(-2000, fy, 5000, 2500); fill_ink(ctx, hexc('#c9d2dc'), 5)
    ctx.set_source_rgba(0, 0, 0, 0.08); ctx.set_line_width(3)
    for i in range(-10, 30): ctx.move_to(i*160, fy); ctx.line_to(i*160 - 400, fy + 1500); ctx.stroke()

def control_room(ctx, fy):
    ctx.rectangle(-2000, -2000, 5000, fy + 2000)
    g = cairo.LinearGradient(0, 0, 0, fy); g.add_color_stop_rgb(0, *hexc('#2b3350')); g.add_color_stop_rgb(1, *hexc('#47507a'))
    ctx.set_source(g); ctx.fill()
    ctx.rectangle(-2000, fy, 5000, 2500); fill_ink(ctx, hexc('#5a5f6e'), 5)

def screen(ctx, x, y, w, h, inner):
    rrect(ctx, x - w/2 - 24, y - h/2 - 24, w + 48, h + 48, 18); fill_ink(ctx, hexc('#2a2d36'), 6)
    rrect(ctx, x - w/2, y - h/2, w, h, 8); ctx.set_source_rgb(*hexc('#060818')); ctx.fill()
    ctx.save(); rrect(ctx, x - w/2, y - h/2, w, h, 8); ctx.clip(); inner(); ctx.restore()

def desk(ctx, x0, x1, y):
    ctx.rectangle(x0, y, x1 - x0, 40); fill_ink(ctx, hexc('#8a6a4a'), 5)
    ctx.rectangle(x0 + 20, y + 40, 30, 260); fill_ink(ctx, hexc('#6b4f36'), 4)
    ctx.rectangle(x1 - 50, y + 40, 30, 260); fill_ink(ctx, hexc('#6b4f36'), 4)

def dartboard(ctx, x, y, r):
    cols = ['#2a2a30', '#efe3c4']
    for k in range(10, 0, -1):
        ctx.arc(x, y, r*k/10, 0, 6.3); fill_ink(ctx, hexc(cols[k % 2] if k > 1 else '#d23a2e'), 4)
    ctx.set_source_rgba(0, 0, 0, 0.3); ctx.set_line_width(3)
    for k in range(12):
        a = k*math.pi/6; ctx.move_to(x + math.cos(a)*r*0.1, y + math.sin(a)*r*0.1); ctx.line_to(x + math.cos(a)*r, y + math.sin(a)*r); ctx.stroke()

def dart(ctx, x, y, s=1.0, ang=-0.5):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(-70, 0); ctx.set_source_rgb(*INK); ctx.set_line_width(8); ctx.stroke()
    rrect(ctx, -110, -9, 50, 18, 8); fill_ink(ctx, hexc('#c9362c'), 3)
    ctx.move_to(-110, 0); ctx.line_to(-150, -24); ctx.line_to(-140, 0); ctx.line_to(-150, 24); ctx.close_path(); fill_ink(ctx, hexc('#f2c230'), 3)
    ctx.restore()

def galaxy(ctx, x, y, r, blur=0.0, rot=0.0):
    rnd = random.Random(8)
    g = cairo.RadialGradient(x, y, 0, x, y, r*(0.5 + 0.6*blur))
    g.add_color_stop_rgba(0, 1, 0.95, 0.8, 0.9); g.add_color_stop_rgba(1, 1, 0.9, 0.8, 0)
    ctx.set_source(g); ctx.arc(x, y, r, 0, 6.3); ctx.fill()
    for k in range(140):
        arm = k % 2; u = rnd.random()
        a = rot + arm*math.pi + u*4.2; rr = r*(0.1 + 0.85*u)
        px = x + math.cos(a)*rr + rnd.uniform(-10, 10); py = y + math.sin(a)*rr*0.7 + rnd.uniform(-10, 10)
        rad = 3 + 3*rnd.random() + blur*14
        ctx.arc(px, py, rad, 0, 6.3); ctx.set_source_rgba(0.75, 0.85, 1, 0.9 - 0.65*blur); ctx.fill()

def shapes_chart(ctx, x, y, s, blur):
    def draw():
        rrect(ctx, x - 200*s, y - 300*s, 400*s, 600*s, 14); fill_ink(ctx, (0.98, 0.98, 0.96), 5)
        rows = [(1, 110), (2, 70), (3, 48), (4, 32)]
        yy = y - 220*s
        for n, sz in rows:
            for k in range(n):
                cx = x + (k - (n - 1)/2)*sz*2.1*s; r = sz*s*0.8
                kind = (k + n) % 3
                if kind == 0: ctx.arc(cx, yy, r, 0, 6.3)
                elif kind == 1: ctx.rectangle(cx - r, yy - r, 2*r, 2*r)
                else: ctx.move_to(cx, yy - r); ctx.line_to(cx + r, yy + r); ctx.line_to(cx - r, yy + r); ctx.close_path()
                ctx.set_source_rgb(*INK); ctx.fill()
            yy += sz*s*2.3
    blurred(ctx, draw, blur)

def stack_block(ctx, x, y, w, col):
    rrect(ctx, x - w/2, y - w*0.6, w, w*0.6, 8); fill_ink(ctx, hexc(col), 5)

# ---------------------------------------------------------------- shots
def s_hook(ctx, t, lt):
    tb = char_t(0, "blurry") - T[0]
    cam = (1.0 + lt*0.035, 0, 0)
    b = 26*sstep((lt - tb + 0.2)/0.5)
    def scene():
        layer(ctx, cam, 0.2, lambda: space_sky(ctx, 1))
        layer(ctx, cam, 0.5, lambda: earth(ctx, 540, 1450, 2600, t))
        layer(ctx, cam, 1.0, lambda: telescope(ctx, 500, 840, 0.88, -0.18 + 0.03*math.sin(t*0.6), 0.55))
    blurred(ctx, scene, b)

def s_setting(ctx, t, lt):
    fy = 1500
    cam = (1.04 + lt*0.02, 0, 0)
    def mid():
        clean_room(ctx, fy)
        # mirror on a stand
        ctx.rectangle(500, 1300, 80, 200); fill_ink(ctx, hexc('#6b7280'), 5)
        ctx.rectangle(380, 1460, 320, 50); fill_ink(ctx, hexc('#59667a'), 5)
        mirror_face(ctx, 540, 900, 360, (lt*0.35) % 1.4)
        def pad(ctx2, ex, ey, hh):
            ctx2.arc(ex - 10, ey - 10, 34, 0, 6.3); fill_ink(ctx2, hexc('#f2c230'), 4)
        tech(ctx, 270, fy + 160, 500, 'smile', arms=(-0.2, -2.0 + 0.25*math.sin(lt*6)), prop=pad, look=1)
        tech(ctx, 820, fy + 200, 500, 'neutral', look=-1)
    layer(ctx, cam, 1.0, mid)

def rays(ctx, xs, y0, top_fn, cx, w, focus, a=1.0, col=(1, 0.85, 0.3)):
    ctx.set_source_rgba(*col, a); ctx.set_line_width(5)
    for u in xs:
        x = cx + u*w/2; ys = top_fn(u)
        ctx.move_to(x, y0); ctx.line_to(x, ys); ctx.line_to(*focus(u)); ctx.stroke()

def s_tool(ctx, t, lt):
    fy = 1560
    cam = (1.05 + lt*0.03, 0, 60)
    def mid():
        clean_room(ctx, fy)
        # mirror lying face up, seen side-on, on a low cradle
        ctx.rectangle(220, fy - 120, 640, 120); fill_ink(ctx, hexc('#59667a'), 5)
        mirror_side(ctx, 540, fy - 200, 700, 60)
        # tool hanging above on a gantry
        ctx.rectangle(60, 300, 40, fy - 300); fill_ink(ctx, hexc('#7c8594'), 5)
        ctx.rectangle(60, 280, 960, 46); fill_ink(ctx, hexc('#7c8594'), 5)
        ctx.rectangle(980, 300, 40, fy - 300); fill_ink(ctx, hexc('#7c8594'), 5)
        null_tool(ctx, 540, 640, 0.75, glow=0.5 + 0.5*math.sin(t*5))
        # light beam
        ctx.set_source_rgba(0.5, 0.9, 1, 0.35 + 0.15*math.sin(t*7))
        ctx.move_to(520, 790); ctx.line_to(560, 790); ctx.line_to(860, fy - 150); ctx.line_to(220, fy - 150); ctx.close_path(); ctx.fill()
        tech(ctx, 830, fy + 330, 500, 'neutral', look=-1, arms=(-0.2, -1.3))
    layer(ctx, cam, 1.0, mid)

def s_lens(ctx, t, lt):
    ts_ = char_t(3, "one point") - T[3]
    k = sstep((lt - ts_)/0.7)
    cam = (1.0 + lt*0.03, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#1d2236')); ctx.paint()
        ctx.set_source_rgba(0.3, 0.5, 0.8, 0.15); ctx.set_line_width(2)
        for i in range(-10, 30): ctx.move_to(i*60, -600); ctx.line_to(i*60, 2600); ctx.move_to(-600, i*60 + 200); ctx.line_to(2000, i*60 + 200); ctx.stroke()
        # cutaway tube
        rrect(ctx, 300, 260, 480, 1400, 30); fill_ink(ctx, hexc('#3d4a5c'), 8)
        rrect(ctx, 340, 300, 400, 1320, 20); ctx.set_source_rgb(*hexc('#141a2a')); ctx.fill()
        ys = [520, 900 + 150*k, 1300]
        # light rays through the lenses
        spread = 120
        ctx.set_source_rgba(1, 0.85, 0.3, 0.75); ctx.set_line_width(6)
        for sgn in (-1, 1):
            ctx.move_to(540 + sgn*spread, 300); ctx.line_to(540 + sgn*spread, ys[0]); ctx.line_to(540 + sgn*40, ys[1])
            ctx.line_to(540 + sgn*(140 + 60*k), ys[2]); ctx.line_to(540 + sgn*(140 + 160*k), 1620); ctx.stroke()
        for i, y in enumerate(ys): lens(ctx, 540, y, 340, 40)
        # brackets on the tube wall
        for y in ys:
            ctx.rectangle(340, y - 12, 30, 24); fill_ink(ctx, hexc('#9aa3ad'), 3)
            ctx.rectangle(710, y - 12, 30, 24); fill_ink(ctx, hexc('#9aa3ad'), 3)
        # ghost of where lens 2 should be
        if k > 0.05:
            ctx.set_dash([14, 10]); ctx.set_source_rgba(0.35, 0.9, 0.45, 0.9); ctx.set_line_width(5)
            ctx.move_to(370, 900); ctx.curve_to(455, 860, 625, 860, 710, 900); ctx.curve_to(625, 940, 455, 940, 370, 900); ctx.stroke(); ctx.set_dash([])
            # tiny gap arrows
            ctx.set_source_rgb(0.95, 0.4, 0.3); ctx.set_line_width(6)
            ctx.move_to(820, 900); ctx.line_to(820, 900 + 150*k); ctx.stroke()
            for yy, d in ((900, 1), (900 + 150*k, -1)):
                ctx.move_to(800, yy + d*22); ctx.line_to(820, yy); ctx.line_to(840, yy + d*22); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_polish(ctx, t, lt):
    fy = 1600
    cam = (1.04 + lt*0.02, 0, 0)
    fl = sstep((lt - 1.6)/2.0)
    def mid():
        clean_room(ctx, fy)
        null_tool(ctx, 840, 640, 0.6, glow=1.0)
        # thumbs up technician
        tech(ctx, 175, fy + 120, 440, 'smile', arms=(-0.05, -2.6), look=1)
        # mirror cross-section being polished
        ctx.rectangle(340, fy - 60, 540, 60); fill_ink(ctx, hexc('#59667a'), 5)
        top = mirror_side(ctx, 610, fy - 170, 600, 60, fl, ghost=fl > 0.05)
        u = math.sin(lt*2.2)*0.9
        px = 610 + u*300; py = top(u)
        rrect(ctx, px - 70, py - 40, 140, 36, 10); fill_ink(ctx, hexc('#f2c230'), 4)
        ctx.move_to(px, py - 40); ctx.line_to(px, py - 300); ctx.set_source_rgb(*INK); ctx.set_line_width(12); ctx.stroke()
        rrect(ctx, px - 50, py - 330, 100, 40, 12); fill_ink(ctx, hexc('#7a4a2c'), 4)
    layer(ctx, cam, 1.0, mid)

def s_launch(ctx, t, lt):
    cam = (1.05 + lt*0.03, 0, 0)
    up = sstep((lt - 0.3)/1.4); pn = sstep((lt - 1.6)/0.8)
    layer(ctx, cam, 0.2, lambda: space_sky(ctx, 2))
    layer(ctx, cam, 0.5, lambda: earth(ctx, 540, 1500, 2600, t))
    def mid():
        def cargo():
            # telescope rising from the bay
            telescope(ctx, 0, -60 - 190*up, 0.55, 0.0, 0.0, panels=pn)
        shuttle(ctx, 540, 1000, 0.95, 0.0, 1.0, cargo)
    layer(ctx, cam, 1.0, mid)

def s_first(ctx, t, lt):
    fy = 1550
    th = char_t(6, "Every star") - T[6]
    bl = sstep((lt - th + 0.3)/0.6)
    cam = (1.05 + lt*0.035, 0, -60)
    def mid():
        control_room(ctx, fy)
        def inner():
            rnd = random.Random(4)
            for k in range(9):
                star(ctx, 250 + rnd.random()*580, 420 + rnd.random()*420, 10 + rnd.random()*10, bl*0.9)
            star(ctx, 540, 640, 26, bl)
        screen(ctx, 540, 640, 640, 480, inner)
        desk(ctx, 60, 1020, 1180)
        for k, x in enumerate((240, 540, 840)):
            rrect(ctx, x - 70, 1110, 140, 70, 8); fill_ink(ctx, hexc('#3a3f4a'), 4)
        f = 'scared' if lt > th else 'smile'
        person(ctx, 260, fy + 260, 540, '#5c7fa3', 'glasses', f, look=1, arms=(-0.2, -1.0) if lt > th else None)
        person(ctx, 820, fy + 260, 540, '#a65b3c', None, f, look=-1, arms=(1.0, 0.2) if lt > th else None)
    layer(ctx, cam, 1.0, mid)

def s_tenx(ctx, t, lt):
    fy = 1500
    cam = (1.02 + lt*0.03, 0, -40)
    n = min(10, int(lt*5.0) + 1)
    def mid():
        clean_room(ctx, fy)
        stack_block(ctx, 300, fy, 150, '#3fbf5a')
        for k in range(n):
            drop = 0
            if k == n - 1 and n < 10:
                drop = 160*(1 - clamp((lt*5.0 - k)*3))
            stack_block(ctx, 720, fy - k*90 - drop, 150, '#e0503a')
        tech(ctx, 520, fy + 300, 520, 'shock' if n > 5 else 'neutral', look=1 if n > 3 else -1, arms=(-0.3, -1.0))
    layer(ctx, cam, 1.0, mid)

def s_return(ctx, t, lt):
    gy = 1500
    cam = (1.04 + lt*0.03, 0, 0)
    layer(ctx, cam, 0.2, lambda: (sky(ctx, '#3e7fd2', '#b8d0ec', -600, 1500), cloud(ctx, 120, 760, 1.0), cloud(ctx, 800, 900, 0.8)))
    def mid():
        # tiny telescope far up in the sky
        ctx.arc(820, 330, 110, 0, 6.3); ctx.set_source_rgba(0.05, 0.07, 0.2, 0.85); ctx.fill()
        telescope(ctx, 820, 330, 0.18, -0.3, 0.55)
        ctx.rectangle(-2000, gy, 5000, 2000); fill_ink(ctx, hexc('#8d8478'), 5)
        # repair shop
        ctx.rectangle(60, gy - 600, 560, 600); fill_ink(ctx, hexc('#d9a56a'), 5)
        ctx.move_to(40, gy - 600); ctx.line_to(640, gy - 600); ctx.line_to(600, gy - 500); ctx.line_to(80, gy - 500); ctx.close_path(); fill_ink(ctx, hexc('#c9362c'), 5)
        for k in range(6):
            ctx.rectangle(80 + k*93, gy - 600, 46, 100); ctx.set_source_rgba(1, 1, 1, 0.8); ctx.fill()
        ctx.move_to(40, gy - 600); ctx.line_to(640, gy - 600); ctx.line_to(600, gy - 500); ctx.line_to(80, gy - 500); ctx.close_path()
        ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        rrect(ctx, 110, gy - 430, 260, 250, 8); fill_ink(ctx, hexc('#bcd8ea'), 5)
        rrect(ctx, 420, gy - 330, 140, 330, 8); fill_ink(ctx, hexc('#6b4f36'), 5)
        # wrench sign as a picture
        ctx.save(); ctx.translate(240, gy - 305); ctx.rotate(0.7)
        ctx.rectangle(-70, -12, 140, 24); fill_ink(ctx, hexc('#8b8f99'), 4)
        ctx.arc(-80, 0, 30, 0.6, 5.7); fill_ink(ctx, hexc('#8b8f99'), 4)
        ctx.restore()
        # shrugging technician with an empty box
        person(ctx, 820, gy + 260, 560, '#5c7fa3', 'cap', 'bored', arms=(-1.25, 1.25), look=-1)
        ctx.rectangle(650, gy + 120, 140, 110); fill_ink(ctx, hexc('#c9a06a'), 4)
        ctx.move_to(650, gy + 120); ctx.line_to(620, gy + 80); ctx.move_to(790, gy + 120); ctx.line_to(820, gy + 80); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_darts(ctx, t, lt):
    tu = T[10] - T[9]
    hits = [0.3, 0.75, 1.2, 1.6]
    pull = sstep((lt - tu - 0.05)/0.9)
    cam = (lerp(2.6, 1.0, pull) + lt*0.02, lerp(300, 0, pull), lerp(-360, 0, pull))
    def mid():
        ctx.set_source_rgb(*hexc('#e8d7b4')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        ctx.set_source_rgba(*hexc('#c7b28a'), 0.6)
        for i in range(-10, 30): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()
        dartboard(ctx, 540, 900, 400)
        offs = [(0, 0), (16, -12), (-10, 14), (8, 18)]
        for k, ht in enumerate(hits):
            if lt < ht: continue
            fly = clamp((lt - ht)*10)
            dart(ctx, 840 + offs[k][0] + (1 - fly)*200, 540 + offs[k][1] + (1 - fly)*80, 1.0, -0.4)
        if pull > 0:
            person(ctx, 900, 1900, 600, '#7a4a6b', 'bonnet', 'bored', look=-1, legs_hidden=1)
    layer(ctx, cam, 1.0, mid)

def s_glasses(ctx, t, lt):
    tg = char_t(11, "a lens") - T[11]
    k = sstep((lt - tg)/0.6)
    cam = (1.04 + lt*0.03, 0, 0)
    def mid():
        ctx.set_source_rgb(*hexc('#dfe8e4')); ctx.rectangle(-2000, -2000, 5000, 5000); ctx.fill()
        ctx.set_source_rgba(0.5, 0.65, 0.6, 0.35)
        for i in range(-10, 30): ctx.rectangle(i*90, -2000, 40, 6000); ctx.fill()
        shapes_chart(ctx, 540, 640, 1.0, 22*(1 - k))
        ctx.rectangle(-1000, 1350, 3000, 1200); fill_ink(ctx, hexc('#8a5a36'))
        hh = 640/3.5; px, gy = 540, 1950
        person(ctx, px, gy, 640, '#3d6b52', None, 'smile' if k > 0.6 else 'strain', legs_hidden=1)
        # glasses dropping onto the face
        hy = gy - 2.98*hh
        gy2 = lerp(hy - 260, hy - hh*0.02, k)
        if lt > tg - 0.4:
            ex = hh*1.06*0.13
            ctx.set_source_rgb(*INK); ctx.set_line_width(hh*0.05)
            for s in (-1, 1): ctx.arc(px + s*ex, gy2, hh*0.16, 0, 6.3); ctx.stroke()
            ctx.move_to(px - ex + hh*0.16, gy2); ctx.line_to(px + ex - hh*0.16, gy2); ctx.stroke()
            for s in (-1, 1): ctx.move_to(px + s*(ex + hh*0.16), gy2); ctx.line_to(px + s*hh*0.5, gy2 - hh*0.05); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_costar(ctx, t, lt):
    fy = 1520
    cam = (1.03 + lt*0.02, 0, 0)
    tf = char_t(12, "the size") - T[12]
    def mid():
        clean_room(ctx, fy)
        costar(ctx, 450, fy + 40, 1.0, 0.0)
        if lt > tf - 0.2:
            fridge(ctx, 760, fy + 40, 0.98)
        tech(ctx, 170, fy + 300, 440, 'smile', look=1)
    layer(ctx, cam, 1.0, mid)

def s_spacewalk(ctx, t, lt):
    cam = (1.0 + lt*0.03, 0, 0)
    ins = sstep((lt - 1.0)/2.6)
    layer(ctx, cam, 0.2, lambda: space_sky(ctx, 3))
    layer(ctx, cam, 0.5, lambda: earth(ctx, 540, 1600, 2600, t))
    def mid():
        # telescope upright, aperture up, side hatch open at the bottom
        ctx.save(); ctx.translate(600, 1240 + 300*(1 - ins)); ctx.scale(0.5, 0.5)
        costar(ctx, 0, 0, 1.0)
        ctx.restore()
        telescope(ctx, 600, 760, 1.0, -math.pi/2, 0.0)
        astronaut(ctx, 300 + 8*math.sin(t*1.3), 1620 - 230*ins + 10*math.sin(t), 440, 'strain', arms=(-1.5, -2.2), lean=0.25)
        astronaut(ctx, 880 + 10*math.sin(t*1.1 + 1), 1290 + 12*math.sin(t*0.9), 420, 'smile', arms=(-0.5, -1.8), look=-1, lean=-0.2)
        # tether
        ctx.set_source_rgb(0.95, 0.85, 0.3); ctx.set_line_width(5)
        ctx.move_to(880, 1200); ctx.curve_to(800, 1100, 760, 1000, 690, 960); ctx.stroke()
    layer(ctx, cam, 1.0, mid)

def s_sharp(ctx, t, lt):
    fy = 1550
    cam = (1.05 + lt*0.035, 0, -60)
    bl = 1 - sstep((lt - 0.3)/0.9)
    def mid():
        control_room(ctx, fy)
        def inner():
            rnd = random.Random(4)
            for k in range(9):
                star(ctx, 250 + rnd.random()*580, 420 + rnd.random()*420, 10 + rnd.random()*10, bl*0.9)
            galaxy(ctx, 540, 640, 170, bl, t*0.1)
        screen(ctx, 540, 640, 640, 480, inner)
        desk(ctx, 60, 1020, 1180)
        cheer = lt > 1.3
        a = 0.15*math.sin(t*9) if cheer else 0
        person(ctx, 260, fy + 260, 540, '#5c7fa3', 'glasses', 'smile', look=1, arms=(-2.4 + a, 2.4 - a) if cheer else None)
        person(ctx, 820, fy + 260, 540, '#a65b3c', None, 'smile', look=-1, arms=(-2.4 - a, 2.4 + a) if cheer else None)
    layer(ctx, cam, 1.0, mid)

def s_museum(ctx, t, lt):
    fy = 1450
    cam = (1.04 + lt*0.02, 0, 0)
    def mid():
        ctx.rectangle(-2000, -2000, 5000, fy + 2000)
        g = cairo.LinearGradient(0, 0, 0, fy); g.add_color_stop_rgb(0, *hexc('#7a2f3a')); g.add_color_stop_rgb(1, *hexc('#a04a52'))
        ctx.set_source(g); ctx.fill()
        ctx.rectangle(-2000, fy, 5000, 2000); fill_ink(ctx, hexc('#b08a5e'), 5)
        ctx.set_source_rgba(0, 0, 0, 0.1); ctx.set_line_width(3)
        for i in range(-10, 30): ctx.move_to(i*140, fy); ctx.line_to(i*140, fy + 1500); ctx.stroke()
        # framed sharp galaxy picture
        rrect(ctx, 500, 320, 400, 330, 6); fill_ink(ctx, hexc('#c9a24a'), 6)
        ctx.rectangle(530, 350, 340, 270); ctx.set_source_rgb(*hexc('#060818')); ctx.fill()
        ctx.save(); ctx.rectangle(530, 350, 340, 270); ctx.clip(); galaxy(ctx, 700, 485, 110, 0.0, 0.4)
        star(ctx, 590, 400, 8, 0); star(ctx, 820, 570, 6, 0); ctx.restore()
        # plinth + costar
        ctx.rectangle(170, fy - 160, 340, 160); fill_ink(ctx, hexc('#efe8dc'), 5)
        costar(ctx, 340, fy - 160, 0.9)
        # rope barrier
        for x in (130, 560):
            ctx.rectangle(x - 10, fy + 30, 20, 200); fill_ink(ctx, hexc('#c9a24a'), 4)
            ctx.arc(x, fy + 30, 18, 0, 6.3); fill_ink(ctx, hexc('#c9a24a'), 4)
        ctx.move_to(130, fy + 50); ctx.curve_to(280, fy + 140, 410, fy + 140, 560, fy + 50); ctx.set_source_rgb(*hexc('#8a1f2a')); ctx.set_line_width(14); ctx.stroke()
        person(ctx, 680, fy + 400, 500, '#5c7fa3', 'glasses', 'smile', look=-1, blink=(int(t*10) % 23 == 0))
        person(ctx, 885, fy + 430, 380, '#e0a03a', 'cap', 'smile', look=-1)
    layer(ctx, cam, 1.0, mid)

SHOTS = [(0.0, s_hook), (T[1]-0.05, s_setting), (T[2]-0.1, s_tool), (T[3]-0.1, s_lens), (T[4]-0.1, s_polish),
         (T[5]-0.1, s_launch), (T[6]-0.1, s_first), (T[7]-0.1, s_tenx), (T[8]-0.1, s_return),
         (T[9]-0.1, s_darts), (T[11]-0.1, s_glasses), (T[12]-0.1, s_costar), (T[13]-0.1, s_spacewalk),
         (T[14]-0.1, s_sharp), (T[15]-0.1, s_museum), (END, None)]

_ts3 = char_t(3, "one point")
_tb0 = char_t(0, "blurry")
KICKS += [(_tb0, 10), (_ts3 + 0.35, 12), (char_t(6, "Every star"), 12)]
KICKS += [(T[7] - 0.1 + k/5.0, 8) for k in range(1, 10)]
KICKS += [(T[9] - 0.1 + h + 0.1, 10) for h in (0.3, 0.75, 1.2, 1.6)]
KICKS += [(T[12] - 0.1 + (char_t(12, "the size") - T[12]) - 0.2, 10)]
