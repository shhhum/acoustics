"""Two follow-on numbers for the report (computed with model.py; nothing measured):
 1. where the RECORDED rectangular design (604x177, 651 mm centre-line, L-shaped, mouth on the floor) would
    really tune, one effect at a time;
 2. realistic physical lengths for TWO identical ports of 0.0535 m2 each (total 0.1069 m2)."""
import json, numpy as np, model as m
QL = json.load(open('results/01_control_fit.json'))['QL']; VB = 0.3; A = 0.106908; r = m.req(A)
fa = lambda L, ki, ko, kind='distributed', n=1, AA=A: m.fb_actual(VB, [m.port(AA, L, ki * m.req(AA), ko * m.req(AA), kind=kind, n=n)], QL=QL, fb_for_QL=34.0)
print("1. recorded rectangular port, one change at a time (tuning in Hz):")
print(f"   as designed (lumped, k_in 0.85, k_out 0.60, L 651)                    {fa(0.6512,0.85,0.60,'lumped'):.1f}")
print(f"   + port air treated as a duct (distributed)                            {fa(0.6512,0.85,0.60):.1f}")
print(f"   + mouth on the floor (k_out 1.165 computed)                           {fa(0.6512,0.85,1.165):.1f}")
print(f"   + sharp 90 deg bend acts 0.44 x 177 = 78 mm shorter than centre-line  {fa(0.6512-0.078,0.85,1.165):.1f}")
print(f"   + second box's mouth alongside (k_out 1.49)                           {fa(0.6512-0.078,0.85,1.49):.1f}")
print("2. two identical ports, 0.053454 m2 each: physical length of EACH for a true 34 Hz")
def Lfor(ki, ko, n, AA):
    lo, hi = 0.05, 2.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if fa(mid, ki, ko, n=n, AA=AA) > 34.0: lo = mid
        else: hi = mid
    return mid
for lab, ki, ko in (('study convention (k 1.45), lumped -> 730; distributed', 0.85, 0.6), ('realistic A: mouths on the floor, far apart (k_in 0.85, k_out 1.15)', 0.85, 1.15),
                    ('realistic B: mouths on the floor close together / beside wall (k_in 1.0, k_out 1.55)', 1.0, 1.55), ('realistic C: inner port of four in a stack pair (k_in 1.0, k_out 1.9)', 1.0, 1.9)):
    print(f"   {lab:90s} {Lfor(ki, ko, 2, A/2)*1e3:.0f} mm   (one port of 0.1069 m2: {Lfor(ki, ko, 1, A)*1e3:.0f} mm)")
