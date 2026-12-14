sections = [(0, T[9]-0.1, [0, 3, 7], 'tense'), (T[9]-0.1, T[10]-0.1, [0, 4, 7], 'light'),
            (T[10]-0.1, T[11]-0.1, [0, 3, 7], 'sad'), (T[11]-0.1, T[15]-0.1, [0, 4, 7], 'light'),
            (T[15]-0.1, END, [0, 4, 7], 'warm')]
# hook: digging in the cornfield
for k in range(5): knock(0.5 + k*0.7, 0.25)
whoosh(0.3, 2.5, 0.25); whoosh(T[1]-0.3, 0.6, 0.5)
# steamboat: chuffing paddles + whistle-ish pop
for k in range(10): pop(T[1] + 0.3 + k*0.5, 0.08, 220)
for k in range(3): chirp(T[1] + 1.0 + k*1.6, 0.12)
# cargo items popping in
for w in ["Boots", "dishes", "axes", "beads", "jars"]: pop(char_t(2, w) - 0.1, 0.3, 900)
# underwater drone
rumble(T[3]-0.1, T[5]-T[3], 0.25)
for k in range(4): drip(T[3] + 0.5 + k*0.9, 0.25, 700)
creak(T[4], 1.6, 0.25, 90)
for k in range(6): pop(T[5] + 0.2 + k*0.45, 0.08, 220)
whoosh(T[6]-0.1, 1.0, 0.4)
crash(_t_hit, 1.0); creak(_t_hit, 1.0, 0.5, 60)
for k in range(8): drip(_t_hit + 0.2 + k*0.15, 0.3, 900 + 100*(k % 3))
rumble(T[7]-0.1, 3.0, 0.6); whoosh(T[7], 2.5, 0.4)
for k in range(10): drip(T[7] + 0.3 + k*0.25, 0.3, 600 + 80*(k % 4))
crash(_t_settle, 0.5)
for k in range(3): chirp(T[8] + 0.4 + k*0.9, 0.12)
whoosh(T[8] - 0.1 + lt_of(8, "Within") + 0.2, 1.2, 0.3)
for k in range(5): drip(T[8] - 0.1 + lt_of(8, "Within") + 0.5 + k*0.2, 0.25, 500)
for k in range(3): chirp(T[9] + 0.3 + k*0.7, 0.15)
for k in range(4): drip(T[10] + 0.5 + k*0.7, 0.15, 400)
# conveyor
for k in range(12): knock(T[11] + k*0.33, 0.06)
whoosh(T[11] - 0.1 + lt_of(11, "Where"), 2.0, 0.3)
# time lapse
whoosh(T[12], 3.0, 0.4)
for k in range(4): pop(T[12] - 0.1 + lt_of(12, "farmers") + k*0.25, 0.2, 1200)
# detector pings then the find
for k in range(6): pop(T[13] + 0.6 + k*0.6, 0.12, 2400)
for k in range(4): pop(_t_beep + 0.1 + k*0.15, 0.4, 2600)
# pumps
rumble(T[14]-0.1, T[15]-T[14], 0.35)
for k in range(10): drip(T[14] + k*0.35, 0.2, 700)
# museum brushing
for k in range(6): whoosh(T[15] + 0.3 + k*0.7, 0.4, 0.12)
pop(T[16] - 0.1 + 0.3, 0.5, 1500)      # lid pops
crash(_t_crunch, 0.25); knock(_t_crunch, 0.4)
for k in range(3): chirp(END - 2.0 + k*0.5, 0.15)
