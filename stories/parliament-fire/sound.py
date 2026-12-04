sections = [(0, T[9]-0.1, [0, 3, 7], 'tense'), (T[9]-0.1, T[13]-0.1, [0, 3, 7], 'light'),
            (T[13]-0.1, END, [0, 4, 7], 'warm')]
_tc = T[7] - 0.1 + 0.9
_tflue = T[12] - 0.1 + char_t(12, "until") - T[12] + 0.3
_tbell = T[15] - 0.1 + char_t(15, "bell") - T[15]
whoosh(0.2, 2.0, 0.3); rumble(0.2, 5.2, 0.5)                       # the blaze
for k in range(16): pop(0.4 + k*0.31, 0.18, 1400 + 300*(k % 3))      # crackle
whoosh(T[1]-0.3, 0.6, 0.5)
for k in range(4): knock(T[1]+0.6 + k*0.45, 0.35)                    # notching
crash(char_t(1, "split") + 0.15, 0.35); pop(char_t(1, "split") + 0.15, 0.6, 500)
for k in range(5): knock(T[2]+0.4 + k*0.25, 0.3)                     # sticks clatter in carts
whoosh(char_t(3, "Instead") - 0.1, 0.6, 0.35); knock(char_t(3, "burn") , 0.5)
for k in range(10): knock(T[4]+0.3 + k*0.48, 0.28)                   # sticks shoved in
rumble(T[4], 5.0, 0.25)
for k in range(14): knock(T[5]+0.1 + k*0.19, 0.22)
rumble(T[5], 3.0, 0.4); whoosh(T[5]+0.3, 2.0, 0.25)
for k in range(8): creak(T[6]+0.3 + k*0.45, 0.25, 0.18, 90 + 15*k)  # hot floorboards
for k in range(8): pop(T[6]+0.6 + k*0.4, 0.15, 1800)
pop(_tc, 0.8, 300); whoosh(_tc, 1.2, 0.7); rumble(_tc, T[9]-_tc, 0.8)
crash(_tc + 1.4, 0.6)
for k in range(30): pop(_tc + 0.2 + k*0.17, 0.2, 1200 + 400*(k % 4))
rumble(T[8]-0.1, 3.2, 0.6)
for k in range(5): drip(T[8]+0.2 + k*0.6, 0.15, 700)                 # river lapping
crash(T[10]-0.15, 0.35); whoosh(T[10]-0.2, 0.7, 0.4)
for k in range(12): pop(T[11]+0.4 + k*0.35, 0.18, 1500 + 300*(k % 3))
rumble(char_t(11, "Wood"), 3.0, 0.35)
whoosh(T[12]+0.2, 1.5, 0.3); creak(T[12]+0.5, 1.5, 0.2, 70)
whoosh(_tflue, 1.0, 0.6); pop(_tflue, 0.6, 400)
for k in range(8): whoosh(T[13]+0.2 + k*0.35, 0.3, 0.2)              # hoses
for k in range(3): chirp(T[14]+0.3 + k*1.1, 0.15)
knock(T[14]-0.1 + 1.8, 0.5)
for k in range(3): pop(_tbell + k*1.2, 0.9 - k*0.2, 196); pop(_tbell + k*1.2, 0.4 - k*0.1, 392)
for k in range(4): chirp(T[15]+0.4 + k*1.0, 0.2)
