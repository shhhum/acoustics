import numpy as np, itertools
c,rho=343.,1.2; Lx,Ly,Lz=6.2,5.8,2.9; V=Lx*Ly*Lz
def beta_w(f): return 0.074 if f<30 else (0.088 if f<50 else 0.136)
bf=0.0037; bap=0.12; Sap=2.1
def modes(fmax=450):
    out=[]
    for nx,ny,nz in itertools.product(range(15),range(15),range(8)):
        fn=c/2*np.sqrt((nx/Lx)**2+(ny/Ly)**2+(nz/Lz)**2)
        if fn<fmax: out.append((nx,ny,nz,fn))
    return out
M=modes()
def delta(n,f):
    nx,ny,nz,_=n; bw=beta_w(f); e=lambda k:2 if k>0 else 1
    Sx=Ly*Lz; Sy=Lx*Lz; Sz=Lx*Ly
    s = e(nx)*(Sx*bw + (Sx-Sap)*bw + Sap*bap) + e(ny)*2*((Sy-Sap)*bw+Sap*bap) + e(nz)*2*Sz*bf
    return c/(2*V)*s
def p(f,src,rcv):
    w=2*np.pi*f; tot=0
    for n in M:
        nx,ny,nz,fn=n
        psi=lambda r: np.cos(nx*np.pi*r[0]/Lx)*np.cos(ny*np.pi*r[1]/Ly)*np.cos(nz*np.pi*r[2]/Lz)
        Lam=np.prod([1 if k==0 else .5 for k in (nx,ny,nz)])
        wn=2*np.pi*fn
        if fn==0: wn=2*np.pi*10.5; d=2*np.pi*10.5/2   # Helmholtz zero mode, Q~1 guess
        else: d=delta(n,f)
        tot+= psi(src)*psi(rcv)/Lam/(wn**2-w**2+2j*d*w)
    return 1j*w*rho*c*c/V*tot  # per unit volume velocity
xs=np.linspace(1.8,5.2,8); ys=np.linspace(1.0,4.8,8)
def G(f,srcs,z=1.6):
    e=[]
    for x in xs:
        for y in ys:
            pp=sum(p(f,s,(x,y,z)) for s in srcs)/len(srcs)
            e.append(abs(pp)**2)
    ref=rho*2*np.pi*f/(2*np.pi*3)
    return 10*np.log10(np.mean(e)/ref**2)
A=[(0.3,2.9,0.3)]
F=[(0.3,1.45,0.3),(0.3,4.35,0.3)]
H=F+[(5.9,1.45,0.3),(5.9,4.35,0.3)]
for f in [25,28,30,32,35,40,45,50,55,59,63,70]:
    print(f, 'A %.1f  F %.1f  H %.1f'%(G(f,A),G(f,F),G(f,H)))
