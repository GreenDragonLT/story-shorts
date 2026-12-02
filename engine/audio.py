import numpy as np, soundfile as sf, json, sys
sys.argv = ['x', 'stills', '1', '1440']
src = open('render.py').read().split("if __name__")[0]
exec(src)  # gives T, char_t, KICKS, END, SHOTS
SR = 48000
N = int(END*SR)
rng = np.random.default_rng(3)
t_all = np.arange(N)/SR

def env_adsr(n, a=0.005, r=0.3):
    e = np.ones(n); na = max(1, int(a*SR)); e[:na] = np.linspace(0, 1, na)
    tt = np.arange(n)/SR; e *= np.exp(-tt/r); return e

def put(buf, start, sig, gain=1.0):
    i = int(start*SR)
    if i >= len(buf): return
    j = min(len(buf), i+len(sig)); buf[i:j] += sig[:j-i]*gain

def lp(x, a):  # one-pole lowpass, a in (0,1)
    y = np.empty_like(x); acc = 0.0
    from scipy.signal import lfilter
    return lfilter([a], [1, a-1], x)

def noise(d): return rng.standard_normal(int(d*SR))

# ------------------------------------------------ music
mus = np.zeros(N)
def note(f, d, amp, kind='pluck'):
    n = int(d*SR); tt = np.arange(n)/SR
    if kind == 'pluck':
        s = (np.sin(2*np.pi*f*tt) + 0.4*np.sin(2*np.pi*2*f*tt) + 0.15*np.sin(2*np.pi*3*f*tt))*np.exp(-tt/0.22)
        s[:200] *= np.linspace(0, 1, 200)
    elif kind == 'bell':
        s = (np.sin(2*np.pi*f*tt) + 0.5*np.sin(2*np.pi*2.76*f*tt)*np.exp(-tt/0.3))*np.exp(-tt/1.2)
        s[:100] *= np.linspace(0, 1, 100)
    else:  # pad
        s = sum(np.sin(2*np.pi*f*k*(1+0.002*k)*tt)/k for k in (1, 2, 3))
        e = np.minimum(1, np.minimum(tt/0.8, (d-tt)/0.8)); s *= np.clip(e, 0, 1)
    return s*amp

D = 146.83
def hz(semi): return D*2**(semi/12)
# drone through tense part, pad sections
# ------------------------------------------------ sfx
sfx = np.zeros(N)
def rumble(start, d, amp):
    n = noise(d); n = lp(lp(n, 0.02), 0.03); n /= np.abs(n).max()+1e-9
    e = np.minimum(1, np.minimum(np.arange(len(n))/SR/0.4, (d - np.arange(len(n))/SR)/0.6)); put(sfx, start, n*np.clip(e, 0, 1), amp)
def whoosh(start, d, amp):
    n = noise(d); n = lp(n, 0.12); tt = np.arange(len(n))/SR
    e = np.sin(np.pi*tt/d)**2; put(sfx, start, n/np.abs(n).max()*e, amp)
def pop(start, amp, f=900):
    tt = np.arange(int(0.25*SR))/SR
    s = noise(0.25)*np.exp(-tt/0.01) + np.sin(2*np.pi*f*tt)*np.exp(-tt/0.06)*0.8 + np.sin(2*np.pi*90*tt)*np.exp(-tt/0.08)
    put(sfx, start, s/np.abs(s).max(), amp)
def drip(start, amp, f=1200):
    tt = np.arange(int(0.18*SR))/SR
    ff = f*(1+2*np.exp(-tt/0.02)); s = np.sin(2*np.pi*np.cumsum(ff)/SR)*np.exp(-tt/0.04); put(sfx, start, s, amp)
def crash(start, amp):
    tt = np.arange(int(1.6*SR))/SR
    s = lp(noise(1.6), 0.25)*np.exp(-tt/0.35) + np.sin(2*np.pi*55*tt)*np.exp(-tt/0.5)
    put(sfx, start, s/np.abs(s).max(), amp)
def creak(start, d, amp, f=70):
    tt = np.arange(int(d*SR))/SR
    ff = f*(1 + 0.15*np.sin(2*np.pi*3*tt) + 0.3*tt/d)
    ph = np.cumsum(ff)/SR; s = 2*(ph % 1) - 1; s = lp(s, 0.08)
    e = np.sin(np.pi*tt/d); put(sfx, start, s/np.abs(s).max()*e, amp)
def knock(start, amp):
    tt = np.arange(int(0.4*SR))/SR
    s = np.sin(2*np.pi*180*tt)*np.exp(-tt/0.05) + lp(noise(0.4), 0.3)*np.exp(-tt/0.015)
    put(sfx, start, s/np.abs(s).max(), amp)
def chirp(start, amp):
    for k in range(3):
        tt = np.arange(int(0.09*SR))/SR; ff = 3200 + 1500*np.sin(np.pi*tt/0.09)
        put(sfx, start + k*0.13, np.sin(2*np.pi*np.cumsum(ff)/SR)*np.sin(np.pi*tt/0.09), amp)


# story-specific: defines `sections` and calls the sfx functions
exec(open('sound.py').read())

for s0, s1, chord, mood in sections:
    d = s1 - s0
    for c in chord:
        mus[int(s0*SR):int(s0*SR)+int(d*SR)] += note(hz(c-12)/2, d, 0.10 if mood != 'sad' else 0.08, 'pad')[:N-int(s0*SR)]
    beat = 60/104
    pat = {'tense': [0, 3, 7, 3, 0, 1, 7, 1], 'light': [0, 7, 3, 7, 12, 7, 3, 7], 'sad': None,
           'warm': [0, 4, 7, 12, 7, 4]}[mood]
    if pat:
        k = 0; tt = s0
        while tt < s1 - 0.1:
            semi = pat[k % len(pat)]
            put(mus, tt, note(hz(semi), 0.6, 0.16 if mood == 'tense' else 0.13, 'pluck'))
            if k % 4 == 0 and mood == 'tense': put(mus, tt, note(hz(semi-24), 0.8, 0.22, 'pluck'))
            tt += beat/2 if mood == 'tense' and s0 > 20 else beat; k += 1
    else:
        for i, semi in enumerate([7, 3, 0, 3, 10, 7]):
            put(mus, s0 + 0.3 + i*0.95, note(hz(semi+12), 2.5, 0.09, 'bell'))


# ------------------------------------------------ mix
v, vsr = sf.read('voice_am_michael.wav')
from scipy.signal import resample_poly
v = resample_poly(v, 2, 1)
voice = np.zeros(N); voice[:min(N, len(v))] = v[:N]
# duck music under voice
env = np.abs(voice); env = lp(lp(env, 0.0008), 0.0008); env /= env.max()
duck = 1 - 0.45*np.clip(env*3, 0, 1)
def rms(x): return np.sqrt(np.mean(x[x != 0]**2)) if np.any(x) else 1
vr = rms(voice)
mus_l = mus/rms(mus)*vr*10**(-14/20)*10**(3/20)   # music +3 dB on its bed level
sfx_l = sfx/np.abs(sfx).max()*np.abs(voice).max()*10**(-6/20)  # SFX -6 dB vs voice peak
mix = voice + mus_l*duck + sfx_l*0.7
fade = np.ones(N); nf = int(0.6*SR); fade[-nf:] = np.linspace(1, 0, nf)
mix *= fade
mix /= np.abs(mix).max()/0.95
sf.write('mix.wav', np.stack([mix, mix], 1), SR)
print('mix', N/SR)
