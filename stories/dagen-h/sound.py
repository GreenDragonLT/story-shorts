sections = [(0, T[6]-0.1, [0, 4, 7, 4], 'light'), (T[6]-0.1, T[8]-0.1, [0, 3, 7], 'tense'),
            (T[8]-0.1, T[11]-0.1, [0, 4, 7, 12], 'light'), (T[11]-0.1, T[14]-0.1, [0, 3, 7], 'light'),
            (T[14]-0.1, END, [0, 4, 7], 'warm')]
whoosh(0.2, 1.6, 0.3); rumble(0.2, 2.0, 0.15)
whoosh(0.3 + 2.2, 1.6, 0.45)                                  # whole road swaps
whoosh(T[1]-0.3, 0.6, 0.5); rumble(T[1], 5.5, 0.12)
whoosh(char_t(1, "most Swedish") + 0.05, 0.9, 0.35)           # zoom to driver
rumble(T[2]-0.1, 4.0, 0.2)                                    # truck engine
whoosh(T[2]-0.1 + 2.2, 0.9, 0.6)                              # oncoming car
pop(T[2]-0.1 + 2.6, 0.5, 500)                                 # duck back
for k in range(5): knock(T[3] + 0.2 + k*0.45, 0.2)            # ballots into the box
knock(_stamp, 1.0)
for k in range(3): chirp(T[4] + 0.4 + k*1.2, 0.2)
whoosh(char_t(4, "underwear") - 0.3, 0.8, 0.3)
creak(T[5] + 0.8, 1.6, 0.25, 160)                             # plastic bag rustle
whoosh(T[5] + 1.2, 1.5, 0.3)
rumble(T[6] - 0.1, 2.8, 0.35); creak(T[6] + 1.6, 1.0, 0.3, 90)   # brakes
knock(T[6] + 2.0, 0.6)                                        # clock tick
for k in range(4): knock(T[6] + 2.8 + k*0.5, 0.3)
creak(T[7], 2.6, 0.2, 60)                                     # slow steering
knock(T[8] + 0.1, 0.7)                                        # five o'clock
rumble(T[8], 3.5, 0.4)
for k in range(10): chirp(T[8] + 0.6 + k*0.3, 0.15)           # cheering whistles
pop(T[9] - 0.1 + 0.9, 0.6, 400)
whoosh(T[10] + 0.2, 0.5, 0.3); knock(T[10] - 0.1 + 0.9, 0.4)  # bus door
whoosh(T[10] - 0.1 + 1.4, 1.0, 0.6)
for k in range(6): knock(T[11] + 0.2 + k*0.42, 0.25)          # footsteps
crash(_trip, 0.6)
for k in range(4): knock(T[12] + 0.3 + k*0.8, 0.2)
rumble(char_t(12, "Nervous") - 0.1, 2.5, 0.2)
whoosh(T[13] + 0.4, 1.0, 0.25)
whoosh(T[14] - 0.2, 0.8, 0.4); rumble(T[14], 2.2, 0.15)
for k in range(3): chirp(T[14] + 0.6 + k*0.6, 0.2)
for k in range(6): pop(T[15] + 0.3 + k*0.65, 0.12, 1400)      # drum hits
