sections = [(0, T[10]-0.1, [0, 7], 'tense'), (T[10]-0.1, T[12]-0.1, [0, 3, 7], 'sad'),
            (T[12]-0.1, T[14]-0.1, [0, 3, 7], 'light'), (T[14]-0.1, T[16]-0.1, [0, 3, 7], 'sad'),
            (T[16]-0.1, END, [0, 4, 7], 'warm')]
_lean = T[7] - 0.1 + 1.0
_top = T[13] - 0.1 + 1.4 + 0.6
whoosh(0.2, 2.0, 0.3); creak(char_t(0, "It sank"), 1.5, 0.5); whoosh(T[1]-0.3, 0.6, 0.5)
for k in range(3): knock(T[2] + 0.3 + k*0.5, 0.4); creak(T[2] + 0.4 + k*0.5, 0.6, 0.2, 90)
creak(T[3], 2.5, 0.35, 60)
for k in range(10): knock(T[4] + 0.2 + k*0.22, 0.25)
creak(T[4] + 1.0, 2.0, 0.4)
for k in range(4): chirp(T[5] + 0.3 + k*0.8, 0.2)
pop(T[5] + 0.5, 0.5, 200)
whoosh(T[6], 1.5, 0.7)
creak(_lean - 0.6, 1.5, 0.7, 55); crash(_lean, 0.6); rumble(_lean, 3.0, 0.6)
for k in range(12): drip(_lean + 0.2 + k*0.15, 0.4, 500 + 60*(k % 5))
rumble(T[8], 3.5, 0.8); whoosh(T[8] + 0.3, 2.0, 0.5)
for k in range(10): drip(T[8] + 1.0 + k*0.3, 0.35, 900)
for k in range(6): drip(T[10] + 0.3 + k*0.4, 0.25, 700)
whoosh(T[12]-0.2, 0.7, 0.4); knock(T[12] + 0.4, 0.3)
crash(_top, 0.8); for_ = [knock(_top + 0.08*k, 0.5) for k in range(4)]
for k in range(4): drip(T[14] + 0.5 + k*1.1, 0.2, 400)
creak(T[15], 3.0, 0.5, 80); rumble(T[15], 3.0, 0.3)
for k in range(3): chirp(T[16] + 0.6 + k*1.4, 0.15)
