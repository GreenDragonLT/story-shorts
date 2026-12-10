sections = [(0, T[10]-0.1, [0, 7], 'tense'), (T[10]-0.1, T[14]-0.1, [0, 4, 7], 'light'),
            (T[14]-0.1, T[16]-0.1, [0, 4, 7], 'light'), (T[16]-0.1, END, [0, 4, 7], 'warm')]
_troll = T[3] - 0.1 + 1.2
_tcrack = T[7] - 0.1 + 1.0
_tpush = T[8] - 0.1 + 1.1
_tstop = T[15] - 0.1 + 1.4
whoosh(0.2, 2.0, 0.3); whoosh(T[1]-0.3, 0.6, 0.5)
creak(1.0, 2.5, 0.2, 55)                                          # stone scraping
for k in range(3): chirp(T[1]+0.6 + k*1.2, 0.15)
whoosh(T[2]-0.1, 1.5, 0.6); whoosh(char_t(2, "dust"), 1.4, 0.5); drip(char_t(2, "even")+0.2, 0.3, 900)
whoosh(T[3]+0.4, 3.5, 0.5); rumble(T[3]+0.4, 3.5, 0.25)          # propeller
knock(_troll, 0.4); knock(_troll + 0.5, 0.35); knock(_troll + 1.0, 0.3); crash(_troll, 0.3)
pop(char_t(4, "GPS"), 0.5, 1200); pop(char_t(4, "GPS") + 0.4, 0.3, 1600)
for k in range(4): whoosh(T[5] + 1.6 + k*0.9, 0.5, 0.15)          # days flying by
for k in range(10): drip(T[6] + k*0.15, 0.25, 900 + 150*(k % 4))   # rain
creak(T[6] + 1.6, 1.2, 0.2, 120)                                  # freezing
crash(_tcrack, 0.6); pop(_tcrack, 0.6, 2200); pop(_tcrack + 0.3, 0.4, 1800); pop(_tcrack + 0.7, 0.3, 2500)
whoosh(T[8]-0.1, 3.0, 0.5); knock(_tpush, 0.6); creak(_tpush, 1.8, 0.35, 60)
whoosh(T[9]-0.1, 3.0, 0.4); creak(T[9], 2.8, 0.3, 50)
for k in range(3): chirp(T[10] + 0.3 + k*0.6, 0.2)
pop(T[11] + 0.8, 0.5, 1500)                                       # phone camera click
whoosh(T[12] + 0.3, 1.0, 0.3); whoosh(char_t(12, "if the"), 2.0, 0.6)
whoosh(T[13]-0.1, 3.5, 0.5); creak(T[13], 3.0, 0.3, 55)
knock(char_t(14, "Rangers"), 0.3); drip(char_t(14, "The ice") + 0.2, 0.3, 1200)
rumble(T[15]-0.1, 1.6, 0.4); crash(_tstop, 0.5); knock(_tstop + 0.1, 0.4)
for k in range(5): chirp(T[16] + 0.6 + k*0.6, 0.2)
pop(char_t(16, "It took"), 0.5, 900)
