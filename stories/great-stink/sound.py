sections = [(0, T[9]-0.1, [0, 7], 'tense'), (T[9]-0.1, T[13]-0.1, [0, 3, 7], 'light'),
            (T[13]-0.1, T[14]-0.1, [0, 3, 7], 'sad'), (T[14]-0.1, END, [0, 4, 7], 'warm')]

whoosh(0.2, 2.5, 0.35); whoosh(T[1]-0.3, 0.6, 0.5)
for k in range(10): pop(0.3 + k*0.36, 0.15, 260)   # hurried footsteps
for k in range(4): chirp(T[1]+0.8 + k*1.3, 0.18)
for k in range(10): drip(T[2]+0.3 + k*0.5, 0.3, 500 + 60*(k % 3))
drip(T[3]+0.8, 0.5, 900)
creak(T[4]+0.2, 2.6, 0.25, 40)
for k in range(12): drip(T[4]+0.3 + k*0.25, 0.25, 300 + 50*(k % 4))  # bubbling
whoosh(T[5]+0.9, 1.6, 0.35)
for k in range(6): drip(T[5]+1.2 + k*0.35, 0.25, 1400)
whoosh(T[6]-0.1, 1.0, 0.6); pop(T[6]-0.05, 0.6, 200)
for k in range(9): pop(char_t(6, "Lawmakers") + k*0.15, 0.18, 240)
for k in range(8): knock(T[7] + k*0.35, 0.2)  # cart wheels clatter
for k in range(3): whoosh(T[8]+0.2 + k*0.6, 0.6, 0.4)
pop(T[8]+0.3, 0.5, 180)
whoosh(T[10]-0.2, 1.0, 0.5); pop(T[10]-0.05, 0.6, 150)
for k in range(10): knock(char_t(11, "into gas") - 1.0 + k*0.09, 0.25)  # lid rattle
rumble(T[11]-0.1+0.6, 4.4, 0.25)
rumble(T[12]-0.1, T[13]-T[12], 0.7); whoosh(T[12], 2.0, 0.5)
knock(T[14]-0.1+1.3, 1.0)
for k in range(10): knock(char_t(14, "Engineer") + 0.4 + k*0.45, 0.2)
whoosh(char_t(15, "and then doubled") - 0.3, 0.6, 0.5); pop(char_t(15, "and then doubled") - 0.03, 0.6, 400)
whoosh(char_t(15, "flushing"), 1.6, 0.7)
for k in range(3): chirp(char_t(15, "London is") + k*1.0, 0.2)

