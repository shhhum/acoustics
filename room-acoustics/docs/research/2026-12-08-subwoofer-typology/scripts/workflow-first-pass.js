export const meta = {
  name: 'sound-room-sub-design',
  description: 'Opus specialist team evaluates 21" B&C subwoofer typologies, counts, size and power for the 6.2 x 5.8 m sound room',
  phases: [
    { title: 'Analyse', detail: 'seven specialists in parallel (room physics, drivers, three simulator groups, amps/DSP, build)', model: 'opus' },
    { title: 'Verify', detail: 'three adversarial reviewers over the combined findings', model: 'opus' },
  ],
}

const CONTEXT = `
SHARED PROJECT CONTEXT (do not re-ask; treat as given)
- A dedicated listening/dance "sound room" built inside a larger venue. Room inner size approx 6.2 m x 5.8 m, height 2.9 m (room walls run up to the venue's hard ceiling; hard floor). Floor area ~36 m2, volume ~104 m3. Venue outside the room is 8 x 15.5 x 2.9 m, hard shell.
- Room walls are deliberately ABSORPTIVE and acoustically LEAKY at low frequency (single-leaf): room side 3 mm fabric | 200 mm 40 kg/m3 rockwool | 25 mm dense rockwool (100 or 160 kg/m3) | 6 mm plywood. Simulated diffuse-field values: fraction of incident energy reflected back into room = 0.57-0.62 at 20-30 Hz, ~0.55 at 30-50 Hz, ~0.40-0.42 at 50-100 Hz, ~0.21 at 100-150 Hz, ~0.11 above 150 Hz. Wall transmission loss only 12-17 dB below 100 Hz, ~20 dB at 100-150 Hz.
- There are open apertures (no doors) centred on three of the four walls, ~9 % of wall area, so the room is NOT a sealed pressure vessel.
- Two main (top) loudspeakers sit in the two corners of one 5.8 m or 6.2 m face, aimed at room centre. Subs are to be designed now.
- Use: relaxed ambient / deep-listening sessions AND club nights, mostly electronic music; sub-bass quality and extension matter (think 28-35 Hz fundamentals, clean, low distortion, low group delay), capacity perhaps 30-60 people.
- Owners are thinking of B&C 21-inch drivers; number of drivers and enclosure typology undecided. DIY/custom plywood build is feasible.
- Candidate typologies to evaluate (the eight horn types of the "00 Simulator" docs): front-loaded horn, back-loaded horn, tapped horn, offset-driver horn, stubbed horn, compound horn, multiple-entry horn (MEH), paraflex horn. Also evaluate push-push (opposed, force-cancelling) and push-pull (one driver inverted, even-order distortion cancelling) driver configurations, with direct-radiator sealed / bass-reflex / bandpass boxes as the baseline.
- B&C 21" drivers in the simulator catalogue (name, ohms, Fs, Qts, Vas L, Sd cm2, Xmax mm, Pe W, sens dB): 21DS115 4ohm 32/0.21/219/1620/15/1700/100; 21DS115 8ohm 34/0.27/204/1620/16.5/1700/99; 21IPAL 1ohm 37/0.21/155/1680/22/2500/99; 21SW115 4ohm 33/0.36/278/1680/14/1700/97; 21SW115 8ohm 30/0.37/318/1680/14/1700/97; 21SW150 4ohm 29/0.26/254/1680/15/1500/95; 21SW152 8ohm 32/0.36/200/1680/15/2000/96; 21SW152 4ohm 32/0.30/200/1680/15/2000/96.

RULES
- You are a senior specialist. Be quantitative: show the formula or the simulation number behind every claim; clearly label anything that is an estimate, rule of thumb, or from memory vs. from a datasheet/simulation you actually read/ran.
- Do NOT write, edit or commit any files in the local repository. Your final message IS your report (plain markdown, max ~900 words unless told otherwise), and it is consumed by a lead engineer, not an end user.
- Report negative results and things you could not verify. Never invent simulation numbers.
`

const SIM = `
SIMULATOR ACCESS ("00 Simulator" MCP server)
- Tools are deferred; load them first with ToolSearch, e.g. query "select:mcp__d45db004-48ff-4c80-ad35-40e36533b8ad__search_docs,mcp__d45db004-48ff-4c80-ad35-40e36533b8ad__read_doc,mcp__d45db004-48ff-4c80-ad35-40e36533b8ad__search_drivers,mcp__d45db004-48ff-4c80-ad35-40e36533b8ad__get_driver,mcp__d45db004-48ff-4c80-ad35-40e36533b8ad__get_enclosure_schema,mcp__d45db004-48ff-4c80-ad35-40e36533b8ad__suggest_enclosure,mcp__d45db004-48ff-4c80-ad35-40e36533b8ad__create_workspace,mcp__d45db004-48ff-4c80-ad35-40e36533b8ad__add_enclosure,mcp__d45db004-48ff-4c80-ad35-40e36533b8ad__update_enclosure,mcp__d45db004-48ff-4c80-ad35-40e36533b8ad__simulate_workspace,mcp__d45db004-48ff-4c80-ad35-40e36533b8ad__get_simulation_results,mcp__d45db004-48ff-4c80-ad35-40e36533b8ad__get_workspace,mcp__d45db004-48ff-4c80-ad35-40e36533b8ad__fold_horn,mcp__d45db004-48ff-4c80-ad35-40e36533b8ad__end_workspace_session".
- Read the docs for each typology first (search_docs then read_doc; each type has its own page with an example design) and get_enclosure_schema before building.
- Create EXACTLY ONE workspace (account limit is 25 drafts shared with other agents) named as instructed below, and put all your candidates in it with add_enclosure (max 12 enclosures per run). Never delete or modify workspaces you did not create. Finish with end_workspace_session.
- Use B&C 21" catalogue drivers (search_drivers query "B&C 21"; the 21DS115-4 is the usual horn driver, 21SW152-4 the usual reflex/tapped-horn driver; 21IPAL optional). State which driver each design uses.
- For every candidate report from the ACTUAL simulation output: driver, net/external volume and rough outer dimensions, F3 and F10, sensitivity (state the simulator's reference conditions: voltage, distance, radiation space), max SPL across 25-100 Hz and what limits it (excursion vs thermal vs port velocity), excursion behaviour below the passband (needs high-pass at what frequency?), group delay at 30/40/60 Hz, impedance minimum, horn path length, and any simulator warnings. Give the workspace URL and revision.
- Tune each candidate sensibly (a few iterations) toward this target: usable to ~28-32 Hz (F3 no higher than ~33 Hz), passband to >=100 Hz, cabinet that can physically go in a 2.9 m high, ~36 m2 room (prefer <= ~700 L external per driver, but report bigger if that is what the type needs). If a type cannot reasonably meet the target, say so and show the closest attempt. If a tool fails after sensible retries, say exactly what failed and fall back to clearly-labelled analytic estimates.
`

const TASKS = [
  {
    key: 'room-physics',
    prompt: `${CONTEXT}
ROLE: Acoustic physicist (small-room low-frequency acoustics).
TASK: Establish the physics that sizes the sub system for this room.
1. Axial/tangential/oblique modes of 6.2 x 5.8 x 2.9 m below 120 Hz (list frequencies), Schroeder frequency estimate, and how the heavy LF wall absorption + leakage (use the reflection numbers given; convert to an equivalent absorption coefficient and estimate modal Q / decay time per mode family; note the hard floor and ceiling remain reflective so the 2.9 m vertical mode ~59 Hz is the least damped) change the picture versus a rigid room.
2. Does the room give "room gain"/pressure-zone gain below the lowest mode (~27.7 Hz)? Quantify realistically given the leak (apertures ~9 % of wall area + low TL walls). State what radiation space to assume when translating half-space/anechoic simulator SPL into in-room SPL (corner/wall boundary gain still applies: quantify).
3. SPL targets: propose defensible sub-band targets for (a) ambient/deep listening and (b) club nights in a 36 m2 room (cite typical dance-floor sub levels, dBC vs dBZ, crest factor, headroom; hearing-safety note). Convert into required volume displacement (litres peak) at 30, 40, 50 Hz for half-space and for the estimated in-room condition, using p = rho * (2*pi*f)^2 * Vd / (2*pi*r*sqrt2) style formulas (show them), at listening distances 2-4 m.
4. Hence: how many 21" drivers (Sd ~0.168 m2, Xmax 15 mm, also 22 mm IPAL) are needed as direct radiators, and how much a horn's extra efficiency actually helps given that displacement, not power, limits output at 30 Hz.
5. Placement: where should subs go (front wall centre cluster, corners, distributed/opposed, under the tops), mono vs stereo subs, interaction with the two corner tops, and whether cardioid/end-fire or a double-bass-array style source/sink layout makes sense in a room this small and this damped. Give a recommended placement and the reasoning (mode excitation, seat-to-seat variation, leakage to the venue).
6. What leaks out: with TL 12-17 dB and open apertures, estimate venue level when the room is at club level, and whether directivity or placement can reduce it.`,
  },
  {
    key: 'drivers',
    prompt: `${CONTEXT}
ROLE: Transducer engineer specialising in pro-audio subwoofer drivers.
TASK: Compare the B&C 21" range for this project. Use web search/fetch to read B&C's current datasheets (bcspeakers.com) and verify/correct the catalogue numbers above: 21DS115, 21SW115, 21SW150, 21SW152, 21IPAL, plus any newer 21" models (e.g. 21DS100?, 21NW? - only if they really exist; verify). For each: Fs, Qts, Qes, Qms, Vas, Sd, Xmax (and how B&C defines it), Xvar/Xdamage, Bl, Mms, Re, Le, power (continuous/program), voice-coil diameter, recommended enclosure / application per B&C, approximate street price if findable.
Then answer: (1) which model suits which loading (sealed, reflex, tapped horn, front-loaded horn, paraflex, bandpass) and why, using EBP = Fs/Qes, Qts, Bl^2/Re motor strength, Mms; (2) Vd per driver (Sd*Xmax, litres peak) and the max clean SPL a single driver can produce at 30 and 40 Hz in half space at 1 m from displacement alone (show formula); (3) IPAL: what the 1-ohm coil and the Powersoft IPAL module/differential pressure control imply in cost and complexity, and whether it is justified in a 36 m2 room; (4) power compression, thermal limits and realistic long-term power for electronic music with sustained sub-bass (crest factor 6-9 dB); (5) is 21" actually the right size here versus 18" (e.g. B&C 18DS115/18SW115/18TBW100) - quantify the Vd, cost, cabinet-size and upper-bass trade; (6) one clear driver recommendation per shortlisted typology. Mark each number as "datasheet (URL)" or "catalogue/unverified".`,
  },
  {
    key: 'sim-horns-A',
    prompt: `${CONTEXT}
ROLE: Horn loudspeaker designer. You will SIMULATE four typologies in the 00 Simulator: FRONT-LOADED horn, BACK-LOADED horn, OFFSET-DRIVER horn, STUBBED horn.
${SIM}
Workspace name: "Sound room subs - FLH BLH offset stubbed".
After the numbers, give for each of the four types: advantages, disadvantages, and a verdict for THIS room (small, damped, 2.9 m ceiling, sub band 28-100 Hz, both quiet listening and club level). Address specifically: required horn length/mouth area for 30 Hz versus what fits (quarter-wave ~2.8 m at 30 Hz; full-size mouth is impossible, so what does undersizing cost in ripple), group delay and transient quality, cone protection below cutoff, back-loaded horn comb filtering between direct front radiation and horn output, and what the stub actually fixes. Finish with a ranked list of your four types plus the single best candidate's full parameter set.`,
  },
  {
    key: 'sim-horns-B',
    prompt: `${CONTEXT}
ROLE: Horn loudspeaker designer. You will SIMULATE four typologies in the 00 Simulator: TAPPED horn, COMPOUND horn, PARAFLEX horn, and MULTIPLE-ENTRY horn (MEH).
${SIM}
Workspace name: "Sound room subs - tapped compound paraflex MEH".
After the numbers, give for each of the four types: advantages, disadvantages, and a verdict for THIS room (small, damped, 2.9 m ceiling, sub band 28-100 Hz, both quiet listening and club level). Address specifically: tapped-horn size-vs-extension efficiency, its out-of-band peaks/need for steep low-pass, rising excursion below tuning and driver cooling; compound horn (each cone face on its own path) versus tapped; paraflex (two resonators coupling both faces, one mouth) bandwidth and build complexity, and the known community 21" paraflex designs; whether an MEH is even relevant for a sub-only box (it is normally a full-range/synergy concept - say so plainly if it is the wrong tool). Finish with a ranked list of your four types plus the single best candidate's full parameter set.`,
  },
  {
    key: 'sim-direct',
    prompt: `${CONTEXT}
ROLE: Subwoofer system designer (direct radiators and multi-driver configurations). You will SIMULATE the non-horn baselines in the 00 Simulator and analyse PUSH-PUSH and PUSH-PULL.
${SIM}
Workspace name: "Sound room subs - direct radiator baselines".
Simulate at least: (a) sealed single 21" (with the EQ/Linkwitz-style boost needed to reach 30 Hz, and what that costs in excursion/power); (b) bass-reflex single 21" tuned ~28-32 Hz (check port velocity; size the port honestly); (c) dual-21" bass-reflex; (d) a 4th- or 6th-order bandpass if the simulator supports it; and, if the simulator can represent them, the dual-opposed and push-pull arrangements (if it cannot, say so and reason analytically).
Then analyse the two configurations precisely:
- PUSH-PUSH (dual opposed, both cones moving outward together on opposite faces, magnets back to back or coupled): mechanical force cancellation (compute the reaction force of a 21" cone, Mms ~ 0.4-0.5 kg, at Xmax and 30-40 Hz: F = Mms*(2*pi*f)^2*x, and what that does to a ~60-90 kg cabinet on a floor), acoustic equivalence to two drivers on one baffle at sub wavelengths, cabinet-wall vibration, no distortion cancellation, packaging (slot-loaded/manifold variants and their added acoustic mass).
- PUSH-PULL (one driver mounted inverted and wired in reverse polarity so cones move in the same acoustic direction but opposite mechanical direction relative to their motors; also the clamshell/isobaric variant and the M-force-style/plenum variants): cancellation of even-order (2nd) harmonic distortion from Bl(x)/Kms(x)/Le(x) asymmetry - quantify the typical benefit and its limits (odd-order untouched), motor/basket noise from the exposed inverted driver, cooling, whether it also gives force cancellation, and whether both can be combined (opposed AND one inverted).
State clearly whether these configurations are alternatives to the horn typologies or can be combined with them (e.g. dual-opposed drivers in a tapped horn or paraflex, push-pull slot-loaded reflex). Finish with a ranked list of your candidates plus the best one's full parameter set, and your honest view on whether a well-executed direct radiator (sealed or reflex, possibly push-push) beats horns in a 36 m2 damped room.`,
  },
  {
    key: 'amps-dsp',
    prompt: `${CONTEXT}
ROLE: Live-sound / installed-sound systems engineer (amplification, DSP, electrical).
TASK: Specify power and processing for a sub system of 2, 4 (and for comparison 1 and 6) B&C 21" drivers (21DS115-4 / 21SW152-4, 1700-2000 W AES each; 21IPAL as an option).
1. Amplifier sizing: rule (amp continuous rating vs driver AES rating, 1-2x), per-channel power and voltage swing needed, impedance loads for series/parallel wiring options of 2 and 4 drivers at 4 or 8 ohm, damping/cable gauge for a short run. Show the difference between THERMAL power and the power actually needed to reach Xmax at 30-40 Hz in reflex/horn/sealed boxes (often well under rated power) - so what is the realistic amplifier requirement?
2. Concrete amplifier classes/models with DSP that fit (e.g. Powersoft X4/T-series/Quattrocanali/Mezzo, Lab.gruppen PLM/D, Linea Research, Crown, t.amp/Sanway budget class-D) - use web search to verify current models and rated power into 4/2 ohm; give 2-3 options at different budgets, and the IPAL module option if relevant. Label anything unverified.
3. Mains: continuous and peak current draw at 110 V/60 Hz and at 230 V (the venue is probably in Taiwan: 110 V 60 Hz standard, 220 V available - cover both), circuit count, inrush, 1/8-power rule for breaker sizing.
4. DSP: high-pass (type, frequency, slope) per typology (sealed, reflex, tapped horn, front-loaded horn, paraflex), low-pass and crossover to the tops (frequency, slopes, why 80-100 Hz), delay/time alignment with corner tops, limiter strategy (peak/RMS/excursion, voltage values for a 4-ohm 1700 W driver), room EQ approach in a heavily damped room, separate "ambient" and "club" presets (level, EQ contour, limiter thresholds), and mono vs stereo sub feed.
5. Hearing safety and level management for a 36 m2 room: recommended ceiling (dBA Leq / dBC), measurement and monitoring.
6. A summary table: number of drivers -> max clean SPL at 35 Hz and 50 Hz at 3 m (state assumptions: half-space + boundary gain, Xmax-limited), amp power to specify, mains requirement.`,
  },
  {
    key: 'build-practical',
    prompt: `${CONTEXT}
ROLE: Loudspeaker cabinet builder / pro-audio product engineer with deep knowledge of the DIY and commercial 21" subwoofer landscape.
TASK: Ground the typology choice in what is actually built and proven. Use web search to verify.
1. Survey proven 21" designs per typology with real dimensions, weight, tuning and measured/claimed response where you can find it: front-loaded horns (e.g. Danley/BC-style, "Cubo", HOG scoop variants), tapped horns (Danley TH118/TH221, DIY Othorn, Keystone-style), paraflex (the Paraflex "Type C" / "Type O" 2x21 and 1x21 community designs), band-pass/hybrids (SKHorn, Skram, Devastator, CKRAM), bass-reflex (e.g. PK Sound, RCF SUB 9006/9007, d&b SL-SUB/B22, L-Acoustics KS28 as 2x18/2x21 reference points), dual-opposed/push-push commercial examples, push-pull slot-loaded examples, and IPAL systems (e.g. Powersoft M-Force is different - clarify; RCF/KV2/Danley IPAL boxes). Give URLs; label anything from memory as unverified.
2. For each typology: external size and weight per driver, plywood sheets and build hours, joinery difficulty (number of internal panels, angle cuts, sealing, access hatch for driver service), tolerance sensitivity, bracing needs, and typical failure modes (air leaks in horn folds, driver cooling in tapped horns, port chuffing).
3. Fit in THIS room: 6.2 x 5.8 m floor, 2.9 m ceiling, tops in two corners of one face, apertures centred on the other three walls. How much floor area can subs sensibly take (people are dancing/lying down in there)? Propose 2-3 physical layouts (e.g. a centre block between the tops on the front wall, subs as a plinth under the tops, built-in behind fabric into the 235 mm wall build-up or into the gap to the venue wall, bench/seating-integrated subs) with dimensions. Note that the room's walls are soft rockwool behind fabric - what does that mean for boundary loading and for cabinets standing against them?
4. Rough cost per typology for 2 and 4 drivers (drivers at ~EUR 600-900 each for 21DS115/21SW152 - verify; birch ply, hardware, finish, amp excluded).
5. Your recommendation of the 2-3 most sensible build options for this project, with the main risk of each.`,
  },
]

phase('Analyse')
const reports = await parallel(TASKS.map(t => () =>
  agent(t.prompt, { label: t.key, phase: 'Analyse', model: 'opus' })
    .then(r => ({ key: t.key, report: r }))))
const ok = reports.filter(r => r && r.report)
log(`${ok.length}/${TASKS.length} specialist reports returned`)
const combined = ok.map(r => `===== REPORT: ${r.key} =====\n${r.report}`).join('\n\n')

const REVIEWERS = [
  { key: 'physics-check', lens: `Check the PHYSICS and ARITHMETIC. Recompute independently: room modes, displacement-limited SPL for N x 21" drivers at 30/40/50 Hz (half space, 1 m and 3 m), boundary/room gain claims given the leaky damped room, reaction-force numbers for push-push, amplifier voltage/power/current numbers. Flag every number that is wrong by more than ~1.5 dB or ~15 %, every contradiction BETWEEN reports, and any simulator result that looks physically implausible (e.g. horn sensitivity far above what the mouth area/size allows, F3 inconsistent with path length).` },
  { key: 'typology-check', lens: `Act as a sceptical senior horn/subwoofer designer. For each typology verdict (front-loaded, back-loaded, tapped, offset-driver, stubbed, compound, MEH, paraflex, sealed, reflex, bandpass, push-push, push-pull) try to REFUTE the stated advantages/disadvantages and the ranking. Were the simulated candidates fairly tuned, or was a type dismissed on a poor attempt? Are size, group delay, excursion and distortion claims supported by the reported simulation numbers? Which conclusions are robust and which are opinion? You may load the 00 Simulator tools via ToolSearch (prefix mcp__d45db004-48ff-4c80-ad35-40e36533b8ad__) to READ the workspaces cited (get_workspace / simulate_workspace on existing revisions) but do not create or modify workspaces.` },
  { key: 'practical-check', lens: `Act as the venue's technical director who has to live with the system. Stress-test the PRACTICAL recommendation: does the proposed number of drivers make sense for a 36 m2 room used for both quiet ambient listening and club nights (is it overkill, is low-level linearity/noise addressed, is 21" justified vs 18")? Sound leakage into the venue through TL 12-17 dB walls and open apertures; neighbours; floor space; build risk; cost; amplifier and mains realism for Taiwan (110 V/60 Hz, 220 V available); serviceability. Identify missing considerations and anything that should be measured or prototyped before committing.` },
]

phase('Verify')
const reviews = await parallel(REVIEWERS.map(r => () =>
  agent(`${CONTEXT}
ROLE: Adversarial reviewer. ${r.lens}

Output: a numbered list of findings, each tagged [ERROR], [CONTRADICTION], [UNSUPPORTED], [MISSING] or [CONFIRMED], with your own corrected number or reasoning. End with (a) the 5 conclusions you consider solid and (b) your own one-paragraph recommendation (typology, driver model, driver count, enclosure size, amp power). Max ~900 words.

SPECIALIST REPORTS TO REVIEW:

${combined}`, { label: r.key, phase: 'Verify', model: 'opus' })
    .then(x => ({ key: r.key, review: x }))))

return { reports: ok, reviews: reviews.filter(Boolean), missing: TASKS.map(t => t.key).filter(k => !ok.find(r => r.key === k)) }
