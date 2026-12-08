import numpy as np, sys
sys.path.insert(0,'/private/tmp/claude-501/s/233873943112/scratchpad/geomfix/reviewer')
from rv import *
FQ=np.array([40.,45.,50.])
for lab,n in (('3 open',3),('2 open',2)):
    Rm=make_room(n); i=np.argsort(Rm.ML[:,0])[:2]; print(lab,[(round(Rm.ML[j,0],1),round(np.pi*Rm.ML[j,0]/Rm.d[j],2)) for j in i])
Rm=make_room(2); Fs,Rs=src_new(); S=np.concatenate([seats_new(z) for z in (0.3,0.9,1.6)])
srcs=Fs+[(p,(lambda f:-0.75*np.exp(-2j*np.pi*f*0.0175))) for p,_ in Rs]
L=lambda: 20*np.log10(np.abs(Rm.H(FQ,srcs,S)))
print('base dec',np.round(dec(L()),1))
for tgt in [(2,0,0),(0,2,0),(1,1,0),(0,0,1)]:
    i=np.where((Rm.ML[:,1]==tgt[0])&(Rm.ML[:,2]==tgt[1])&(Rm.ML[:,3]==tgt[2]))[0][0]; sv=Rm.d[i]; Rm.d[i]=1e7
    print('kill',tgt,round(Rm.ML[i,0],1),np.round(dec(L()),1)); Rm.d[i]=sv
# canceller benefit on dense grid incl 2h only
S2=np.concatenate([seats_new(z,16) for z in (0.9,1.6)])
for lab,s in (('corners',Fs),('canc',srcs)):
    print('16x16 2h',lab,np.round(dec(20*np.log10(np.abs(Rm.H(FQ,s,S2)))),1))
