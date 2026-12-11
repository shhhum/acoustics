# Part 2: fold box (vented 350L Fb29 / Fb34 / sealed 350L) + 24 Hz BW4 HPF into the room model for the chosen layouts
import numpy as np,sys; sys.path.insert(0,'.')
from room import *; from box import *
R=Room(2.84)
SE=np.concatenate([grid(1.6),grid(0.9)]); LY=grid(0.2)
xf,xr,zs=0.5,5.7,0.5
a_c,tau_c=0.75,0.018
LAY={
 'A2 corners, 1 drv/corner (2 drv)':[((xf,.5,zs),1),((xf,5.3,zs),1)],
 'A4 corners, 2 drv/corner (4 drv)':[((xf,.5,.30),1),((xf,.5,.88),1),((xf,5.3,.30),1),((xf,5.3,.88),1)],
 'G4 corners + rear-corner canceller (4 drv)':[((xf,.5,zs),1),((xf,5.3,zs),1),((xr,.5,zs),(lambda F:-a_c*np.exp(-2j*np.pi*F*tau_c))),((xr,5.3,zs),(lambda F:-a_c*np.exp(-2j*np.pi*F*tau_c)))],
 'E4 layout H (4 drv)':[((xf,1.45,zs),1),((xf,4.35,zs),1),((xr,1.45,zs),1),((xr,4.35,zs),1)],
}
BOX={'V29':('vented',29),'V34':('vented',34),'S':('sealed',None)}
F=np.arange(18,100.01,0.5)
def peq(f,f0,g,Q):  # analog peaking (RBJ prototype, s-domain)
    A=10**(g/40); w0=2*np.pi*f0; s=2j*np.pi*f
    return (s**2+s*(A/Q)*w0+w0**2)/(s**2+s*w0/(A*Q)+w0**2)
def design1(Rdb,f,T,lo,hi):
    band=(f>=lo)&(f<=hi); filt=[]; cur=Rdb.copy()
    for it in range(7):
        ex=cur-T
        if ex[band].max()<=3.0: return filt,cur,True
        i=np.argmax(np.where(band,ex,-99)); best=None
        for f0 in f[i]+np.arange(-2,2.01,0.5):
          for Q in [0.7,1,1.4,2,2.8,4,5.6,8,11]:
            for g in -np.arange(1,ex[i]+3,0.5):
                h=20*np.log10(np.abs(peq(f,f0,g,Q))); new=cur+h; dev=new[band]-T
                if dev.min()< -3.0: continue
                J=dev.max()
                if best is None or J<best[0]-1e-9: best=(J,f0,g,Q,new)
        if best is None: return filt,cur,False
        filt.append(best[1:4]); cur=best[4]
    return filt,cur,(cur[band]-T).max()<=3.0
def design(Rdb,f,lo=28,hi=80):
    band=(f>=lo)&(f<=hi); m=Rdb[band].min()
    for dT in np.arange(3.0,0.0,-0.25):
        T=m+dT; filt,cur,ok=design1(Rdb,f,T,lo,hi)
        if ok: return T,filt,cur
    return T,filt,cur
def eqresp(f,filt):
    h=np.ones(len(f),complex)
    for f0,g,Q in filt: h*=peq(f,f0,g,Q)
    return h
def gd(H,f):
    ph=np.unwrap(np.angle(H)); return -np.gradient(ph,2*np.pi*f)*1e3
Fg=np.arange(10,120.01,0.05)
pick=lambda arr,ff,fs: [arr[np.argmin(abs(ff-q))] for q in fs]
for lname,srcs in LAY.items():
    Hr=R.H(F,srcs,SE); HrL=R.H(F,srcs,LY)   # pressure per unit U_out of a full-level driver
    print(f"\n######## {lname}")
    for bname,(kind,Fb) in BOX.items():
        U,x,_=box(F,90.,kind,Fb=Fb); hp=hpf(F)
        p=Hr*(U*hp)[:,None]; Rdb=10*np.log10(np.mean(np.abs(p)**2,1)/2e-5**2)
        pL=HrL*(U*hp)[:,None]; RdbL=10*np.log10(np.mean(np.abs(pL)**2,1)/2e-5**2)
        T,filt,cur=design(Rdb,F)
        # per-frequency max (sine), limited by min(90V, Xmax) of the full-level drivers
        Vl,lim=vlim(F,kind,Fb)
        Umax,_,_=box(F,Vl,kind,Fb=Fb)
        pm=Hr*Umax[:,None]; Mdb=10*np.log10(np.mean(np.abs(pm)**2,1)/2e-5**2)
        P10=np.percentile(20*np.log10(np.abs(pm)/2e-5),10,axis=1)
        # flat-system max: k = min over 28-80 of 20log(Vlim/(90|hp*eq|)); flat level ~ cur + k
        heq=eqresp(F,filt); band=(F>=28)&(F<=80)
        kk=20*np.log10(Vl/(90*np.abs(hp*heq))); k=kk[band].min(); fk=F[band][np.argmin(kk[band])]
        ps=Hr*(U*hp*heq*10**(k/20))[:,None]; Ls=20*np.log10(np.abs(ps)/2e-5)
        p10=np.percentile(Ls,10,axis=1); p90=np.percentile(Ls,90,axis=1)
        print(f"        at flat-max operating point, seat 10th..90th pct: "+' '.join(f"{q:.0f}:{a:.0f}..{b:.0f}" for q,a,b in zip([30,35,40,45,50,60,70],pick(p10,F,[30,35,40,45,50,60,70]),pick(p90,F,[30,35,40,45,50,60,70])))+f" | min over 30-80 of 10th pct: {p10[band&(F>=30)].min():.1f}")
        # group delay box+HPF (net radiated volume velocity), and with EQ
        Ug,_,_=box(Fg,1.0,kind,Fb=Fb); hg=hpf(Fg); g1=gd(Ug*hg,Fg); g2=gd(Ug*hg*eqresp(Fg,filt),Fg)
        print(f"  [{bname}] seat-avg (stand+seat) @90V+HPF: "+' '.join(f"{q:.0f}:{v:.0f}" for q,v in zip([20,25,28,30,35,40,45,50,55,60,63,70,80,100],pick(Rdb,F,[20,25,28,30,35,40,45,50,55,60,63,70,80,100]))))
        print(f"        lying z0.2 @90V+HPF:            "+' '.join(f"{q:.0f}:{v:.0f}" for q,v in zip([20,25,28,30,35,40,45,50,55,60,63,70,80,100],pick(RdbL,F,[20,25,28,30,35,40,45,50,55,60,63,70,80,100]))))
        print(f"        PEQ (cut-only, flat +-3 dB 28-80 around T={T:.1f}): "+'; '.join(f"{f0:.1f}Hz {g:+.1f}dB Q{Q}" for f0,g,Q in filt)+f" | residual 28-80: {cur[band].min()-T:+.1f}..{cur[band].max()-T:+.1f}")
        print(f"        per-freq MAX sine in-room (seat-avg): "+' '.join(f"{q:.0f}:{v:.1f}{l}" for q,v,l in zip([25,28,30,35,40,50,60,70,80],pick(Mdb,F,[25,28,30,35,40,50,60,70,80]),pick(lim,F,[25,28,30,35,40,50,60,70,80]))))
        print(f"        per-freq MAX, 10th-pct seat:          "+' '.join(f"{q:.0f}:{v:.1f}" for q,v in zip([25,28,30,35,40,50,60,70,80],pick(P10,F,[25,28,30,35,40,50,60,70,80]))))
        print(f"        flat-system max after EQ: level ~{T+k:.1f} dB (+-3), limited at {fk:.1f} Hz; EQ'd levels at max: "+' '.join(f"{q:.0f}:{v:.1f}" for q,v in zip([30,40,50,60],pick(cur+k,F,[30,40,50,60]))))
        print(f"        group delay box+HPF ms: "+' '.join(f"{q}:{v:.0f}" for q,v in zip([25,30,35,40,50],pick(g1,Fg,[25,30,35,40,50])))+" | incl EQ: "+' '.join(f"{q}:{v:.0f}" for q,v in zip([25,30,35,40,50],pick(g2,Fg,[25,30,35,40,50]))))
        np.save(f"eq_{lname[:2]}_{bname}.npy",np.array(filt,dtype=float) if filt else np.zeros((0,3)))
