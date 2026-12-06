sections = [(0, T[9]-0.1, [0, 7], 'tense'), (T[9]-0.1, T[13]-0.1, [0, 3, 7], 'light'),
            (T[13]-0.1, T[14]-0.1, [0, 3, 7], 'sad'), (T[14]-0.1, END, [0, 4, 7], 'warm')]
# hook: two trains charging, then the smash
for k in range(12): knock(0.3 + k*0.3, 0.18)                       # rail clatter
whoosh(2.6, 1.4, 0.4); crash(TP0, 1.0); pop(TP0, 0.9, 140); rumble(TP0, 1.4, 0.8)
whoosh(T[1]-0.3, 0.6, 0.5)
_t1 = T[1] - 0.05
for k in range(4): pop(_t1 + [0.5, 1.1, 1.6, 2.3][k], 0.6, 500)   # tents pop up
for k in range(3): chirp(_t1 + 3.0 + k*0.6, 0.2)
for k in range(6): pop(T[2] - 0.1 + 0.4 + k*0.5, 0.15, 2400)       # sparkle tings
for k in range(5): knock(T[3] + 0.2 + k*0.6, 0.2)                  # wrench taps
for k in range(3): chirp(T[4] + 0.3 + k*1.2, 0.2)
rumble(T[4], 4.8, 0.2)                                              # crowd murmur
_t5 = T[5] - 0.1
for k in range(8): knock(_t5 + 0.2 + k*0.28, 0.2)
whoosh(_t5 + 0.8, 0.6, 0.4); knock(_t5 + 1.3, 0.5)                  # crewman jumps, lands
for k in range(16): knock(_t5 + 2.4 + k*0.17, 0.22)                 # rails at speed
whoosh(_t5 + 2.4, 2.6, 0.45)
crash(_tm, 0.8); creak(_tm, 0.6, 0.4, 90)
crash(_te, 1.0); pop(_te, 1.0, 110); rumble(_te, 2.6, 1.0); whoosh(_te + 0.1, 1.6, 0.7)
for k in range(10): whoosh(T[7] + 0.1 + k*0.3, 0.4, 0.3)            # debris whizzing
for k in range(6): knock(T[7] + 0.8 + k*0.4, 0.35)
whoosh(_tph - 0.6, 0.6, 0.5); knock(_tph, 0.8)
for k in range(3): chirp(T[9] + 0.4 + k*0.8, 0.2)
for x in (0.25, 0.85, 1.45): whoosh(T[10] - 0.1 + x - 0.4, 0.4, 0.35); crash(T[10] - 0.1 + x, 0.6)
for k in range(8): drip(T[11] + 0.2 + k*0.25, 0.25, 900 + 120*(k % 3))   # fizz
pop(char_t(11, "crack"), 0.9, 1400)
for k in range(10): drip(char_t(11, "crack") + 0.05 + k*0.06, 0.3, 1800)
for k in range(6): drip(T[12] + 0.3 + k*0.4, 0.2, 700)                   # bubbling
creak(_tcr, 0.4, 0.5, 200); pop(_tcr + 0.55, 0.8, 300); whoosh(_tcr + 0.55, 2.0, 0.8)
whoosh(T[13] - 0.1, 2.5, 0.12)
for k in range(3): knock(T[14] + 0.3 + k*0.25, 0.15)
pop(char_t(14, "free train"), 0.4, 1600)
knock(T[15] + 0.2, 0.4)
for k in range(4): chirp(char_t(15, "rehired") + 0.3 + k*0.5, 0.25)
