import numpy as np
rho,c=1.204,343.2; Z0=rho*c
m=0.3
print("Z0",Z0)
print("== fabric alone over rigid-backed air cavity D, at quarter-wave frequency (cot=0): Z=Rs||jwm (Pieren 2012 form, as written in Tang 2018 eq.5)")
for D in (0.05,0.10):
    f=c/(4*D); w=2*np.pi*f
    for Rs in (200,300,600,900,1200,1800):
        Z=Rs*1j*w*m/(Rs+1j*w*m)
        R=(Z-Z0)/(Z+Z0); a=1-abs(R)**2
        print(f"D={D*1000:.0f}mm f={f:.0f}Hz Rs={Rs}: |Z|/Z0={abs(Z)/Z0:.2f} Re(Z)/Z0={Z.real/Z0:.2f} alpha={a:.3f}")
print("== free-field normal-incidence insertion loss of a limp resistive sheet: IL=20log10|1+Z/(2 Z0)|")
for f in (250,500,1000,2000,4000,8000):
    w=2*np.pi*f
    print(f, " ".join(f"Rs{Rs}:{20*np.log10(abs(1+(Rs*1j*w*m/(Rs+1j*w*m))/(2*Z0))):.1f}dB" for Rs in (200,300,600,900,1200,1800)))
print("fixed (non-moving) sheet limit:", " ".join(f"Rs{Rs}:{20*np.log10(1+Rs/(2*Z0)):.1f}dB" for Rs in (200,300,600,900,1200,1800)))
print("== static rig: tube ID -> flow and dp at Rs=900 (and 600/1200)")
for ID in (0.05,0.075,0.10,0.15):
    A=np.pi*ID**2/4
    for v in (0.0005,0.005,0.01,0.02,0.05):
        q=A*v
        print(f"ID={ID*1000:.0f}mm A={A*1e4:.1f}cm2 v={v*1000:.1f}mm/s q={q*6e4:.2f} L/min dp600={600*v:.2f} dp900={900*v:.2f} dp1200={1200*v:.2f} Pa ; SDP810-125 err at 900: {(0.08+0.03*900*v)/(900*v)*100:.1f}%")
print("== nonlinearity bias within rig range, dp/v = a + b v")
for b in (150,1000,3000):
    print("b",b," ".join(f"v={v*1000:.0f}mm/s:+{b*v/900*100:.1f}%" for v in (0.0005,0.005,0.01,0.02,0.05)))
