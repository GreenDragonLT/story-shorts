sections = [(0, T[9]-0.1, [0, 7], 'tense'), (T[9]-0.1, T[14]-0.1, [0, 3, 7], 'light'),
            (T[14]-0.1, END, [0, 4, 7], 'warm')]
whoosh(0.2, 2.0, 0.3); whoosh(char_t(0, "blurry") - 0.2, 0.8, 0.5); pop(char_t(0, "blurry"), 0.4, 300)
whoosh(T[1]-0.3, 0.6, 0.5)
for k in range(5): whoosh(T[1] + 0.3 + k*1.0, 0.6, 0.12)          # polishing strokes
rumble(T[2], 4.0, 0.12)                                             # lab hum
for k in range(4): pop(T[2] + 0.5 + k*1.0, 0.12, 1800)              # lamp blips
creak(char_t(3, "one point"), 0.8, 0.5, 90); knock(char_t(3, "one point") + 0.35, 0.6)
for k in range(5): whoosh(T[4] + 0.2 + k*0.75, 0.5, 0.18)
pop(T[4] + 0.3, 0.2, 1500)                                          # green lamp ding
rumble(T[5] - 0.1, 3.0, 0.35); whoosh(T[5] + 0.4, 2.0, 0.3)
pop(char_t(6, "Every star"), 0.6, 220); whoosh(char_t(6, "Every star") - 0.2, 0.8, 0.4)
for k in range(1, 10): knock(T[7] - 0.1 + k/5.0, 0.35)
whoosh(T[8], 0.8, 0.25)
for h in (0.3, 0.75, 1.2, 1.6): knock(T[9] - 0.1 + h + 0.1, 0.6); whoosh(T[9] - 0.1 + h - 0.05, 0.2, 0.25)
whoosh(T[10] - 0.1, 0.9, 0.35)
whoosh(char_t(11, "a lens") - 0.3, 0.5, 0.3); pop(char_t(11, "a lens") + 0.3, 0.3, 1400)
knock(char_t(12, "the size") - 0.3, 0.5)
rumble(T[13] - 0.1, 4.5, 0.15); for_ = [creak(T[13] + 1.2 + k*1.2, 0.6, 0.2, 120) for k in range(2)]
for k in range(4): chirp(T[14] + 1.3 + k*0.3, 0.2)                 # cheers as little chirps
pop(T[14] + 0.4, 0.3, 1800)
for k in range(3): knock(T[15] + 0.5 + k*2.0, 0.12)                # museum footsteps
