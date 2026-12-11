"""Club-level headroom of the 12-inch pair, using the study's own rules (report 23, scripts/tops/architect/integrate.py)
so that the recorded +1.4 dB can be reproduced before a horn is put in.
  demand   : 2-point club requirement, peak dB at 1 m free field per octave: 125 Hz 124.8, 250 Hz 126.6, 500 Hz 124.3
  band     : 100-400 Hz
  hs2ff    : assumed baffle-step rule, half-space curve -> free field: -6 dB <=150 Hz, 0 dB >=500 Hz, log in between
  thermal  : voltage rule, Vpk = 2*sqrt(Pe*Znom) = 178.9 V  (4 x rated power on peaks)
  excursion: sine at the octave level at each frequency, LR4 high-pass 100 Hz and low-pass 400 Hz, Xmax 9 mm
'study convention' : the recorded curves were labelled 'per 2.83 V' but correspond to 2.258 V (see control.py); the
                     study then scaled voltage from 2.83 V.  conv='study' repeats that; conv='true' uses real 2.83 V."""
import math, numpy as np
import model as M
OCT = [125, 250, 500]; REQ = {125: 124.8, 250: 126.6, 500: 124.3}
LO, HI = 100.0, 400.0
VPK = 2 * math.sqrt(M.DRV['Pe'] * M.DRV['Znom'])
def hs2ff(f):
    f = np.asarray(f, float)
    return np.where(f <= 150, -6.0, np.where(f >= 500, 0.0, -6.0 * np.log(500 / np.maximum(f, 1)) / np.log(500 / 150)))
def lr4(f, fc, kind):
    s = 1j * np.asarray(f, float) / fc; d = s * s + math.sqrt(2) * s + 1
    return np.abs((s * s / d) ** 2 if kind == 'hp' else (1 / d) ** 2)
def req_oct(f):
    f = np.asarray(f, float); idx = np.argmin(np.abs(np.log(np.array(OCT)[None, :] / f[:, None])), axis=1)
    return np.array([REQ[OCT[i]] for i in idx])
def frac(fo):
    a, b = max(fo / 2 ** .5, LO), min(fo * 2 ** .5, HI); return 0 if b <= a else math.log(b / a) / math.log(2)

def headroom(res_fn, conv='study', curve='spl'):
    """res_fn(f, V) -> model.solve output.  Returns margins in dB (positive = spare)."""
    Vdrive = math.sqrt(M.DRV['Re']) if conv == 'study' else 2.83
    out = {}
    # (a) the architect's 3-point thermal formula
    fe = np.array([min(max(fo, LO * 1.15), HI / 1.15) for fo in OCT]); r = res_fn(fe, Vdrive)
    s = r[curve] + hs2ff(fe); parts = [2.83 * 10 ** ((REQ[fo] + 10 * math.log10(frac(fo)) - s[i]) / 20) for i, fo in enumerate(OCT)]
    vn = math.sqrt(sum(p * p for p in parts))
    out['V_need_3pt'] = vn; out['thermal_3pt'] = 20 * math.log10(VPK / vn); out['V_parts'] = parts
    out['sens_ff_mean'] = float(np.mean(s)); out['maxspl_ff'] = float(np.min(s) + 20 * math.log10(VPK / 2.83))
    # (b) the same rule on 1/12-octave bands (catches horn ripple that three sample points can miss)
    fb = np.geomspace(LO, HI, 25); fc = np.sqrt(fb[1:] * fb[:-1]); r = res_fn(fc, Vdrive); s = r[curve] + hs2ff(fc)
    v2 = 0.0; v2oct = {fo: 0.0 for fo in OCT}
    for i, f in enumerate(fc):
        fo = OCT[int(np.argmin([abs(math.log(o / f)) for o in OCT]))]
        e = (2.83 * 10 ** ((REQ[fo] + 10 * math.log10(1 / 12) - s[i]) / 20)) ** 2; v2 += e; v2oct[fo] += e
    out['V_need_fine'] = math.sqrt(v2); out['thermal_fine'] = 20 * math.log10(VPK / math.sqrt(v2))
    out['V_fine_by_octave'] = {fo: math.sqrt(v) for fo, v in v2oct.items()}
    # (c) excursion
    f = np.geomspace(50, 600, 300); r = res_fn(f, Vdrive); s = r[curve] + hs2ff(f)
    need = req_oct(f) + 20 * np.log10(lr4(f, LO, 'hp') * lr4(f, HI, 'lp')) - s
    x = r['x_pk'] * 10 ** (need / 20) * (2.83 / Vdrive) * (Vdrive / 2.83)      # x scales with volts; need is in dB re the curve
    i = int(np.argmax(x)); out['x_max_mm'] = float(x[i] * 1e3); out['x_max_f'] = float(f[i]); out['x_margin'] = 20 * math.log10(M.DRV['Xmax'] / x[i])
    for ft in (100, 125, 160, 200, 250, 315, 400):
        out[f'x_mm_{ft}'] = float(np.interp(ft, f, x) * 1e3)
    out['x_f'] = f; out['x_curve'] = x
    return out
