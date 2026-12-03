sections = [(0, T[9]-0.1, [0, 7], 'tense'), (T[9]-0.1, T[13]-0.1, [0, 3, 7], 'light'),
            (T[13]-0.1, END, [0, 4, 7], 'warm')]
_tp = char_t(5, "The bit"); _tst = char_t(4, "the drill stuck")
whoosh(0.2, 2.0, 0.35); rumble(0.3, 4.5, 0.4); whoosh(T[1]-0.3, 0.6, 0.5)
for k in range(4): chirp(T[1]+0.8 + k*1.4, 0.2)
rumble(T[2], 3.0, 0.25)                                   # rig engine
for k in range(6): knock(T[2]+0.2 + k*0.4, 0.15)          # drill thumps
rumble(T[3], 4.0, 0.2)
creak(_tst, 0.8, 0.5, 60); knock(_tst, 0.5)
creak(T[5], 1.0, 0.5, 55); crash(_tp, 0.9); pop(_tp, 0.9, 140)
rumble(T[6]-0.1, T[9]-T[6], 0.9); whoosh(T[6], 2.5, 0.6)
for k in range(10): drip(T[6]+0.2 + k*0.3, 0.3, 500 + 60*(k % 3))
for k in range(3): whoosh(T[7]+0.2 + k*1.1, 1.2, 0.5)
for k, d in enumerate((0.0, 0.9, 1.3, 1.8)): whoosh(T[8]-0.1 + d + 0.4, 0.9, 0.5); creak(T[8]-0.1 + d + 0.2, 0.7, 0.35, 80 + 20*k)
crash(T[8]-0.1 + 2.0, 0.7); crash(T[8]-0.1 + 3.0, 0.8)
for k in range(4): chirp(T[9]+0.3 + k*0.5, 0.2)
whoosh(T[10]-0.2, 0.7, 0.4)
for k in range(6): drip(T[10]+0.3 + k*0.3, 0.35, 900)    # flopping fish
for k in range(12): drip(char_t(11, "Pour") + k*0.15, 0.3, 1400 + 100*(k % 3))
rumble(T[12]-0.1, 4.5, 0.5); whoosh(T[12], 2.0, 0.4)
rumble(T[13]-0.1, 4.6, 0.6); whoosh(T[13]+0.5, 3.0, 0.5)
for k in range(4): chirp(T[14]+0.4 + k*0.8, 0.2)
for p in POPS: pop(T[15]-0.1 + p, 0.8, 300); drip(T[15]-0.1 + p + 0.05, 0.4, 700)
for k in range(3): chirp(T[15]+2.6 + k*0.4, 0.2)
