"""Fit the unknown DCX464 mid-section parameters to the B&C datasheet curves (impedance + 2.83 V response on the
ME464), then report how well the 1-D model matches.  B&C publish no Thiele-Small data for the DCX464, so
Bl, moving mass, suspension, compression ratio and front-chamber volume are FITTED [C from DS curves], with
Re (5.05 ohm, read from the impedance plot), Le (0.21 mH [DS]) and Sd (90 cm2 [E]) fixed.
The datasheet measurement is taken as a free-standing horn (unbaffled mouth, rad='free').
ME464 area profile is read from the B&C drawing (./source/ME464_drawing.png) [DS, my reading +/-10 mm]:
round 36 mm throat -> vertical slot about 40 x 135 mm at 0.17 m -> straight-sided bell to the 538 x 470 mm aperture
at 0.46 m.   Run: python3 fit_validate.py
"""
import os, sys, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import horn1d as H
ds = json.load(open(os.path.join(HERE, 'dcx464_me464_digitised.json')))
dig = json.load(open(os.path.join(HERE, '..', '..', 'followup4', 'aiming', 'me464_directivity_digitised.json')))['contours_deg_off_axis']
ST = H.DRIVER0['St']
ME464 = dict(kind='cd_slot', St=ST, Sm=0.538 * 0.470, L=0.46, mouth_wh=(0.538, 0.470), slot=(0.17, 0.040, 0.135))
def me464_bw(f):
    """-6 dB beamwidths from the digitised -12 dB contours (report 26 convention: bell-shaped lobe, BW6 = sqrt(2) x angle)."""
    out = []
    for pl in ('horizontal', 'vertical'):
        ff = np.array(sorted(float(k) for k in dig[pl])); a = np.array([dig[pl][str(int(k))]['-12']['mean'] for k in ff])
        out.append(np.minimum(180.0, np.sqrt(2) * np.interp(np.log(f), np.log(ff), a)))
    return out
def me464_di(f):
    """On-axis directivity index of the free-standing ME464 [C from digitised DS map]: Molloy's formula from the two
    beamwidths; where the map shows no -12 dB contour at all (400 Hz and below) the horn is treated as omni (0 dB),
    with a linear fade between 'beamwidth 180 deg' (3 dB) and 'no contour' (0 dB)."""
    raw = []
    for pl in ('horizontal', 'vertical'):
        ff = np.array(sorted(float(k) for k in dig[pl])); a = np.array([dig[pl][str(int(k))]['-12']['mean'] for k in ff])
        raw.append(np.sqrt(2) * np.interp(np.log(f), np.log(ff), a))
    bh, bv = np.minimum(raw[0], 180.0), np.minimum(raw[1], 180.0); wide = np.clip((np.minimum(raw[0], raw[1]) - 180) / (np.sqrt(2) * 180 - 180), 0, 1)
    return H.molloy_di(bh, bv) * 1.0 - 3.0 * wide * (np.minimum(raw[0], raw[1]) >= 180)
fz = np.array(ds['mf_imp']['f_Hz']); zz = np.array(ds['mf_imp']['v']); fs = np.array(ds['mf_spl']['f_Hz']); ss = np.array(ds['mf_spl']['v'])
mz = (fz >= 150) & (fz <= 2500); ms = (fs >= 300) & (fs <= 2000)
def variant(slot_area=None, kind='cd_slot', T=1.0, mouth_scale=1.0):
    """ME464-size horn: same throat, aperture and depth; the internal profile is the uncertain part."""
    if kind == 'cd_slot':
        hs = 0.155; return H.profile('cd_slot', ST, ME464['Sm'], 0.46, mouth_wh=(0.538, 0.470), slot=(0.17, slot_area / hs, hs))
    return H.profile(kind, ST, ME464['Sm'] * mouth_scale, 0.46, T=T)
VARIANTS = {'drawing: slot 70 cm2 at 0.17 m, straight bell': dict(slot_area=70e-4), 'drawing, slot 55 cm2': dict(slot_area=55e-4),
            'drawing, slot 90 cm2': dict(slot_area=90e-4), 'plain exponential': dict(kind='exponential'),
            'hypex T=0.6': dict(kind='hypex', T=0.6), 'hypex T=1.5': dict(kind='hypex', T=1.5), 'hypex T=2 (towards conical)': dict(kind='hypex', T=2.0), 'hypex T=3': dict(kind='hypex', T=3.0), 'conical': dict(kind='conical')}
NAMES = ['Bl', 'Mms', 'Cms', 'Rms', 'CR', 'Vf', 'Lint']; LO = np.array([8, 1e-3, 1e-5, 0.5, 4, 1e-6, 0.02]); HI = np.array([22, 15e-3, 3e-4, 20, 16, 4e-5, 0.15])
def drv_of(p):
    d = dict(H.DRIVER0); d.update({n: float(v) for n, v in zip(NAMES, np.exp(p))}); return d
DI = me464_di(fs[ms])
def make(xS):
    prez = H.horn_throat(fz[mz], *xS); pres = H.horn_throat(fs[ms], *xS)
    def model(p):
        d = drv_of(p); rz = H.run(fz[mz], d, pre=prez); rs = H.run(fs[ms], d, pre=pres)
        return 20 * np.log10(np.abs(rz['Ze']) / zz[mz]), H.spl_1m(rs['Pac'], DI) - ss[ms]
    def cost(p):
        q = np.exp(p); pen = 100 * np.sum(np.maximum(0, np.log(LO / q)) ** 2 + np.maximum(0, np.log(q / HI)) ** 2)
        ez, es = model(p); return np.mean(ez ** 2) + np.mean(es ** 2) + pen
    return model, cost
def nelder(fn, p0, it=1200, step=0.2):
    n = len(p0); P = [np.array(p0, float)] + [np.array(p0, float) + step * np.eye(n)[i] for i in range(n)]; F = [fn(p) for p in P]
    for _ in range(it):
        o = np.argsort(F); P = [P[i] for i in o]; F = [F[i] for i in o]; c = np.mean(P[:-1], axis=0)
        r = c + (c - P[-1]); fr = fn(r)
        if fr < F[0]:
            e = c + 2 * (c - P[-1]); fe = fn(e); P[-1], F[-1] = (e, fe) if fe < fr else (r, fr)
        elif fr < F[-2]: P[-1], F[-1] = r, fr
        else:
            k = c + 0.5 * (P[-1] - c); fk = fn(k)
            if fk < F[-1]: P[-1], F[-1] = k, fk
            else:
                P = [P[0]] + [P[0] + 0.5 * (p - P[0]) for p in P[1:]]; F = [F[0]] + [fn(p) for p in P[1:]]
    return P[int(np.argmin(F))], min(F)
def fit(xS, nstart=10, seed=1):
    model, cost = make(xS); rng = np.random.default_rng(seed); best, fb, allp = None, 1e9, []
    for s in range(nstart):
        bl = rng.uniform(10, 20); mm = rng.uniform(3e-3, 9e-3)        # physically motivated starts: fs 245 Hz, Zpeak 47 ohm
        p0 = np.log([bl, mm, 1 / ((2 * np.pi * 245) ** 2 * mm), bl ** 2 / 42, rng.uniform(6, 14), rng.uniform(2e-6, 1.5e-5), rng.uniform(0.04, 0.1)])
        p, fv = nelder(cost, p0); allp.append((fv, np.exp(p)))
        if fv < fb: best, fb = p, fv
    return best, fb, model, allp
if __name__ == '__main__':
    res = {}
    for name, kw in VARIANTS.items():
        xS = variant(**kw); p, fv, model, allp = fit(xS); ez, es = model(p)
        res[name] = (fv, p, xS, model, allp)
        print(f'profile "{name}": cost {fv:6.2f} | |Z| rms {np.sqrt(np.mean(ez**2)):.2f} dB | SPL rms {np.sqrt(np.mean(es**2)):.2f} dB | throat flare cutoff {H.flare_cutoff(*xS):.0f} Hz | '
              + ' '.join(f'{n}={v:.3g}' for n, v in zip(NAMES, np.exp(p))))
    bestname = min(res, key=lambda k: res[k][0]); fv, best, (x, S), model, allp = res[bestname]
    print(f'\nBEST PROFILE: "{bestname}".  Spread of the fitted values over the restarts within 10 % of the best cost (the fit is not unique):')
    good = np.array([q for c_, q in allp if c_ < fv * 1.1])
    for i, n in enumerate(NAMES): print(f'   {n:5s} {good[:, i].min():.3g} .. {good[:, i].max():.3g}')
    d = drv_of(best); ez, es = model(best)
    print('\nFITTED DCX464 mid section [C, fitted to DS curves]:'); [print(f'  {n:5s} = {d[n]:.4g}') for n in NAMES]
    print(f'  fixed: Re {d["Re"]} ohm, Le {d["Le"]*1e3} mH, Sd {d["Sd"]*1e4:.0f} cm2 [E], throat 36 mm')
    print(f'\nVALIDATION (best profile):  |Z| rms error {np.sqrt(np.mean(ez**2)):.2f} dB ({(10**(np.sqrt(np.mean(ez**2))/20)-1)*100:.0f} %), max {np.abs(ez).max():.2f} dB, 150-2500 Hz;'
          f'  SPL rms error {np.sqrt(np.mean(es**2)):.2f} dB, max {np.abs(es).max():.2f} dB, 300-2000 Hz')
    ff = np.array([200., 250, 300, 350, 400, 450, 500, 630, 800, 1000, 1250, 1600, 2000]); r = H.run(ff, d, x, S)
    sp = H.spl_1m(r['Pac'], me464_di(ff)); print('\n  f Hz | SPL model | SPL datasheet | |Z| model | |Z| datasheet | throat r | excursion mm pk @2.83 V')
    rows = []
    for i, f in enumerate(ff):
        sd = np.interp(np.log(f), np.log(fs), ss); zd = np.exp(np.interp(np.log(f), np.log(fz), np.log(zz)))
        print(f'  {f:5.0f} | {sp[i]:6.1f} | {sd:6.1f} | {abs(r["Ze"][i]):6.2f} | {zd:6.2f} | {r["rt"][i]:5.2f} | {r["xpk_mm"][i]:.4f}')
        rows.append(dict(f=f, spl_model=round(float(sp[i]), 2), spl_ds=round(float(sd), 2), z_model=round(float(abs(r['Ze'][i])), 2), z_ds=round(float(zd), 2)))
    # impedance ripple peaks (mouth reflections): model vs datasheet
    fine = np.geomspace(300, 1500, 600); zf = np.abs(H.run(fine, d, x, S)['Ze'])
    pk = [round(float(fine[k])) for k in range(1, len(fine) - 1) if zf[k] > zf[k - 1] and zf[k] > zf[k + 1]]
    print('\n  impedance ripple maxima 300-1500 Hz: model', pk, ' datasheet [447, 666, 954]')
    dense = np.geomspace(150, 3000, 240); rd = H.run(dense, d, x, S)
    json.dump(dict(driver=d, names_fitted=NAMES, best_profile=bestname, best_profile_kwargs=VARIANTS[bestname], x=np.round(x, 4).tolist(), S=np.round(S, 6).tolist(), bl_range=[float(good[:, 0].min()), float(good[:, 0].max())], all_profiles={k: float(v[0]) for k, v in res.items()}, table=rows, ripple_peaks_model=pk,
                   z_rms_err_dB=float(np.sqrt(np.mean(ez**2))), spl_rms_err_dB=float(np.sqrt(np.mean(es**2))),
                   curve=dict(f=np.round(dense, 1).tolist(), spl=np.round(H.spl_1m(rd['Pac'], me464_di(dense)), 2).tolist(),
                              z=np.round(np.abs(rd['Ze']), 3).tolist())), open(os.path.join(HERE, 'fit_results.json'), 'w'), indent=1)
