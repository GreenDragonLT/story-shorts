sections = [(0, T[10]-0.1, [0, 7], 'tense'), (T[10]-0.1, T[12]-0.1, [0, 3, 7], 'light'),
            (T[12]-0.1, T[15]-0.1, [0, 3, 7], 'light'), (T[15]-0.1, END, [0, 4, 7], 'warm')]

def bellhit(start, amp, f=164.8, cracked=False, d=3.0):
    tt = np.arange(int(d*SR))/SR
    s = np.zeros_like(tt)
    for ratio, a, dec in ((0.5, 0.6, 2.5), (1.0, 1.0, 1.6), (1.19, 0.5, 1.0), (1.5, 0.35, 0.8), (2.0, 0.5, 0.7), (2.6, 0.2, 0.4)):
        det = (1 + 0.004*np.sin(ratio*7)) if cracked else 1
        s += a*np.sin(2*np.pi*f*ratio*det*tt)*np.exp(-tt/dec)
    s += 0.6*lp(noise(d), 0.3)*np.exp(-tt/0.02)
    if cracked:
        s += 0.35*lp(noise(d), 0.15)*np.exp(-tt/0.5)*(1 + np.sin(2*np.pi*31*tt))
    put(sfx, start, s/np.abs(s).max(), amp)

_second_hit = T[2] - 0.1 + 0.8
_crack = T[7] - 0.1 + (char_t(7, "cracked") - T[7] - 0.15)
_glass = T[12] - 0.1 + (char_t(12, "Hit it") - T[12] + 0.5)
_twist = T[16] - 0.1 + (char_t(16, "bong") - T[16] - 0.2)

bellhit(0.4, 0.5, cracked=True)
whoosh(T[1]-0.3, 0.6, 0.5)
for k in range(5): creak(T[1] + 0.8 + k*0.9, 0.7, 0.25, 60 + k*5)       # ropes hauling
bellhit(_second_hit, 0.7, f=150, cracked=True); crash(_second_hit + 0.05, 0.35)
rumble(char_t(2, "melted"), 2.5, 0.25)                                    # furnace roar
pop(T[3] + 1.4, 0.3, 700)
creak(T[4] + 0.1, 1.4, 0.35, 50)                                          # chain hoist
knock(char_t(4, "Far") + 0.1, 0.5)
for h in (0.9, 2.2): bellhit(T[5] - 0.1 + h, 1.0); knock(T[5] - 0.1 + h, 0.4)
bellhit(T[6] + 0.1, 0.45)
for k in range(3): chirp(T[6] + 0.3 + k*0.5, 0.18)
bellhit(_crack, 1.0, cracked=True); crash(_crack, 0.9); pop(_crack + 0.02, 0.6, 2400)
for k in range(3): bellhit(char_t(8, "small") + k*0.9, 0.3, f=330)
for k in range(3): knock(char_t(9, "It ended") + 0.3 + k*0.35, 0.7)    # gavel
whoosh(T[11] - 0.2, 0.7, 0.4)
for k in range(6): whoosh(T[11] + 0.3 + k*0.35, 0.25, 0.15)               # calendar pages
for k, w in enumerate(("tapping", "sings")):
    bellhit(char_t(12, w) + 0.15 + k*0.05, 0.35, f=880, d=1.5)
crash(_glass, 0.8); pop(_glass, 0.6, 3000)
for k in range(10): drip(_glass + 0.05 + k*0.05, 0.25, 2500 + 300*(k % 3))
for h in [0.5, 1.6, 2.7, 3.8, 4.9]: bellhit(T[13] - 0.1 + h, 0.55, cracked=h > 3)
creak(T[14] + 0.3, 1.6, 0.45, 45)                                         # bell turning
whoosh(char_t(14, "fitted"), 0.6, 0.35)
for k in range(5): knock(char_t(14, "cut a") + 0.2 + k*0.18, 0.4)        # chisel
for k in range(3): bellhit(T[15] + 0.1 + k*0.8, 0.45, cracked=True)
bellhit(_twist, 1.0, cracked=True)
