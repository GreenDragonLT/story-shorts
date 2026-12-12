sections = [(0, T[9]-0.1, [0, 3, 7], 'tense'), (T[9]-0.1, T[11]-0.1, [0, 4, 7], 'light'),
            (T[11]-0.1, T[13]-0.1, [0, 4, 7], 'light'), (T[13]-0.1, T[14]-0.1, [0, 3, 7], 'sad'),
            (T[14]-0.1, T[15]-0.1, [0, 4, 7], 'warm'), (T[15]-0.1, END, [0, 4, 7], 'light')]
# hook: train bursts out, drops, lands
whoosh(0.1, 0.8, 0.5); crash(_hk_wall, 0.7); rumble(_hk_wall, 1.4, 0.4); whoosh(1.0, 0.8, 0.4); crash(_hk_land, 1.0); rumble(_hk_land, 1.4, 0.6)
for k in range(3): chirp(T[1] + 0.8 + k*1.2, 0.15)                       # station square
for k in range(14): knock(T[2] + k*0.42, 0.12)                           # rail clacks
whoosh(T[2] + 0.5, 2.0, 0.25)
for k in range(12): knock(T[3] + k*0.3, 0.14)
whoosh(T[3] - 0.1, 3.8, 0.5)
creak(char_t(4, "air") , 1.8, 0.5, 420); whoosh(char_t(4, "air"), 1.5, 0.4)  # brake squeal
for k in range(8): knock(T[4] + k*0.32, 0.12)
for k in range(10): knock(T[5] + k*0.33, 0.08)
for k in range(5): pop(T[5] + 0.3 + k*0.6, 0.15, 1800)                   # pen scratches
whoosh(T[6] - 0.1, 1.2, 0.4); crash(_tb, 0.6); rumble(T[6], _tw - T[6], 0.35); crash(_tw, 0.9)
for k in range(6): knock(_tw + 0.1 + k*0.12, 0.2)                        # bricks
creak(_te, 0.9, 0.45, 50); whoosh(_te + 0.2, 0.8, 0.5); crash(_tl, 1.0); rumble(_tl, 1.6, 0.7)
for k in range(6): knock(T[8] + 0.1 + k*0.18, 0.15)                     # running feet
for k in range(3): pop(T[8] - 0.1 + lt_of(8, "Photographers") + 0.9 + k*0.9, 0.5, 600)   # flash powder
for k in range(3): chirp(T[9] + 0.5 + k*0.9, 0.15)
whoosh(T[10] + 0.6, 0.8, 0.3)
for k in range(5): knock(_t_brk - 0.5 + k*0.13, 0.18)
rumble(T[11], 4.5, 0.15); creak(T[11] + 0.5, 4.0, 0.2, 160)              # trolley rattle
creak(T[12] + 1.1, 0.8, 0.35, 420); creak(T[12] + 1.1, 1.5, 0.3, 380)    # brakes
knock(_t_gavel, 0.6); knock(_t_gavel + 0.3, 0.4)
creak(T[14] - 0.1 + lt_of(14, "Fourteen"), 2.0, 0.25, 60)
creak(T[14] - 0.1 + lt_of(14, "giant winch"), 1.6, 0.35, 90)
whoosh(T[15], 0.8, 0.3)
for k in range(3): chirp(END - 2.0 + k*0.5, 0.15)
