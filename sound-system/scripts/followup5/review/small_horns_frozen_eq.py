"""Review check 6 (report 37): report 36's "lowest safe crossover by horn size" (ME464 500 Hz, XT1464-size 630 Hz,
ME90-size 710 Hz, 0.60 m deep horn 400 Hz) redone with the equaliser frozen below the crossover (see
eq_below_crossover.py).  Also the electrical cost: peak volts and average watts at the driver for club level.
Same driver fit, same 'size-only' horns (hypex T=2 family) as report 36 - they are NOT models of the real products.
[C]; nothing measured.  python3 small_horns_frozen_eq.py > small_horns_frozen_eq_out.txt (first lines = loading_check's printout)"""
import json, os, numpy as np, loading_check as LC
H = LC.H; F = LC.F; ST = LC.ST
def prog(a, fc, freeze=True, crest=15.0):
    q = (F / fc) ** 4; hp = q / (1 + q); pe = a['p1'].copy()
    if freeze: pe[F < fc] = np.interp(fc, F, a['p1'])
    w = LC.psd(crest) * (hp * (1 - LC.lr4_hp(F, 4000))) ** 2
    x = np.sqrt(np.trapezoid(w * (a['x1'] / pe) ** 2, F)) * 10 ** (crest / 20) * 1e3
    v = np.sqrt(np.trapezoid(w / pe ** 2, F)); pw = np.trapezoid(w / pe ** 2 * (1 / a['r']['Ze']).real, F)
    return x, v * 10 ** (crest / 20), pw
CAND = [('ME464 (538x470 aperture, 0.46 m)', (LC.x464, LC.S464), (80, 60, 0.538, 0.470)),
        ('XT1464-size (0.38x0.30, 0.26 m)', H.profile('hypex', ST, 0.38 * 0.30, 0.26, T=2.0), (60, 50, 0.38, 0.30)),
        ('ME90-size (0.27x0.27, 0.14 m)', H.profile('hypex', ST, 0.27 * 0.27, 0.14, T=2.0), (80, 60, 0.27, 0.27)),
        ('Max box 0.70x0.56, 0.46 m', H.profile('hypex', ST, 0.70 * 0.56, 0.46, T=2.0), (90, 50, 0.70, 0.56)),
        ('Max box 0.70x0.56, 0.60 m', H.profile('hypex', ST, 0.70 * 0.56, 0.60, T=2.0), (90, 50, 0.70, 0.56))]
FCS = [300, 350, 400, 450, 500, 560, 630, 710, 800, 900, 1000]; out = []
print('\nEQ FROZEN BELOW THE CROSSOVER: excursion margin dB (vs 0.576 mm reference) | peak volts at the driver | average watts, by crossover')
for name, (x, S), pat in CAND:
    a = LC.analyse(x, S, LC.di_keele(F, *pat)); row = dict(name=name, by_fc={})
    for fc in (400, 500, 630, 800):
        xp, vp, pw = prog(a, fc); row['by_fc'][fc] = dict(margin=round(float(20 * np.log10(LC.xr / xp)), 1), v_peak=round(float(vp), 1), p_avg=round(float(pw), 2))
    low6 = next((fc for fc in FCS if 20 * np.log10(LC.xr / prog(a, fc)[0]) >= 6), None); low6_old = next((fc for fc in FCS if 20 * np.log10(LC.xr / prog(a, fc, False)[0]) >= 6), None)
    row['lowest_fc_6dB_frozen'] = low6; row['lowest_fc_6dB_report36'] = low6_old; row['sens400'] = round(float(np.interp(400, F, a['sens'])), 1); out.append(row)
    print(f'   {name}: sens at 400 Hz {row["sens400"]} dB | ' + ' ; '.join(f'{fc} Hz: {d["margin"]:+.1f} dB, {d["v_peak"]:.0f} V pk, {d["p_avg"]:.1f} W' for fc, d in row['by_fc'].items())
          + f' | lowest crossover with >= 6 dB: {low6} Hz (report 36 method: {low6_old} Hz)')
print('   reading: with sensible EQ the excursion criterion no longer separates the horn sizes by much; what separates them at a 400-500 Hz crossover')
print('   is sensitivity (drive voltage and heat) and - outside this model - pattern control and distortion.')
json.dump(out, open(os.path.join(LC.HERE, 'small_horns_frozen_eq.json'), 'w'), indent=1)
