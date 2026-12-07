_hook_c = char_t(0, "fell down") - T[0] + 0.55
_col_c = char_t(7, "crashed") - 0.15 + 0.45
sections = [(0, T[9]-0.1, [0, 7], 'tense'), (T[9]-0.1, T[13]-0.1, [0, 3, 7], 'light'),
            (T[13]-0.1, END, [0, 4, 7], 'warm')]
creak(max(0.2, _hook_c - 1.6), 1.5, 0.5, 60)
crash(_hook_c, 1.0); pop(_hook_c, 0.9, 110); rumble(_hook_c, 2.2, 0.9)
for k in range(5): knock(_hook_c + 0.25 + k*0.18, 0.3)
whoosh(T[1]-0.3, 0.6, 0.5)
creak(T[1]+0.5, 4.5, 0.25, 50)                                     # lift jacks
for k in range(8): knock(T[1]+0.6 + k*0.6, 0.2)
for k in range(12): pop(T[2]+0.1 + k*0.25, 0.08, 1600 + 300*(k % 3))  # computer blips
for k in range(3): pop(T[3]-0.1 + 0.3 + k*0.4, 0.15, 500)          # warning pulses
for k in range(3): knock(char_t(3, "heavier") + 0.35 + k*0.15, 0.6)  # plates land
creak(T[4], 2.3, 0.45, 55)
whoosh(T[5]-0.1, 3.0, 0.45); whoosh(T[5]+1.5, 2.0, 0.3)            # wind
for k in range(7): pop(T[6] + 0.1 + k*0.6, 0.25, 200)              # ball bounces
whoosh(T[6]+0.3, 3.5, 0.25)                                        # crowd hiss
creak(char_t(7, "folded"), 1.6, 0.6, 45)
crash(_col_c, 1.0); pop(_col_c, 1.0, 100); rumble(_col_c, 2.5, 1.0)
for k in range(6): knock(_col_c + 0.2 + k*0.16, 0.35)
whoosh(T[8], 2.5, 0.2)
for k in range(3): chirp(T[9] + 0.3 + k*0.6, 0.2)
knock(T[10] + 0.6, 0.3)
pop(char_t(11, "Squeeze") + 0.35, 0.6, 300); creak(char_t(11, "Squeeze"), 0.6, 0.4, 120)
for k in range(6): pop(T[12] - 0.1 + 0.4 + k*0.5, 0.35, 250 + 40*k); creak(T[12] - 0.1 + 0.4 + k*0.5, 0.4, 0.2, 90)
for k in range(6): knock(T[13] + 0.4 + k*0.45, 0.25)
for k in range(3): chirp(T[13] + 1.0 + k*0.9, 0.15)
for k in range(6): knock(T[14] + 0.4 + k*0.3, 0.12)                # chalk taps
pop(char_t(15, "won") - 0.4, 0.3, 220); whoosh(char_t(15, "won"), 2.5, 0.45)
