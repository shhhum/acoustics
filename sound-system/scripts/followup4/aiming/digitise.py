"""Digitise the ME464 directivity maps (B&C datasheet PDF https://marketing.bcspeakers.com/ME464.pdf, page 2,
'Horn mounted on B&C DCX464 compression driver'). Images are 400x209 px JPEG-in-PDF, so accuracy is about
+/-3 deg and +/-3 % in frequency.  Output: contour angles (deg off axis) at -12,-18,-24,-30,-36 dB vs frequency.
Assumption [E]: map is normalised to the on-axis level at each frequency (0 dB on axis). Colour bar ticks: -12..-48
in 6 dB bands; dark red = above -12 dB.
Run: uv run --with numpy --with pillow python3 digitise.py <dir with the two png> <out.json>
"""
import sys, json, numpy as np
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
REF = {'>-12': (146, 1, 2), '-12..-18': (253, 54, 1), '-18..-24': (253, 223, 3), '-24..-30': (133, 254, 135),
       '-30..-36': (3, 224, 252), '-36..-42': (2, 54, 252), '-42..-48': (3, 1, 145), '<-48': (1, 1, 1)}
KEYS = list(REF); RGB = np.array([REF[k] for k in KEYS], float)
X0, XDEC = 101.25, 211.25          # x pixel of 1 kHz, pixels per decade (from tick labels 500..20k)
YTOP, YBOT = 14.5, 192.5           # +180 deg .. -180 deg
FREQS = [400, 500, 630, 800, 1000, 1250, 1600, 2000, 2500, 3150, 4000, 5000, 6300, 8000, 10000, 12500, 16000, 19000]
LEVELS = [-12, -18, -24, -30, -36]
res = {}
for name, fn in (('vertical', 'me464_vertical_map_from_datasheet.png'), ('horizontal', 'me464_horizontal_map_from_datasheet.png')):
    a = np.asarray(Image.open(f'{src}/{fn}').convert('RGB')).astype(float)
    cls = np.argmin(((a[:, :, None, :] - RGB[None, None]) ** 2).sum(-1), axis=2)   # class index per pixel
    ys = np.arange(a.shape[0]); ang = 180 - (ys - YTOP) / (YBOT - YTOP) * 360
    tab = {}
    for f in FREQS:
        x = X0 + XDEC * np.log10(f / 1000); xs = [int(round(x + d)) for d in (-2, -1, 0, 1, 2)]
        xs = [min(max(v, 17), 369) for v in xs]
        row = {}
        for sign in (+1, -1):
            for li, L in enumerate(LEVELS):
                vals = []
                for xi in xs:
                    col = cls[:, xi]
                    order = np.argsort(np.abs(ang)); found = None
                    for i in order:                      # walk outward from the axis on this side
                        if ang[i] * sign <= 0 or ang[i] * sign > 178: continue
                        if col[i] > li:                  # first pixel that is below level L
                            found = abs(ang[i]); break
                    vals.append(found if found is not None else 180.0)
                row.setdefault(L, []).append(float(np.median(vals)))
        tab[f] = {str(L): {'up': round(v[0], 1), 'down': round(v[1], 1), 'mean': round((v[0] + v[1]) / 2, 1)} for L, v in row.items()}
    res[name] = tab
json.dump({'source': 'https://marketing.bcspeakers.com/ME464.pdf', 'note': __doc__, 'contours_deg_off_axis': res}, open(out, 'w'), indent=1)
for name in res:
    print(name, '  f: angle at -12 / -18 / -24 / -30 / -36 dB (mean of two sides) | Gaussian-equivalent -6 dB beamwidth = 2*a12/sqrt2')
    for f in FREQS:
        t = res[name][f]; print(f'{f:6d}', ' '.join(f"{t[str(L)]['mean']:6.1f}" for L in LEVELS), f"| {2 * t['-12']['mean'] / 2 ** .5:5.0f}",
                                f"  up/down -12: {t['-12']['up']:.0f}/{t['-12']['down']:.0f}")
