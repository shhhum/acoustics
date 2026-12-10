"""Review check 4 (report 37): an option none of the three reports tried - a steeper high-pass on the horn
(48 dB/oct Linkwitz-Riley instead of 24) at the same crossover frequency.  Same demand, same reference, same model as
loading_check.py; reported with the model sensitivity and with the B&C curve.  [C]; nothing measured.
python3 steeper_filter.py > steeper_filter_out.txt   (the first lines of the output are loading_check's own printout)"""
import numpy as np, loading_check as LC
def club(x1, p1, fc, order, crest=15.0):
    q = (LC.F / fc) ** order; hp = q / (1 + q)
    w = LC.psd(crest) * (hp * (1 - LC.lr4_hp(LC.F, 4000))) ** 2
    return np.sqrt(np.trapezoid(w * (x1 / p1) ** 2, LC.F)) * 10 ** (crest / 20) * 1e3
print('\nSTEEPER HIGH-PASS ON THE HORN: excursion margin (dB) at club peaks, ME464')
print('   fc Hz | LR24, model sens | LR48, model sens | LR24, B&C curve | LR48, B&C curve')
for fc in (400, 450, 500):
    r = [20 * np.log10(LC.xr / club(LC.a['x1'], p, fc, o)) for p in (LC.a['p1'], LC.p1_ds) for o in (4, 8)]
    print(f'   {fc:5d} | {r[0]:+5.1f} | {r[1]:+5.1f} | {r[2]:+5.1f} | {r[3]:+5.1f}')
print('   (LR48 needs FIR or eight biquads per side and has more group delay at the crossover; the lobe depth AT the crossover frequency is unchanged, the band it affects is narrower.)')
