"""Reviewer's own geometry check of report 51 (physics review, 2026-12-11).  Hand-built from README Addendum 9 and
the dimensions printed in report 51; no code imported from the reviewed folders.  Nothing measured.
Room frame: corner at (0,0), half A's wall-side panel along x (outer face y = 0), mm."""
import math, json
R2 = math.sqrt(2); out = []
def P(s=''):
    print(s); out.append(s)
def area(p): return abs(sum(p[i][0] * p[(i + 1) % len(p)][1] - p[(i + 1) % len(p)][0] * p[i][1] for i in range(len(p)))) / 2
def dist(a, b): return math.hypot(a[0] - b[0], a[1] - b[1])
OUT = [(0, 0), (1228, 0), (1228, 231), (729.5, 729.5)]
P("OUTER half: sides %.1f / %.1f / %.1f / %.1f mm, plan %.4f m2, outer volume %.1f L" % (dist(OUT[0], OUT[1]), dist(OUT[1], OUT[2]), dist(OUT[2], OUT[3]), dist(OUT[3], OUT[0]), area(OUT) / 1e6, area(OUT) * 975 / 1e6))
tw, te, tb, td = 18, 18, 36, 18          # wall-side, end face, baffle, dividing wall
# inner lines: y = tw ; x = 1228 - te ; x + y = 1459 - tb*sqrt2 ; x - y = td*sqrt2
cb = 1459 - tb * R2; cd = td * R2
INN = [(tw + cd, tw), (1228 - te, tw), (1228 - te, cb - (1228 - te)), ((cb + cd) / 2, (cb - cd) / 2)]
H = 975 - 36 - 18
P("INNER outline (x,y): " + ", ".join("(%.1f, %.1f)" % p for p in INN))
P("  inner sides: wall panel %.1f, end face %.1f, baffle %.1f, dividing wall %.1f (report 50: 1167 / 180 / 698 / 952)" % (dist(INN[0], INN[1]), dist(INN[1], INN[2]), dist(INN[2], INN[3]), dist(INN[3], INN[0])))
gross = area(INN) * H / 1e6
P("  inner plan %.4f m2, height %d, gross internal %.1f L (report: 402.6); with a single 18 mm baffle %.1f L" % (area(INN) / 1e6, H, gross, area([(tw + cd, tw), (1210, tw), (1210, 1459 - 18 * R2 - 1210), ((1459 - 18 * R2 + cd) / 2, (1459 - 18 * R2 - cd) / 2)]) * H / 1e6))
avail = gross - 16 - 0.025 * gross
P("  minus driver 16 L and 2.5 %% bracing: %.1f L for air + port (report: 376.5)" % avail)

P("\nPRIMARY P-128S")
w, L = 128, 490
y_part0, y_part1 = tw + w, tw + w + 18            # partition 146..164
x_in = 1228 - L
P("  end face: 18 + %d + 18 + %d = 231 -> closed strip %d (report 67)" % (w, 231 - 36 - w, 231 - 36 - w))
P("  pocket between partition and baffle at the end-face panel: %.1f mm (report 34)" % (cb - 1210 - y_part1))
vol_port = (w + 18) * H * (L - te) / 1e6
P("  port air + partition inside the box: %.1f L (report 63.5); net air %.1f L (report 313)" % (vol_port, avail - vol_port))
extra = (900 * 120 * 18 + 34 * 60 * 921 + 4000 * 18 * 18) / 1e6
P("  not counted by the report: strap + glue block + cleats = %.1f L -> %.1f L unless they are taken from the bracing allowance" % (extra, avail - vol_port - extra))
A = 2 * w * (H - 18) / 2 / 1e6
P("  openings 2 x %d x %.1f, total %.4f m2 (report 0.1156); port air volume %.1f L" % (w, (H - 18) / 2, A, A * L))
# clearances of the inner end
pe = (x_in, y_part1)
P("  partition inner end (%.0f, %.0f): to the dividing wall %.0f mm (report ~390), to the baffle inner face %.0f mm (report 358)" % (pe[0], pe[1], (pe[0] - pe[1] - cd) / R2, (cb - pe[0] - pe[1]) / R2))
P("  straight ahead of the port (along the wall-side panel) the dividing wall is %.0f-%.0f mm from the inner end" % (x_in - (y_part0 + cd), x_in - (tw + cd)))
# driver: centre 352.5 along the face from the dividing wall; axis along the inward normal (-1,-1)/sqrt2
def face_pt(t, d): return (729.5 + (t - d) / R2, 729.5 - (t + d) / R2)
for md in (250, 300):
    worst = min(face_pt(352.5 + md / 2, d)[1] for d in (160, 245)) - y_part1
    xw = face_pt(352.5 + md / 2, 245)[0]
    P("  motor %d mm dia (GUESS), 245 mm deep: nearest point y = %.1f at x = %.0f -> %.1f mm from the partition (report %s); partition spans x %.0f-1228 so it IS beside the motor" % (md, worst + y_part1, xw, worst, '55' if md == 250 else '30', x_in))
c = face_pt(352.5 + 254, 36); P("  driver cut-out edge on the inner baffle face: (%.0f, %.0f) -> %.0f mm above the partition" % (c[0], c[1], c[1] - y_part1))
P("  driver frame 547 on the 705 face, centred: %.1f mm each side" % ((705 - 547) / 2))
P("  shelf 18 at 469.5-487.5 above the outer bottom: openings 18-469.5 and 487.5-939 = %.1f and %.1f high" % (469.5 - 18, 939 - 487.5))
P("  inner end of the port to the driver axis in plan: port end x %.0f; motor centre at (%.0f, %.0f)" % (x_in, face_pt(352.5, 245)[0], face_pt(352.5, 245)[1]))
P("  longest inside dimension along the wall-side panel %.0f mm -> first lengthwise mode about %.0f Hz (report 147)" % (dist(INN[0], INN[1]), 343e3 / 2 / dist(INN[0], INN[1])))

P("\nFALLBACK F8-106S (baffle frame: t along the face from the dividing plane, d behind the outer face)")
S = 1031.66 - 18 * R2; Dd = 705 - 18 * R2
P("  inner lines: t >= 18, d >= 36, t + d <= %.1f, t - d <= %.1f; corners (18,36) (%.1f,36) (%.1f,%.1f) (18,%.1f)  (report 50: (716,36) (843,163) (18,988))" % (S, Dd, Dd + 36, (S + Dd) / 2, (S - Dd) / 2, S - 18))
tc = 421.5
P("  driver centre %.1f: flange %.1f from the outer edge of the baffle (report 10); cut-out edge %.1f from the partition (124-142) (report 25.5); flange edge %.1f from the slot's partition edge" % (tc, 705 - tc - 273.5, tc - 254 - 142, tc - 273.5 - 142))
P("  baffle ligament between the 508 cut-out and the full-height slot: %.1f mm of 36 mm ply, 921 mm tall, carrying bolts on the 527 circle (%.1f mm from the partition)" % (tc - 254 - 124, tc - 263.5 - 142))
P("  cut-out edge to the end-face panel inner line: %.1f mm (report 28)" % ((Dd - (tc + 254 - 36)) / R2))
P("  partition inner end (142, 420): to the wall-side panel %.0f mm (report 314); to the corner panel at d = 698: %.0f (report 278)" % ((S - 142 - 420) / R2, 698 - 420))
P("  corner panel at d = 698: span from t = 18 to t = %.1f -> %.1f long (report 290)" % (S - 698, S - 698 - 18))
tri = 0.5 * (S - 698 - 18) ** 2 * H / 1e6; pan = 18 * (S - 698 - 18 + 9) * H / 1e6
P("  closed corner: air %.1f L + panel %.1f L = %.1f L (report 45)" % (tri, pan, tri + pan))
vp = (106 + 18) * H * (420 - 36) / 1e6
P("  port air + partition inside: %.1f L; net air %.1f L (report 288); openings 2 x 106 x 451.5 = %.4f m2 (report 0.0957)" % (vp, avail - vp - tri - pan, 2 * 106 * 451.5 / 1e6))
P("  width available beside the 547 frame on the 705 face with 10 mm at the outer edge and 18 mm dividing panel: %.0f mm for slot + partition (report: slot 106 + 18)" % (705 - 10 - 547))

P("\nREPORT 50's 11a mouth: drawn at t 600-716 on a face 705 long; the end-face panel's inner line meets the face plane at t = %.1f -> %.1f mm clear from t = 600 (report 51: 80)" % (Dd, Dd - 600))
open('results/02_geometry.txt', 'w').write("\n".join(out) + "\n")
