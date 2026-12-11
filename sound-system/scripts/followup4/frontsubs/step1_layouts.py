# Step 1: every layout, all boxes in phase at equal level (no DSP), exact geometry. One variable = sub positions.
import numpy as np, json, os
from fs import *
Rm = room('new', 'P'); S8 = S_pool(8)
RES = {}
print(f"exact geometry Lx {Lx} Ly {Ly} openings centred {OPEN_C} m; freqs {FT.tolist()}")
for nm, L in LAYOUTS().items():
    s = L['src']; e8 = evenness(Rm, s, 8); e16 = evenness(Rm, s, 16)
    J = float(Jfun(Rm.H(FO, s, S8))); T = decay(Rm, s); lk = leak(Rm, s)
    hr = headroom(Rm, s) if L['n'] == 4 else headroom(Rm, s)
    RES[nm] = dict(positions=[(round(p[0], 3), round(p[1], 3), round(p[2], 3)) for p, _ in s], footprint_m2=round(L['foot'], 2),
                   dec8=e8['dec'].tolist(), dec16=e16['dec'].tolist(), sd8=e8['sd'].tolist(), sd16=e16['sd'].tolist(),
                   dec_lie=e8['dec_lie'].tolist(), dec_seat=e8['dec_seat'].tolist(), dec_stand=e8['dec_stand'].tolist(),
                   G=e8['G'].tolist(), J=J, decay_s=T, leak_28_40_50=lk.tolist(), **{k: hr[k] for k in ('flatmax', 'headroom', 'limited_at', 'peq', 'p10', 'resid')})
    print(f"\n### {nm}   [{L['n']} boxes, footprint {L['foot']:.2f} m2]")
    print("  deficit 8x8   : " + ' / '.join(f"{x:4.1f}" for x in e8['dec']) + "   16x16: " + ' / '.join(f"{x:4.1f}" for x in e16['dec']))
    print("  seat sd 8x8   : " + ' / '.join(f"{x:4.1f}" for x in e8['sd']) + "   16x16: " + ' / '.join(f"{x:4.1f}" for x in e16['sd']))
    print("  deficit lying : " + ' / '.join(f"{x:4.1f}" for x in e8['dec_lie']) + "   seated: " + ' / '.join(f"{x:4.1f}" for x in e8['dec_seat']) + "   standing: " + ' / '.join(f"{x:4.1f}" for x in e8['dec_stand']))
    print("  room gain G   : " + ' / '.join(f"{x:+5.1f}" for x in e8['G']) + f"   objective J {J:.2f}")
    print(f"  decay 25-50 Hz {T:.2f} s | flat max {hr['flatmax']:.1f} dB -> headroom vs 119: {hr['headroom']:+.1f} dB (limited @ {hr['limited_at']} Hz; PEQ {hr['peq']})")
    print("  worst-tenth level at flat max, 30/35/40/45/50/60/80: " + ' / '.join(f"{hr['p10'][q]:.1f}" for q in (30, 35, 40, 45, 50, 60, 80)))
    print("  openings re seat average @28/40/50: " + ' / '.join(f"{x:+.1f}" for x in lk))
json.dump(RES, open(os.path.join(HERE, 'out', 'step1_layouts.json'), 'w'), indent=1)
