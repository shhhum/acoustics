import numpy as np
from scipy import signal
rho,c=1.2,343.
# HPF group delay
def gd(b,a,f):
    w=2*np.pi*np.array(f,float); 
    ww=np.linspace(w[0]*0.999,w[0]*1.001,3)
    h=signal.freqs(b,a,ww)[1]; ph=np.unwrap(np.angle(h)); return -(ph[2]-ph[0])/(ww[2]-ww[0])*1e3
for (n,fc,f) in [(4,27,30),(4,27,35),(4,27,50),(8,25,30),(2,22,30),(4,25,30),(4,28,30)]:
    b,a=signal.butter(n,2*np.pi*fc,'high',analog=True); print('BW%d HP %dHz gd@%d = %.1f ms'%(n,fc,f,gd(b,a,[f])))
b,a=signal.butter(2,2*np.pi*90,'low',analog=True); b2=np.polymul(b,b);a2=np.polymul(a,a)
print('LR4 90 gd@40',gd(b2,a2,[40]))
# sealed excursion checks
def sealed_x(V,f,Bl,Re,Mms,Fs,Qms,Sd,Vb):
    Kms=(2*np.pi*Fs)**2*Mms; Kb=rho*c*c*Sd**2/Vb; Rms=2*np.pi*Fs*Mms/Qms
    w=2*np.pi*f; Zm=Rms+1j*(w*Mms-(Kms+Kb)/w)
    v=(Bl*V/Re)/(Zm+Bl**2/Re); I=(V-Bl*v)/Re
    return abs(v)/w*np.sqrt(2)*1e3, abs(I)**2*Re
print('SW152-8 150L 30Hz 98V x_pk mm, coilW',sealed_x(98,30,39.0,6.0,0.45,32,6.4,0.168,0.15))
print('DS115-4 200L 30Hz 63V',sealed_x(63,30,28.6,2.1,0.409,32,9.8,0.162,0.2))
print('DS115-4 200L 40Hz 80V',sealed_x(80,40,28.6,2.1,0.409,32,9.8,0.162,0.2))
# vented box: 21SW152-4, 350L Fb29, QL7 ; SPL and excursion
def vented(f,V,Bl,Re,Mms,Fs,Qms,Sd,Vb,Fb,QL=7):
    w=2*np.pi*f; Kms=(2*np.pi*Fs)**2*Mms; Rms=2*np.pi*Fs*Mms/Qms
    Cab=Vb/(rho*c*c); Map=1/((2*np.pi*Fb)**2*Cab); Ral=QL/(2*np.pi*Fb*Cab)  # leak in parallel
    # acoustic domain: source pressure p_s = Bl*V/(Re*Sd), source impedance
    Zas=(Bl**2/(Re*Sd**2))+ (Rms+1j*(w*Mms-Kms/w))/Sd**2
    Zbox=1/(1j*w*Cab+1/(1j*w*Map)+1/Ral)
    ps=Bl*V/(Re*Sd)
    Ud=ps/(Zas+Zbox); pb=Ud*Zbox; Up=pb/(1j*w*Map)
    Uout=Ud-Up  # net radiated volume velocity (cone out minus port inflow sign)
    p=rho*w*abs(Uout)/(2*np.pi*1)  # 1m half space, rms if V rms
    x=abs(Ud)/Sd/w*np.sqrt(2)*1e3
    return 20*np.log10(p/2e-5),x
for f in [25,28,30,35,40,50,60]:
    s,x=vented(f,2.0,32.5,3.3,0.46,32,7.0,0.168,0.35,29)
    # V to reach Xmax 15mm
    Vx=2.0*15/x; Vth=np.sqrt(2000*4)
    Vuse=min(Vx,Vth)
    print('B f=%d 1Wn %.1f dB x@2V %.2f mm  V@Xmax %.0f  SPL@min(Xmax,89V) %.1f  SPL@Xmax %.1f'%(f,s,x,Vx,s+20*np.log10(Vuse/2),s+20*np.log10(Vx/2)))
