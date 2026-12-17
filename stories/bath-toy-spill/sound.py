sections = [(0, T[2]-0.1, [0, 4, 7], 'light'), (T[2]-0.1, T[5]-0.1, [0, 3, 7], 'tense'), (T[5]-0.1, T[11]-0.3, [0, 4, 7], 'light'),
            (T[11]-0.3, T[12]-0.2, [0, 3, 7], 'sad'), (T[12]-0.2, T[14]-0.1, [0, 4, 7], 'light'), (T[14]-0.1, END, [0, 4, 7], 'warm')]
def squeak(a, g, f=900):
    tt = np.arange(int(0.22*SR))/SR; ff = f*(1 + 0.7*np.sin(np.pi*tt/0.22))
    ph = 2*np.pi*np.cumsum(ff)/SR; put(sfx, a, (np.sin(ph) + 0.5*np.sin(2*ph) + 0.25*np.sin(3*ph))/1.5*np.sin(np.pi*tt/0.22)**0.6, g)
def plop(a, g=0.4, f=420): drip(a, g, f); whoosh(a, 0.35, g*0.6)
def waves(a, b, g=0.14):
    k = a
    while k < b: whoosh(k, 1.5, g); k += 1.1
# hook: falling toys, big splash, glasses
waves(0, T[2], 0.12); whoosh(0.05, 0.7, 0.4); crash(_land0, 0.75); plop(_land0, 0.6, 260); squeak(_land0 + 0.2, 0.35)
for k in range(9): plop(1.05 + k*0.27, 0.22, 420 + 70*(k % 4))
for k in range(4): pop(_sci + 0.18 + k*0.13, 0.35 - 0.05*k, 1100 + 120*k)
# harbour
tt = np.arange(int(1.3*SR))/SR; put(sfx, T[1] + 0.05, (np.sin(2*np.pi*98*tt) + 0.6*np.sin(2*np.pi*147*tt) + 0.3*np.sin(2*np.pi*196*tt))/1.9*np.clip(np.minimum(tt/0.1, (1.3 - tt)/0.3), 0, 1), 0.35)
pop(_tub, 0.4, 700); drip(_tub + 0.15, 0.3, 800); drip(_tub + 0.3, 0.3, 1000); squeak(_tub + 0.7, 0.18, 800)
for k in range(2): chirp(T[1] + 1.2 + k*1.3, 0.1)
# storm
rumble(T[2] - 0.1, T[5] - T[2], 0.75)
for b in _bolt: crash(b, 0.9); rumble(b, 1.2, 0.8)
for k in range(5): whoosh(T[2] - 0.1 + k*0.95, 1.3, 0.4)
creak(T[2] + 0.5, 1.0, 0.35, 60); creak(T[3] - 0.05, _snap - T[3] + 0.1, 0.5, 75)
pop(_snap, 0.8, 1500); crash(_snap, 0.6); pop(_snap + 0.08, 0.6, 1300)
for k, s_ in enumerate(_spl3): crash(s_, 0.42); whoosh(s_, 0.5, 0.35)
for k in range(5): knock(_snap + 0.1 + k*0.2, 0.4)
crash(_hit4, 0.95); whoosh(_hit4, 0.9, 0.6); knock(_open4, 0.7); creak(_open4, 0.25, 0.4, 200)
for k in range(5): knock(_open4 + 0.1 + k*0.08, 0.25)
whoosh(_full - 0.05, 0.4, 0.5)
for k, w in enumerate(_word4): pop(w + 0.04, 0.5, 620 + 130*k); squeak(w + 0.06, 0.22, 700 + 130*k)
# soggy card
waves(T[5], T[9], 0.14)
for k in range(8): drip(T[5] + 0.2 + k*0.2, 0.2, 700 + 90*(k % 3))
for k in range(5): creak(_apart - 0.1 + k*0.1, 0.18, 0.25, 130 + 25*k)
for k in range(4): plop(_apart + 0.55 + k*0.06, 0.35, 380 + 60*k)
# rising toys
for k in range(14): drip(T[6] + 0.05 + k*0.19, 0.2, 500 + 110*(k % 5))
for k in range(4): squeak(T[6] + 0.5 + k*0.62, 0.13, 800 + 90*k)
# alaska
squeak(_squeak, 0.6, 850); squeak(_squeak + 0.3, 0.3, 650)
for k in range(3): chirp(T[7] + 0.3 + k*0.9, 0.12)
# office
for k in range(2):
    for j in range(8): pop(T[8] - 0.05 + k*0.55 + j*0.045, 0.14, 1900)
whoosh(_exc, 0.5, 0.5); knock(_exc + 0.45, 0.4); knock(_exc + 0.9, 0.4)
for k in range(5): whoosh(_exc + 0.1 + k*0.14, 0.25, 0.25)
# bottles
waves(T[9], T[12], 0.12)
for d in _drops: whoosh(d, 0.35, 0.25); plop(d + 0.38, 0.5, 340)
whoosh(_flood, 1.0, 0.6)
for k in range(10): squeak(_flood + 0.25 + k*0.17, 0.16, 650 + 110*((k*3) % 5))
# beachcombers
for k in range(3): pop(T[10] + 0.2 + k*0.18, 0.35, 700 + 120*k)
for k in range(8): whoosh(_rep - 0.5 + k*0.14, 0.5, 0.28)
# ice
for k in range(4): whoosh(T[11] - 0.1 + k*1.1, 1.6, 0.3)
for k in range(6): creak(_stuck + k*0.07, 0.15, 0.3, 320 + 40*k)
knock(_stuck, 0.4)
for k in range(5): pop(_years + 0.1 + k*0.26, 0.22, 900)
# bath
for k in range(7): whoosh(T[12] + k*0.5, 0.7, 0.28); drip(T[12] + 0.2 + k*0.5, 0.22, 600 + 80*(k % 3))
# map
for k in range(3): whoosh(T[13] - 0.1 + k*0.75, 0.9, 0.4)
for k in range(3): pop(_lap + (T[14] - 0.35 - _lap)*(k + 1)/3, 0.45, 750 + 150*k)
# computer
for k in range(9): pop(T[14] + k*0.15, 0.14, 1500 + 200*(k % 3))
waves(_when, T[15], 0.18)
for k in range(2): plop(_when + 0.35 + k*0.35, 0.3, 450)
for k in range(2): pop(_right + k*0.12, 0.4, 900 + 300*k)
# atlantic
waves(T[15], _brit, 0.14)
for k in range(8): drip(T[15] + 0.1 + k*0.27, 0.2, 900 + 120*(k % 3))
creak(_pop - 0.5, 0.45, 0.4, 260); crash(_pop, 0.6)
for k in range(4): plop(_pop + 0.62 + k*0.02, 0.35, 360 + 70*k); squeak(_pop + 0.08 + k*0.09, 0.2, 700 + 120*k)
whoosh(_brit, 1.8, 0.35); whoosh(_brit + 0.7, 1.4, 0.3)
# devon
waves(T[16] - 0.1, _news, 0.14)
for k in range(4): knock(T[16] + 0.15 + k*0.42, 0.16)
squeak(_duck16 + 0.05, 0.45, 850)
for f in _flash16: pop(f, 0.45, 2200); whoosh(f, 0.2, 0.3)
whoosh(_news, 0.35, 0.7); knock(_news + 0.3, 0.8)
# closer look
whoosh(T[17] + 0.2, 0.5, 0.3)
for k in range(3): drip(_look + k*0.25, 0.2, 700)
whoosh(_other - 0.05, 0.25, 0.35); pop(_other + 0.08, 0.6, 1300); squeak(_other + 0.45, 0.35, 600)
