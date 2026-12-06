sections = [(0, T[9]-0.1, [0, 7], 'tense'), (T[9]-0.1, T[11]-0.1, [0, 3, 7], 'light'),
            (T[11]-0.1, T[14]-0.1, [0, 3, 7], 'light'), (T[14]-0.1, END, [0, 4, 7], 'warm')]
_sw = 1/0.8  # sway period
whoosh(0.1, 2.0, 0.4)
for k in range(5): creak(0.4 + k*_sw, 0.8, 0.35, 90)
for k in range(10): knock(0.3 + k*_sw/2, 0.12)                     # stamping feet
whoosh(T[1]-0.3, 0.6, 0.5)
for k in range(4): chirp(T[1]+0.5 + k*1.2, 0.2)                    # gulls on the Thames
for k in range(6): pop(T[2]+0.2 + k*0.45, 0.12, 1400)              # opening-day bustle
for k in range(5): chirp(T[2]+0.3 + k*0.6, 0.12)
for k in range(3): creak(T[3]+0.3 + k*_sw, 0.7, 0.2, 100)
for k in range(5): knock(T[4]+0.2 + k*_sw/2, 0.25)                 # the wide steps
for k in range(3): whoosh(T[4]+0.4 + k*_sw, 0.6, 0.2)
for k in range(8): knock(T[5] + k*_sw/2, 0.22 + 0.03*k)            # crowd falling into step
for k in range(4): creak(T[5]+0.2 + k*_sw, 0.8, 0.3 + 0.05*k, 85)
for k in range(8): knock(T[6] + k*_sw/2, 0.45)
for k in range(4): creak(T[6]+0.2 + k*_sw, 1.0, 0.55, 75)
rumble(T[6], 4.4, 0.35)
for k in range(3): creak(T[7]+0.3 + k*_sw, 0.9, 0.4, 80)
_lk = T[8] - 0.1 + 1.0
creak(T[8], 1.0, 0.4, 160); knock(_lk, 1.0); pop(_lk + 0.05, 0.6, 2200)
drip(T[9]+0.4, 0.3, 700); drip(T[9]+0.9, 0.25, 800)                # duck plops
for k in range(3): whoosh(T[10]-0.1 + 0.4 + k*0.9, 0.35, 0.5); knock(T[10]-0.1 + 0.75 + k*0.9, 0.6)
for k in range(5): whoosh(T[11]+0.3 + k/0.55/2*1.0, 0.7, 0.25)     # swing
for k in range(4): knock(T[12] + k*_sw, 0.3); pop(T[12] + k*_sw, 0.2, 600)
for k in range(1, 4): knock(T[13] - 0.1 + k/0.8, 0.6); pop(T[13] - 0.1 + k/0.8 + 0.08, 0.3, 1800)
for k in range(8): knock(T[14] + k*0.46, 0.2)                      # test crowd marching
for k in range(4): chirp(T[15]+0.4 + k*0.9, 0.2)
