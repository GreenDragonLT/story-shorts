sections = [(0, T[9]-0.1, [0, 7], 'tense'), (T[9]-0.1, T[10]-0.1, [0, 3, 7], 'light'), (T[10]-0.1, T[11]-0.1, [0, 3, 7], 'sad'),
            (T[11]-0.1, T[14]-0.1, [0, 3, 7], 'light'), (T[14]-0.1, END, [0, 4, 7], 'warm')]
_tc = T[8] - 0.1 + 1.0
whoosh(0.1, 2.0, 0.5); creak(0.3, 2.0, 0.4)
whoosh(T[1]-0.3, 0.6, 0.5)
for k in range(4): chirp(T[1]+0.5 + k*1.1, 0.2)          # gulls
for k in range(3): whoosh(T[2]+1.0 + k*1.0, 0.7, 0.3)      # wind on the side wall
for k in range(4): creak(T[3]+0.2 + k*0.9, 0.6, 0.25, 90)  # bouncing deck
rumble(T[4], 3.0, 0.12)                                    # wind tunnel fan
creak(T[4]+1.5, 1.5, 0.3, 110)
for k in range(4): whoosh(T[5]+k*0.9, 1.0, 0.45)
creak(T[6]+0.2, 3.0, 0.6, 60); whoosh(T[6], 2.5, 0.5)
for k in range(3): knock(T[7]+0.6 + k*0.5, 0.25)          # hands and knees
creak(T[7]+1.0, 2.0, 0.4, 70)
creak(_tc - 0.6, 0.8, 0.8, 50); crash(_tc, 0.9); pop(_tc, 0.8, 140)
crash(_tc + 1.0, 1.0); rumble(_tc, 2.4, 0.9); whoosh(_tc + 1.0, 1.4, 0.6)
for k in range(8): drip(_tc + 1.1 + k*0.12, 0.35, 500 + 60*(k % 4))
drip(T[10]+0.3, 0.3, 700)
for k in range(5): whoosh(T[11]+0.2 + k*0.7, 0.6, 0.25)
for k in range(4): whoosh(T[12]+0.3 + k*0.9, 0.8, 0.3 + 0.1*k)
for k in range(8): pop(T[13]+0.3 + k*0.25, 0.06, 1600)   # projector clatter
for k in range(3): whoosh(T[14]+0.4 + k*1.2, 0.7, 0.25)
for k in range(6): drip(T[15]+0.4 + k*0.7, 0.25, 900 + 80*(k % 3))  # bubbles
