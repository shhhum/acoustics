# Re-run roomphys part2 flat-max for A2/A4/G4 with Fb34 + 27 Hz HPF (protection the corner-cabinet sims require).
# Imports part2.py's functions (text before its group-delay section) unedited; F band 28-80 and 30-80.
import numpy as np, sys, os
RP = '/private/tmp/claude-501/s/233873943112/scratchpad/geomfix/physicist/orig/roomphys'
sys.path.insert(0, RP); os.chdir(RP)
src = open(RP + '/part2.py').read().split("Fg=np.arange")[0]
exec(src)
for lname, srcs in LAY.items():
    if lname[:2] not in ('A2', 'A4', 'G4'):
        continue
    Hr = R.H(F, srcs, SE)
    for bname, kind, Fb, fc in [('V29/HPF24', 'vented', 29, 24.), ('V34/HPF24', 'vented', 34, 24.), ('V34/HPF27', 'vented', 34, 27.)]:
        U, x, _ = box(F, 90., kind, Fb=Fb); hp = hpf(F, fc)
        p = Hr * (U * hp)[:, None]; Rdb = 10 * np.log10(np.mean(np.abs(p) ** 2, 1) / 2e-5 ** 2)
        out = []
        for lo in (28, 30):
            band = (F >= lo) & (F <= 80)
            T, filt, cur = design(Rdb, F, lo=lo)
            Vl, lim = vlim(F, kind, Fb); heq = eqresp(F, filt)
            kk = 20 * np.log10(Vl / (90 * np.abs(hp * heq))); k = kk[band].min()
            _, x1, _ = box(F, 1.0, kind, Fb=Fb); xop = x1 * 90 * np.abs(hp * heq) * 10 ** (k / 20) * 1.414e3
            ps = Hr * (U * hp * heq * 10 ** (k / 20))[:, None]; Ls = 20 * np.log10(np.abs(ps) / 2e-5)
            p10 = np.percentile(Ls, 10, axis=1)
            out.append(f"{lo}-80: flat {T + k:.1f} ({len(filt)} PEQ) x@op max {xop.max():.1f}mm@{F[xop.argmax()]:.0f}Hz p10@40 {p10[np.argmin(abs(F - 40))]:.1f}")
        print(f"{lname[:3]} {bname}: " + ' | '.join(out))
