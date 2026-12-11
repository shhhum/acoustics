"""Low-frequency loading of the DCX464 mid section on different horn sizes and profiles.
Uses the driver fitted in fit_validate.py (fit_results.json) and the 1-D model horn1d.py.
Outputs per horn: normalised throat resistance, 2.83 V sensitivity, diaphragm excursion, and the lowest crossover
at which club peaks keep the diaphragm inside the excursion B&C's own power test produces.
Run: python3 loading.py
"""
import os, sys, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import horn1d as H
fit = json.load(open(os.path.join(HERE, 'fit_results.json'))); DRV = fit['driver']; ST = DRV['St']
F = np.geomspace(100, 6000, 500)
def di_keele(f, nom_h, nom_v, w, h):
    """On-axis DI: Keele beamwidths (uncapped) + Molloy; fades from 3 dB (beamwidth 180) to 0 dB (no control), as in fit_validate.me464_di."""
    rh = np.maximum(nom_h, 25300.0 / (w * f)); rv = np.maximum(nom_v, 25300.0 / (h * f))
    wide = np.clip((np.minimum(rh, rv) - 180) / (np.sqrt(2) * 180 - 180), 0, 1)
    return H.molloy_di(np.minimum(rh, 180), np.minimum(rv, 180)) - 3 * wide * (np.minimum(rh, rv) >= 180)
def lr4_hp(f, fc): q = (f / fc) ** 4; return q / (1 + q)
def bw2(f, fc, hp=True): q = (f / fc) ** 2; return (q if hp else 1) / np.sqrt(1 + q * q)
# club requirement, 2-point, peak dB at 1 m on axis per octave [C in report 23]; rms = peak - 15 dB (crest factor of the brief)
REQ = {250: 126.6, 500: 124.3, 1000: 124.7, 2000: 122.7, 4000: 119.9}; CREST = 15.0
PSD = np.zeros_like(F)                                           # Pa^2/Hz (rms), pink inside each octave
for b, r in REQ.items():
    m = (F >= b / np.sqrt(2)) & (F < b * np.sqrt(2)); PSD[m] = (2e-5) ** 2 * 10 ** ((r - CREST) / 10) / (F[m] * np.log(2))
def analyse(x, S, di, rad='free', drv=DRV):
    r = H.run(F, drv, x, S, V=1.0, rad=rad); p1 = 2e-5 * 10 ** (H.spl_1m(r['Pac'], di) / 20); x1 = np.abs(r['v']) / (2 * np.pi * F)
    return dict(r=r, p1=p1, x1=x1, sens=20 * np.log10(p1 * 2.83 / 2e-5))
def program(a, fc):
    w = PSD * (lr4_hp(F, fc) * (1 - lr4_hp(F, 4000))) ** 2
    xr = np.sqrt(np.trapezoid(w * (a['x1'] / a['p1']) ** 2, F)); vr = np.sqrt(np.trapezoid(w / a['p1'] ** 2, F))
    pe = np.trapezoid(w / a['p1'] ** 2 * (1 / a['r']['Ze']).real, F)
    return xr * 10 ** (CREST / 20) * 1e3, vr, pe                # peak excursion mm, rms volts, average electrical watts
def at(a, key, f): return float(np.interp(np.log(f), np.log(F), a[key] if key in a else a['r'][key]))
# ---- reference: B&C's own rating.  110 W 'nominal (AES)' with a 12 dB/oct high-pass at the recommended 0.3 kHz [DS].
# AES2 convention [M]: pink noise over one decade (300 Hz - 3 kHz), 6 dB crest factor, voltage = sqrt(P x Zmin), Zmin 6.4 ohm [DS].
x464, S464 = np.array(fit['x']), np.array(fit['S'])
def me464_like(Sm, L, kind='hypex', T=2.0): return H.profile(kind, ST, Sm, L, T=T)
a464 = analyse(x464, S464, di_keele(F, 80, 60, 0.538, 0.470))
wn = (1 / F) * (bw2(F, 300) * bw2(F, 3000, hp=False)) ** 2; vref = np.sqrt(110 * 6.4)
xref_rms = np.sqrt(np.trapezoid(wn * (a464['x1']) ** 2, F) / np.trapezoid(wn, F)) * vref * 1e3; XREF_PK = 2 * xref_rms
print(f'REFERENCE [C from DS rating]: B&C 110 W AES noise (300 Hz-3 kHz, 12 dB/oct, {vref:.1f} V rms) on the ME464 moves the mid diaphragm '
      f'{xref_rms:.3f} mm rms, {XREF_PK:.3f} mm peak at 6 dB crest.  This peak is used as the allowed excursion.')
print(f'   (same test with a sine at 300 Hz at full voltage would be {at(a464, "x1", 300)*vref*1.414e3:.2f} mm peak - not a rated condition)')
FCS = [300, 350, 400, 450, 500, 560, 630, 710, 800, 900, 1000, 1120, 1250, 1400, 1600]
CAND = [  # name, profile xS, (nomH, nomV, mouthW, mouthH), note
    ('ME464 (B&C, 538x470 aperture, 0.46 m)', (x464, S464), (80, 60, 0.538, 0.470)),
    ('XT1464-size (0.38x0.30, 0.26 m)', me464_like(0.38 * 0.30, 0.26), (60, 50, 0.38, 0.30)),
    ('ME90-size (0.27x0.27, 0.14 m)', me464_like(0.27 * 0.27, 0.14), (80, 60, 0.27, 0.27)),
    ('Max box 0.70x0.56, 0.46 m deep', me464_like(0.70 * 0.56, 0.46), (90, 50, 0.70, 0.56)),
    ('Max box 0.70x0.56, 0.60 m deep', me464_like(0.70 * 0.56, 0.60), (90, 50, 0.70, 0.56)),
    ('Max box 0.70x0.56, 0.60 m, exponential', H.profile('exponential', ST, 0.70 * 0.56, 0.60), (90, 50, 0.70, 0.56)),
    ('Max box 0.70x0.56, 0.60 m, hypex T=0.6', H.profile('hypex', ST, 0.70 * 0.56, 0.60, T=0.6), (90, 50, 0.70, 0.56)),
    ('Max box 0.70x0.56, 0.60 m, conical', H.profile('conical', ST, 0.70 * 0.56, 0.60), (90, 50, 0.70, 0.56)),
    ('Max box 0.70x0.56, 0.60 m, oblate spheroid', H.profile('os', ST, 0.70 * 0.56, 0.60), (90, 50, 0.70, 0.56)),
    ('Round tractrix, 0.60 m deep (mouth shrinks to fit)', H.profile('tractrix', ST, 0.70 * 0.56, 0.60), None),
    ('Round tractrix, 0.46 m deep (mouth shrinks to fit)', H.profile('tractrix', ST, 0.70 * 0.56, 0.46), None)]
def lowest(a, need):
    for fc in FCS:
        xp, vr, pe = program(a, fc)
        if 20 * np.log10(XREF_PK / xp) >= need: return fc
    return None
out = dict(reference=dict(xref_rms_mm=xref_rms, xref_peak_mm=XREF_PK, vref=vref), candidates=[], f_Hz=np.round(F[::5], 1).tolist())
print('\nCANDIDATES (DCX464 mid section; free-standing mouth; 2.83 V; club 2-point peak requirement of report 23)')
for name, (x, S), pat in CAND:
    if pat is None:                                              # round horn: beamwidth ~ piston of the mouth diameter
        dm = 2 * np.sqrt(S[-1] / np.pi); pat = (58.0 * 343 / dm / 1000 * 0 + 30, 30, dm, dm)   # narrows with f; nominal floor 30 deg [E]
    a = analyse(x, S, di_keele(F, *pat)); ab = analyse(x, S, di_keele(F, *pat), rad='baffled')
    row = dict(name=name, mouth_m2=round(float(S[-1]), 4), length_m=round(float(x[-1]), 3), flare_cutoff_throat_Hz=round(H.flare_cutoff(x, S)),
               keele_H_Hz=round(25300 / (pat[0] * pat[2])), keele_V_Hz=round(25300 / (pat[1] * pat[3])))
    for f in (400, 500, 630, 800):
        row[f'r_{f}'] = round(at(a, 'rt', f), 2); row[f'sens_{f}'] = round(at(a, 'sens', f), 1); row[f'x283_{f}_um'] = round(at(a, 'x1', f) * 2.83 * 1.414e6, 1)
    row['sens_1k'] = round(at(a, 'sens', 1000), 1)
    row['prog'] = {}
    for fc in (400, 450, 500, 630, 800, 1000, 1250):
        xp, vr, pe = program(a, fc); xpb = program(ab, fc)[0]
        row['prog'][str(fc)] = dict(x_peak_mm=round(float(xp), 3), exc_margin_dB=round(float(20 * np.log10(XREF_PK / xp)), 1), exc_margin_baffled_dB=round(float(20 * np.log10(XREF_PK / xpb)), 1),
                                    v_rms=round(float(vr), 2), v_peak=round(float(vr * 10 ** (CREST / 20)), 1), p_avg_W=round(float(pe), 2), thermal_margin_dB=round(float(10 * np.log10(110 / pe)), 1))
    row['lowest_fc_margin0'] = lowest(a, 0); row['lowest_fc_margin6'] = lowest(a, 6); row['lowest_fc_margin6_baffled'] = lowest(ab, 6)
    row['sens_curve'] = np.round(a['sens'][::5], 2).tolist(); row['r_curve'] = np.round(a['r']['rt'][::5], 3).tolist()
    row['x_club_curve_um'] = np.round((a['x1'] / a['p1'] * 2e-5 * 10 ** (124.3 / 20) * 1.414e6)[::5], 1).tolist()
    out['candidates'].append(row)
    print(f'\n {name}: mouth {S[-1]:.3f} m2, length {x[-1]:.2f} m, throat flare cutoff {row["flare_cutoff_throat_Hz"]} Hz, Keele H/V {row["keele_H_Hz"]}/{row["keele_V_Hz"]} Hz')
    print('    throat resistance r (1 = ideal) at 400/500/630/800 Hz: ' + ' / '.join(f'{row[f"r_{f}"]:.2f}' for f in (400, 500, 630, 800)))
    print('    sensitivity dB @2.83 V 1 m at 400/500/630/800/1k Hz:   ' + ' / '.join(f'{row[f"sens_{f}"]:.1f}' for f in (400, 500, 630, 800)) + f' / {row["sens_1k"]:.1f}')
    print('    crossover fc:            ' + '  '.join(f'{fc:>6}' for fc in row['prog']))
    print('    club peak excursion mm:  ' + '  '.join(f'{v["x_peak_mm"]:6.3f}' for v in row['prog'].values()))
    print('    excursion margin dB:     ' + '  '.join(f'{v["exc_margin_dB"]:+6.1f}' for v in row['prog'].values()) + '   (vs B&C rated-power test; baffled mouth: ' + ' '.join(f'{v["exc_margin_baffled_dB"]:+.1f}' for v in row['prog'].values()) + ')')
    print('    peak volts / avg watts:  ' + '  '.join(f'{v["v_peak"]:4.0f}/{v["p_avg_W"]:<5.1f}' for v in row['prog'].values()) + '   thermal margin dB: ' + ' '.join(f'{v["thermal_margin_dB"]:+.0f}' for v in row['prog'].values()))
    print(f'    LOWEST CROSSOVER: excursion margin >= 0 dB at {row["lowest_fc_margin0"]} Hz; >= 6 dB (recommended, covers model error) at {row["lowest_fc_margin6"]} Hz (baffled mouth: {row["lowest_fc_margin6_baffled"]} Hz)')
# ---- parameter sweep: mouth area x length, same profile family ----
print('\nSWEEP (hypex T=2 family = the profile that fits the ME464 data; r at 500 Hz / sensitivity at 500 Hz / lowest crossover with 6 dB excursion margin)')
areas = [0.073, 0.114, 0.18, 0.253, 0.392]; lens = [0.14, 0.26, 0.36, 0.46, 0.60]; sw = []
print('   mouth m2 \\ length m: ' + '   '.join(f'{L:>14.2f}' for L in lens))
for Sm in areas:
    line = []
    for L in lens:
        x, S = me464_like(Sm, L); w = np.sqrt(Sm * 1.2); h = Sm / w; a = analyse(x, S, di_keele(F, 80, 60, w, h)); lf = lowest(a, 6)
        sw.append(dict(mouth_m2=Sm, length_m=L, r500=round(at(a, 'rt', 500), 2), r400=round(at(a, 'rt', 400), 2), sens500=round(at(a, 'sens', 500), 1), sens400=round(at(a, 'sens', 400), 1), lowest_fc=lf, flare_Hz=round(H.flare_cutoff(x, S))))
        line.append(f'{sw[-1]["r500"]:.2f}/{sw[-1]["sens500"]:5.1f}/{str(lf):>4}')
    print(f'   {Sm:5.3f}              ' + '   '.join(f'{s:>14}' for s in line))
out['sweep'] = sw
# ---- sensitivity of the verdict to the fitted driver (Bl is the weakly determined value) ----
print('\nSENSITIVITY to the fitted Bl (range found between fits 12-18.5 T m): lowest crossover with 6 dB margin, ME464 / XT1464-size / ME90-size')
for bl in (12.0, 15.0, 18.45):
    d2 = dict(DRV); d2['Bl'] = bl; d2['Rms'] = DRV['Rms'] * (bl / DRV['Bl']) ** 2
    ar = analyse(x464, S464, di_keele(F, 80, 60, 0.538, 0.470), drv=d2); xr = np.sqrt(np.trapezoid(wn * ar['x1'] ** 2, F) / np.trapezoid(wn, F)) * vref * 2e3
    res = []
    for name, (x, S), pat in CAND[:3]:
        a = analyse(x, S, di_keele(F, *pat), drv=d2); lf = next((fc for fc in FCS if 20 * np.log10(xr / program(a, fc)[0]) >= 6), None); res.append(lf)
    print(f'   Bl {bl:5.2f}: reference peak {xr:.3f} mm; lowest crossover {res}')
json.dump(out, open(os.path.join(HERE, 'loading_results.json'), 'w'), indent=1)
