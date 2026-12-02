def rumble(t):
    for a, b, amp in RUMBLE:
        if a <= t < b: return amp
    return 0

def draw_frame(ctx, f):
    t = f / FPS
    idx = max(i for i, (s0, fn) in enumerate(SHOTS[:-1]) if s0 <= t)
    s0, fn = SHOTS[idx]
    lt = t - s0
    ctx.save()
    ctx.scale(S, S)
    # shake
    sx = sy = rot = 0.0
    for kt, amp in KICKS:
        k = int(round((t - kt)*FPS))
        if 0 <= k < 7:
            d = amp*(1 - k/7)*(1 if k % 2 == 0 else -1)
            sy += d; sx += d*0.4; rot += d*0.0012
    r = rumble(t)
    if r: sx += r*math.sin(t*71); sy += r*math.cos(t*53)
    ctx.translate(W/2 + sx, H/2 + sy); ctx.rotate(rot); ctx.scale(1.02, 1.02); ctx.translate(-W/2, -H/2)
    fn(ctx, t, lt)
    ctx.restore()
    # flash
    for fa in FLASH_AT:
        k = (t - fa)*FPS
        if 0 <= k < 9:
            ctx.set_source_rgba(1, 1, 1, 1 - k/9); ctx.paint()
    # fade in/out
    if t > END - 0.6:
        ctx.set_source_rgba(0, 0, 0, clamp((t - (END - 0.6))/0.6)); ctx.paint()
    if t < 0.15:
        ctx.set_source_rgba(0, 0, 0, 1 - t/0.15); ctx.paint()
    # gentle vignette
    g = cairo.RadialGradient(OUT_W/2, OUT_H/2, OUT_H*0.35, OUT_W/2, OUT_H/2, OUT_H*0.75)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.28)
    ctx.set_source(g); ctx.paint()

def render(f0, f1, out):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, OUT_W, OUT_H)
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{OUT_W}x{OUT_H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        ctx = cairo.Context(surf); ctx.set_source_rgb(0, 0, 0); ctx.paint()
        draw_frame(ctx, f)
        surf.flush(); p.stdin.write(surf.get_data())
    p.stdin.close(); p.wait()

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'stills':
        surf = cairo.ImageSurface(cairo.FORMAT_RGB24, OUT_W, OUT_H)
        for tt in sys.argv[2].split(','):
            ctx = cairo.Context(surf); ctx.set_source_rgb(0, 0, 0); ctx.paint()
            draw_frame(ctx, int(float(tt)*FPS)); surf.write_to_png(f'stills/s_{tt}.png')
    else:
        part, nparts = map(int, sys.argv[2].split('/'))
        f0 = NF*part//nparts; f1 = NF*(part+1)//nparts
        render(f0, f1, f'part{part}.tmp.mp4')
        import os; os.rename(f'part{part}.tmp.mp4', f'part{part}.mp4')
        print('done', part, NF)
