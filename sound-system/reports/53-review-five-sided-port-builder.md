# 53 — Builder's review of report 51 (five-sided corner sub: the two-port design)

Date: 2026-12-11. Author: Claude (adversarial practical reviewer, "cabinet builder", follow-up 8).
Reviews report 51 (primary P-128S, fallback F8-106S) against reports 49 and 50.
Script and raw output: `scripts/followup8/review/builder_fit.py` → `results/builder_fit.txt` (written from the
owner's outline and the manufacturer's page; it does not import the designers' geometry modules).
**Nothing here is measured.** Stiffness figures are hand formulas (birch ply E 9 GPa assumed). I did not
re-run the acoustic model: tuning, air speed and response in report 51 are outside this review.

Words used: *wall-side panel* = the 1.228 m panel against the room wall; *dividing wall* = the diagonal panel
the two mirror halves share; *end face* = the short 231 mm face; *partition* = the panel that separates the
port from the box; *shelf* = the mid-height board that splits the port in two; *T-nut* = a threaded steel
insert hammered into the back of the baffle for the driver bolts.

## What I would tell the owner to build

Build the primary design (two stacked 128 × 451.5 mm ports on the end face) — it leaves the front baffle
uncut, the driver comes out of the front, and every dimension in report 51 fits — but glue the top on from the
start, replace the loose strips with one sliding extension board, and add the braces, the acute-corner fillet
and the wall stand-off listed below. Do not cut the partition line until the real driver is on the bench and
its motor diameter is measured, because that one number (not published by the maker) decides the channel width.

## Numbered corrections (most important first)

1. **Motor clearance if the motor is 300 mm: 37 mm, not 30 mm.** CORRECTED. Each 50 mm of motor diameter
   costs 17.7 mm (25 mm ÷ √2), so 250 mm → 54.6 mm (report: 55, CONFIRMED), 300 mm → **36.9 mm**. With the
   driver moved 55 mm towards the dividing wall it is 75.8 mm. Report 50's "49 instead of 67" follows the same
   rule, so report 51's 30 is the odd one out.
2. **The 18 mm strap sits in that clearance.** CORRECTED (omission). The strap is "on the box side" of the
   partition, right beside the motor: clearance with the strap is **36.6 mm** (250 mm motor) or **18.9 mm**
   (300 mm motor). Not stated in report 51.
3. **One 120 mm strap does not cover the 650 mm setting.** CORRECTED. With 50 + 100 + 100 strips the joints
   are 150 mm apart; lapping 35 mm each side needs a strap **220 mm** wide. The 120 mm strap works only up to
   550 mm (50 + 100).
4. **A 921 mm strip cannot be stood up inside a 921 mm box with foam under both edges.** CORRECTED. Trial
   strips must be about **915 mm** high (a 100 mm wide strip turned in its own plane needs ≤ 915.6 mm; tilted
   in its thickness direction ≤ 920.8 mm), with the foam taking up the gap.
5. **A housed partition is 933 mm high, not 921 mm.** CORRECTED. The parts list gives 921 × 400 but build step
   2 routs 6 mm housings top and bottom: cut it **933 mm** if housed, 921 mm only if it sits on cleats. A
   housed piece cannot be added after the top is glued, so the final glued extension of box 1 must go on
   cleats; those cleats (top and bottom, box side, x = 528–828 mm) have to be fixed before the top goes on.
6. **Build steps 1 and 7 contradict each other.** CORRECTED. Step 1 leaves the top off or on a foam gasket
   until the port is trimmed; step 7 trims through the driver hole. Trimming through the hole works, so the
   loose top is not needed — and a 0.5 m² top on a foam gasket will not hold the 3.9 kPa of the full-power
   port-noise test. **Glue the top before testing.**
7. **Reach through the driver hole: fine to 600 mm of port, not to 700 mm.** CORRECTED. From the centre of
   the hole the strip joint is 350 mm away in plan and 561 mm to its top and bottom screws; the inner end at
   490 mm is 397 / 592 mm; at 700 mm it is 551 / **704 mm** — past a comfortable arm. "An arm's length" is
   CONFIRMED for 400–600 mm only.
8. **The glue block is not a 34 × 60 rectangle and it is not filler.** CORRECTED. The pocket is a 45° wedge:
   16.1 mm wide at the outer plane, 34.1 mm at the end-face inner plane (report: 34, CONFIRMED), widening
   inwards. The block must be ripped at 45°. It is also structural: with the end-face panel gone, this block
   and the partition are the only things holding the baffle's outer edge. Hand estimate of that edge's
   movement at full power: 0.45 mm on the partition edge alone, **0.05 mm** with a full-height block glued to
   both partition and baffle, 0.8 mm with the block but no shelf. Simplest build: run the baffle through to
   the end plane with a 45° bevel (51 mm of its end grain shows) and glue one 45° block behind it; the
   separate 67 mm "closing strip" disappears.
9. **The top box as described pushes into the wall.** CORRECTED (omission; affects the primary mouth). 35 mm
   proud at the back (my figure 35.3, CONFIRMED) means each rear corner of the top is **25 mm beyond the wall
   plane**. Either the top is chamfered, or the base stands 25 mm off both walls. Report 51 puts the mouth
   18 mm from the wall and does not mention this. If the base stands off, the mouth is 43 mm from the wall
   with an open 25 mm gap behind the box; the "hard cheek" should then be the version bolted to the box, in
   line with the wall-side panel. Decide this before trimming, because it changes the outside end of the port.
10. **Fallback: the baffle is cut loose from the dividing wall.** CORRECTED (omission). Beside the two mouths
    the baffle keeps only a 36 mm rail at the top, the 18 mm shelf nose and nothing at the bottom (the bottom
    panel's edge). Ply between mouth and driver hole is **43.5 mm**, of which 18 mm is glued to the partition
    edge and 25.5 mm (report, CONFIRMED) is free. A bolt at 9 o'clock would sit 16 mm from the partition face —
    its T-nut does not fit cleanly. Turn the 8-bolt pattern 22.5° so the bolts straddle (36 mm from the
    partition). On the other side the outer bolts are 20 mm from the mitred baffle corner (40 mm if
    straddling) and the flange 10 mm from the edge (CONFIRMED). Buildable, but it is the weakest baffle of the
    two designs.
11. **Fallback corner panel closes 39 L of air plus 5 L of wood = 44 L** (report: 45 L; CONFIRMED within
    rounding). It makes a sealed void that can never be inspected — glue it airtight or fill it.
12. **The acute corner cannot be reached once the box is closed.** CORRECTED (omission). It is 1043 mm from
    the driver hole. Glue and seal that joint with the top off and glue in a full-height 45° fillet
    (60 mm legs, 1.2 L); it will never be serviceable later.

## Claim-by-claim

| Claim in report 51 | Verdict | My figure / note |
|---|---|---|
| Driver: outside diameter 547, bolt circle 527, cut-out 508, depth 261, flange + gasket 16, 16 L, 18.5 kg | CONFIRMED | Maker's product page re-fetched 2026-12-11. Retailer listings add: **8 mounting holes** |
| Motor diameter 250 mm | UNSUPPORTED | Not on the maker's page, the print sheet or any listing I found. Measure it |
| End face 18 + 128 + 18 + 67 = 231 | CONFIRMED | |
| Gross internal 402.6 L; inner end face 180 mm | CONFIRMED | 402.6 L; 180.1 mm |
| Driver centred at 352.5: flange 79 mm from each baffle edge | CONFIRMED | Baffle uncut by the port in the primary |
| Inner port end about 390 mm from the dividing wall, 358 mm from the baffle | CONFIRMED | 388–401; 358 |
| Clearance 55 mm (250 motor) | CONFIRMED | 54.6 |
| Clearance 30 mm (300 motor) | CORRECTED | 36.9 |
| Driver removable from the front | CONFIRMED | 245 mm behind the outer face, nothing in the way, both designs |
| Port can be built before the box is closed | CONFIRMED | And must be: wall-side panel + partition + shelf as one bench sub-assembly |
| Strips changed through the driver hole | CONFIRMED with corrections 3, 4, 7 | Driver (18.5 kg, 8 bolts) comes out for every change |
| Partition without shelf 35–79 Hz; with shelf 146–330 Hz | CONFIRMED | Same hand formula gives 35 / 146 Hz. The shelf is needed |
| Outside size unchanged, passes a 0.97 m door on 0.73 m | CONFIRMED | Narrowest width 729.5 mm, 240 mm spare, upright only (975 + feet > 970). Recessed handles only |
| Fallback: cut-out 25.5 from partition, frame 28 from end-face panel, flange 10 from edge | CONFIRMED | 25.5 / 28.3 / 10.0 |
| Fallback: inner end 314 mm to wall-side panel, 278 mm to corner panel; corner panel 290 wide | CONFIRMED | 314 / 278 / 290 |
| Bracing allowance 10.1 L covers the braces | CONFIRMED | Braces below total about 4–5 L |
| Tuning, air speed, response, end corrections | NOT REVIEWED | Outside a builder's check |

## The questions asked

**Can a hand and a driver reach every screw and glue joint?** With the top off, yes, everything. After
closing: the box side of the partition and the port-to-top joint are reachable through the driver hole; the
inside of each port is reachable from its mouth (128 mm wide, a forearm fits, 400–490 mm deep). Not reachable
after closing: the acute corner (correction 12) and, in the fallback, the void behind the corner panel.
Use glued-in threaded inserts or T-nuts with a dab of epoxy for the driver: it will come out several times.

**Is the baffle strong enough?** Primary: yes — the port takes nothing from it; 36 mm ply with 98.5 mm of
wood either side of the hole. Its outer edge needs the glued block (correction 8). Fallback: marginal but
buildable (correction 10).

**Where the braces go** (report 51 gives none beyond the shelf). Hand-formula first resonances of the bare
18 mm panels: dividing wall 68 Hz, bottom 94 Hz, wall-side panel beyond the port 96 Hz (up to about twice
that if rigidly glued) — all inside or near the 28–120 Hz band.

1. One horizontal window brace at shelf height (z 469.5–487.5 mm), behind the motor (more than 280 mm
   behind the front face), joining dividing wall, wall-side panel and the inner end of the partition; half of
   it cut away. About 1.1 L. Raises the dividing wall to about 178 Hz and the wall-side panel to about 207 Hz.
   Keep its openings large near the port's inner end.
2. One 44 × 44 mm post, bottom to top, through that brace near the middle of the floor. 1.8 L. Supports the
   18 mm bottom and the top under the top box.
3. The acute-corner fillet (correction 12).
4. Bolt the two halves together through the dividing walls (four M8, reached through the driver holes) with
   a gasket between: in use the pressures on the two dividing walls cancel only if they touch.

**Handles.** About 92 kg per half (shell 61, partition and shelf 6, braces 3, driver 18.5, hardware 3) —
a two-person lift or a dolly. Recessed handles only. None in the wall-side panel beyond 528 mm from the room
corner: a 65–90 mm handle cup there would stand in the 128 mm port. Put two on the dividing wall and one on
the wall-side panel near the acute end. People will lift the mouth end by the shelf, so house and glue the
shelf (do not rely on cleats).

**Feet.** Four M10 cone feet in fixed cups (as Addendum item 8), with 100 × 100 mm doublers inside: near the
acute corner (190, 70), under the partition line at the mouth (1175, 155), under the baffle at the end face
(1150, 265) and under the baffle at the dividing wall (745, 660) (mm from the room corner). The estimated
centre of mass is 155–380 mm inside every edge of that foot pattern. No foot insert under the port floor
(x 738–1228, y 18–146).

**Connector plate.** Not on the end face: the only closed strip is 34 mm wide behind and 17 mm from the mouth,
and a cable would hang in the air stream. Not on the two panels against walls or the dividing wall. Put one
NL4 socket low in the outer corner of the baffle (about 610 mm along the face, 100 mm up; 184 mm clear of the
driver flange), in an airtight dish.

**Does the top box load a panel the port has weakened?** No. CONFIRMED by my own check. Its side walls stand
on a line 350 mm from the dividing wall — 2.5 mm from the driver axis — carried by the baffle at the front
and the wall-side panel at the back, a 620 mm span of 36 mm top. That line crosses the port zone 513–641 mm
from the room corner, beyond the port's inner end (738 mm) at the nominal length. A quarter of the 82 kg top
on that line sags a bare 150 mm strip by about 0.12 mm; the post in brace 2 removes even that. The port cuts
neither the top nor the wall-side panel. The real interface problem is the wall (correction 9).

**Is the adjustable tuning practical?** Yes, for the first box, with changes. Replace the three strips and
strap with **one sliding board** (about 915 × 300 mm, 18 mm) lapped on the box side of the fixed partition
and held by six screws: 400–600 mm in any step, no butt joints, no strap problem. It costs the same 18 mm of
motor clearance as the strap (correction 2). Each change means taking the driver out. 50 mm is about 0.75 Hz
by report 51's own slope, so expect one or two changes, not fine trimming. Boxes 2–4 get a one-piece housed
partition at the settled length. Beyond 600 mm the reach fails (correction 7); if the first test asks for
more than 600 mm, accept the tuning reached at 600 mm or narrow the port instead of lengthening it (not
modelled here).

## Limits of this review

- Nothing measured. Geometry is exact arithmetic on the owner's outline; stiffness and mass figures are
  estimates. Mass 92 kg assumes 680 kg/m³ ply.
- Motor diameter, basket shape and the maker's hole pattern drawing were not found; hole count is from
  retailer listings, not the maker.
- Top box taken as 0.70 × 0.717 m, 82 kg, front flush with the base front (README Addenda 4, 7, 8).
- Report 51's acoustic claims (34.0 Hz, 16.2 / 16.6 m/s, the corrections to reports 49 and 50) were not
  re-derived here.
- Handle, foot and connector positions are proposals, not checked against a hardware catalogue.

## Files

- `scripts/followup8/review/builder_fit.py` — all arithmetic above
- `scripts/followup8/review/results/builder_fit.txt` — its output
