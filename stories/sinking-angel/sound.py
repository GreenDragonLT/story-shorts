sections = [(0, T[4]-0.1, [0, 4, 7], 'light'), (T[4]-0.1, T[11]-0.1, [0, 7], 'tense'),
            (T[11]-0.1, T[15]-0.1, [0, 3, 7], 'light'), (T[15]-0.1, END, [0, 4, 7], 'warm')]
_tq = char_t(10, "earthquake") - 0.2
_tf = char_t(10, "shook") + 0.2
whoosh(0.2, 2.0, 0.3)
for k in range(6): creak(0.8 + k*0.9, 0.5, 0.18, 60 + 6*k)          # column rising
whoosh(T[1]-0.3, 0.6, 0.5)
for k in range(4): chirp(T[1] + 1.2 + k*1.1, 0.2)
for k in range(6): drip(T[2] + 0.3 + k*0.5, 0.3, 700 + 60*(k % 3))  # lake
whoosh(char_t(2, "and over"), 1.6, 0.35)
for k in range(8): drip(T[3] + 0.2 + k*0.4, 0.35, 1000 + 120*(k % 4))
rumble(T[4], 3.8, 0.25)                                             # pump engine
for k in range(10): drip(T[4] + 0.3 + k*0.35, 0.3, 1400)
creak(T[5] + 0.2, 2.5, 0.35, 55); rumble(T[5], 3.2, 0.4); crash(T[5] - 0.1 + 1.5, 0.4)
knock(T[6] + 0.6, 0.5); whoosh(T[6] + 0.1, 1.0, 0.3)
creak(T[7], 2.6, 0.3, 50); rumble(T[7], 2.6, 0.3)
_t9 = char_t(8, "Workers")
_dur = T[9] - T[8]
_step = (_dur - (_t9 - T[8]) - 0.3)/14
for k in range(14): knock(_t9 + 0.1 + k*_step, 0.35)
for k in range(3): chirp(T[9] + 0.2 + k*0.4, 0.25)
rumble(_tq, _tf - _tq + 1.0, 1.0); creak(_tq + 0.2, 1.2, 0.4, 80)
whoosh(_tf, 0.8, 0.6); crash(_tf + 0.75, 1.0); pop(_tf + 0.75, 0.7, 300)
_ts = char_t(11, "Squeeze")
for k in range(12): drip(_ts + 0.3 + k*0.18, 0.4, 1300 + 100*(k % 3))
for k in range(6): drip(T[12] + 0.5 + k*0.55, 0.3, 900)
crash(char_t(13, "Streets") + 0.05, 0.5); creak(T[13] + 0.1, 1.0, 0.3, 45)
pop(char_t(13, "pipes"), 0.6, 500); whoosh(char_t(13, "pipes"), 1.2, 0.5)
for k in range(4): pop(T[14] + 0.3 + k*0.45, 0.12, 2400)          # radar pings
for k in range(4): chirp(T[15] + 0.5 + k*1.2, 0.2)
