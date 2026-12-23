# Lumped vented-box model (computed, not simulator) used to PRE-SIZE slot ports for
# 1x/2x B&C 21SW152-4 so peak port air speed <= 17 m/s at 90 Vrms with 24 Hz BW4 HPF.
# Simulator (00 Simulator) results are authoritative; this only picks the starting area.
import numpy as np
rho,c=1.204,343.0
D=dict(Re=3.3,Le=0.0015,Bl=32.5,Mms=0.46,Cms=5.10436e-5,Rms=13.5616,Sd=0.168)
def hpf(f,fc=24.0):  # BW4 magnitude/phase
    s=1j*f/fc
    return s**4/((s**2+0.7654*s+1)*(s**2+1.8478*s+1))
def run(Vb,fb,Ap,n=1,V=90.0,QL=10):
    f=np.logspace(np.log10(15),np.log10(200),800); w=2*np.pi*f
    Sd=D['Sd']*n; Mms=D['Mms']*n; Cms=D['Cms']/n; Rms=D['Rms']*n; Bl=D['Bl']
    Ze=(D['Re']+1j*w*D['Le'])   # drivers in parallel, each own amp share: model per-driver voltage V
    Cab=Vb/(rho*c**2); Map=1/((2*np.pi*fb)**2*Cab); Ral=QL*2*np.pi*fb*Map
    Zb=1/(1j*w*Cab+1/(1j*w*Map)+1/Ral)
    Vin=V*np.sqrt(2)*hpf(f)           # peak volts per driver
    # per-driver force Bl*I ; n drivers in parallel on same box
    Zm=(Rms+1j*w*Mms+1/(1j*w*Cms))    # n-driver mech
    Zmot=n*Bl**2/Ze                    # n motors
    F=n*Bl*Vin/Ze
    u=F/(Zm+Zmot+Sd**2*Zb)             # cone velocity
    U=u*Sd; pb=U*Zb; Up=pb/(1j*w*Map)
    vport=np.abs(Up)/Ap; x=np.abs(u)/w
    Uout=U-pb*1j*w*Cab-pb/Ral  # net = port flow (U - compression - leak) + ... radiated = U_cone_front - ... ; use cone+port sum:
    Urad=np.abs(U - (U - Up - pb/Ral))  # placeholder not used
    return f,vport,x
for n,cases in [(1,[(250,29),(250,32),(250,34),(300,29),(300,32),(300,34),(350,29),(350,32),(350,34)]),(2,[(700,29),(700,32),(600,32),(600,34)])]:
    for Vb,fb in cases:
        for Ap in np.arange(0.05,0.30,0.005):
            f,v,x=run(Vb/1000,fb,Ap,n)
            if v.max()<=17: break
        i=v.argmax()
        print(f"{n}x {Vb}L fb{fb}: Ap>={Ap:.3f} m2 -> vmax {v.max():.1f} m/s @ {f[i]:.1f} Hz; xpk max(20-80Hz) {1e3*x[(f>20)&(f<80)].max():.1f} mm")
