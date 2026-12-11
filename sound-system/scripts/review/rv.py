import numpy as np
rho,c=1.2,343.0;P0=rho*c*c
def drv(Re,Bl,Mms,Qms,Fs,Vas,Sd):
    Cms=Vas/(P0*Sd*Sd); Rms=2*np.pi*Fs*Mms/Qms
    return dict(Re=Re,Bl=Bl,Mms=Mms,Cms=Cms,Rms=Rms,Sd=Sd)
SW=drv(3.3,32.5,0.46,7.0,32,0.200,0.168)
DS=drv(2.1,28.6,0.409,9.8,32,0.219,0.168)
def sim(d,f,V,kind,Vb=None,fb=None,Vf=None,fbf=None,QL=7):
    w=2*np.pi*f; s=1j*w; Sd=d['Sd']
    a=np.sqrt(Sd/np.pi); Mrad=8*rho*a/(3*np.pi*Sd)*Sd*Sd  # half-space-ish air load, mech
    Zm=d['Rms']+s*(d['Mms']+Mrad)+1/(s*d['Cms'])
    # acoustic load on rear (and front for BP) as mech impedance Sd^2*Za
    def Zsealed(Vx): return 1/(s*Vx/P0)
    def Zvent(Vx,fx):
        Ca=Vx/P0; Ma=1/((2*np.pi*fx)**2*Ca); Ra=QL/(2*np.pi*fx*Ca)  # leak
        Zp=s*Ma; Zc=1/(s*Ca); Zl=Ra
        Y=1/Zp+1/Zc+1/Zl; return 1/Y,Zp
    if kind=='sealed':
        Za=Zsealed(Vb); Ztot=Zm+Sd*Sd*Za
        u=d['Bl']*V/d['Re']/(Ztot+d['Bl']**2/d['Re']); U=u*Sd; Uout=U
    elif kind=='vented':
        Za,Zp=Zvent(Vb,fb); Ztot=Zm+Sd*Sd*Za
        u=d['Bl']*V/d['Re']/(Ztot+d['Bl']**2/d['Re']); U=u*Sd
        pbox=U*Za; Up=pbox/Zp; Uout=U-Up  # cone front U minus port (port flow out = -..)
        vport=None
    elif kind=='bp4':
        Zr=Zsealed(Vb); Zf,Zp=Zvent(Vf,fbf); Ztot=Zm+Sd*Sd*(Zr+Zf)
        u=d['Bl']*V/d['Re']/(Ztot+d['Bl']**2/d['Re']); U=u*Sd
        pf=U*Zf; Uout=pf/Zp
    x=np.abs(u/(1j*w))*1.0  # peak if V peak
    I=(V-d['Bl']*u)/d['Re']
    p=rho*w*np.abs(Uout)/(2*np.pi*1.0)
    return 20*np.log10(p/np.sqrt(2)/2e-5) if True else None, x, np.abs(I), np.angle(Uout)
f=np.array([25,28,30,35,40,50,60,80,100,120.])
# (1) amps-dsp claim: sealed 200L DS115-4, Vrms at Xmax, coil dissipation
print("DS115 sealed 200L: Vrms for 15mm pk, I2Re at that V")
for fr,Vr in [(30,63),(35,71),(40,80)]:
    spl,x,I,_=sim(DS,np.array([fr]),Vr*np.sqrt(2),'sealed',Vb=0.2)
    Irms=I[0]/np.sqrt(2)
    print(fr,Vr,'x_pk mm %.1f'%(x[0]*1e3),'Irms %.1f'%Irms,'I2Re W %.0f'%(Irms**2*DS['Re']),'|Z| %.2f'%(Vr/Irms))
# (2) BP4 feasibility, SW152-4, at 2.0 V rms (1W/4ohm) sensitivity
print("\nVented 350L fb29 vs BP4 variants, SW152-4, 2.0Vrms, SPL 1m")
spl,x,_,_=sim(SW,f,2.0*np.sqrt(2),'vented',Vb=0.35,fb=29)
print('vent350/29',np.round(spl,1))
for Vr,Vf,fbf in [(0.25,0.15,45),(0.20,0.20,50),(0.15,0.25,52),(0.12,0.30,50),(0.10,0.30,55)]:
    spl,x,_,_=sim(SW,f,2.0*np.sqrt(2),'bp4',Vb=Vr,Vf=Vf,fbf=fbf)
    print('bp4 Vr%.2f Vf%.2f fb%d'%(Vr,Vf,fbf),np.round(spl,1))
# (3) xmax-limited SPL comparisons
