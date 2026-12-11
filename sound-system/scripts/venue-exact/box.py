"""Lumped 21SW152-4 box model (same equations as first-pass vent2.py: Le*0.5 semi-inductance, QL=10 leak there;
here QL selectable, default 7 as in review/rv.py & review/chk.py). V in Vrms -> complex rms quantities."""
import numpy as np
rho=1.204; c=343.
d=dict(Fs=32.,Re=3.3,Qms=7.0,Vas=0.200,Sd=0.168,Bl=32.5,Mms=0.460,Le=1.5e-3,Xmax=0.015)
d['Cms']=d['Vas']/(rho*c**2*d['Sd']**2); d['Rms']=2*np.pi*d['Fs']*d['Mms']/d['Qms']
def box(f,V,kind,Vb=0.350,Fb=None,QL=7,Sp=0.11):
    f=np.asarray(f,float); w=2*np.pi*f; s=1j*w
    Ze=d['Re']+s*d['Le']*0.5
    Zd=(d['Bl']**2/Ze+d['Rms']+s*d['Mms']+1/(s*d['Cms']))/d['Sd']**2
    Cab=Vb/(rho*c**2)
    if kind=='vented':
        Map=1/((2*np.pi*Fb)**2*Cab); Ral=QL*2*np.pi*Fb*Map
        Yb=s*Cab+1/(s*Map)+1/Ral
    else:
        Yb=s*Cab+0*w; Map=None
    Zb=1/Yb
    Pg=V*d['Bl']/(Ze*d['Sd'])
    Ud=Pg/(Zd+Zb); pb=Ud*Zb
    Up=pb/(s*Map) if kind=='vented' else 0*Ud     # port volume velocity (into box positive)
    Uout=Ud-Up            # net radiated (cone front minus port inflow) == Ud*(s*Cab+1/Ral)*Zb
    if kind=='vented': Uout=Ud*(s*Cab+1/Ral)*Zb
    x=np.abs(Ud)/(w*d['Sd'])           # rms excursion
    vp=np.abs(Up)/Sp if kind=='vented' else 0*w
    return Uout,x,vp
def spl1m(Uout,f): return 20*np.log10(rho*2*np.pi*np.asarray(f)*np.abs(Uout)/(2*np.pi*1.0)/2e-5)
def hpf(f,fc=24.,n=4):
    assert n==4
    s=1j*np.asarray(f,float)/fc
    return s**4/((s**2+0.765367*s+1)*(s**2+1.847759*s+1))
def vlim(f,kind,Fb=None,Vamp=90.):
    _,x1,_=box(f,1.0,kind,Fb=Fb); Vx=d['Xmax']/(np.sqrt(2)*x1); return np.minimum(Vamp,Vx),np.where(Vx<Vamp,'X','V')
if __name__=='__main__':
    F=np.array([25,28,30,35,40,50,60,80.])
    print("control vs first-pass B (350L Fb29, 90Vrms): expect ~127/126.4/126 at 30/40/60; port 15.9 m/s @28Hz 63V w/ 0.078 m2")
    for kind,Fb in [('vented',29),('vented',34),('sealed',None)]:
        U,x,vp=box(F,90,kind,Fb=Fb); s=spl1m(U,F)
        V,lim=vlim(F,kind,Fb)
        Ul,_,_=box(F,V,kind,Fb=Fb)
        print(f"{kind} Fb={Fb}: SPL@90V "+' '.join(f"{f:.0f}:{a:.1f}" for f,a in zip(F,s)))
        print(f"      xpk@90V mm "+' '.join(f"{f:.0f}:{a*1.414e3:.1f}" for f,a in zip(F,x)))
        print(f"      maxSPL "+' '.join(f"{f:.0f}:{a:.1f}{l}" for f,a,l in zip(F,spl1m(Ul,F),lim)))
        if kind=='vented':
            _,_,vp63=box(np.array([28.]),63,kind,Fb=Fb,Sp=0.078); print(f"      port v @28Hz 63V, 0.078m2: {vp63[0]:.1f} m/s;  at Vlim w/ 0.11 m2: "+' '.join(f"{f:.0f}:{v:.1f}" for f,v in zip(F,box(F,V,kind,Fb=Fb)[2])))
    # sealed Qtc/fc
    Cab=0.35/(rho*c**2); Cas=d['Cms']*d['Sd']**2; a=Cas/Cab; print("sealed alpha",a,"fc",d['Fs']*np.sqrt(1+a))
