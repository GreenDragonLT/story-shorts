sections = [(0, T[4]-0.1, [0, 7], 'tense'), (T[4]-0.1, T[5]-0.1, [0, 3, 7], 'sad'), (T[5]-0.1, T[9]-0.1, [0, 7], 'tense'),
            (T[9]-0.1, T[14]-0.1, [0, 3, 7], 'light'), (T[14]-0.1, END, [0, 4, 7], 'warm')]
for k in range(10): creak(0.3 + k*0.55, 0.4, 0.15)
whoosh(T[1]-0.3, 0.6, 0.5)
for k in range(3): chirp(T[1]+0.5 + k*0.9, 0.2)
rumble(T[2], 3.2, 0.25)
for k in range(12): drip(T[2]+0.1 + k*0.25, 0.3, 900 + 60*(k % 3))
crash(T[2]-0.1+0.3, 0.25)
for k in range(6): pop(T[3]+0.3 + k*0.45, 0.06, 2400)        # flies
knock(char_t(5, "Lay")+0.1, 0.4); whoosh(char_t(5, "bury"), 0.8, 0.3); rumble(char_t(5, "raise"), 1.4, 0.3)
for k in range(8): creak(T[6]+0.2 + k*0.45, 0.4, 0.25)
knock(T[6]+0.4, 0.5)
rumble(T[7]-0.1, T[8]-T[7], 0.35); knock(T[7]+0.3, 0.5)
for k in range(6): creak(T[7]+0.6 + k*0.8, 0.4, 0.2)
for k in range(4): knock(T[8]+0.3 + k*0.5, 0.2)              # footsteps on the ramp
pop(T[9]+0.2, 0.3, 1800)
for k in range(5): knock(T[10]+0.2 + k*0.7, 0.3)
for k in range(4): creak(T[11]+0.3 + k*0.4, 0.4, 0.25)
crash(T[11]-0.1+1.6, 0.3)
for k in range(8): creak(T[12]+0.2 + k*0.5, 0.4, 0.2)
rumble(T[13]-0.1, 4.5, 0.3)
for k in range(8): knock(T[13]+0.1 + k*0.55, 0.2)            # hooves
whoosh(T[14]+0.1, 2.5, 0.3)
for k in range(12): knock(T[15]+0.1 + k*0.55, 0.12)          # train wheels clack
