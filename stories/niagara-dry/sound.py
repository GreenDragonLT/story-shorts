sections = [(0, T[10]-0.1, [0, 7], 'tense'), (T[10]-0.1, T[14]-0.1, [0, 3, 7], 'light'),
            (T[14]-0.1, END, [0, 4, 7], 'warm')]
_toff = char_t(0, "turned off") + 0.2
rumble(0.0, _toff + 0.6, 0.35)                                  # roar of the falls
creak(_toff - 0.8, 1.4, 0.45, 60)                               # valve wheel turning
whoosh(_toff + 0.2, 1.0, 0.4)
whoosh(T[1]-0.3, 0.6, 0.5)
rumble(T[1], T[2]-T[1], 0.3)
for k, tl in enumerate(_land):
    creak(tl - 1.0, 0.5, 0.35, 120); whoosh(tl - 0.5, 0.5, 0.4); crash(tl, 0.8); pop(tl, 0.5, 150)
rumble(T[2], T[3]-T[2], 0.25)
for k in range(8): knock(T[3] + 0.3 + k*0.45, 0.25)               # rocks piling up
rumble(T[3], T[4]-T[3], 0.25)
for k in range(3): chirp(T[4] + 0.6 + k*1.1, 0.15)
rumble(T[4], T[5]-T[4], 0.22)
for k in range(4):                                               # trucks dumping rock
    _ts = T[5] - 0.1 + k*1.55
    rumble(_ts, 0.7, 0.25); creak(_ts + 0.55, 0.5, 0.3, 90)
    for j in range(5): knock(_ts + 0.75 + j*0.07, 0.35)
    drip(_ts + 1.05, 0.5, 400)
whoosh(T[6], 1.2, 0.4)
for k in range(6): drip(T[6] + 0.3 + k*0.25, 0.3, 500 + 80*k)
rumble(T[6], 3.0, 0.2)
rumble(T[7]-0.1, 0.9, 0.4); whoosh(T[7] + 0.1, 1.0, 0.35)
for k in range(10): drip(T[8] + 0.1 + k*0.3, 0.45, 1100 + 150*(k % 3))
for k in range(4): chirp(T[8] + 0.4 + k*0.7, 0.15)
for k in range(6): pop(T[9] + 0.4 + k*0.7, 0.2, 2400)             # camera clicks
rumble(T[9], 4.5, 0.12)                                           # crowd murmur
for k in range(3): chirp(T[10] + 0.3 + k*0.5, 0.2)
pop(T[11] + 1.0, 0.5, 700)
knock(_tp12, 0.4); whoosh(_tp12 + 0.2, 0.6, 0.4)
for k in range(8): knock(_tp12 + 0.45 + k*0.09, 0.45)               # books toppling
for k in range(3): knock(T[13] + 0.4 + k*1.2, 0.3)
_tn = char_t(14, "November") - 0.3
for k in range(10): pop(T[14] + 0.2 + k*0.22, 0.25, 1800 + 200*(k % 2))   # drill
whoosh(_tn, 1.2, 0.6); rumble(_tn + 0.2, T[15] - _tn, 0.4)
rumble(T[15]-0.1, 3.5, 0.3)
for k in range(4): pop(T[15] + 0.6 + k*0.8, 0.15, 2600)            # sensor beeps
for k in range(6): pop(T[16] + 0.6 + k*0.6, 0.18, 3000)            # coin tings
for k in range(3): chirp(T[16] + 1.0 + k*1.1, 0.15)
