sections = [(0, T[10]-0.1, [0, 7], 'tense'), (T[10]-0.1, T[14]-0.1, [0, 3, 7], 'light'),
            (T[14]-0.1, END, [0, 4, 7], 'warm')]
_tj = lt_of(0, "jumped", 0.0) - 0.15
creak(0.2, 2.0, 0.25, 60)                                  # train on the rail
whoosh(_tj, 0.7, 0.5); crash(_tj, 0.5); crash(T_HOOK_SPLASH, 0.8); whoosh(T_HOOK_SPLASH, 0.8, 0.5)
creak(T[1], 4.0, 0.2, 55)
for k in range(3): chirp(T[1] + 0.8 + k*1.5, 0.2)
whoosh(T[2] + 0.2, 0.6, 0.3)
pop(char_t(2, "ticket") + 0.1, 0.5, 1200)
for k in range(4): knock(T[3] + 0.2 + k*0.5, 0.35)         # heavy steps aboard
knock(T[4] + 0.1, 0.6)                                    # door shuts
pop(char_t(4, "flashbulbs") - 0.1, 0.8, 1800); pop(char_t(4, "popped") - 0.1, 0.8, 1700); pop(char_t(4, "popped") + 0.4, 0.6, 1900)
creak(char_t(4, "sway") - 0.6, 2.2, 0.5, 65)
creak(char_t(5, "trumpeted") - 0.2, 0.9, 0.8, 330)        # trumpet
for k in range(6): knock(char_t(5, "charged") + k*0.2, 0.5)
for k in range(3): whoosh(T[6] + k*0.25, 0.4, 0.35)
crash(T_BURST, 1.0); pop(T_BURST, 0.9, 400); whoosh(T_BURST + 0.1, 1.2, 0.6)
whoosh(T[8] - 0.1, 1.8, 0.6)
crash(T_SPLASH, 1.0); rumble(T_SPLASH, 1.5, 0.5)
for k in range(10): drip(T_SPLASH + 0.2 + k*0.12, 0.35, 600 + 90*(k % 4))
for k in range(4): pop(T[9] + 0.3 + k*0.7, 0.5, 1800)
for k in range(6): drip(T[10] + 0.4 + k*0.5, 0.3, 900)
creak(T[10] + 0.6, 0.8, 0.5, 300)
for k in range(3): knock(T[11] + 0.3 + k*0.35, 0.35)
for k in range(6): chirp(T[11] + 1.0 + k*0.3, 0.15)
knock(T[12] - 0.1 + lt_of(12, "Push") + 0.3, 0.4); creak(T[12] - 0.1 + lt_of(12, "Push") + 0.3, 2.5, 0.35, 120)
creak(T[13], 3.5, 0.4, 70)
for k in range(8): knock(T[13] + 0.2 + k*0.45, 0.3)
for k in range(6): drip(T[14] + 0.3 + k*0.45, 0.3, 700)
knock(char_t(15, "fined"), 0.9); knock(char_t(15, "official"), 0.8)
for k in range(6): pop(char_t(15, "fined") + 0.1 + k*0.13, 0.3, 2600)  # coins
for k in range(4): chirp(T[16] + 0.3 + k*0.4, 0.2)
for k in range(5): pop(T[16] - 0.1 + lt_of(16, "dairy") - 0.1 + k*0.12, 0.35, 1500)
whoosh(T[17] - 0.1 + lt_of(17, "jumbo") - 0.35, 0.5, 0.4); pop(T[17] - 0.1 + lt_of(17, "jumbo") + 0.45, 0.6, 600)
