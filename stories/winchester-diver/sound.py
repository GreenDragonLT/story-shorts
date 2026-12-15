sections = [(0, T[5]-0.1, [0, 4, 7], 'light'), (T[5]-0.1, T[8]-0.1, [0, 3, 7], 'tense'), (T[8]-0.1, T[12]-0.1, [0, 3, 7], 'light'),
            (T[12]-0.1, _t_flu, [0, 4, 7], 'light'), (_t_flu, T[16]-0.1, [0, 3, 7], 'sad'), (T[16]-0.1, END, [0, 4, 7], 'warm')]
def bub(a, n, d=0.28, g=0.14):
    for k in range(n): drip(a + k*d + 0.05*(k % 3), g, 480 + 90*(k % 4))
# hook: underwater strain
rumble(0.1, T[1]-0.3, 0.35); bub(0.5, 12); creak(1.2, 2.0, 0.25, 60); whoosh(T[1]-0.3, 0.6, 0.5)
for k in range(4): chirp(T[1] + 0.6 + k*1.2, 0.12)
drip(T[2] + 0.3, 0.3, 500); creak(_t_swamp, 0.25, 0.35, 120); crash(_t_swamp, 0.35); creak(_t_swamp + 0.4, 0.2, 0.3, 140)
# logs dropping, then the cathedral
for i in range(13): knock(T[3] - 0.1 + 0.35 + i*0.15 + 0.28, 0.3)
whoosh(_t_land - 0.5, 0.5, 0.4); crash(_t_land, 1.0)
for k in range(5): drip(_t_land + 0.1 + k*0.09, 0.3, 700 + 100*k)
creak(T[4], 2.5, 0.4, 55)
for k in range(3): pop(T[4] - 0.1 + lt_of(4, "owls") - 0.4 + k*0.2, 0.3, 420); 
# dig
for k in range(4): knock(T[5] + 0.3 + k*0.5, 0.25)
crash(_t_fill, 0.4); whoosh(_t_fill, 1.6, 0.5); bub(_t_fill + 0.3, 7, 0.22, 0.25)
# pump chug
for k in range(int((T[8] - T[6])/0.32)): pop(T[6] + k*0.32, 0.16, 180); whoosh(T[6] + k*0.32, 0.2, 0.14)
crash(_t_give, 0.8); creak(_t_give, 1.4, 0.6, 50); rumble(_t_give, T[8]-_t_give, 0.8)
for k in range(5): knock(_t_give + 0.3 + k*0.2, 0.3)
crash(T[8], 0.35); pop(T[8], 0.4, 300)
# descent
drip(T[9] + 0.1, 0.4, 400); whoosh(T[9], 1.0, 0.35); rumble(T[9], T[10]-T[9], 0.35); bub(T[9] + 0.5, 15)
for k in range(4): chirp(T[10] + 0.4 + k*1.2, 0.12)
for k in range(24): pop(T[11] - 0.1 + 0.5 + k*0.07, 0.14, 700 + 25*k)
whoosh(_t_sq, 1.2, 0.35)
for k in range(8): drip(_t_sq + 0.1 + k*0.15, 0.25, 800 + 80*(k % 3))
rumble(T[13], T[14]-T[13], 0.3); bub(T[13] + 0.2, 16, 0.3, 0.1)
for k in range(9): knock(T[13] - 0.1 + 1.0 + (k + 0.87)*0.52, 0.3)
for k in range(int((T[15] - T[14])/0.32)): pop(T[14] + k*0.32, 0.1, 180)
whoosh(T[14], 1.2, 0.3)
for k in range(10): knock(T[14] - 0.1 + lt_of(14, "build") - 0.3 + k*0.19, 0.22)
for k in range(3): chirp(T[15] + 0.3 + k*0.9, 0.14)
whoosh(_t_unveil, 0.8, 0.5); pop(_t_wrong, 0.5, 300); crash(_t_wrong, 0.25)
whoosh(_t_swap, 0.6, 0.45); creak(_t_swap, 0.5, 0.3, 80); crash(_t_new, 0.9)
pop(_t_new + 0.5, 0.3, 420)
