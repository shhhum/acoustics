"""Adversarial check of the provenance audit (2026-12-23, Claude Opus 5.6 verifier).

Own implementation: no soundroom / common.py import. Surface-impedance recursion with tan(),
Gauss-Legendre angles in sin^2(theta) (weight-free Paris integral), JCA re-typed, optional limp frame
(rho_limp = (rt*re - r0^2)/(rt + re - 2 r0), rt = bulk density + phi r0).
Control: wall A (fabric Rs300 | 40x200 | 160x25 | ply 9) must give 0.268-0.271 for 50-300 Hz.
"""
import itertools, sys
import numpy as np
r0, c, eta, kap, gam, cp, P0 = 1.204, 343.0, 1.82e-5, .0257, 1.4, 1006.0, 101325.0
NT = 24
x, wx = np.polynomial.legendre.leggauss(NT); smax = np.sin(np.radians(78))**2
S2 = (x+1)/2*smax; WT = wx/2; CT = np.sqrt(1-S2)          # d(sin^2) = sin2θ dθ, normalised
sigma0 = lambda d: 3.18e-9*d**1.53/(8e-6)**2

class E:
    def __init__(s, f, Rs=300., m=.3, ply=9., k=None, limp=False):
        s.f = np.asarray(f); s.w = 2*np.pi*s.f[:, None]; s.kx2 = (s.w/c)**2*S2; s.k = k or {}; s.limp = limp
        h = ply/1000; D = 8e9*h**3*(1+.03j)/12/(1-.09); s.Zp = 1j*(s.w*600*h - D*s.kx2**2/s.w)
        jm = 1j*s.w*m; s.Zf = Rs*jm/(Rs+jm) if Rs else 0; s.Z0 = r0*c/CT; s.c = {}
    def lay(s, d, t):
        if (d, t) not in s.c:
            if d == 0: rho, K = r0+0j, gam*P0*(r0*c*c/(gam*P0))
            else:
                sg = sigma0(d)*s.k.get(d, 1.); ph = 1-d/2600; a = 1.05 if d >= 90 else 1.
                L = np.sqrt(8*a*eta/(sg*ph)); Lp = 2*L
                rho = a*r0/ph*(1+sg*ph/(1j*s.w*r0*a)*np.sqrt(1+4j*a*a*eta*r0*s.w/(sg*L*ph)**2))
                K = gam*P0/ph/(gam-(gam-1)/(1-8j*kap/(Lp**2*cp*r0*s.w)*np.sqrt(1+1j*Lp**2*cp*r0*s.w/(16*kap))))
                if s.limp: rt = d+ph*r0; rho = (rt*rho-r0**2)/(rt+rho-2*r0)
            kz = np.sqrt(s.w**2*rho/K-s.kx2+0j); s.c[d, t] = (s.w*rho/kz, kz*t/1000)
        return s.c[d, t]
    def both(s, st):
        """|R|^2 and tau, Paris averaged; tau from forward pressure/velocity march."""
        p, v = np.ones_like(s.kx2)+0j, 1/s.Z0+0j*s.kx2
        p = p+s.Zp*v
        for d, t in reversed(st):
            Z, q = s.lay(d, t); C, S = np.cos(q), np.sin(q); p, v = p*C+1j*Z*S*v, 1j*S/Z*p+C*v
        p = p+s.Zf*v; inc = (p+s.Z0*v)/2; ref = (p-s.Z0*v)/2
        return (abs(ref/inc)**2)@WT, (abs(1/inc)**2)@WT
    def R(s, st): return s.both(st)[0]
def seq(ds, n, kmax):
    for k in range(1, kmax+1):
        for d in itertools.combinations(ds, k):
            for cut in itertools.combinations(range(1, n), k-1):
                e = (0,)+cut+(n,); yield tuple((d[i], 25*(e[i+1]-e[i])) for i in range(k))
nm = lambda s: "|".join(f"g{t}" if d == 0 else f"{d}x{t}" for d, t in s)
D6 = (30, 40, 60, 80, 100, 160); SV, A, B = ((30,200),(160,25)), ((40,200),(160,25)), ((40,175),(160,50))
A100, NC, SNC = ((40,200),(100,25)), ((40,225),), ((30,225),)
g = np.geomspace(50, 300, 48); G = np.geomspace(20, 10000, 400)
bm = lambda y, lo, hi: float(y[(G >= lo)&(G < hi)].mean())
a = bm(E(G).R(A), 50, 300); print(f"CONTROL wall A {a:.4f}"); assert .268 < a < .271 or sys.exit("control fail")

print("\n1. ladder, band means of reflected (rigid | limp) and TL125-band(88-177) dB")
bands = [(20,50),(50,300),(300,1000),(1000,4000)]
for lab, st, Rs, ply in (("saved",SV,300,9),("front40",A,300,9),("+Rs900",A,900,9),("presented",A,900,6),("presented, 9 ply Rs300 only front",A,300,6),
                         ("presented 100cap",A100,900,6),("presented no cap",NC,900,6),("A-build no cap Rs300 p9",NC,300,9),("30 no cap Rs300 p9",SNC,300,9)):
    o = []
    for l in (False, True):
        R, T = E(G, Rs=Rs, ply=ply, limp=l).both(st); tl = -10*np.log10(T)
        o.append(" ".join(f"{bm(R,*b):.3f}" for b in bands)+f" TL63 {bm(tl,44,88):.1f} TL125 {bm(tl,88,177):.1f}")
    print(f"  {lab:34s} {o[0]}  ||limp {o[1]}")

nog = list(seq(D6, 9, 3)); s2 = list(seq((40,160), 9, 2))
def rank(e, c): return sorted((float(e.R(s).mean()), s) for s in c)
def pos(r, s): return next(i+1 for i, q in enumerate(r) if q[1] == s)
print(f"\n2. rank of saved / A in {len(nog)} stacks, and 40/160 winner, for each fabric Rs, ply, frame")
for l in (False, True):
    for Rs, m, ply in ((0,.3,9),(300,.3,9),(900,.3,9),(900,.9,9),(1500,.3,9),(300,.3,12),(900,.3,6)):
        e = E(g, Rs=Rs, m=m, ply=ply, limp=l); r = rank(e, nog); q = rank(e, s2)
        print(f"  {'limp ' if l else 'rigid'} Rs{Rs:5d} m{m} ply{ply:2d}: best {nm(r[0][1]):22s} {r[0][0]:.4f}  saved #{pos(r,SV)} {r[pos(r,SV)-1][0]:.4f}  A #{pos(r,A)} {r[pos(r,A)-1][0]:.4f} | 40/160 best {nm(q[0][1])} {q[0][0]:.4f}, 2nd {nm(q[1][1])} {q[1][0]:.4f}, nocap {q[pos(q,NC)-1][0]:.4f}")

print("\n3. variable leftover gap (wool <= full, gap = remainder >= 15, any interface incl. behind fabric) - auditor only tried 15 mm")
for ds, k, lab in ((D6, 3, "six densities"), ((40,160), 2, "40/160")):
    for cav, N in ((190,7),(240,9),(225,9)):
        c_ = set()
        for n in range(3, N+1):
            gap = cav-25*n
            for s in seq(ds, n, k):
                if gap == 0: c_.add(s)
                else: c_.update(s[:i]+((0,gap),)+s[i:] for i in range(len(s)+1))
        r = rank(E(g), c_); full = [q for q in r if sum(t for d, t in q[1] if d) == 25*N]; part = [q for q in r if sum(t for d, t in q[1] if d) < 25*N]
        print(f"  {lab} cavity {cav}: {len(r)} stacks; best {nm(r[0][1])} {r[0][0]:.4f}; best full-wool {nm(full[0][1])} {full[0][0]:.4f}; best with less wool {nm(part[0][1])} {part[0][0]:.4f} (#{pos(r,part[0][1])})")

print("\n4. PAIRED sigma Monte Carlo (factor U[.5,1.5], N=1500, own seed)")
rng = np.random.default_rng(77); f2 = np.geomspace(50, 300, 24)
for mode in ("common", "independent"):
    for l in (False, True):
        d = {k: [] for k in ("presented-saved", "A-saved", "A-B", "A-A100", "A-nocap", "saved-nocap30")}
        for _ in range(1500 if not l else 500):
            u = rng.uniform(.5, 1.5); k = {x_: (u if mode == "common" else rng.uniform(.5, 1.5)) for x_ in D6}
            e, p = E(f2, k=k, limp=l), E(f2, 900, .3, 6, k=k, limp=l); m_ = lambda e_, s: float(e_.R(s).mean())
            sv, a_ = m_(e, SV), m_(e, A)
            for key, val in zip(d, (m_(p, A)-sv, a_-sv, a_-m_(e, B), a_-m_(e, A100), a_-m_(e, NC), sv-m_(e, SNC))): d[key].append(val)
        print(f"  {mode} {'limp' if l else 'rigid'}: "+"; ".join(f"{k_} {np.percentile(v_,5):+.3f}/{np.median(v_):+.3f}/{np.percentile(v_,95):+.3f} P(<0)={np.mean(np.array(v_)<0):.2f}" for k_, v_ in d.items()))

print("\n5. lever sizes on wall A, 50-300 | 20-50 | 1-4k (Rs) ")
for Rs in (0, 100, 300, 600, 900, 1500):
    R = E(G, Rs=Rs).R(A); print(f"  Rs {Rs}: {bm(R,50,300):.4f} | {bm(R,20,50):.4f} | {bm(R,1000,4000):.4f}")
print("  Rs 900 with areal mass .9:", [round(bm(E(G,900,.9).R(A),*b),3) for b in bands])
for s in (NC, ((40,200),(60,25)), A100, A, B, ((40,150),(160,75))): print(f"  {nm(s)}: {bm(E(G).R(s),50,300):.4f} | {bm(E(G).R(s),20,50):.4f}")
print("\n6. objective band, both frames (six densities / 40-160), Rs300 ply9 and Rs900 ply6")
for l in (False, True):
    for Rs, ply in ((300,9),(900,6)):
        for lo, hi in ((20,50),(20,300),(30,300),(50,300)):
            e = E(np.geomspace(lo, hi, 40), Rs, .3, ply, limp=l); r, q = rank(e, nog), rank(e, s2); v = lambda s: float(e.R(s).mean())
            print(f"  {'limp ' if l else 'rigid'} Rs{Rs} ply{ply} {lo}-{hi}: best6 {nm(r[0][1])} {r[0][0]:.3f} saved {v(SV):.3f} | best40/160 {nm(q[0][1])} {q[0][0]:.3f} A {v(A):.3f} A100 {v(A100):.3f} nocap {v(NC):.3f}")
