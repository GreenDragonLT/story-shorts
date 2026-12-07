sections = [(0, T[3]-0.1, [0, 4, 7], 'light'), (T[3]-0.1, T[9]-0.1, [0, 3, 7], 'tense'),
            (T[9]-0.1, T[13]-0.1, [0, 3, 7], 'light'), (T[13]-0.1, END, [0, 4, 7], 'warm')]
whoosh(0.2, 2.0, 0.3); creak(0.6, 2.5, 0.35, 90); creak(3.6, 2.2, 0.3, 95)
whoosh(T[1]-0.3, 0.6, 0.5)
for k in range(3): chirp(T[1]+1.0 + k*1.6, 0.2)
whoosh(T[2]+0.2, 2.6, 0.35)
for k in range(4): chirp(T[2]+0.4 + k*0.8, 0.25)
rumble(T[3]-0.1, 1.5, 0.4); crash(T[3]-0.1+1.3, 0.6)
rumble(T[4], 3.4, 0.35); whoosh(T[4]+0.3, 2.8, 0.3)
for k in range(10): pop(T[5]-0.1 + 0.4 + k*0.28, 0.25, 2400)                  # coins
for k in range(11): creak(T[6]-0.1 + k*0.45, 0.32, 0.35, 220 + 20*(k % 2))     # saw strokes
creak(T[7]-0.1, 3.3, 0.4, 80); knock(T[7]-0.1+3.3, 0.6)                       # crane + landing
rumble(T[8], 2.3, 0.4); whoosh(T[8]+0.2, 1.8, 0.4)
for k in range(4): knock(T[9]+0.2 + k*0.45, 0.3)
whoosh(T[10]-0.2, 0.7, 0.4)
_tb = char_t(10, "So they") + 0.1
for k in range(6): knock(_tb + k*0.3, 0.35)
for k in range(18): pop(T[11]-0.1 + 0.8 + k*0.11 + 0.4, 0.2, 1800 + 100*(k % 3))  # bricks
whoosh(T[12]-0.1, 1.6, 0.35); knock(T[12]-0.1+1.8, 0.8); crash(T[12]-0.1+1.8, 0.4)
for k in range(4): chirp(T[13]+0.4 + k*1.0, 0.25)
for k in range(6): pop(T[14]-0.1 + 0.3 + k*0.45, 0.35, 1200)
whoosh(T[15]+0.2, 2.2, 0.35)
for k in range(3): chirp(T[15]+2.5 + k*1.2, 0.2)
