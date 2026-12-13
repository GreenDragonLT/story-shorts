sections = [(0, T[10]-0.1, [0, 3, 7], 'tense'), (T[10]-0.1, T[12]-0.1, [0, 4, 7], 'light'),
            (T[12]-0.1, T[14]-0.1, [0, 4, 7], 'light'), (T[14]-0.1, END, [0, 4, 7], 'warm')]
# hook: streaks, the chunk lands
whoosh(0.1, 2.2, 0.5); rumble(0.0, _hk_land + 0.8, 0.35); crash(_hk_land, 1.0)
knock(_hk_land + 1.0, 0.2)
whoosh(T[1] - 0.3, 0.6, 0.4)
for k in range(3): pop(T[2] + 0.4 + k*0.5, 0.15, 400)                    # thruster puffs
for k in range(5): creak(T[3] + 0.1 + k*0.32, 0.18, 0.15, 900)           # calendar pages
rumble(T[4], 3.4, 0.25); whoosh(T[4] + 0.5, 2.5, 0.25)                  # solar storm
whoosh(T[5], 2.6, 0.4)                                                   # drag
for k in range(3): chirp(T[6] + 0.4 + k*1.0, 0.12)
pop(_t_press, 0.4, 1200)
for k in range(6): pop(_t_press + 0.5 + k*0.45, 0.08, 1500)              # control-room blips
whoosh(T[8] - 0.1, 4.2, 0.5); rumble(T[8] - 0.1, 4.4, 0.6); crash(_tbreak, 0.7)
whoosh(T[9], 1.4, 0.4); crash(_t9_land, 1.0); rumble(_t9_land, 1.2, 0.5)
for k in range(3): chirp(T[10] + 0.2 + k*0.5, 0.15)
knock(T[11] - 0.1 + lt_of(11, "littering") - 0.1, 0.4)
for k in range(10): knock(T[12] + k*0.3, 0.08)                            # footsteps
whoosh(T[12] - 0.1 + lt_of(12, "puffed") - 0.3, 1.2, 0.35)
for k in range(6): drip(T[12] - 0.1 + lt_of(12, "puffed") + 0.5 + k*0.35, 0.25, 900)
whoosh(T[13], 3.4, 0.3)
for k in range(3): chirp(T[14] + 0.3 + k*0.8, 0.15)
whoosh(T[14] - 0.1 + lt_of(14, "flew") - 0.2, 3.0, 0.4)
whoosh(T[15], 3.4, 0.4); crash(_t_mir, 0.4)
for k in range(6): pop(T[16] + 0.4 + k*0.6, 0.12, 2200)                  # bills/coins
whoosh(T[16] - 0.1 + lt_of(16, "and paid") - 0.2, 1.2, 0.35)
for k in range(3): chirp(END - 2.0 + k*0.5, 0.15)
