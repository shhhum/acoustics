"""Review check 5 (report 37): report 36's excursion margins assume the horn is equalised flat at EVERY frequency,
including far below the crossover (the inverse of the horn's own roll-off is applied down to 177 Hz, the bottom of the
250 Hz demand octave).  Its own section 7 says "do not add boost below the crossover".  Here the margin is recomputed
with the equaliser gain frozen below the crossover at its value AT the crossover (what a DSP set-up would do), and the
share of the excursion that comes from below the crossover is shown.  Same demand, reference and driver model.
[C]; nothing measured.   python3 eq_below_crossover.py > eq_below_crossover_out.txt (first lines = loading_check's printout)"""
import json, os, numpy as np, loading_check as LC
F = LC.F
def club(x1, p1, fc, freeze, order=4, crest=15.0, fmax=None):
    q = (F / fc) ** order; hp = q / (1 + q); pe = p1.copy()
    if freeze: pe[F < fc] = np.interp(fc, F, p1)
    w = LC.psd(crest) * (hp * (1 - LC.lr4_hp(F, 4000))) ** 2 * (x1 / pe) ** 2
    if fmax: w = np.where(F <= fmax, w, 0)
    return np.sqrt(np.trapezoid(w, F)) * 10 ** (crest / 20) * 1e3
print('\nSHARE OF THE CLUB-PEAK EXCURSION ENERGY THAT COMES FROM BELOW THE CROSSOVER (report 36 method, flat EQ everywhere, model sensitivity)')
for fc in (400, 450, 500):
    tot = club(LC.a['x1'], LC.a['p1'], fc, False); below = club(LC.a['x1'], LC.a['p1'], fc, False, fmax=fc)
    print(f'   crossover {fc} Hz: {100*(below/tot)**2:.0f} % of the excursion energy is below the crossover; EQ boost applied at 250 / 300 / 350 Hz re the crossover frequency: '
          + ' / '.join(f'{20*np.log10(np.interp(fc, F, LC.a["p1"])/np.interp(x, F, LC.a["p1"])):+.1f}' for x in (250, 300, 350)) + ' dB')
print('\nEXCURSION MARGIN (dB), ME464, 15 dB crest, reference = B&C rating test as read by report 36 (0.576 mm peak)')
print('   fc Hz | report 36 (flat EQ everywhere) | EQ frozen below crossover, model sens | same, B&C curve as sensitivity | same + LR48, B&C curve')
out = []
for fc in (350, 400, 450, 500, 630):
    r = [20 * np.log10(LC.xr / v) for v in (club(LC.a['x1'], LC.a['p1'], fc, False), club(LC.a['x1'], LC.a['p1'], fc, True), club(LC.a['x1'], LC.p1_ds, fc, True), club(LC.a['x1'], LC.p1_ds, fc, True, 8))]
    out.append(dict(fc=fc, report36=round(float(r[0]), 1), frozen_model=round(float(r[1]), 1), frozen_bc_curve=round(float(r[2]), 1), frozen_bc_curve_lr48=round(float(r[3]), 1)))
    print(f'   {fc:5d} | {r[0]:+5.1f} | {r[1]:+5.1f} | {r[2]:+5.1f} | {r[3]:+5.1f}')
lo = 20 * np.log10(LC.ref_peak_mm(LC.a['x1'], 20000.0) / LC.xr); hi = 20 * np.log10(LC.ref_peak_mm(LC.a['x1'], 3000.0, np.sqrt(110 * 8)) / LC.xr)
print(f'   other readings of the rating test shift every figure by {lo:+.1f} .. {hi:+.1f} dB; fitted-Bl uncertainty about +-1 dB (report 36); 12 dB crest adds +3 dB.')
print('   acoustic result of freezing the EQ: below the crossover the horn output falls at its own rate on top of the filter, so the acoustic high-pass is steeper than LR24 there;')
print('   the level AT the crossover frequency and above is unchanged.')
json.dump(out, open(os.path.join(LC.HERE, 'eq_below_crossover.json'), 'w'), indent=1)
