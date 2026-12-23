"""Derive limp density from the two-phase momentum equations (no recalled formula) and compare with indep.jca(limp=True).
Rigid-frame drag law: air averaged velocity V=phi*vf. Pressure gradient G=-dp/dx.
fluid:  phi*G = jw[phi*R0*vf] + drag ; frame: (1-phi)*G = jw*r1*vs - drag (frame stress = 0)
drag = b*(vf-vs) with b fixed by the rigid-frame density: phi^2... phi*G = jw*phi^2*req*vf when vs=0.
Added-mass/viscous coupling all sits in b, so b = jw*(phi^2*req - phi*R0). Total volume flux U = phi*vf+(1-phi)*vs; rho_limp = G/(jw U)."""
import numpy as np, indep as I
f = I.F; w = 2*np.pi*f
for rho in (30, 40, 100, 160):
    p = I.params(rho); Z, k = I.jca(f, p); req = Z*k/w; Zl, kl = I.jca(f, p, True); lim = Zl*kl/w
    ph = p["phi"]; b = 1j*w*(ph**2*req - ph*I.RHO); out = []
    for i in range(f.size):
        A = np.array([[1j*w[i]*ph*I.RHO + b[i], -b[i]], [-b[i], 1j*w[i]*rho + b[i]]])
        vf, vs = np.linalg.solve(A, [ph, 1-ph]); out.append(1/(1j*w[i]*(ph*vf+(1-ph)*vs)))
    print(rho, "max rel diff limp density, derived vs Panneton form:", np.max(abs(np.array(out)-lim)/abs(lim)))
