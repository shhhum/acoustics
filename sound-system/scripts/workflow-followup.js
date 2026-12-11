export const meta = {
  name: 'sound-room-sub-followup',
  description: 'Follow-up: re-check sub layout, tuning and cabinet under the 2 m corner-stack height limit, and give horns a fair retry at the corrected tuning',
  phases: [
    { title: 'Refine', detail: 'room model with corner stacks, corner-plinth cabinet in the simulator, tapped horn/paraflex retry', model: 'opus' },
    { title: 'Verify', detail: 'one adversarial reviewer', model: 'opus' },
  ],
}

const CTX = `
PROJECT CONTEXT (given; do not re-ask)
- Sound room inside a venue. Inner plan 6.2 m (x, depth) x 5.8 m (y, width). Structural height was 2.9 m; NEW: floor is raised 60 mm on a FILLED slab (only cable channels are hollow), so the acoustic height is ~2.84 m. NEW: FRP grating + LED lighting structures hang below the ceiling at 2.10-2.38 m above the finished floor (acoustically transparent at sub frequencies, but a physical limit and a rattle risk). In the two FRONT corners, where the loudspeakers go, clear height is 2.10 m, and the owners want the complete speaker stack (sub + top) to be 2.00 m tall. The tops are not chosen yet: assume the sub cabinet may be 1.0-1.2 m tall and evaluate both ends.
- Walls are absorptive and leaky at LF: energy reflection 0.57-0.62 at 20-30 Hz, ~0.55 at 30-50, ~0.41 at 50-100, 0.21 at 100-150 Hz; TL 12-17 dB below 100 Hz; open apertures (~2.1 m2 each) centred on the two side walls and the rear wall. Front wall (x=0, the 5.8 m face) is solid and carries the tops in its two corners.
- FINDINGS OF THE FIRST PASS (ten Opus agents, cross-checked by two independent modal sums):
  * Modes 27.7 (1,0,0), 29.6 (0,1,0), 40.5 (1,1,0), 55.3, 59.1 x2 Hz; damped Q ~6-8. Seat-averaged gain G(f) = in-room SPL minus half-space SPL at 3 m; in-room SPL ~= SPL(half-space, 1 m) - 9.5 dB + G. For front-wall-centre source: G = +11/+14/+10/+3/0/+2/+5 dB at 25/28/30/35/40/50/55 Hz. Layouts (G at 28/40/50 Hz; seat-to-seat range at 28/40 Hz): front centre +14/0/+2 (12/17 dB); front corners +14/+1/+4 (12/19 dB); front pair at y=1.45/4.35 m +14/+1/+2 (12/15 dB); front+rear pairs at those y ("layout H") 0/-3/+1 (4/13 dB). 40 Hz (modal gap) is the binding frequency; no pressure-vessel gain above ~25 Hz.
  * Driver: B&C 21SW152-4 (Re 3.3, Bl 32.5, Mms 460 g, Qts 0.30, Vas 200 L, Sd 1680 cm2, Xmax 15 / Xvar 16 mm, 2000 W nominal) preferred over 21DS115-4 (Xvar only 11.5 mm) and 21IPAL (Xvar 15 mm, needs OEM IpalMod).
  * Simulated vented baseline "B": 1x21SW152-4, 350 L net, Fb 29 Hz, slot 600x130 mm x 0.56 m: F3 27.2 Hz; at 90 Vrms (2 kW/4 ohm amp) about 127/126.4/126 dB at 30/40/60 Hz half-space 1 m; group delay 44/14/5 ms at 30/40/60 Hz incl. 22 Hz HPF; port 15.9 m/s at 28 Hz at 63 V (22.5 m/s at 89 V - too fast; reviewers want >=0.11 m2 slot).
  * Simulated tapped horn TH-2 (21SW152-4, 3.3 m path, 507 L net, taps 15 %/75 %): F3 28.9 Hz, max SPL 129.5 dB at 40 Hz (Xmax), 117 dB at 25 Hz, group delay 58 ms at 30 Hz before HPF; fold tool could not place the taps. Paraflex PH2 (21DS115): 458 L, F3 28.2, 128.3 dB at 40 Hz.
  * Front-loaded, back-loaded, offset, stubbed, compound, MEH horns and 4th/6th-order bandpass were rejected (cannot be sized for 30 Hz here / comb notches / narrow band).
  * UNRESOLVED: (1) tuning - the room adds +10..14 dB at 28-30 Hz for front-wall layouts, so one reviewer wants vented Fb 33-36 Hz (or a horn tuned higher) while others keep 28-30 Hz; (2) placement - corner stacks under the tops (what the owners now intend) have the worst 40 Hz seat variation, layout H the best; (3) whether a tapped horn/paraflex tuned for what the room actually needs beats the vented box.
- Target: club capability ~118-120 dB sine-equivalent at the seats across 30-80 Hz with cones well below their limit; also quiet ambient/deep-listening sessions (people seated or lying on the floor).
- Existing scratch scripts you may read and reuse (copy, do not edit in place): /private/tmp/claude-501/s/233873943112/scratchpad/modal_sum.py, room_phys.py, seats.py, h.py, fine.py (room modal model), review/modal.py (independent modal sum), vent2.py and review/rv.py (lumped vented/sealed box models), xmax_volts.py.

RULES: be quantitative; label estimate vs simulated vs computed; never invent simulation numbers; report negative results. Do NOT touch the git repository. Put any scripts you write in a NEW sub-directory of /private/tmp/claude-501/s/233873943112/scratchpad/followup/<your-key>/ and list their paths. Your final message is your report (markdown, <= ~900 words) for the lead engineer.
`

const SIMNOTE = `
SIMULATOR ("00 Simulator" MCP): load tools with ToolSearch, e.g. "select:mcp__d45db004-48ff-4c80-ad35-40e36533b8ad__search_docs,mcp__d45db004-48ff-4c80-ad35-40e36533b8ad__read_doc,mcp__d45db004-48ff-4c80-ad35-40e36533b8ad__search_drivers,mcp__d45db004-48ff-4c80-ad35-40e36533b8ad__get_driver,mcp__d45db004-48ff-4c80-ad35-40e36533b8ad__get_enclosure_schema,mcp__d45db004-48ff-4c80-ad35-40e36533b8ad__get_workspace,mcp__d45db004-48ff-4c80-ad35-40e36533b8ad__create_workspace,mcp__d45db004-48ff-4c80-ad35-40e36533b8ad__add_enclosure,mcp__d45db004-48ff-4c80-ad35-40e36533b8ad__update_enclosure,mcp__d45db004-48ff-4c80-ad35-40e36533b8ad__simulate_workspace,mcp__d45db004-48ff-4c80-ad35-40e36533b8ad__get_simulation_results,mcp__d45db004-48ff-4c80-ad35-40e36533b8ad__fold_horn,mcp__d45db004-48ff-4c80-ad35-40e36533b8ad__end_workspace_session". Create exactly ONE new workspace with the name given below (do not modify or delete existing workspaces; you may read them). Report workspace URL, revision and run ids. Quote max-SPL figures at a stated drive VOLTAGE (use 90 Vrms = 2 kW/4 ohm amplifier as the common reference, and state excursion at that voltage) rather than the simulator's "real power" thermal rule, which over-states output at impedance peaks. Use Xvar/Xmax = 15 mm for the 21SW152.
`

const TASKS = [
  { key: 'layout-tuning', prompt: `${CTX}
ROLE: Room-acoustics physicist. TASK: settle placement and tuning under the new constraint, with the modal model (height 2.84 m; reproduce the first-pass G for the front-centre source at 2.9 m FIRST as a control and report the comparison).
1. Layouts to compare at equal total volume velocity, listener grid x 1.8-5.2, y 1.0-4.8 m, at ear heights 1.6 m (standing), 0.9 m (seated) and 0.2 m (lying): (a) two front-corner stacks, sub acoustic centre ~0.5 m high, ~0.5 m from each wall; (b) same but two drivers per corner; (c) front pair at y=1.45/4.35 m against the front wall (subs detached from the corner tops); (d) corner pair + rear pair flanking the rear aperture (layout H variant with the front pair in the corners); (e) layout H as originally defined; (f) corner pair + ONE rear-wall sub; (g) corner pair plus rear pair driven with reduced level/delay/polarity as a mode canceller (optimise simply: gain and delay of the rear pair to flatten 25-60 Hz and minimise seat variance). For each: G at 25/28/30/35/40/45/50/55/59/63/70/80 Hz, seat-to-seat range and standard deviation, and the level at the three apertures (leak proxy).
2. For the best two layouts, fold in the BOX response: vented 350 L with Fb 29 Hz vs Fb 34 Hz vs sealed 350 L (port plugged; Qtc~0.38, fc~40 Hz), each with a 24 Hz BW4 high-pass. Give the predicted seat-averaged in-room response 20-100 Hz at 90 Vrms and the PEQ cuts needed for flat +-3 dB, then the resulting MAX in-room level at 30/40/50/60 Hz after that EQ (excursion or 90 V limited), per driver and for 2 and 4 drivers. This resolves the Fb 29 vs 34 dispute - say which wins and by how much, including group delay at 30-40 Hz (box + HPF) and decay.
3. The 59 Hz vertical mode with the 2.84 m height (now ~60.4 Hz; no longer exactly coincident with the 59.1 Hz width mode): effect for lying listeners, and whether sub height in the stack (acoustic centre at 0.5 m vs a second driver at ~1.4 m) helps.
4. Recommendation: placement, driver count, tuning, and what is lost by insisting on corner stacks only versus adding a rear pair.` },
  { key: 'corner-cabinet', prompt: `${CTX}
ROLE: Subwoofer cabinet designer. TASK: design the actual vented cabinet that goes under a top speaker in a 2.10 m corner (total stack 2.00 m).
${SIMNOTE}
Workspace name: "Sound room subs - corner plinth vented".
1. Simulate 1x21SW152-4 vented at net volumes 250, 300, 350 L and tunings 29, 32, 34 Hz (nine combos is fine in one workspace; max 12 enclosures per run), each with a slot port sized so peak port velocity stays <= ~17 m/s at 90 Vrms at the worst frequency (report the slot area and length you needed, and the port's first pipe resonance), with a 24 Hz BW4 high-pass. Report F3/F10, SPL and excursion at 90 Vrms at 25/30/35/40/50/60/80 Hz, group delay at 30/40/60 Hz, min impedance. Also the port-plugged (sealed) variant of the 350 L box.
2. Also simulate a 2x21 version (700 L and 600 L) for one-box-per-corner with two drivers.
3. Turn the best 1x21 and the best 2x21 into real cabinets: outer dimensions for sub heights 1.0 m and 1.2 m with 18 mm birch ply (driver cut-out ~ 515 mm, driver depth ~ 260 mm, port volume and bracing included in gross volume), footprint, weight estimate, panel list. Variants to consider and judge: front-firing single; two drivers on adjacent faces firing along the two walls; opposed (push-push) on two opposite side faces - is that viable in a corner where one driver would face a soft rockwool wall 0.1-0.2 m away (compute the added acoustic mass/slot loading and required clearance); driver(s) front-firing with one mounted magnet-out (push-pull) - protrusion and guard. A removable port extension/insert to switch Fb between ~29 and ~34 Hz and a port plug for a sealed "ambient" mode: give the insert dimensions.
4. Structural: the top speaker (assume 30-60 kg, 0.8-1.0 m tall) stands on the sub. Decoupling the top from sub vibration, cabinet walking (single front-firing 21" reaction force 245-436 N at Xmax), feet/spikes on the filled raised floor, clearance to the fabric/rockwool walls, keeping cable channels out from under the footprint, driver service access, handles, and rattle risk from the FRP grating/LED fixtures overhead (what sweep test to run).
5. Give a final cabinet spec sheet for the recommended option.` },
  { key: 'horn-retry', prompt: `${CTX}
ROLE: Horn designer giving the horn typologies a FAIR second attempt now that the requirement has changed: the room itself supplies +10..14 dB at 28-30 Hz, the binding band is 35-50 Hz, and the cabinet must fit in a corner under a top speaker (sub height <= 1.0-1.2 m, footprint ideally <= ~0.8 x 0.8 m, absolute max ~1.0 x 0.9 m).
${SIMNOTE}
Workspace name: "Sound room subs - horn retry 35 Hz".
1. Using the B&C 21SW152-4 (and, only if clearly better, the 21DS115-4 limited to its Xvar 11.5 mm), design and tune: (a) a tapped horn with lower corner ~33-36 Hz (shorter path ~2.5-2.8 m), (b) a paraflex with the same target, (c) one front-loaded/offset-driver horn only if you believe it can now compete. Net volume budget 350-550 L. Iterate tap positions/areas seriously.
2. For each: net volume, path, F3/F10, SPL and cone excursion at 90 Vrms at 25/30/35/40/45/50/60/80/100 Hz, the voltage at which the cone reaches 15 mm at each of those frequencies, ripple 35-90 Hz, group delay at 30/35/40/50/60 Hz (state with/without a 26 Hz BW4 HPF), impedance minimum, out-of-band peaks and the low-pass needed.
3. Try to FOLD the best candidate with fold_horn into <= 1.2 m height and the footprint above; report whether a valid fold with correct tap positions exists, the outer dimensions, and what the as-built passage simulates to. If the tool cannot fold it, say so plainly and estimate the external size.
4. Compare honestly, per driver and per external litre, against the vented reference (350 L net / ~500 L external: ~127/126.4/126 dB at 30/40/60 Hz at 90 Vrms, group delay 44/14/5 ms at 30/40/60 Hz). Verdict: is there any horn here that is worth its build complexity in this room? State the dB advantage at 40 Hz at equal voltage AND at equal excursion limit, the size and group-delay penalty, driver cooling and serviceability. If the honest answer is "no", say no.` },
]

phase('Refine')
const reports = (await parallel(TASKS.map(t => () =>
  agent(t.prompt, { label: t.key, phase: 'Refine', model: 'opus' }).then(r => ({ key: t.key, report: r }))))).filter(r => r && r.report)
log(`${reports.length}/${TASKS.length} follow-up reports returned`)
const combined = reports.map(r => `===== REPORT: ${r.key} =====\n${r.report}`).join('\n\n')

phase('Verify')
const review = await agent(`${CTX}
ROLE: Adversarial reviewer (acoustic physics + loudspeaker engineering). Review the three follow-up reports below. Recompute what you can independently (you may read the scripts they list and the scratch scripts named in the context, and write your own under /private/tmp/claude-501/s/233873943112/scratchpad/followup/review/). Check especially: that the 2.9 m control reproduced before the 2.84 m results were trusted; the Fb 29 vs 34 Hz conclusion (is the comparison at equal voltage and equal excursion, after EQ?); port velocity and port length realism; whether the cabinet dimensions really enclose the stated net volume plus port, driver and bracing; push-push clearance arithmetic; whether the horn retry was a genuine attempt; any double counting of boundary gain. Output a numbered list tagged [ERROR]/[CONTRADICTION]/[UNSUPPORTED]/[MISSING]/[CONFIRMED] with corrected numbers, then the final recommendation in one paragraph (layout, driver count, cabinet net volume and outer size, tuning, amplifier, what to prototype first). Max ~800 words.

${combined}`, { label: 'followup-review', phase: 'Verify', model: 'opus' })

return { reports, review, missing: TASKS.map(t => t.key).filter(k => !reports.find(r => r.key === k)) }
