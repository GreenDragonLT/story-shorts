sections = [(0, T[9]-0.1, [0, 7], 'tense'), (T[9]-0.1, T[11]-0.1, [0, 3, 7], 'sad'),
            (T[11]-0.1, T[13]-0.1, [0, 4, 7], 'light'), (T[13]-0.1, T[14]-0.1, [0, 3, 7], 'sad'),
            (T[14]-0.1, END, [0, 4, 7], 'warm')]
_tb = T[6] - 0.1 + 0.75
_tt = T[7] - 0.1 + 0.35
_ti = char_t(11, "Hit") + 0.45
_ta = T[12] - 0.1 + 2.6
_tn = char_t(14, "NASA") - 0.25 + 2.0
whoosh(0.2, 2.0, 0.3); whoosh(T[1]-0.3, 0.6, 0.5)
for k in range(4): chirp(T[1]+0.5 + k*1.1, 0.2)                 # morning birds
whoosh(T[2]-0.1, 3.2, 0.6)                                       # fireball crossing the sky
rumble(T[3]-0.1, 3.0, 0.2); whoosh(T[3]+0.2, 2.5, 0.4)
rumble(T[4]-0.1, 4.3, 0.35); whoosh(T[4], 4.0, 0.45)            # squeezed air roar
for k in range(3): knock(T[5]+0.4 + k*0.9, 0.15)                 # spoon on bowl
whoosh(T[6]-0.1, 0.8, 0.5)
crash(_tb, 1.0); pop(_tb, 1.0, 110); rumble(_tb, 3.0, 1.0); whoosh(_tb + 0.1, 1.6, 0.7)
crash(_tt, 0.7); whoosh(_tt, 1.0, 0.6); knock(_tt + 0.7, 0.6); pop(_tt + 0.85, 0.4, 700)
rumble(T[8]-0.1, 4.0, 0.8)
for k in range(10): creak(T[8] + 0.1 + k*0.33, 0.35, 0.35, 60 + 8*(k % 4)); knock(T[8] + 0.35 + k*0.33, 0.35)
whoosh(T[9]-0.1, 1.2, 0.2)
for k in range(6): whoosh(T[10] + k*0.45, 0.4, 0.15)             # years flying by
whoosh(_ti - 0.5, 0.5, 0.4); pop(_ti, 0.8, 400); crash(_ti, 0.4)
for k in range(8): drip(_ti + 0.1 + k*0.1, 0.35, 1300 + 120*(k % 3))
whoosh(T[12]-0.1, 2.7, 0.5); crash(_ta, 0.9); pop(_ta, 0.8, 140); rumble(_ta, 1.6, 0.6)
for k in range(5): chirp(T[13]+0.6 + k*0.7, 0.08)
creak(T[14] + 0.5, 1.2, 0.25, 90)                                # dome turning
whoosh(_tn - 1.5, 1.5, 0.3); pop(_tn, 0.8, 300); crash(_tn, 0.5)
for k in range(5): chirp(T[15]+0.5 + k*1.2, 0.2)
