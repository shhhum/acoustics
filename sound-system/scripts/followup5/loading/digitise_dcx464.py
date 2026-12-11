"""Digitise the B&C DCX464-8 datasheet curves (blue = MF section, red = HF section).
Source images [DS]: https://bcspeakers.com/uploads/products/graphs/2019_07_16_11_51_37_71_SPL_464_8.PNG
                    https://bcspeakers.com/uploads/products/graphs/2019_07_16_11_51_37_74_IMP_464_8.PNG
(from product page https://www.bcspeakers.com/en/products/coaxial-driver/1-4/8/dcx464 ; copies in ./source/).
The same curves appear on the ME464-464 combination sheet (https://marketing.bcspeakers.com/ME464-464-8.pdf),
so they are taken as 'DCX464 on ME464, 2.83 V, 1 m'  [E: the page does not state the horn explicitly].
Axis calibration read from the gridlines: x 20 Hz @ px 73 .. 20 kHz @ px 1898 (log); SPL 120 dB @ y 21 .. 70 dB @ y 832;
impedance 200 ohm @ y 21 .. 2 ohm @ y 832 (log).  Accuracy about +/-0.3 dB, +/-3 % ohm, +/-1 % Hz.
Run: uv run --with numpy --with pillow python3 digitise_dcx464.py
"""
import os, json, numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
X0, X1, Y0, Y1 = 73, 1898, 21, 832
def curve(path, colour):
    a = np.asarray(Image.open(path).convert('RGB')).astype(int)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    m = (b > 170) & (r < 90) & (g < 90) if colour == 'blue' else (r > 170) & (g < 90) & (b < 90)
    m[:, :X0 + 2] = False; m[:Y0 + 2, :] = False; m[Y1 - 1:, :] = False
    xs, ys = [], []
    for x in range(X0 + 2, X1):
        yy = np.nonzero(m[:, x])[0]
        if len(yy): xs.append(x); ys.append(yy.mean())
    f = 20 * 10 ** ((np.array(xs) - X0) / (X1 - X0) * 3)
    return f, np.array(ys)
out = {}
f, y = curve(os.path.join(HERE, 'source', 'DCX464_SPL_464_8.png'), 'blue'); spl = 120 - (y - Y0) / (Y1 - Y0) * 50
fz, yz = curve(os.path.join(HERE, 'source', 'DCX464_IMP_464_8.png'), 'blue'); z = 200 * 10 ** (-(yz - Y0) / (Y1 - Y0) * 2)
fh, yh = curve(os.path.join(HERE, 'source', 'DCX464_SPL_464_8.png'), 'red'); splh = 120 - (yh - Y0) / (Y1 - Y0) * 50
grid = np.round(10 ** np.arange(np.log10(150), np.log10(8000) + 1e-9, 1 / 24), 1)   # 1/8-oct-ish grid
out['mf_spl'] = dict(unit='dB SPL, 2.83 V, 1 m', f_Hz=grid.tolist(), v=np.round(np.interp(np.log(grid), np.log(f), spl), 2).tolist())
gz = np.round(10 ** np.arange(np.log10(30), np.log10(8000) + 1e-9, 1 / 48), 1)
out['mf_imp'] = dict(unit='ohm (magnitude)', f_Hz=gz.tolist(), v=np.round(np.exp(np.interp(np.log(gz), np.log(fz), np.log(z))), 3).tolist())
gh = np.round(10 ** np.arange(np.log10(1000), np.log10(19000) + 1e-9, 1 / 12), 1)
out['hf_spl'] = dict(unit='dB SPL, 2.83 V, 1 m', f_Hz=gh.tolist(), v=np.round(np.interp(np.log(gh), np.log(fh), splh), 2).tolist())
out['source'] = 'B&C DCX464-8 product page graphs (see docstring)'
json.dump(out, open(os.path.join(HERE, 'dcx464_me464_digitised.json'), 'w'), indent=0)
for ff in (200, 250, 300, 400, 500, 630, 800, 1000, 1600, 2000, 3150, 4000):
    print(f'{ff:6d} Hz  MF SPL {np.interp(np.log(ff), np.log(f), spl):6.1f} dB   |Z| {np.exp(np.interp(np.log(ff), np.log(fz), np.log(z))):6.2f} ohm')
i = np.argmax(z); print(f'impedance peak {z[i]:.1f} ohm at {fz[i]:.0f} Hz;  |Z| at 30 Hz {np.exp(np.interp(np.log(30), np.log(fz), np.log(z))):.2f} ohm')
# local maxima / minima of |Z| between 300 and 1500 Hz (horn mouth-reflection ripple)
s = (fz > 300) & (fz < 1500); fs_, zs = fz[s], z[s]
for k in range(5, len(zs) - 5):
    w = zs[k - 5:k + 6]
    if zs[k] == w.max() and (k == 5 or zs[k] != zs[k-1]): print(f'  |Z| local max {zs[k]:.2f} ohm at {fs_[k]:.0f} Hz')
    if zs[k] == w.min() and (k == 5 or zs[k] != zs[k-1]): print(f'  |Z| local min {zs[k]:.2f} ohm at {fs_[k]:.0f} Hz')
