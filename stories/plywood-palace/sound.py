sections = [(0, T[9]-0.1, [0, 7], 'tense'), (T[9]-0.1, T[14]-0.1, [0, 3, 7], 'light'), (T[14]-0.1, END, [0, 4, 7], 'warm')]
_hl = 1.85
whoosh(0.2, 1.4, 0.3); whoosh(0.9, 0.95, 0.6); crash(_hl, 0.8)
for k in range(8): drip(_hl + 0.05 + k*0.06, 0.4, 2200 + 200*(k % 3))   # glass tinkle
whoosh(T[1]-0.3, 0.6, 0.5)
for k in range(3): chirp(T[1]+0.6 + k*1.3, 0.2)
creak(T[2]+0.2, 3.0, 0.3, 120)                               # hoist
for k in range(4): whoosh(T[3]+k*1.2, 1.0, 0.45)             # gusts
for k in range(3): creak(T[3]+0.4 + k*1.2, 0.8, 0.2, 140)
for k in range(5): creak(T[4]+0.1 + k*0.98, 0.6, 0.25, 160)  # stressed bond
for k in range(5): whoosh(T[4]+k*0.98, 0.7, 0.3)
_sn = T[5] - 0.1 + 0.45
creak(_sn - 0.4, 0.4, 0.5, 220); pop(_sn, 1.0, 2600); crash(_sn, 0.6)
for k in range(10): drip(_sn + 0.05 + k*0.05, 0.4, 2400 + 150*(k % 4))
for x in _crash_lands:
    whoosh(x - 0.6, 0.6, 0.4); crash(x, 0.85)
    for k in range(6): drip(x + 0.04 + k*0.06, 0.35, 2300 + 180*(k % 3))
rumble(T[6]-0.1, 2.2, 0.2)
for k in range(4): whoosh(T[7]+k*0.95, 0.9, 0.5)              # wind
knock(T[7]+0.3, 0.3)
for k in range(9): knock(T[8]+0.3 + k*0.42, 0.35)              # hammering
for k in range(3): chirp(T[9]+0.1 + k*0.4, 0.2)
whoosh(T[10]-0.2, 0.7, 0.3)
for k in range(3): creak(T[10]+0.2 + k*1.3, 1.1, 0.35, 70)     # swaying tower
creak(char_t(11, "Bend it once"), 0.6, 0.25, 300)
for k in range(8): creak(char_t(11, "back and") + k*0.2, 0.18, 0.18, 320)
pop(_clip_snap, 0.9, 1800)
for k in range(4): creak(T[12]+0.2 + k*0.9, 0.6, 0.2, 170)
for k in range(4): drip(T[12]+0.5 + k*0.8, 0.25, 2600)
_tw = char_t(13, "Two three") - 0.1
for k in range(6): knock(T[13]+0.2 + k*0.4, 0.25)
rumble(_tw, 3.0, 0.3); creak(_tw + 0.3, 2.5, 0.35, 55)
snip = T[14] - 0.1 + 1.2
pop(snip, 0.5, 1400)
for k in range(5): pop(snip + 0.15 + k*0.12, 0.15, 900 + 100*k)  # claps
for k in range(4): knock(T[15]+0.4 + k*1.2, 0.15)                # footsteps
for k in range(3): chirp(T[15]+1.0 + k*1.8, 0.2)
