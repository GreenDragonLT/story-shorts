sections = [(0, T[9]-0.1, [0, 7], 'tense'), (T[9]-0.1, T[14]-0.1, [0, 3, 7], 'light'),
            (T[14]-0.1, END, [0, 4, 7], 'warm')]
for k in range(10): pop(0.3 + k*0.55, 0.25, 2200)                  # sparks crackle
for k in range(6): knock(3.6 + k*0.4, 0.3)                           # key clicks on aurora power
whoosh(T[1]-0.3, 0.6, 0.5)
for k in range(4): knock(T[1] + 1.5 + k*1.1, 0.12)                   # pencil taps
_tf = T[2] - 0.1 + 0.6
whoosh(_tf - 0.3, 0.6, 0.5); pop(_tf, 0.8, 1400); rumble(_tf, 1.5, 0.3)
for k in range(5): knock(T[3] + 0.1 + k*0.25, 0.3)                   # running footsteps
knock(T[3] + 1.5, 0.5)                                               # door
rumble(T[4], 4.8, 0.5); whoosh(T[4] + 0.3, 3.5, 0.4)
_th = T[5] - 0.1 + 0.7
whoosh(_th - 0.5, 0.6, 0.6); crash(_th, 0.9); rumble(_th, 1.5, 0.8)
whoosh(T[6], 2.5, 0.3)
for k in range(5): chirp(T[7] + 0.3 + k*0.6, 0.25)                   # birds fooled by the light
rumble(T[7] + 0.2, 3.5, 0.2)                                         # campfire crackle bed
for k in range(8): pop(T[7] + 0.4 + k*0.45, 0.15, 2600)
for k in range(12): pop(T[8] + 0.05 + k*0.32, 0.5, 1800 + 300*(k % 3))  # sparks
crash(T[8] - 0.05, 0.5); whoosh(T[8] + 1.6, 1.5, 0.4)                 # paper catching fire
whoosh(T[9], 1.2, 0.2)
for k in range(6): pop(T[10] + 0.2 + k*0.35, 0.3, 2000)
for k in range(6): whoosh(T[11] + 0.2 + k*1.2, 0.6, 0.3)             # magnet swishes
for k in range(8): pop(T[12] + 0.3 + k*0.55, 0.2, 2200)
rumble(T[12], 4.5, 0.25)
for k in range(14): knock(T[13] + 0.3 + k*0.38, 0.25)                # telegraph key clicks
for k in range(4): pop(T[14] + 0.4 + k*0.9, 0.15, 1200)              # beeps in control room
for k in range(4): chirp(T[15] + 0.5 + k*1.2, 0.2)
