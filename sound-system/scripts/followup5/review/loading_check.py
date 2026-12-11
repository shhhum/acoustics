"""Review check 1 (report 37): is "400 Hz is on the edge, raise to 450-500 Hz" (report 36) larger than the model error?
Re-uses horn1d.py and fit_results.json READ-ONLY (loading.py itself is not imported because it rewrites its json).
[C] everything printed here is computed; nothing is measured.   python3 loading_check.py > loading_check_out.txt
"""
import os, sys, json, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); LD = os.path.join(HERE, '..', 'loading'); sys.path.insert(0, LD)
import horn1d as H
fit = json.load(open(os.path.join(LD, 'fit_results.json'))); DRV = fit['driver']; ST = DRV['St']
dig = json.load(open(os.path.join(LD, 'dcx464_me464_digitised.json')))['mf_spl']
F = np.geomspace(100, 6000, 500)
def di_keele(f, nom_h, nom_v, w, h):
    rh = np.maximum(nom_h, 25300.0 / (w * f)); rv = np.maximum(nom_v, 25300.0 / (h * f))
    wide = np.clip((np.minimum(rh, rv) - 180) / (np.sqrt(2) * 180 - 180), 0, 1)
    return H.molloy_di(np.minimum(rh, 180), np.minimum(rv, 180)) - 3 * wide * (np.minimum(rh, rv) >= 180)
def lr4_hp(f, fc): q = (f / fc) ** 4; return q / (1 + q)
def bw2(f, fc, hp=True): q = (f / fc) ** 2; return (q if hp else 1) / np.sqrt(1 + q * q)
REQ = {250: 126.6, 500: 124.3, 1000: 124.7, 2000: 122.7, 4000: 119.9}
def psd(crest):
    P = np.zeros_like(F)
    for b, r in REQ.items():
        m = (F >= b / np.sqrt(2)) & (F < b * np.sqrt(2)); P[m] = (2e-5) ** 2 * 10 ** ((r - crest) / 10) / (F[m] * np.log(2))
    return P
def analyse(x, S, di, rad='free', drv=DRV):
    r = H.run(F, drv, x, S, V=1.0, rad=rad); p1 = 2e-5 * 10 ** (H.spl_1m(r['Pac'], di) / 20); x1 = np.abs(r['v']) / (2 * np.pi * F)
    return dict(r=r, p1=p1, x1=x1, sens=20 * np.log10(p1 * 2.83 / 2e-5))
def club_peak_mm(x1, p1, fc, crest=15.0):
    w = psd(crest) * (lr4_hp(F, fc) * (1 - lr4_hp(F, 4000))) ** 2
    return np.sqrt(np.trapezoid(w * (x1 / p1) ** 2, F)) * 10 ** (crest / 20) * 1e3
def ref_peak_mm(x1, f_hi=3000.0, vref=np.sqrt(110 * 6.4), f_lo=300.0):
    wn = (1 / F) * (bw2(F, f_lo) * bw2(F, f_hi, hp=False)) ** 2
    return 2 * np.sqrt(np.trapezoid(wn * x1 ** 2, F) / np.trapezoid(wn, F)) * vref * 1e3
x464, S464 = np.array(fit['x']), np.array(fit['S'])
a = analyse(x464, S464, di_keele(F, 80, 60, 0.538, 0.470))
FCS = (400, 450, 500, 630)
print('CONTROL: reproduce report 36 (ME464, free mouth): reference 0.576 mm peak; margins +1.6 / +5.3 / +8.6 / +15.5 dB at 400/450/500/630 Hz')
xr = ref_peak_mm(a['x1']); m0 = [20 * np.log10(xr / club_peak_mm(a['x1'], a['p1'], fc)) for fc in FCS]
print(f'   mine: reference {xr:.3f} mm peak; margins ' + ' / '.join(f'{v:+.1f}' for v in m0))
ok = abs(xr - 0.576) < 0.002 and max(abs(np.array(m0) - np.array([1.6, 5.3, 8.6, 15.5]))) < 0.06
print('   CONTROL', 'OK' if ok else 'FAILED')

# ---- (b) the model is 4.5 dB low at 400 Hz against the B&C curve.  The club demand is "equalised flat", so the model
# charges EQ boost that the real horn does not need.  Replace the model's sensitivity by the digitised B&C curve
# (same model excursion-per-volt).  This is a bound, not a better model: we do not know the real excursion per volt.
fd, vd = np.array(dig['f_Hz']), np.array(dig['v'])
sens_ds = np.interp(np.log(F), np.log(fd), vd); inband = (F >= fd.min()) & (F <= fd.max())
p1_ds = np.where(inband, 2e-5 * 10 ** (sens_ds / 20) / 2.83, a['p1'])
print('\nMODEL vs DATASHEET sensitivity (dB, 2.83 V): ' + '; '.join(f'{f} Hz {np.interp(f, F, a["sens"]):.1f} vs {np.interp(f, F, sens_ds):.1f}' for f in (300, 350, 400, 450, 500, 630)))
m_ds = [20 * np.log10(xr / club_peak_mm(a['x1'], p1_ds, fc)) for fc in FCS]
print('(b) margins with the B&C curve as the sensitivity (model excursion per volt kept): ' + ' / '.join(f'{v:+.1f}' for v in m_ds) + ' dB at 400/450/500/630 Hz')

# ---- (c) the reference: AES test conditions are from memory in report 36.  B&C sheet footnote says only "AES Standard",
# high-pass 12 dB/oct or steeper, Zmin 6.3 ohm (combination sheet) / 6.4 (driver page).
print('\n(c) reference excursion (peak, 6 dB crest) under different readings of the rating test, and the 400 / 500 Hz margins that follow:')
rows = []
for lab, fhi, vref in (('300 Hz-3 kHz, V from Zmin 6.4 (report 36)', 3000, np.sqrt(110 * 6.4)), ('300 Hz-5.5 kHz (driver band), Zmin', 5500, np.sqrt(110 * 6.4)),
                       ('300 Hz-20 kHz, Zmin', 20000, np.sqrt(110 * 6.4)), ('300 Hz-3 kHz, V from nominal 8 ohm', 3000, np.sqrt(110 * 8.0))):
    x_ = ref_peak_mm(a['x1'], fhi, vref); mm = [20 * np.log10(x_ / club_peak_mm(a['x1'], a['p1'], fc)) for fc in (400, 500)]
    md = [20 * np.log10(x_ / club_peak_mm(a['x1'], p1_ds, fc)) for fc in (400, 500)]
    rows.append((lab, x_, mm, md)); print(f'   {lab:45s}: ref {x_:.3f} mm | model-sens margins {mm[0]:+.1f} / {mm[1]:+.1f} | datasheet-sens margins {md[0]:+.1f} / {md[1]:+.1f}')
allm400 = [r[2][0] for r in rows] + [r[3][0] for r in rows]; allm500 = [r[2][1] for r in rows] + [r[3][1] for r in rows]
print(f'   => 400 Hz margin spans {min(allm400):+.1f} .. {max(allm400):+.1f} dB; 500 Hz spans {min(allm500):+.1f} .. {max(allm500):+.1f} dB (15 dB crest); add +3 dB for 12 dB crest; Bl uncertainty moves it about +-1 dB more (report 36).')
print(f'   => the STEP 400 -> 500 Hz is {m0[2]-m0[0]:+.1f} dB (model sens) or {m_ds[2]-m_ds[0]:+.1f} dB (datasheet sens): the step is robust, the absolute margin is not.')

# ---- (d) independent order-of-magnitude check without the driver model: a fully loaded throat.
# P_ac = U^2 * rho c / St * r ; on-axis SPL = Lw - 11 + DI ; diaphragm peak x = sqrt(2) U / (Sd w)
print('\n(d) independent hand check: diaphragm excursion needed for the 500 Hz-octave club peak (124.3 dB at 1 m), all of it placed at one frequency')
for f, r, di in ((400, 0.29, 3.0), (500, 0.53, 5.3), (630, 0.41, 7.5)):
    Lw = 124.3 + 10.99 - di; P = 1e-12 * 10 ** (Lw / 10); U = np.sqrt(P / (H.RHO * H.C / ST * r)); x = np.sqrt(2) * U / (DRV['Sd'] * 2 * np.pi * f) * 1e3
    print(f'   {f} Hz: throat r {r}, DI {di} dB -> {P:.1f} W acoustic at the peak, diaphragm {x:.2f} mm peak (Sd 90 cm2 [E])  vs reference 0.58 mm')
print('   (same order as the model: at 400-500 Hz club peaks need a few tenths of a millimetre; the concern in report 36 is physical, its size is uncertain)')

# ---- (e) "depth, not mouth, sets the lowest crossover": does it survive a change of profile family and removal of the DI term?
print('\n(e) lowest crossover with >= 6 dB margin, mouth area x depth; three variants')
GR = [300, 350, 400, 450, 500, 560, 630, 710, 800, 900, 1000, 1120, 1250]
def lowest(an, xref):
    for fc in GR:
        if 20 * np.log10(xref / club_peak_mm(an['x1'], an['p1'], fc)) >= 6: return fc
    return None
areas = [0.073, 0.114, 0.253, 0.392]; lens = [0.26, 0.36, 0.46, 0.60]; res = {}
for lab, kind, T, usedi in (('hypex T=2, Keele DI (report 36)', 'hypex', 2.0, True), ('exponential, Keele DI', 'exponential', 1.0, True), ('hypex T=2, DI fixed 6 dB', 'hypex', 2.0, False)):
    print(f'   {lab}:   depths {lens}'); res[lab] = []
    for Sm in areas:
        row = []
        for L in lens:
            x, S = H.profile(kind, ST, Sm, L, T=T); w = np.sqrt(Sm * 1.2); h = Sm / w
            an = analyse(x, S, di_keele(F, 80, 60, w, h) if usedi else np.full_like(F, 6.0)); row.append(lowest(an, xr))
        res[lab].append(row); print(f'      mouth {Sm:5.3f} m2: {row}')
json.dump(dict(control_margins=m0, margins_datasheet_sens=m_ds, fcs=list(FCS), reference_variants=[dict(label=r[0], ref_mm=r[1], model=r[2], datasheet=r[3]) for r in rows],
               depth_vs_mouth=res, areas=areas, lens=lens), open(os.path.join(HERE, 'loading_check.json'), 'w'), indent=1)
