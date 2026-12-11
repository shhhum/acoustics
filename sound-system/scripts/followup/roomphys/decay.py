# Decay: in-room energy decay (Schroeder, seat-averaged EDC) in the 25-50 Hz octave for box+HPF+PEQ+room, and box-only ringing
import numpy as np,sys; sys.path.insert(0,'.')
import part2 as P2   # re-runs part2 prints (cheap); reuse LAY, peq, eqresp
from room import *; from box import *
R=Room(2.84)
df=0.05; F=np.arange(df,200.0001,df); fs=400.
seats=np.concatenate([grid(1.6,4,4),grid(0.9,4,4)])
def lp4(f,fc): s=1j*f/fc; return 1/((s**2+0.765367*s+1)*(s**2+1.847759*s+1))
BP=hpf(F,25.)*lp4(F,50.)
def edc_metrics(h_t):
    e=np.mean(h_t**2,axis=1)   # seat-averaged energy
    E=np.cumsum(e[::-1])[::-1]; L=10*np.log10(E/E[0]); t=np.arange(len(L))/fs
    t0=lambda x: t[np.argmax(L<=x)]
    return (t0(-25)-t0(-5))*3, (t0(-10))*6, t0(-20)
def ring(Hc):  # box-only: time from envelope peak to -20 dB (band-limited 25-50)
    h=np.fft.irfft(np.concatenate([[0],Hc*BP]))
    env=np.abs(h); i=np.argmax(env); Ld=20*np.log10(env/env[i]+1e-12)
    j=i+np.argmax(np.convolve(Ld[i:],np.ones(9)/9,'same')< -20)  # smoothed
    return (j-i)/fs*1e3, i/fs*1e3
print("\n=== DECAY (25-50 Hz octave), seat-avg EDC over 32 seats (z1.6+0.9): T20->T60 [s], EDT [s], t(-20dB) [s]")
for lname in ['A4 corners, 2 drv/corner (4 drv)','G4 corners + rear-corner canceller (4 drv)','E4 layout H (4 drv)']:
    Hr=R.H(F,P2.LAY[lname],seats)
    for bname,(kind,Fb) in P2.BOX.items():
        filt=np.load(f"eq_{lname[:2]}_{bname}.npy")
        U,_,_=box(F,1.0,kind,Fb=Fb); hp=hpf(F); eq=P2.eqresp(F,[tuple(r) for r in filt])
        out=[]
        for lab,chain in [('noEQ',U*hp),('EQ',U*hp*eq)]:
            Hs=Hr*(chain*BP)[:,None]
            h=np.fft.irfft(np.vstack([np.zeros((1,Hs.shape[1])),Hs]),axis=0)
            out.append(edc_metrics(h))
        rb,pk=ring(U*hp)
        print(f"{lname[:3]} {bname}: noEQ T60~{out[0][0]:.2f} EDT {out[0][1]:.2f} t-20 {out[0][2]:.2f} | with PEQ T60~{out[1][0]:.2f} EDT {out[1][1]:.2f} t-20 {out[1][2]:.2f} | box+HPF alone ring to -20dB {rb:.0f} ms after peak (peak at {pk:.0f} ms)")
