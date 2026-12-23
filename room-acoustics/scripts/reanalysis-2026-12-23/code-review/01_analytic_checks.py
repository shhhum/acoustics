"""Analytic / independent checks missing from sim/tests. Prints PASS/FAIL with the max error."""
from common import *
F = np.geomspace(20, 10000, 90); TH = np.deg2rad([0., 20, 45, 60, 77]); Z0 = AIR.Z0
n_fail = 0
def chk(name, err, tol):
    global n_fail; ok = err <= tol; n_fail += (not ok); print(f"{'PASS' if ok else 'FAIL'} {name}: max err {err:.2e} (tol {tol:g})")

def my_jca(f, rho, d=8e-6):
    """Retyped from Allard & Atalla form (memory), no import from soundroom."""
    eta, r0, g, P0, cp, kap = 1.82e-5, 1.204, 1.4, 101325., 1006., .0257
    s = 3.18e-9*rho**1.53/d**2; ph = 1-rho/2600; a = 1.05 if rho >= 90 else 1.
    L = (8*a*eta/(s*ph))**.5; Lp = 2*L; w = 2*np.pi*f
    r = a*r0/ph + s/(1j*w)*np.sqrt(1+4j*a*a*eta*r0*w/(s*L*ph)**2)
    Pr = eta*cp/kap
    G = np.sqrt(1+1j*Lp**2*Pr*r0*w/(16*eta)); beta = g-(g-1)/(1+8*eta/(1j*Lp**2*Pr*w*r0)*G)
    return r, g*P0/ph/beta

def global_solve(wool, Rs, ms, ply_h, f, th, order=None):
    """Independent solver: unknown up/down wave amplitudes in each layer, one dense linear system per (f, theta).
    No transfer matrices. Returns |R|^2, |t|^2."""
    w = 2*np.pi*f; k0 = w/343.; kx = k0*np.sin(th); Za = 1.204*343/np.cos(th)
    n = len(wool); A = np.zeros((2*n+2, 2*n+2), complex); b = np.zeros(2*n+2, complex)
    # unknowns: R, (a_i, b_i) i=0..n-1, t ; p_i(x) = a e^{-jkz x} + b e^{-jkz(d-x)}
    q = []
    for rho, d in wool:
        r, K = my_jca(np.array([f]), rho); kz = np.sqrt(w*w*r[0]/K[0]-kx*kx)
        if kz.imag > 0: kz = -kz
        q.append((w*r[0]/kz, np.exp(-1j*kz*d)))
    Zf = 1/(1/Rs + 1/(1j*w*ms)) if Rs > 0 else 0
    # front: v: (1-R)/Za = (a-bE)/Z ; p: 1+R - Zf*v = a+bE
    Z, E = q[0]
    A[0,0] = 1/Za; A[0,1] = 1/Z; A[0,2] = -E/Z; b[0] = 1/Za
    A[1,0] = 1+Zf/Za; A[1,1] = -1; A[1,2] = -E; b[1] = -1+Zf/Za
    for i in range(n-1):
        Z, E = q[i]; Y, G = q[i+1]; r = 2+2*i; c = 1+2*i
        A[r, c:c+4] = [E, 1, -1, -G]; A[r+1, c:c+4] = [E/Z, -1/Z, -1/Y, G/Y]
    Z, E = q[-1]; c = 2*n-1; m = 600*ply_h; D = 8e9*ply_h**3*(1+.03j)/12/(1-.09)
    Zp = 1j*(w*m - D*kx**4/w)
    A[-2, c:c+3] = [E/Z, -1/Z, -1/Za]; A[-1, c:c+3] = [E, 1, -(1+Zp/Za)]
    x = np.linalg.solve(A, b); return abs(x[0])**2, abs(x[-1])**2

# 1 rigid backed wool, oblique, closed form
for rho, d in ((40, .2), (160, .025)):
    r, K = my_jca(F, rho); w = 2*np.pi*F
    kz = np.sqrt((w*w*r/K)[:, None]-((w/343)[:, None]*np.sin(TH))**2); kz = np.where(kz.imag > 0, -kz, kz)
    ref = -1j*(w*r)[:, None]/kz/np.tan(kz*d)
    ly, _ = build_layers(WallStack(fabric=Fabric(thickness=0), layers=[RockwoolLayer(density=rho, thickness=d)], plywood=Plywood(thickness=0)))
    Z = tmm.surface_impedance(ly, F, TH); chk(f"rigid-backed {rho}Kx{d*1e3:.0f} closed form, 5 angles", np.max(abs(Z/ref-1)), 1e-9)
# 2 full presented wall & control vs global solver
for nm, st, wool, Rs, h in (("presented 160", stack(160), [(40,.2),(160,.025)], 900, .006),("presented 100", stack(100), [(40,.2),(100,.025)], 900, .006),
                        ("saved 30x200|160x25", stack(160, Fabric(thickness=.001), 9, front=30), [(30,.2),(160,.025)], 300, .009)):
    ly, _ = build_layers(st); R2 = abs(tmm.reflection(tmm.surface_impedance(ly, F, TH, "air"), TH))**2; T2 = abs(tmm.transmission_coefficient(ly, F, TH))**2
    G = np.array([[global_solve(wool, Rs, .3, h, f, t) for t in TH] for f in F])
    chk(f"{nm}: |R|^2 vs independent wave-amplitude solver", np.max(abs(R2-G[...,0])), 1e-9)
    chk(f"{nm}: TL dB vs independent solver", np.max(abs(10*np.log10(T2/G[...,1]))), 1e-6)
    Gr = np.array([[global_solve(wool[::-1], Rs, .3, h, f, t) for t in TH] for f in F])
    print(f"   order check: swapping wool layers in the independent solver changes |R|^2 by up to {np.max(abs(Gr[...,0]-R2)):.3f} -> layers[0] is at the fabric, layers[-1] at the plywood")
# 3 field-averaged limp mass law closed form
m = 3.6; a = np.pi*F*m/Z0; c2 = np.cos(np.deg2rad(78))**2
tau = np.log((1+a*a)/(1+a*a*c2))/(a*a*(1-c2))
chk("field mass law (0-78 deg) closed-form integral, 256 angles, dB", np.max(abs(tmm.field_transmission_loss([tmm.PlateLayer(m)], F, 256)+10*np.log10(tau))), .01)
# 4 coincidence transparency of an undamped plate
D = 8e9*.006**3/12/.91; fc = 343**2/2/np.pi*(3.6/D)**.5; th = np.deg2rad(60)
chk("undamped 6 mm plate: TL=0 at fc/sin^2(60)", float(abs(tmm.transmission_loss([tmm.PlateLayer(3.6, D)], [fc/np.sin(th)**2], [th])[0,0])), 1e-6); print(f"   fc 6 mm = {fc:.0f} Hz")
# 5 energy: dissipation from net power flux layer by layer
ly, _ = build_layers(stack(160)); T = tmm.stack_matrix(ly, F, TH); t = tmm.transmission_coefficient(ly, F, TH); Zt = Z0/np.cos(TH)
v = np.stack([t, t/Zt], -1); P = [np.real(v[...,0]*np.conj(v[...,1]))*Zt]; names = []
for L in ly[::-1]:
    v = np.einsum("...ij,...j->...i", tmm.layer_matrix(L, F, TH), v); P.append(np.real(v[...,0]*np.conj(v[...,1]))*Zt); names.append(L.name)
R2 = abs(tmm.reflection(tmm.surface_impedance(ly, F, TH, "air"), TH))**2
chk("power entering wall = 1-|R|^2", np.max(abs(P[-1]-(1-R2))), 1e-9); chk("no layer generates power", max(0, -min((P[i+1]-P[i]).min() for i in range(len(ly)))), 1e-12)
th, wg = tmm.paris_angles(64); f = np.geomspace(20, 10000, 400); t = tmm.transmission_coefficient(ly, f, th); Zt = Z0/np.cos(th); v = np.stack([t, t/Zt], -1); prev = np.real(v[...,0]*np.conj(v[...,1]))*Zt
for L in ly[::-1]:
    v = np.einsum("...ij,...j->...i", tmm.layer_matrix(L, f, th), v); cur = np.real(v[...,0]*np.conj(v[...,1]))*Zt; e = (cur-prev)@wg; prev = cur
    print(f"   heat in {L.name:20s} 50-300 Hz {band(f,e,50,300):.3f}  1-4 kHz {band(f,e,1000,4000):.3f}")
# 6 lossless stack dissipates nothing
ls = [tmm.FluidLayer(.1, tmm.air_model()), tmm.PlateLayer(3.6, D), tmm.FluidLayer(.05, tmm.air_model()), tmm.PlateLayer(5.)]
chk("lossless: |R|^2+|t|^2=1", np.max(abs(abs(tmm.reflection(tmm.surface_impedance(ls, F, TH, "air"), TH))**2+abs(tmm.transmission_coefficient(ls, F, TH))**2-1)), 1e-9)
# 7 subdivision invariance
s8 = stack(160); s8 = s8.model_copy(update={"layers": [RockwoolLayer(density=40, thickness=.025)]*8+[s8.layers[1]]})
x, y = compute_wall(stack(160), S), compute_wall(s8, S)
chk("200 mm = 8 x 25 mm, reflected", np.max(abs(np.array(x["energy"]["reflected"])-y["energy"]["reflected"])), 1e-10)
# 8 reciprocity in TL, not in reflection
rev = compute_wall(stack(160, reverse=True), S)
chk("TL invariant under full reversal", np.max(abs(tmm.transmission_loss(ly, F, TH)-tmm.transmission_loss(ly[::-1], F, TH))), 1e-6)
print(f"   dense layer at fabric instead: refl 50-300 {band(x['f'],rev['energy']['reflected'],50,300):.3f} vs {band(x['f'],x['energy']['reflected'],50,300):.3f}")
# 9 quasi-static limit: rigid-frame wool is a pure DC resistor
Rt = 900*0 + sum(3.18e-9*r**1.53/64e-12*d for r, d in ((40,.2),(160,.025)))
chk("normal TL at 0.01 Hz = 20log(1+R/2rc), dB (no-fabric)", abs(float(tmm.transmission_loss(build_layers(stack(160, Fabric(thickness=0)))[0], [.01], [0.])[0,0])-20*np.log10(1+Rt/2/Z0)), .01)
print("FAILURES:", n_fail)
