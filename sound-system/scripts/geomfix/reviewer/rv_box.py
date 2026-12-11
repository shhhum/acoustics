# Reviewer: box-in-room flat max + worst-decile seat + 25-50 Hz decay, corrected geometry. Own driver.
# Uses original part2.py's PEQ designer (peq/design1/design/eqresp, copied text) and box.py (unchanged).
import numpy as np, sys
sys.path.insert(0, '/private/tmp/claude-501/s/233873943112/scratchpad/geomfix/reviewer')
sys.path.insert(0, '/private/tmp/claude-501/s/233873943112/scratchpad/geomfix/reviewer/orig')
from rv import make_room, src_new, src_old, seats_new, seats_old
import box as B
src = open('/private/tmp/claude-501/s/233873943112/scratchpad/geomfix/reviewer/orig/part2.py').read()
s0 = src.index('def peq'); s1 = src.index('def gd')
exec(src[s0:s1])
F = np.arange(18, 100.01, 0.5); VB = 0.300; SIMCORR = -0.9
def chain(Fb, fc):
    U90, _, _ = B.box(F, 90., 'vented', Vb=VB, Fb=Fb)
    _, x1, _ = B.box(F, 1.0, 'vented', Vb=VB, Fb=Fb)
    Vl = np.minimum(90., B.d['Xmax']/(np.sqrt(2)*x1))
    return U90, x1, Vl, B.hpf(F, fc)
ix = lambda f: int(np.argmin(abs(F-f)))
for name, Rm, sf, ss in [('old*', make_room(3), src_old, seats_old), ('P', make_room(2), src_new, seats_new), ('R', make_room(3), src_new, seats_new)]:
    Fs, Rs = sf()
    Fs2 = [((p[0], p[1], 0.90), 1) for p, _ in Fs]
    tau = 0.018 if name == 'old*' else 0.0175
    lays = {'b4 (2/corner z.25+.90)': Fs + Fs2,
            'c4 (corners + rear canceller -0.75)': Fs + [(p, (lambda f, t=tau: -0.75*np.exp(-2j*np.pi*f*t))) for p, _ in Rs]}
    for sl, zz in (('3h', (0.3, 0.9, 1.6)), ('2h', (0.9, 1.6))):
        S = np.concatenate([ss(z) for z in zz])
        for ln, srcs in lays.items():
            Hr = Rm.H(F, srcs, S)
            for Fb in (34, 29):
                U, x1, Vl, hp = chain(Fb, 27.)
                p = Hr*(U*hp)[:, None]; Rdb = 10*np.log10(np.mean(np.abs(p)**2, 1)/4e-10)
                T, filt, cur = design(Rdb, F, lo=28, hi=80)
                heq = eqresp(F, filt); band = (F >= 28) & (F <= 80)
                kk = 20*np.log10(Vl/(90*np.abs(hp*heq))); k = kk[band].min()
                g = np.abs(hp*heq)*10**(k/20)   # drive gain re 90 V at operating point
                xpk = x1*90*g*np.sqrt(2)*1e3
                Ls = 20*np.log10(np.abs(Hr*(U*hp*heq*10**(k/20))[:, None])/2e-5)
                p10 = np.percentile(Ls, 10, axis=1); avg = 10*np.log10(np.mean(10**(Ls/10), 1))
                print(f"{name:4s} {sl} {ln:38s} Fb{Fb}: flat {T+k+SIMCORR:.1f} (raw {T+k:.1f}) | p10@40 {p10[ix(40)]+SIMCORR:.1f} avg@40 {avg[ix(40)]+SIMCORR:.1f} | p10@45/50 {p10[ix(45)]+SIMCORR:.1f}/{p10[ix(50)]+SIMCORR:.1f} | x_pk max 28-80 {xpk[band].max():.1f} mm, <28 {xpk[F<28].max():.1f} mm @ {F[F<28][xpk[F<28].argmax()]:.1f} | PEQ " + ('; '.join(f'{a:.1f}/{b:+.1f}/Q{c}' for a, b, c in filt) or 'none'))
# decay (25-50 Hz, seat-avg Schroeder EDC, T20x3), Fb34 + HPF27, no EQ
df = 0.05; Fd = np.arange(df, 200.0001, df); fs = 400.
def lp4(f, fc): s = 1j*f/fc; return 1/((s**2+0.765367*s+1)*(s**2+1.847759*s+1))
U, _, _ = B.box(Fd, 1.0, 'vented', Vb=VB, Fb=34); ch = U*B.hpf(Fd, 27.)*B.hpf(Fd, 25.)*lp4(Fd, 50.)
def t60(H):
    h = np.fft.irfft(np.vstack([np.zeros((1, H.shape[1])), H*ch[:, None]]), axis=0)
    E = np.cumsum(np.mean(h**2, 1)[::-1])[::-1]; L = 10*np.log10(E/E[0]); t = np.arange(len(L))/fs
    a = t[np.argmax(L <= -5)]; b = t[np.argmax(L <= -25)]; return 3*(b-a)
for name, Rm, sf, ss in [('old*', make_room(3), src_old, seats_old), ('P', make_room(2), src_new, seats_new)]:
    Fs, Rs = sf(); tau = 0.018 if name == 'old*' else 0.0175
    S = np.concatenate([ss(z, 5) for z in (0.3, 0.9, 1.6)])
    t1 = t60(Rm.H(Fd, Fs, S)); t2 = t60(Rm.H(Fd, Fs + [(p, (lambda f, t=tau: -0.75*np.exp(-2j*np.pi*f*t))) for p, _ in Rs], S))
    print(f"decay {name}: corners T60 {t1:.2f} s, canceller {t2:.2f} s (5x5x3 seats)")
