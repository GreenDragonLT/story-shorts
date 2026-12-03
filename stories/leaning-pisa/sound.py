sections = [(0, T[9]-0.1, [0, 3, 7], 'tense'), (T[9]-0.1, T[14]-0.1, [0, 3, 7], 'light'),
            (T[14]-0.1, END, [0, 4, 7], 'warm')]
whoosh(0.2, 2.0, 0.3); creak(0.6, 2.5, 0.25, 60); whoosh(T[1]-0.3, 0.6, 0.5)
for k in range(4): chirp(T[1]+0.5 + k*1.1, 0.2)            # harbour gulls
rumble(T[1], 5.0, 0.1)
for k in range(4): drip(T[2]+0.9 + k*0.4, 0.4, 260)          # squelchy mud
for k in range(4): knock(T[3]+0.2 + k*1.0 + 0.7, 0.4)      # stone blocks set down
creak(T[4]-0.1+0.8, 2.4, 0.5, 55); rumble(T[4]-0.1+0.8, 2.2, 0.5); crash(T[4]-0.1+0.9, 0.3)
for k in range(10): knock(T[5]+0.1 + k*0.33, 0.18)          # marching boots
for k in range(4): whoosh(T[5]+0.3 + k*1.0, 0.5, 0.2)       # days flying by
for k in range(3): knock(T[6]+0.4 + k*1.1, 0.45)            # new floors
pop(T[7]+1.4, 0.5, 700)
knock(char_t(8, "Italy") + 0.4, 0.9); crash(char_t(8, "Italy") + 0.4, 0.35)   # gate clangs shut
whoosh(T[10]-0.2, 0.7, 0.4); creak(T[10], 1.6, 0.4, 65)
creak(T[11]+1.0, 2.0, 0.35, 90); pop(T[11]-0.1+2.0, 0.4, 300)               # mattress springs
rumble(T[12], 4.5, 0.3)
for k in range(5): drip(T[13]+0.3 + k*0.7, 0.3, 900)
for k in range(6): pop(T[14]+0.3 + k*0.8, 0.25, 220)        # soil plops into the bucket
creak(T[14]+1.5, 3.0, 0.25, 50)
for k in range(5): chirp(T[15]+0.3 + k*1.1, 0.25)
