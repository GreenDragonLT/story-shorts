import cairo, math, json, sys, subprocess, random

FPS = 30
OUT_W, OUT_H = int(sys.argv[3]) if len(sys.argv) > 3 else 1440, 0
OUT_H = OUT_W * 16 // 9
S = OUT_W / 1080.0
W, H = 1080, 1920

TIM = json.load(open("timing_am_michael.json"))
def ts(i): return TIM[i]["start"]
END = TIM[-1]["end"] + 0.6
NF = int(END * FPS)

INK = (0.043, 0.039, 0.047)
PLUM = (0.141, 0.090, 0.149)
def hexc(h, a=None):
    h = h.lstrip('#'); c = tuple(int(h[i:i+2], 16)/255 for i in (0, 2, 4))
    return c if a is None else c + (a,)

def clamp(x, a=0, b=1): return max(a, min(b, x))
def sstep(x): x = clamp(x); return x*x*x*(x*(x*6-15)+10)
def lerp(a, b, t): return a + (b-a)*t
def mixc(c1, c2, t): return tuple(lerp(a, b, t) for a, b in zip(c1, c2))

# ---------------------------------------------------------------- primitives
def fill_ink(ctx, col, lw=4.5, ink=INK):
    ctx.set_source_rgb(*col[:3]); ctx.fill_preserve()
    ctx.set_source_rgb(*ink); ctx.set_line_width(lw); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()

def rrect(ctx, x, y, w, h, r):
    r = min(r, w/2, h/2)
    ctx.new_sub_path()
    ctx.arc(x+w-r, y+r, r, -math.pi/2, 0); ctx.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    ctx.arc(x+r, y+h-r, r, math.pi/2, math.pi); ctx.arc(x+r, y+r, r, math.pi, 1.5*math.pi)
    ctx.close_path()

def sky(ctx, top, hor, y0=-1500, y1=1500):
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgb(0, *hexc(top)); g.add_color_stop_rgb(1, *hexc(hor))
    ctx.set_source(g); ctx.rectangle(-4000, -4000, 9000, 9000); ctx.fill()

def cloud(ctx, x, y, s, col=(1, 1, 1), a=0.9):
    ctx.set_source_rgba(*col, a)
    for dx, dy, r in [(0, 0, 60), (60, -25, 70), (130, 0, 55), (60, 15, 60)]:
        ctx.arc(x+dx*s, y+dy*s, r*s, 0, 2*math.pi); ctx.fill()

def house(ctx, x, gy, w, h, col, snow=0.0, lit=False, seed=0):
    rnd = random.Random(seed)
    # body
    ctx.rectangle(x, gy-h, w, h); fill_ink(ctx, hexc(col))
    # shade side strip
    ctx.set_source_rgba(0.15, 0.12, 0.3, 0.18); ctx.rectangle(x+w*0.86, gy-h, w*0.14, h); ctx.fill()
    # plinth
    ctx.rectangle(x-4, gy-38, w+8, 38); fill_ink(ctx, hexc('#7c7468'), 3.5)
    # cornice
    ctx.rectangle(x-10, gy-h-22, w+20, 24); fill_ink(ctx, hexc('#d9cdb4'), 3.5)
    if snow > 0:
        ctx.set_source_rgb(0.97, 0.98, 1.0); rrect(ctx, x-12, gy-h-22-16*snow, w+24, 16*snow+6, 8*snow); ctx.fill()
    # chimney
    cx = x + w*rnd.uniform(0.15, 0.7)
    ctx.rectangle(cx, gy-h-80, 34, 58); fill_ink(ctx, hexc('#8a4b3a'), 3.5)
    ctx.rectangle(cx-5, gy-h-90, 44, 14); fill_ink(ctx, hexc('#6d3c2f'), 3)
    # windows
    cols = max(2, int(w // 95)); rows = max(2, int((h-80)//130))
    ww, wh = 46, 74
    for r in range(rows):
        for c in range(cols):
            wx = x + (c+0.5)*w/cols - ww/2; wy = gy - h + 40 + r*(h-90)/rows
            ctx.rectangle(wx-6, wy-10, ww+12, 10); fill_ink(ctx, hexc('#d9cdb4'), 2.5)  # hood
            ctx.rectangle(wx, wy, ww, wh)
            fill_ink(ctx, hexc('#ffd27a') if (lit and rnd.random() < 0.6) else hexc('#3b4a63'), 3.5)
            ctx.set_source_rgb(*INK); ctx.set_line_width(2)
            ctx.move_to(wx+ww/2, wy); ctx.line_to(wx+ww/2, wy+wh); ctx.move_to(wx, wy+wh/2); ctx.line_to(wx+ww, wy+wh/2); ctx.stroke()
            ctx.rectangle(wx-4, wy+wh, ww+8, 8); fill_ink(ctx, hexc('#d9cdb4'), 2.5)  # sill
    # door
    dx = x + w*0.12
    rrect(ctx, dx, gy-120, 52, 82, 6); fill_ink(ctx, hexc('#4a3226'), 3.5)

def street(ctx, gy, col='#8d8478', x0=-3000, x1=6000):
    ctx.rectangle(x0, gy, x1-x0, 3000); fill_ink(ctx, hexc(col), 4.5)
    ctx.set_source_rgba(0, 0, 0, 0.08)
    for i in range(int(x0), int(x1), 70):
        ctx.rectangle(i, gy+40, 40, 10); ctx.fill()
        ctx.rectangle(i+35, gy+110, 40, 10); ctx.fill()
    ctx.rectangle(x0, gy, x1-x0, 22); fill_ink(ctx, hexc('#b3ab9d'), 3)  # curb/sidewalk

def tank(ctx, cx, gy, w, h, col='#8a9099', bulge=0.0, cut=False, fill_level=0.0, fill_col='#3a1c0a', streaks=0.0, paint=0.0):
    x = cx - w/2
    # body with bulge
    ctx.move_to(x, gy)
    ctx.curve_to(x - bulge, gy - h*0.35, x - bulge, gy - h*0.65, x, gy - h)
    ctx.curve_to(x + w*0.3, gy - h - 34, x + w*0.7, gy - h - 34, x + w, gy - h)
    ctx.curve_to(x + w + bulge, gy - h*0.65, x + w + bulge, gy - h*0.35, x + w, gy)
    ctx.close_path()
    g = cairo.LinearGradient(x, 0, x+w, 0)
    base = hexc(col); paintc = hexc('#5a3a22')
    c = mixc(base, paintc, paint)
    g.add_color_stop_rgb(0, *mixc(c, (1, 1, 1), 0.12)); g.add_color_stop_rgb(0.55, *c); g.add_color_stop_rgb(1, *mixc(c, (0.1, 0.1, 0.25), 0.45))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    if cut:
        ctx.save()
        rrect(ctx, x+30, gy-h+20, w-60, h-30, 10); ctx.set_source_rgb(*hexc('#2b2f3a')); ctx.fill()
        if fill_level > 0:
            ctx.rectangle(x+30, gy-10-fill_level, w-60, fill_level); ctx.set_source_rgb(*hexc(fill_col)); ctx.fill()
        rrect(ctx, x+30, gy-h+20, w-60, h-30, 10); ctx.set_source_rgb(*INK); ctx.set_line_width(5); ctx.stroke()
        ctx.restore()
    else:
        # rivet rings
        ctx.set_source_rgba(0, 0, 0, 0.35)
        for k in range(1, 7):
            yy = gy - h*k/7
            ctx.set_line_width(2.5); ctx.move_to(x+4, yy); ctx.line_to(x+w-4, yy); ctx.stroke()
            for j in range(int(w//28)):
                ctx.arc(x+14+j*28, yy+7, 3.2, 0, 2*math.pi); ctx.fill()
        if streaks > 0:
            for j, sx in enumerate([0.2, 0.37, 0.61, 0.8]):
                L = h*0.55*clamp(streaks*1.3 - j*0.12)
                if L <= 0: continue
                ctx.set_source_rgba(*hexc('#3a1c0a'), 0.85*(1-paint))
                ctx.move_to(x+w*sx-6, gy-h*0.62); ctx.line_to(x+w*sx+6, gy-h*0.62)
                ctx.line_to(x+w*sx+4, gy-h*0.62+L); ctx.arc(x+w*sx, gy-h*0.62+L, 5, 0, math.pi); ctx.close_path(); ctx.fill()

def trestle(ctx, x0, x1, y, bend=0.0, bend_x=0.0):
    # elevated railway: deck + posts
    def by(x):
        d = abs(x - bend_x); return y + bend*90*math.exp(-(d/260)**2)
    ctx.set_source_rgb(*hexc('#3e5546'))
    ctx.move_to(x0, by(x0)-40)
    for xx in range(int(x0), int(x1)+1, 20): ctx.line_to(xx, by(xx)-40)
    for xx in range(int(x1), int(x0)-1, -20): ctx.line_to(xx, by(xx)+10)
    ctx.close_path(); fill_ink(ctx, hexc('#3e5546'), 5)
    for px in range(int(x0)+40, int(x1), 200):
        tilt = bend*60*math.exp(-((px-bend_x)/260)**2)
        ctx.move_to(px, by(px)+10); ctx.line_to(px+tilt, by(px)+600)
        ctx.move_to(px+24, by(px)+10); ctx.line_to(px+24+tilt, by(px)+600)
        ctx.set_source_rgb(*INK); ctx.set_line_width(16); ctx.stroke()
        ctx.move_to(px+3, by(px)+10); ctx.line_to(px+3+tilt, by(px)+600)
        ctx.move_to(px+21, by(px)+10); ctx.line_to(px+21+tilt, by(px)+600)
        ctx.set_source_rgb(*hexc('#4b6655')); ctx.set_line_width(8); ctx.stroke()

def train(ctx, x, y):
    for k in range(3):
        rrect(ctx, x+k*250, y-130, 236, 120, 14); fill_ink(ctx, hexc('#7d2f2a'), 5)
        for j in range(4):
            ctx.rectangle(x+k*250+20+j*54, y-112, 36, 40); fill_ink(ctx, hexc('#ffe2a1'), 3)

def molasses_wave(ctx, front, gy, hgt, t, direction=1, back=-4000):
    # side-view wave moving in +x (direction=1)
    d = direction
    ctx.move_to(back, gy+5)
    n = 40
    pts = []
    for i in range(n+1):
        u = i/n
        x = lerp(back, front - d*hgt*0.55, u)
        hh = hgt*(0.75 + 0.12*math.sin(u*9 + t*3) + 0.08*math.sin(u*23 - t*5))
        pts.append((x, gy - hh))
    ctx.line_to(*pts[0])
    for p in pts[1:]: ctx.line_to(*p)
    # curling front
    fx = front
    ctx.curve_to(fx - d*hgt*0.1, gy - hgt*1.08, fx + d*hgt*0.35, gy - hgt*0.95, fx + d*hgt*0.28, gy - hgt*0.62)
    ctx.curve_to(fx + d*hgt*0.18, gy - hgt*0.42, fx + d*hgt*0.05, gy - hgt*0.55, fx + d*hgt*0.12, gy - hgt*0.3)
    ctx.curve_to(fx + d*hgt*0.2, gy - hgt*0.1, fx + d*hgt*0.35, gy, fx + d*hgt*0.45, gy + 5)
    ctx.close_path()
    g = cairo.LinearGradient(0, gy-hgt, 0, gy)
    g.add_color_stop_rgb(0, *hexc('#6b3412')); g.add_color_stop_rgb(1, *hexc('#2a1206'))
    ctx.set_source(g); ctx.fill_preserve(); ctx.set_source_rgb(*INK); ctx.set_line_width(6); ctx.stroke()
    # gloss highlights
    ctx.set_source_rgba(*hexc('#c98a4a'), 0.75); ctx.set_line_width(7); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(4):
        u = (k*0.21 + t*0.15) % 1
        x = lerp(front - d*1400, front - d*hgt*0.5, u)
        ctx.move_to(x, gy - hgt*0.66); ctx.line_to(x + d*90, gy - hgt*0.7); ctx.stroke()
    ctx.move_to(fx - d*hgt*0.02, gy - hgt*0.95); ctx.curve_to(fx + d*hgt*0.12, gy - hgt*1.0, fx + d*hgt*0.24, gy - hgt*0.88, fx + d*hgt*0.24, gy - hgt*0.75); ctx.stroke()
    # flying droplets
    ctx.set_source_rgb(*hexc('#3a1c0a'))
    rnd = random.Random(7)
    for k in range(10):
        ph = (t*1.7 + rnd.random()) % 1
        dx = d*(hgt*0.2 + ph*hgt*0.5*rnd.uniform(0.5, 1.2)); dy = -hgt*0.9 - ph*hgt*0.5 + ph*ph*hgt*0.9
        ctx.arc(fx + dx, gy + dy, 9 + 6*rnd.random(), 0, 2*math.pi); ctx.fill()

# ---------------------------------------------------------------- characters
HATS = {}
def person(ctx, x, gy, ht, coat='#41506b', hat=None, face='neutral', run=None, lean=0.0,
           arms=None, skin='#f3e3cf', look=0.0, legs_hidden=0.0, blink=False, prop=None):
    hh = ht/3.5; hw = hh*1.06
    lw = max(3.0, hh*0.075)
    ctx.save(); ctx.translate(x, gy); ctx.rotate(lean)
    hip = -1.45*hh; neck = hip - 1.05*hh
    # legs
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    def limb(x0, y0, ang, L, knee=0.0):
        mx = x0 + math.sin(ang)*L*0.5; my = y0 + math.cos(ang)*L*0.5
        ex = mx + math.sin(ang+knee)*L*0.5; ey = my + math.cos(ang+knee)*L*0.5
        ctx.move_to(x0, y0); ctx.line_to(mx, my); ctx.line_to(ex, ey)
        ctx.set_source_rgb(*PLUM); ctx.set_line_width(hh*0.11); ctx.stroke()
        return ex, ey
    if run is not None:
        a = math.sin(run)*0.7
        l1 = (a, -0.35 if a > 0 else 0.0); l2 = (-a, -0.35 if -a > 0 else 0.0)
        arm_a = (-a*1.1, a*1.1)
    else:
        l1 = (0.12, 0); l2 = (-0.12, 0); arm_a = (-0.15, 0.15)
    if arms is not None: arm_a = arms
    # never cross the chest: the left arm may only swing outward/up on the left (<= 0.2),
    # the right arm only outward/up on the right (>= -0.2). Raised arms: (-2.5, 2.5).
    arm_a = (min(arm_a[0], 0.2), max(arm_a[1], -0.2))
    if legs_hidden < 1:
        for la, kn in (l1, l2):
            ex, ey = limb(0, hip, la, 1.45*hh, kn)
            ctx.save(); ctx.translate(ex, ey); ctx.scale(1, 0.55)
            ctx.arc(hh*0.09, 0, hh*0.17, 0, 2*math.pi); ctx.restore()
            ctx.set_source_rgb(*PLUM); ctx.fill()
    # torso coat
    tw = hh*0.82
    ctx.move_to(-tw*0.42, neck+hh*0.05)
    ctx.curve_to(-tw*0.55, neck+hh*0.5, -tw*0.62, hip, -tw*0.55, hip+hh*0.12)
    ctx.line_to(tw*0.55, hip+hh*0.12)
    ctx.curve_to(tw*0.62, hip, tw*0.55, neck+hh*0.5, tw*0.42, neck+hh*0.05)
    ctx.close_path(); fill_ink(ctx, hexc(coat), lw, PLUM)
    # arms
    for side, aa in ((-1, arm_a[0]), (1, arm_a[1])):
        sx = side*tw*0.42; sy = neck + hh*0.18
        ang = side*(0.35) + aa
        ex = sx + math.sin(ang)*hh*1.15; ey = sy + math.cos(ang)*hh*1.15
        ctx.move_to(sx, sy); ctx.line_to(ex, ey); ctx.set_source_rgb(*PLUM); ctx.set_line_width(hh*0.1); ctx.stroke()
        ctx.arc(ex, ey, hh*0.1, 0, 2*math.pi); ctx.fill()
        if prop and side == 1: prop(ctx, ex, ey, hh)
    # head (bean)
    cy = neck - hh*0.48
    ctx.save(); ctx.translate(0, cy)
    ctx.move_to(0, -hh*0.52)
    ctx.curve_to(hw*0.62, -hh*0.52, hw*0.55, hh*0.2, hw*0.32, hh*0.42)
    ctx.curve_to(hw*0.12, hh*0.52, -hw*0.12, hh*0.52, -hw*0.32, hh*0.42)
    ctx.curve_to(-hw*0.55, hh*0.2, -hw*0.62, -hh*0.52, 0, -hh*0.52)
    ctx.close_path(); fill_ink(ctx, hexc(skin), lw, PLUM)
    ex = hw*0.13; ey = -hh*0.02; lx = look*hw*0.08
    ctx.set_source_rgb(*PLUM)
    for s in (-1, 1):
        if blink or face == 'bored':
            ctx.set_line_width(hh*0.05); ctx.move_to(lx+s*ex-hh*0.06, ey); ctx.line_to(lx+s*ex+hh*0.06, ey); ctx.stroke()
        else:
            r = hh*0.065 if face != 'scared' else hh*0.08
            ctx.arc(lx+s*ex, ey, r, 0, 2*math.pi); ctx.fill()
    ctx.set_line_width(hh*0.045)
    if face in ('scared', 'shock'):
        # worried brows: inner ends up (inner ends down reads as angry)
        ctx.move_to(lx-ex-hh*0.08, ey-hh*0.13); ctx.line_to(lx-ex+hh*0.06, ey-hh*0.19)
        ctx.move_to(lx+ex+hh*0.08, ey-hh*0.13); ctx.line_to(lx+ex-hh*0.06, ey-hh*0.19); ctx.stroke()
        ctx.save(); ctx.translate(lx, hh*0.22); ctx.scale(1, 1.3); ctx.arc(0, 0, hh*0.08, 0, 2*math.pi); ctx.restore()
        ctx.set_source_rgb(*hexc('#5a1f2a')); ctx.fill_preserve(); ctx.set_source_rgb(*PLUM); ctx.stroke()
    elif face == 'smile':
        ctx.arc(lx, hh*0.13, hh*0.12, 0.2, math.pi-0.2); ctx.stroke()
    elif face == 'strain':
        ctx.move_to(lx-hh*0.1, hh*0.2); ctx.line_to(lx-hh*0.03, hh*0.16); ctx.line_to(lx+hh*0.03, hh*0.21); ctx.line_to(lx+hh*0.1, hh*0.17); ctx.stroke()
        ctx.move_to(lx-ex-hh*0.08, ey-hh*0.1); ctx.line_to(lx-ex+hh*0.07, ey-hh*0.15)
        ctx.move_to(lx+ex+hh*0.08, ey-hh*0.1); ctx.line_to(lx+ex-hh*0.07, ey-hh*0.15); ctx.stroke()
    elif face == 'sniff':
        ctx.arc(lx, hh*0.2, hh*0.04, 0, 2*math.pi); ctx.stroke()
    elif face == 'stern':
        ctx.move_to(lx-hh*0.1, hh*0.2); ctx.line_to(lx+hh*0.1, hh*0.2); ctx.stroke()
        ctx.move_to(lx-ex-hh*0.08, ey-hh*0.16); ctx.line_to(lx-ex+hh*0.07, ey-hh*0.1)
        ctx.move_to(lx+ex+hh*0.08, ey-hh*0.16); ctx.line_to(lx+ex-hh*0.07, ey-hh*0.1); ctx.stroke()
    else:
        ctx.move_to(lx-hh*0.08, hh*0.2); ctx.line_to(lx+hh*0.08, hh*0.2); ctx.stroke()
    # hats
    if hat == 'cap':
        ctx.move_to(-hw*0.5, -hh*0.25); ctx.curve_to(-hw*0.5, -hh*0.75, hw*0.5, -hh*0.75, hw*0.5, -hh*0.25)
        ctx.line_to(hw*0.75, -hh*0.2); ctx.line_to(-hw*0.5, -hh*0.25); ctx.close_path(); fill_ink(ctx, hexc('#5b4a3c'), lw, PLUM)
    elif hat in ('bowler', 'bowlerm'):
        ctx.save(); ctx.translate(0, -hh*0.42); ctx.scale(1, 0.25); ctx.arc(0, 0, hw*0.62, 0, 2*math.pi); ctx.restore(); fill_ink(ctx, hexc('#2c2a2e'), lw, PLUM)
        ctx.arc(0, -hh*0.45, hw*0.4, math.pi, 2*math.pi); ctx.close_path(); fill_ink(ctx, hexc('#2c2a2e'), lw, PLUM)
    elif hat == 'bonnet':
        ctx.arc(0, -hh*0.2, hw*0.58, math.pi*0.95, math.pi*2.05); ctx.close_path(); fill_ink(ctx, hexc('#c9665a'), lw, PLUM)
    elif hat == 'glasses':
        ctx.set_line_width(hh*0.035)
        for s in (-1, 1): ctx.arc(lx+s*ex, ey, hh*0.12, 0, 2*math.pi); ctx.stroke()
        ctx.move_to(lx-ex+hh*0.12, ey); ctx.line_to(lx+ex-hh*0.12, ey); ctx.stroke()
    if hat in ('top', 'topm'):
        ctx.rectangle(-hw*0.62, -hh*0.48, hw*1.24, hh*0.1); fill_ink(ctx, hexc('#1f1d22'), lw, PLUM)
        ctx.rectangle(-hw*0.38, -hh*1.15, hw*0.76, hh*0.7); fill_ink(ctx, hexc('#1f1d22'), lw, PLUM)
        ctx.rectangle(-hw*0.38, -hh*0.62, hw*0.76, hh*0.1); ctx.set_source_rgb(*hexc('#7a2f3a')); ctx.fill()
    if hat in ('topm', 'bowlerm'):
        ctx.set_source_rgb(*hexc('#3a2a22'))
        for s in (-1, 1):
            ctx.move_to(lx, hh*0.1); ctx.curve_to(lx+s*hh*0.12, hh*0.02, lx+s*hh*0.25, hh*0.08, lx+s*hh*0.3, hh*0.02)
            ctx.curve_to(lx+s*hh*0.22, hh*0.2, lx+s*hh*0.08, hh*0.16, lx, hh*0.15); ctx.close_path(); ctx.fill()
    ctx.restore()
    ctx.restore()

def shadow(ctx, x, gy, w):
    ctx.save(); ctx.translate(x, gy); ctx.scale(1, 0.22); ctx.arc(0, 0, w, 0, 2*math.pi); ctx.restore()
    ctx.set_source_rgba(0.1, 0.08, 0.2, 0.28); ctx.fill()

# ---------------------------------------------------------------- camera
def camera(ctx, zoom=1.0, cx=0.0, cy=0.0, p=1.0):
    z = 1 + (zoom - 1)*p
    ctx.translate(W/2, H/2); ctx.scale(z, z); ctx.translate(-W/2 - cx*p, -H/2 - cy*p)

def layer(ctx, cam, p, fn):
    ctx.save(); camera(ctx, cam[0], cam[1], cam[2], p); fn(); ctx.restore()

