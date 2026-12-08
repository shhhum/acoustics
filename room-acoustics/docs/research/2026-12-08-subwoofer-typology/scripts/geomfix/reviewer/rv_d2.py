import numpy as np, sys
sys.path.insert(0,'/private/tmp/claude-501/s/233873943112/scratchpad/geomfix/reviewer')
from rv import *
Rm=make_room(2); Fs,Rs=src_new(); S=np.concatenate([seats_new(z) for z in (0.3,0.9,1.6)])
Hf=Rm.H(FO,Fs,S); Hr=Rm.H(FO,Rs,S)
for t in (0.0175,0.018): print('J',t,round(J(Hf-(0.75*np.exp(-2j*np.pi*FO*t))[:,None]*Hr),3))
FQ=np.array([28.,40.,45.,50.]); hf=Rm.H(FQ,Fs,S); hr=Rm.H(FQ,Rs,S)
for t in (0.0145,0.0175,0.0205): print(t, np.round(dec(20*np.log10(np.abs(hf-(0.75*np.exp(-2j*np.pi*FQ*t))[:,None]*hr))),1))
print('corners',np.round(dec(20*np.log10(np.abs(hf))),1))
