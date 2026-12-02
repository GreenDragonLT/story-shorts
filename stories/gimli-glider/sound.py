sections = [(0, T[9]-0.1, [0, 7], 'tense'), (T[9]-0.1, T[11]-0.1, [0, 3, 7], 'tense'), (T[11]-0.1, T[13]-0.1, [0, 3, 7], 'light'),
            (T[13]-0.1, T[14]-0.1, [0, 7], 'tense'), (T[14]-0.1, END, [0, 4, 7], 'warm')]
_left = T[6] - 0.1 + char_t(6, "Then the left") - T[6] + 0.3
_land = T[13] - 0.1 + 1.6
rumble(0, 2.5, 0.35); whoosh(0.2, 2.0, 0.3); whoosh(T[1]-0.3, 0.6, 0.5)
for k in range(3): chirp(T[1] + 0.5 + k*1.2, 0.15)
pop(T[2] + 0.3, 0.4, 600)
for k in range(8): knock(T[2] + 1.0 + k*0.18, 0.12)
rumble(T[3], 2.5, 0.25)
knock(T[4] + 0.6, 0.6); creak(T[4] + 0.5, 1.0, 0.3, 120)
rumble(T[5], 3.0, 0.7); whoosh(T[5] + 0.5, 2.0, 0.5)
for k in range(6): pop(T[6] + 0.3 + k*0.25, 0.25, 1400)
pop(_left, 0.8, 150); whoosh(_left, 1.5, 0.4)
pop(T[7] + 0.6, 0.8, 120); for_ = [pop(T[7] + 0.7 + k*0.25, 0.25, 1400) for k in range(5)]
whoosh(T[8], 3.0, 0.6)
whoosh(T[9] + 0.3, 1.5, 0.3)
rumble(T[10], 3.0, 0.5); for_ = [chirp(T[10] + 0.4 + k*0.7, 0.15) for k in range(3)]
for k in range(4): knock(T[11] + 0.5 + k*0.2, 0.3)
pop(T[11] + 1.6, 0.4, 500)
drip(T[12] + 1.3, 0.5, 600)
whoosh(T[13] - 0.1, 1.5, 0.5); crash(_land, 1.0); rumble(_land, 1.8, 0.9); creak(_land + 0.2, 1.4, 0.6, 140)
for k in range(5): chirp(T[14] + 0.3 + k*0.4, 0.2)
whoosh(T[15] - 0.2, 0.6, 0.3); knock(char_t(15, "Today"), 0.4)
