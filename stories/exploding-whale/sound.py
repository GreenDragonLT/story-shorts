sections = [(0, T[9]-0.1, [0, 7], 'tense'), (T[9]-0.1, T[14]-0.1, [0, 3, 7], 'light'),
            (T[14]-0.1, END, [0, 4, 7], 'warm')]
_tp = T[7] - 0.1 + (char_t(7, "Chunks") - T[7] - 0.5)
whoosh(0.2, 2.0, 0.3); whoosh(T[1]-0.3, 0.6, 0.5)
for k in range(4): chirp(T[1]+0.6 + k*1.2, 0.2)          # gulls
rumble(T[1], 5.5, 0.15)                                   # surf
pop(T[2]-0.1+1.6, 0.7, 160); crash(T[2]-0.1+1.6, 0.5)    # boulder blast
knock(T[3]+0.3, 0.3); whoosh(T[3]+0.4, 0.5, 0.25)        # brush stroke
for k in range(6): knock(T[4]+0.1 + k*0.45, 0.35)         # crates set down
whoosh(T[5]+0.4, 0.8, 0.3)
for k in range(4): chirp(T[5]+1.2 + k*0.6, 0.25)
for k in range(5): pop(T[6]+0.4 + k*0.5, 0.08, 1800)      # camera whirr ticks
knock(_tp - 0.2, 0.8)                                     # plunger
crash(_tp, 1.0); pop(_tp, 1.0, 120); rumble(_tp, 2.4, 1.0); whoosh(_tp + 0.1, 1.5, 0.6)
for k in range(14): drip(T[8] + 0.1 + k*0.28, 0.45, 300 + 40*(k % 4))   # splats
crash(char_t(8, "one huge") + 0.25, 0.9)
whoosh(T[10]-0.2, 0.7, 0.4)
pop(char_t(11, "Pop it") + 0.5, 1.0, 900)
for k in range(10): drip(char_t(11, "Pop it") + 0.6 + k*0.08, 0.4, 1500)
for k in range(3): whoosh(T[12]+0.2 + k*1.6, 1.2, 0.35)
for k in range(5): chirp(T[13]+0.2 + k*0.35, 0.3)
for k in range(5): knock(char_t(13, "Workers") + 0.2 + k*0.4, 0.25)
rumble(T[14]-0.1, 2.5, 0.3)                               # excavator engine
for k in range(4): chirp(T[15]+0.5 + k*1.3, 0.2)
