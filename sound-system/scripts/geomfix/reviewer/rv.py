# Independent reviewer driver. Imports the UNCHANGED room.py/box.py (copied to ./orig). Own geometry, own variant
# handling (monkeypatch room.ap_frac + own Y0 with n openings), own scans.
# Frame (forced by room.py, Lx=6.2, Ly=5.8): x = across (6.2 m), y = depth from FRONT wall y=0 (5.8 m), z up.
# Old (wrong) frame in room.py: front wall x=0 (5.8 m face), depth along x.
import numpy as np, sys, json
sys.path.insert(0, '/private/tmp/claude-501/s/233873943112/scratchpad/geomfix/reviewer/orig')
import room as RM
c, rho = RM.c, RM.rho

def make_room(n_open, bscale=1.0):
    """n_open lumped 2.1 m2 openings; apertures folded into wall beta with ap_frac = 2.1*n/68.2 ~ 0.03*n."""
    RM.ap_frac = 0.03 * n_open
    orig = RM.rb_wall
    if bscale != 1.0:
        RM.rb_wall = lambda f, o=orig: bscale * o(f)
    R = RM.Room(2.84)
    rbw_fn = RM.rb_wall
    RM.rb_wall = orig
    apf = RM.ap_frac; RM.ap_frac = 0.09
    def Y0(f, R=R, n=n_open, apf=apf):
        w = 2*np.pi*np.atleast_1d(np.asarray(f, float)); C = R.V/(rho*c**2); k = w/c
        Rr = rho*c*(k*R.a_eq)**2/2/R.Sap; Zap = Rr + 1j*w*rho*R.leff/R.Sap
        rbw = np.array([rbw_fn(x) for x in np.atleast_1d(f)])  # NB rbw_fn reads RM.ap_frac at call time -> fix below
        return 1j*w*C + n/Zap + rbw*(R.Sw*(1-apf*0.75))/(rho*c) + 2*R.Sz*(0.03/8)/(rho*c)
    # rb_wall reads the module global ap_frac at call time; wrap so Y0 uses this room's apf
    def rbw_fixed(f, apf=apf, b=bscale):
        return b*((1-apf*0.75)*RM.rebeta(min(RM.alpha_wall(f), 0.9)) + apf*0.75*RM.beta_ap)
    rbw_fn = rbw_fixed
    R.Y0 = Y0
    # sanity: modal damping consistent with apf
    bw = np.array([rbw_fixed(f) for f in R.ML[:, 0]]); r = lambda k: np.where(k > 0, 2, 1)
    d2 = c/(2*R.V)*(bw*2*R.Sx*r(R.ML[:, 1]) + bw*2*R.Sy*r(R.ML[:, 2]) + (0.03/8)*2*R.Sz*r(R.ML[:, 3]))
    assert np.allclose(d2, R.d), 'damping mismatch'
    return R

# ---- sources (review convention: 0.78 m from front/rear wall, 0.5 m from side wall, z 0.25) ----
def src_new(z=0.25):
    F = [((0.5, 0.78, z), 1), ((5.7, 0.78, z), 1)]
    Rr = [((0.5, 5.8-0.78, z), 1), ((5.7, 5.8-0.78, z), 1)]
    return F, Rr
def src_old(z=0.25):
    F = [((0.78, 0.5, z), 1), ((0.78, 5.3, z), 1)]
    Rr = [((6.2-0.78, 0.5, z), 1), ((6.2-0.78, 5.3, z), 1)]
    return F, Rr
def seats_new(z, n=8):
    return np.array([(x, y, z) for x in np.linspace(1.0, 5.2, n) for y in np.linspace(1.5, 5.0, n)])
def seats_old(z, n=8):  # same brief window, old orientation (depth along x, width 5.8 -> 1.0..4.8)
    return np.array([(y, x, z) for x in np.linspace(1.0, 4.8, n) for y in np.linspace(1.5, 5.0, n)])
ZS = [0.5, 1.05, 1.6]; OF = [-0.35, 0, 0.35]
def openings_new(rear):
    A = {'L x=0': np.array([(0.02, 2.8+o, z) for o in OF for z in ZS]),
         'R x=6.2': np.array([(6.18, 2.8+o, z) for o in OF for z in ZS])}
    if rear: A['rear y=5.8'] = np.array([(3.1+o, 5.78, z) for o in OF for z in ZS])
    return A

FT = np.array([25, 28, 30, 35, 40, 45, 50, 55, 59, 63, 70, 80.])
FO = np.arange(25, 60.01, 0.5)
pm = lambda L, ax=1: 10*np.log10(np.mean(10**(L/10), ax))
def G_of(h, F): return 20*np.log10(np.abs(h)/RM.p_half(F)[:, None])
def dec(L): return pm(L) - np.percentile(L, 10, axis=1)
def J(h):
    L = 20*np.log10(np.abs(h)); return L.std(1).mean() + pm(L).std()
def scan(Hf, Hr, taus=np.arange(0, 0.0301, 0.0005), As=np.arange(0.0, 1.201, 0.05)):
    best = None
    for pol in (1, -1):
        for a in As:
            for t in taus:
                j = J(Hf + (a*pol*np.exp(-2j*np.pi*FO*t))[:, None]*Hr)
                if best is None or j < best[0]: best = (j, pol, round(a, 2), round(t*1e3, 1))
    return best

if __name__ == '__main__':
    out = {}
    # ---------- CONTROL: original layouts.py conventions (src x .5/5.7, z .5; grid x1.8-5.2,y1.0-4.8) ----------
    R0 = RM.Room(2.84)
    g16 = RM.grid(1.6); S2 = np.concatenate([RM.grid(1.6), RM.grid(0.9)])
    C = [((0.5, 0.5, 0.5), 1), ((0.5, 5.3, 0.5), 1)]; RC = [((5.7, 0.5, 0.5), 1), ((5.7, 5.3, 0.5), 1)]
    G = 10*np.log10(np.mean(10**(G_of(R0.H(FT, [(p, 0.5) for p, _ in C], g16), FT)/10), 1))
    print('CONTROL old geometry, a corners z1.6 G:', ' '.join(f'{x:+.1f}' for x in G))
    print('   stored layouts_out.txt              : +11.0 +13.4  +9.8  +3.2  +1.0  +1.0  +3.2  +6.4  +6.6  +5.5  +1.7  +2.8')
    b = scan(R0.H(FO, C, S2), R0.H(FO, RC, S2))
    print(f'CONTROL canceller (rear corners, 1.6+0.9): J {b[0]:.2f} pol {b[1]} a {b[2]} tau {b[3]} ms  (stored: J 3.69 pol -1 a 0.75 tau 18.0)')
    # check my n-open Room with n=3 reproduces room.Room exactly
    R3 = make_room(3); hh = R3.H(FT, C, g16); h0 = R0.H(FT, C, g16)
    print('make_room(3) vs Room max rel diff', np.max(np.abs(hh-h0)/np.abs(h0)))

    cfgs = {'old*': (make_room(3), src_old, seats_old, None),
            'P': (make_room(2), src_new, seats_new, False),
            'R': (make_room(3), src_new, seats_new, True)}
    Z = [0.3, 0.9, 1.6]
    for name, (Rm, sf, ss, rear) in cfgs.items():
        Fs, Rs = sf(); S3 = np.concatenate([ss(z) for z in Z]); S2n = np.concatenate([ss(z) for z in (1.6, 0.9)]); n = 64
        Hf3 = Rm.H(FO, Fs, S3); Hr3 = Rm.H(FO, Rs, S3)
        b3 = scan(Hf3, Hr3); b2 = scan(Rm.H(FO, Fs, S2n), Rm.H(FO, Rs, S2n))
        print(f'\n===== {name}: canceller optimum, wide scan (tau 0-30 ms, a 0-1.2, both pol)')
        print(f'   3 heights: J {b3[0]:.2f} pol {b3[1]} a {b3[2]} tau {b3[3]}  | front only J {J(Hf3):.2f}')
        print(f'   1.6+0.9  : J {b2[0]:.2f} pol {b2[1]} a {b2[2]} tau {b2[3]}')
        a, tau = b3[2], b3[3]*1e-3
        # robustness on J and decile deficits
        J0 = J(Hf3); Jb = b3[0]
        line = []
        for dt in (-3, -2, -1, 1, 2, 3):
            jj = J(Hf3 - (a*np.exp(-2j*np.pi*FO*(tau+dt*1e-3)))[:, None]*Hr3)
            line.append(f'{dt:+d}ms keep {100*(J0-jj)/(J0-Jb):.0f}%')
        print('   delay robustness (fraction of J benefit kept):', '; '.join(line))
        for bs in (0.7, 1.3):
            Rb = make_room(2 if name == 'P' else 3, bs)
            Hfb = Rb.H(FO, Fs, S3); Hrb = Rb.H(FO, Rs, S3)
            jfix = J(Hfb - (a*np.exp(-2j*np.pi*FO*tau))[:, None]*Hrb)
            bb = scan(Hfb, Hrb, taus=np.arange(0.010, 0.0251, 0.0005), As=np.arange(0.3, 1.201, 0.05))
            print(f'   beta x{bs}: front-only J {J(Hfb):.2f}; fixed setting J {jfix:.2f}; re-opt J {bb[0]:.2f} a {bb[2]} tau {bb[3]}')
        # layouts at FT: corners, canceller at (a, tau) found and at 0.75/18
        res = {}
        for lab, srcs in [('corners', Fs),
                          ('canc_opt', Fs + [(p, (lambda F, a=a, t=tau: -a*np.exp(-2j*np.pi*F*t))) for p, _ in Rs]),
                          ('canc_.75_17.5', Fs + [(p, (lambda F: -0.75*np.exp(-2j*np.pi*F*0.0175))) for p, _ in Rs]),
                          ('canc_.75_18', Fs + [(p, (lambda F: -0.75*np.exp(-2j*np.pi*F*0.018))) for p, _ in Rs])]:
            tot = sum(abs(g(np.array([40.]))[0]) if callable(g) else abs(g) for _, g in srcs)
            nsrc = [(p, (lambda F, g=g, t=tot: g(F)/t) if callable(g) else g/tot) for p, g in srcs]
            L = G_of(Rm.H(FT, nsrc, S3), FT); st = L[:, 2*n:3*n]
            res[lab] = dict(G_stand=pm(st), G_pool=pm(L), dec_pool=dec(L), dec_stand=dec(st), sd_pool=L.std(1))
            print(f'  [{lab}] G stand : ' + ' '.join(f'{x:+5.1f}' for x in pm(st)))
            print(f'  [{lab}] G pooled: ' + ' '.join(f'{x:+5.1f}' for x in pm(L)))
            print(f'  [{lab}] dec pooled 28/40/45/50: ' + '/'.join(f'{dec(L)[list(FT).index(f)]:.1f}' for f in (28, 40, 45, 50))
                  + ' | stand ' + '/'.join(f'{dec(st)[list(FT).index(f)]:.1f}' for f in (28, 40, 45, 50))
                  + ' | sd pooled ' + '/'.join(f'{L.std(1)[list(FT).index(f)]:.1f}' for f in (28, 40, 45, 50)))
            if rear is not None:
                hs = Rm.H(np.arange(25, 80.1, 1.), nsrc, S3); ms = np.mean(np.abs(hs)**2)
                tot_leak = 0
                for k, Pp in openings_new(rear).items():
                    hp = Rm.H(np.arange(25, 80.1, 1.), nsrc, Pp); v = np.mean(np.abs(hp)**2); tot_leak += v
                    h28 = Rm.H(FT, nsrc, Pp); rel = 10*np.log10(np.mean(np.abs(h28)**2, 1)/np.mean(np.abs(Rm.H(FT, nsrc, S3))**2, 1))
                    print(f'      opening {k}: band25-80 {10*np.log10(v/ms):+.1f}; @28/40/50 ' + '/'.join(f'{rel[list(FT).index(f)]:+.1f}' for f in (28, 40, 50)))
                print(f'      SUM openings 25-80 re seats: {10*np.log10(tot_leak/ms):+.1f} dB')
        # grid-density sensitivity of decile deficits (16x16)
        S3d = np.concatenate([ss(z, 16) for z in Z])
        for lab, srcs in [('corners', Fs), ('canc_opt', Fs + [(p, (lambda F, a=a, t=tau: -a*np.exp(-2j*np.pi*F*t))) for p, _ in Rs])]:
            L = 20*np.log10(np.abs(Rm.H(FT, srcs, S3d)))
            print(f'  16x16 grid [{lab}] dec pooled 28/40/45/50: ' + '/'.join(f'{dec(L)[list(FT).index(f)]:.1f}' for f in (28, 40, 45, 50)))
        out[name] = {k: {kk: vv.tolist() for kk, vv in v.items()} for k, v in res.items()}
        out[name]['opt'] = dict(a=a, tau_ms=tau*1e3, pol=b3[1])
    # mode list in the corrected frame
    Rp = cfgs['P'][0]; idx = np.argsort(Rp.ML[:, 0])[:10]
    print('\nlowest modes (nx across 6.2, ny depth 5.8, nz):', [(round(Rp.ML[i, 0], 1), tuple(Rp.ML[i, 1:].astype(int)), round(np.pi*Rp.ML[i, 0]/Rp.d[i], 1)) for i in idx])
    C3 = cfgs['R'][0]
    for lab, Rm in (('P', Rp), ('R', C3)):
        Cc = Rm.V/(rho*c**2); n = 2 if lab == 'P' else 3; Map = rho*Rm.leff/Rm.Sap/n
        print(f'  {lab}: Helmholtz f_H {1/(2*np.pi*np.sqrt(Map*Cc)):.2f} Hz')
    json.dump(out, open('/private/tmp/claude-501/s/233873943112/scratchpad/geomfix/reviewer/rv_out.json', 'w'), indent=1)
