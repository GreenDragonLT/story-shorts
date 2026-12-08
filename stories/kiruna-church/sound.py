sections = [(0, T[3]-0.1, [0, 4, 7], 'light'), (T[3]-0.1, T[6]-0.1, [0, 3, 7], 'tense'),
            (T[6]-0.1, T[14]-0.1, [0, 4, 7], 'light'), (T[14]-0.1, END, [0, 4, 7], 'warm')]
whoosh(0.2, 1.8, 0.3); rumble(0.2, T[1]-0.3, 0.12); creak(0.8, 1.4, 0.2)
whoosh(T[1]-0.3, 0.6, 0.5)
for k in range(3): chirp(T[1]+0.5 + k*1.1, 0.2)
for k in range(4): chirp(T[2]+0.4 + k*0.9, 0.18)
rumble(T[3], T[4]-T[3], 0.35)
for k in range(10): knock(T[3]+0.3 + k*0.35, 0.18)          # drill hammering
crash(T[4]-0.1+0.6, 0.7); creak(T[4]+0.6, 1.4, 0.35, 50)   # ground cracks
for k in range(4): whoosh(T[5]+0.2 + k*0.9, 0.8, 0.25)     # trucks pass
rumble(T[5], T[6]-T[5], 0.15)
creak(T[6]+0.4, 1.0, 0.25, 90); knock(T[6]-0.1+1.5, 0.5)   # gauge maxes out
whoosh(T[7], 1.4, 0.35)
for k in range(3): knock(T[7]+1.3 + k*0.2, 0.45)            # beams clang into place
rumble(T[7]+(T[8]-T[7])*0.5, (T[8]-T[7])*0.4, 0.2)
rumble(T[8], T[9]-T[8], 0.25)
rumble(T[9], T[10]-T[9], 0.12); creak(T[9]+0.5, 2.0, 0.15)
whoosh(T[10]-0.2, 0.7, 0.35)
for k in range(8): pop(T[11]+0.2 + k*0.45, 0.12, 2000)       # clock ticks
whoosh(T[12]+0.1, 1.0, 0.2)
knock(T[13]-0.1+1.0, 0.8); creak(T[13]-0.1+1.05, 0.9, 0.4, 120)
for k in range(5): chirp(T[14]+0.4 + k*1.0, 0.18)
whoosh(T[15]+0.4, 2.0, 0.3)
for k in range(4): pop(T[16]+0.3 + k*0.9, 0.25, 660)       # church bell
for k in range(3): chirp(T[16]+1.2 + k*1.1, 0.18)
