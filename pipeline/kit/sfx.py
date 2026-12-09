import numpy as np, wave, sys
SR = 44100
def env(n, a, d):  # attack/decay exponential
    t = np.arange(n)/SR
    e = np.minimum(1, t/max(a,1e-4)) * np.exp(-t/d); return e
def tone(f0, f1, dur, d, vol=0.3):
    n = int(dur*SR); f = np.linspace(f0, f1, n); ph = 2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*env(n, 0.002, d)*vol
def noise(dur, vol=0.3, seed=0):
    return np.random.default_rng(seed).normal(0, 1, int(dur*SR))*vol
def lp(x, k):  # one-pole lowpass, k in (0,1)
    y = np.zeros_like(x); acc = 0.0
    for i in range(len(x)):
        acc += k*(x[i]-acc); y[i] = acc
    return y
def lp_fast(x, win):
    c = np.cumsum(np.insert(x, 0, 0)); return (c[win:]-c[:-win])/win
def pop(vol=0.22): return tone(980, 520, 0.09, 0.03, vol) + lp_fast(noise(0.02, vol*0.6), 3)[:int(0.02*SR)-3].tolist() and tone(980, 520, 0.09, 0.03, vol)
def pop2(vol=0.22):
    x = tone(900, 480, 0.10, 0.035, vol); c = noise(0.012, vol*0.5); x[:len(c)] += c*np.linspace(1,0,len(c)); return x
def whoosh(dur=0.45, vol=0.22, seed=1):
    n = int(dur*SR); x = noise(dur, 1, seed)
    t = np.linspace(0, 1, n); e = np.sin(np.pi*t)**2
    # sweep: mix of smoothing widths
    a = lp_fast(np.pad(x, (40,0)), 40)[:n]; b = lp_fast(np.pad(x, (6,0)), 6)[:n]
    return (a*(1-t) + b*t*0.5)*e*vol*3
def click(vol=0.12, seed=0):
    x = noise(0.012, vol, seed); x = x - lp_fast(np.pad(x,(4,0)),4)[:len(x)]; return x*np.linspace(1,0,len(x))**2
def tick(vol=0.08): return tone(3200, 3000, 0.02, 0.006, vol)
def hit(vol=0.5): return tone(120, 45, 0.6, 0.18, vol) + tone(60, 40, 0.6, 0.3, vol*0.6)
def sparkle(vol=0.08):
    out = np.zeros(int(1.2*SR))
    for i, f in enumerate([2093, 2637, 3136, 4186, 3520]):
        s = tone(f, f, 0.6, 0.15, vol); o = int(i*0.07*SR); out[o:o+len(s)] += s
    return out
def riser(dur, vol=0.12):
    n = int(dur*SR); t = np.linspace(0,1,n); x = noise(dur,1,9)
    return (lp_fast(np.pad(x,(20,0)),20)[:n]*t**2*vol*3 + tone(200, 800, dur, 9, vol*0.3)*t)

def music(dur, bpm=100, light_at=None, end_at=None):
    n = int(dur*SR); t = np.arange(n)/SR; out = np.zeros(n)
    beat = 60/bpm
    chords = [(220.0, 261.63, 329.63), (174.61, 220.0, 261.63), (130.81, 196.0, 261.63), (196.0, 246.94, 293.66)]
    bar = beat*4
    for i in range(int(dur/bar)+1):
        f = chords[i % 4]; s0 = int(i*bar*SR); s1 = min(n, int((i+1)*bar*SR)+int(0.3*SR))
        tt = np.arange(s1-s0)/SR
        e = np.minimum(1, tt/0.5) * np.minimum(1, np.maximum(0, (bar+0.3-tt)/0.6))
        for fr in f:
            out[s0:s1] += (np.sin(2*np.pi*fr*tt) + 0.3*np.sin(2*np.pi*fr*2*tt + 0.3))*e*0.035
        bf = f[0]/2
        out[s0:s1] += np.sin(2*np.pi*bf*tt)*e*0.05
    # soft kick + hat
    for k in range(int(dur/beat)):
        tk = k*beat
        if end_at and tk > end_at: break
        s = int(tk*SR); kk = tone(110, 48, 0.25, 0.09, 0.22); out[s:s+len(kk)] += kk[:n-s]
        hh = click(0.05, k); s2 = int((tk+beat/2)*SR); out[s2:s2+len(hh)] += hh[:max(0,n-s2)]
    return out

def build(events, dur, out):
    mix = music(dur, end_at=dur-1.5)*0.9
    fx = np.zeros(int((dur+1.5)*SR))
    for ts, s in events:
        i = int(ts*SR); s = np.asarray(s); fx[i:i+len(s)] += s[:len(fx)-i]
    mix = mix + fx[:len(mix)]
    # fade out end
    fo = int(1.0*SR); mix[-fo:] *= np.linspace(1, 0, fo)
    mix = np.tanh(mix*1.4)/np.tanh(1.4)
    mix = mix/np.abs(mix).max()*0.89
    st = np.stack([mix, mix], 1)
    with wave.open(out, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st*32767).astype(np.int16).tobytes())
