sections = [(0, T[10]-0.1, [0, 7], 'tense'), (T[10]-0.1, T[14]-0.1, [0, 3, 7], 'light'),
            (T[14]-0.1, END, [0, 4, 7], 'warm')]
whoosh(0.2, 2.0, 0.3); whoosh(T[1]-0.3, 0.6, 0.5)
for k in range(3): chirp(T[1]+0.8 + k*1.4, 0.2)
rumble(T[1], 4.5, 0.08)                                    # river
for k in range(6): knock(T[2]+0.3 + k*0.6, 0.25)           # building
whoosh(T[3]+0.3, 2.6, 0.3)                                 # tape unrolling
for k in range(3): chirp(T[4]+0.6 + k*1.1, 0.2)            # gull, North Sea
whoosh(T[5]+0.4, 1.2, 0.3)
pop(_tw, 0.8, 500)
whoosh(T[7]+0.1, 1.0, 0.4); knock(_td, 0.9); crash(_td, 0.4)
creak(T[8], _tm - T[8], 0.35, 60)
knock(_tm, 1.0); crash(_tm, 0.7); pop(_tm, 0.6, 140)
whoosh(T[9]-0.1, 0.5, 0.3)
knock(T[10]+0.2, 0.3)
for k in range(4): pop(T[11]+0.4 + k*0.33, 0.3, 2200)     # camera clicks
whoosh(T[12]+0.6, 1.4, 0.25); whoosh(T[12]+2.1, 1.2, 0.25)
whoosh(T[13]+0.3, 0.8, 0.3)
creak(T[14]+0.3, 1.7, 0.4, 55); knock(_tf, 0.7)
for k in range(4): chirp(T[14]+2.6 + k*0.5, 0.15)
for k in range(3): knock(T[15]+0.9 + k*0.3, 0.15)
for k in range(4): chirp(T[16]+0.4 + k*1.0, 0.2)
