sections = [(0, T[9]-0.1, [0, 7], 'tense'), (T[9]-0.1, T[13]-0.1, [0, 4, 7], 'light'),
            (T[13]-0.1, T[15]-0.1, [0, 4, 7], 'warm'), (T[15]-0.1, END, [0, 4, 7], 'light')]
whoosh(0.2, 1.0, 0.4); creak(0.3, 1.0, 0.35, 45); crash(_tslam, 0.7); rumble(_tslam, 1.2, 0.5)
for k in range(4): knock(_tslam + 0.5 + k*0.35, 0.15)                       # queue arriving
whoosh(T[1]-0.3, 0.6, 0.5)
for k in range(3): chirp(T[1] + 0.6 + k*1.1, 0.15)
creak(T[2] + 0.2, 3.5, 0.15, 40); rumble(T[2], 3.5, 0.2)                      # engine
whoosh(T[3]-0.1, 3.2, 0.7); whoosh(T[3] + 1.2, 2.0, 0.5)                     # sandstorm
whoosh(T[4]-0.1, 4.0, 0.5); creak(T[4] + 1.0, 3.0, 0.35, 50)                # swing
whoosh(T[5], 2.0, 0.3); creak(T[5], 2.2, 0.3, 45)
crash(_tbow, 0.8); rumble(_tbow, 1.0, 0.5); crash(_tstern, 0.9); rumble(_tstern, 1.4, 0.6); creak(_tbow + 0.2, 1.0, 0.4, 35)
for k in range(10): knock(T[7] + 0.1 + k*0.18, 0.12)                        # queue
for w in ["oil", "cars", "sneakers", "sheep"]: pop(char_t(8, w), 0.5, 900)
creak(char_t(8, "sheep") + 0.3, 0.5, 0.3, 380)                              # baa
rumble(T[9], 1.8, 0.25); knock(T[9] + 1.2, 0.3); knock(T[9] + 2.45, 0.3)   # digger
for k in range(4): knock(T[10] + 0.3 + k*1.25, 0.2)
whoosh(char_t(10, "longer") - 0.2, 1.3, 0.5); crash(_tland, 0.4)
for k in range(5): knock(T[11] + 0.3 + k*0.45, 0.2)                         # shovel
whoosh(_tpush, 1.0, 0.4); rumble(_tpush, 0.9, 0.2)
rumble(T[12], 4.2, 0.3); for_ = [drip(T[12] + 0.3 + k*0.3, 0.15, 700 + 90*(k % 5)) for k in range(12)]
rumble(T[13]-0.1, 3.0, 0.4); creak(T[13] + 0.2, 1.2, 0.4, 40); whoosh(_tfree, 1.5, 0.5)
creak(_tfree + 0.4, 1.4, 0.35, 220); creak(_tfree + 1.0, 1.4, 0.3, 260)    # horns
for k in range(4): chirp(_tfree + 1.5 + k*0.4, 0.2)
creak(T[14] + 0.2, 2.0, 0.2, 60); whoosh(T[14] + 2.2, 2.5, 0.4)
creak(T[15] + 0.3, 1.5, 0.25, 40)
for k in range(6): whoosh(char_t(15, "for a month") + k*0.25, 0.3, 0.15)
for k in range(3): chirp(END - 2.0 + k*0.5, 0.15)
