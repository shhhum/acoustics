export const meta = {
  name: 'sound-room-sub-geometry-fix',
  description: 'Re-run the sub placement and tuning model with the corrected room orientation (front wall on the 6.2 m side, two side openings)',
  phases: [
    { title: 'Rerun', detail: 'room model with corrected geometry, control first', model: 'opus' },
    { title: 'Verify', detail: 'independent re-computation', model: 'opus' },
  ],
}
const REPO = '/Users/shum/Library/CloudStorage/Dropbox/Amass Studio/Software/acoustics/room-acoustics/docs/research/2026-12-08-subwoofer-typology'
const CTX = `
CONTEXT. A subwoofer study for a sound room was done with the WRONG room orientation. Prior work (read it first): ${REPO}/README.md (summary + addendum), ${REPO}/reports/11-followup-layout-tuning.md and 14-followup-review.md, and the model scripts in ${REPO}/scripts/followup/roomphys/ (room.py, control.py, layouts.py, box.py, part2.py, decay.py, part3.py, cancel_sens.py) and ${REPO}/scripts/followup/review/ (canceller_*.py, g4_hpf27.py). Do NOT edit anything under ${REPO}; copy what you need into your own new directory under /private/tmp/claude-501/s/233873943112/scratchpad/geomfix/<your-key>/ and work there. Do not touch git.

OLD (wrong) geometry: front wall (carrying the two top loudspeakers in its corners) = the 5.8 m face; room depth 6.2 m; three openings centred on the two side walls and the rear wall.
CORRECTED geometry (from the owner): the FRONT wall is the LONG side, 6.2 m wide; room depth is 5.8 m; acoustic height 2.84 m. There are TWO openings, one in each short side wall (the 5.8 m walls), centred 2.8 m from the front wall. The owner did not mention a rear opening: treat "no rear opening" as the primary case (variant P) and also compute "rear opening still present, centred on the 6.2 m rear wall" as a sensitivity case (variant R). Opening size is not confirmed: keep the previous assumption of about 2.1 m2 each (about 1.0 m wide x 2.1 m high). Wall absorption data unchanged (energy reflection 0.57-0.62 at 20-30 Hz, ~0.55 at 30-50, ~0.41 at 50-100, 0.21 at 100-150 Hz; hard floor/ceiling alpha 0.03). If the existing model folds the apertures into a uniform wall admittance, say so, and additionally make the leak area change explicit (two openings = 4.2 m2 instead of 6.3 m2) in whatever way the model permits; state clearly what the model can and cannot resolve about opening position.
Sub cabinets: vented 300 L net, B&C 21SW152-4, Fb 34 Hz (also Fb 29 for comparison), 27 Hz BW4 high-pass, 90 Vrms limit, Xmax 15 mm; lumped box model reads ~0.9 dB hot vs the 00 Simulator (apply the correction and say so). Box face positions as in the review scripts (acoustic centre about 0.78 m out from the corner along each wall direction used there, 0.25-0.9 m high; reuse their convention and state it).
Listener positions: a grid covering the floor area from 1.5 m to 5.0 m in front of the front wall (depth) and 1.0 m to 5.2 m across the 6.2 m width, at heights 0.3 m (lying), 0.9 m (seated), 1.6 m (standing).
`
phase('Rerun')
const rerun = await agent(`${CTX}
ROLE: Room-acoustics physicist. TASK:
0. CONTROL FIRST: run the existing model unchanged with the OLD geometry and confirm it reproduces report 11's numbers (corner layout G at 25/28/30/35/40/50 Hz and the canceller optimum of ~18 ms / gain 0.75). Report the comparison. Only then change geometry.
1. With the corrected geometry (variant P, then R), for these layouts at equal total volume velocity: (a) two front-corner subs; (b) four drivers in the two front corners; (c) front corners + rear-corner pair driven as an inverted delayed canceller - re-optimise gain and delay (scan delay 12-22 ms in 0.5 ms steps, gain 0.4-1.0) for flattest seat-average and lowest seat variance 25-60 Hz, and report the robustness (delay +-1, +-3 ms; wall admittance +-30 %); (d) front corners + rear pair in phase (layout-H style); (e) front pair moved to the quarter points of the 6.2 m front wall, for reference. For each: seat-average G(f) at 25/28/30/35/40/45/50/55/59/63/70/80 Hz (standing only, AND pooled over the three heights), seat standard deviation and worst-decile deficit (seat average minus 10th-percentile seat) at 28, 40 and 45-50 Hz, 25-50 Hz decay time (same method as decay.py), and level at the two side openings relative to the seat average (leak proxy).
2. Explain physically what changed versus the old orientation (which axial mode the front pair now cancels and which it drives; where the side openings now sit relative to the depth-mode node; effect of removing the rear opening on leakage and on the lowest-mode damping).
3. Fold in the box (Fb 34 vs Fb 29, 27 Hz HPF): flat-max level (flat +-3 dB 28-80 Hz with cut-only PEQ, 90 V or Xmax limited) for layout (b) with 4 drivers and layout (c) with 4 drivers, the PEQ needed, and the worst-decile seat level at 40 Hz at that flat max. Does Fb 34 still win?
4. Lying listeners and the 60.4 Hz vertical mode: any change.
5. A clear table "old value -> corrected value" for every headline number the README addendum quotes (G at 28/40 Hz for corners; canceller gain/delay; worst-decile deficits corners-only vs canceller at 40 and 45-50 Hz; decay 0.46 -> 0.20 s; flat-max ~125-126 dB and worst-decile 120-122 dB; headroom cost ~6 dB), and state whether the recommendation (4 x single vented 300 L / Fb 34 boxes, front-corner stacks + rear-corner canceller) still stands.
List the scripts you wrote with full paths and include the exact chart-ready arrays: G(f) for corners-only and for the optimised canceller (standing, 12 frequencies above). Final message = the report (markdown, <= ~900 words).`, { label: 'geometry-rerun', phase: 'Rerun', model: 'opus' })

phase('Verify')
const review = await agent(`${CTX}
ROLE: Adversarial reviewer. Below is a report that re-ran the room model with the corrected geometry. Independently recompute the key results with your OWN script (you may import the original room.py / box.py from the repo copy but write your own driver code; do not reuse the author's new scripts except to read them for bugs): control at the old geometry; corrected-geometry G(f) for front corners; the canceller optimum (delay, gain) and its robustness; worst-decile deficits at 40 and 45-50 Hz for corners-only vs canceller; flat-max level. Check that the front wall really is the 6.2 m face in the author's coordinates (source and listener coordinates consistent, openings on the 5.8 m walls at 2.8 m from the front), that the listener grid matches the brief, and that the 0.9 dB simulator correction was applied once. Output: numbered findings tagged [CONFIRMED]/[ERROR]/[CONTRADICTION]/[UNSUPPORTED]/[MISSING] with your corrected numbers, then a final table of the headline numbers you stand behind (including the two chart arrays), and one sentence on whether the recommendation stands. <= ~700 words.

REPORT TO REVIEW:
${rerun}`, { label: 'geometry-review', phase: 'Verify', model: 'opus' })
return { rerun, review }
