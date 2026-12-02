sections = [(0, T[9]-0.1, [0, 7], 'tense'), (T[9]-0.1, T[13]-0.1, [0, 3, 7], 'light'),
            (T[13]-0.1, T[15]-0.1, [0, 3, 7], 'sad'), (T[15]-0.1, T[16]-0.1, [0, 5, 8], 'tense'), (T[16]-0.1, END, [0, 4, 7], 'warm')]

rumble(0, T[1], 0.8); whoosh(0.2, 3, 0.35); whoosh(T[1]-0.3, 0.6, 0.5)
for k in range(14): pop(7.2 + k*0.32, 0.12, 300)  # train clatter
whoosh(T[2]+0.1, 1.3, 0.3)  # pour
for k in range(8): drip(T[3]+0.4 + k*0.45, 0.35, 1000 + 80*(k % 3))
for k in range(5): drip(T[4]+0.2 + k*0.4, 0.4, 1500)
creak(char_t(5, "The steel"), 1.6, 0.6, 60)
for kt, amp in KICKS[:9]: pop(kt, 0.9, 800 + 60*(int(kt*10) % 5))
rumble(T[7]-0.1, T[9]-T[7]+0.3, 1.0); whoosh(T[7], 2.5, 0.6)
crash(T[8]-0.05, 0.9); creak(char_t(8, "and bent"), 1.2, 0.7, 45)
drip(T[9]+1.0, 0.5, 600)
whoosh(char_t(10, "at once")-1.0, 1.0, 0.5); crash(char_t(10, "at once")-0.05, 1.0)
knock(T[11]-0.1+0.95, 0.6)
whoosh(char_t(12, "and the front"), 1.6, 0.6)
rumble(T[13]-0.1, 2.0, 0.25)
knock(T[15]-0.1+0.88, 1.0); knock(char_t(15, "sign off")-0.03, 0.7)
for k in range(4): chirp(T[16]+0.5 + k*1.1, 0.25)

