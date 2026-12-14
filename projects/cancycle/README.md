# CanCycle R0.10 — independent component laboratory

## Intended user experience

A person inserts an empty can, turns an accessible, rounded handwheel, sees progress, and receives one smooth-edged aluminum-alloy piece. One separate service-only waste container captures removed internal/external coatings and sealant. A failed cleanliness, bonding or safety check must cause rejection, never a success indication. No user access to sharp edges, debris, moving tooling or hazardous energy.

## R0.2 owner requirements — entirely mechanical

This section supersedes any electronic-display or controller concept. All operating and safety functions on the eventual physical machine must be mechanical: no electricity, electronics, motors, batteries, powered sensors, or digital displays. Software remains an offline research and interaction-modeling tool only.

One public handwheel rotates in one direction only; no backward rotation, kickback, or sudden stored-energy discharge is permitted. Retain cycle position when the user stops. The handwheel supplies all normal operating work. A mechanical revolution counter and mechanically indexed stage indicator must show progress; any remaining-turn estimate must be based on validated data, never presented as proof of completion or safety.

Functional sequence: capture empty can in guarded intake; automatically separate top and retain it for metal recovery; remove adherent internal liner and external inks/varnish/sealant; collect nonmetal waste separately; verify feedstock acceptance; gradually consolidate cleaned alloy; verify product acceptance; dispense smooth output; return automatically to intake-ready state without reverse public input. Treat the owner's coarse scraping/scooping concept as a hypothesis, not an approved cutting or abrasion design. Cured liners are not necessarily polyethylene or peelable. Lid and body both need cleaning. No fine airborne metal/polymer dust, exposed blades, pinch points, or uncontrolled stored energy.

Internal motions may return to their starting position while public input remains one-way. The machine's mass is not a substitute for a rated load-bearing structure or verified containment. A jam, abnormal condition, insufficient cleaning, or uncertain bonding must inhibit progress/dispensing; never ask the public to crank harder. Provide independently engineered mechanical stopping, fault containment and service-only safe energy isolation/recovery. A one-way input must not prevent qualified service personnel from making the equipment safe. Protect against forced reverse, overspeed, misuse, wet/closed cans and foreign objects. No public reset of faults under retained energy.

The complete physical implementation, including electronics-free quality acceptance, is unverified. Qualification requires physical evidence and independent engineering review; do not claim a turn counter can detect coatings or bonding. No hardware sizing, sharp-tool geometry, high-force mechanism fabrication or real machine control is provided here. First demonstrator uses inert materials and low energy only.

### Reusable offline sequence model

Open demo.html locally for the browser-only simulation. Run `node projects/cancycle/mechanical-cycle.js` for the 17 state-transition checks. The model represents ordered stages, forward-only public input, retained progress, simulated inspection/verification outcomes, collection/reset and fault isolation. Its stage transitions and accepted-turn counts are illustrative and are not actual machine timing or a mechanical design. Test-only approval and isolation buttons represent hypothetical external evidence; they are not controls on the physical sculpture. Do not use this model to actuate hardware.

## R0.3 — animated kinematic demonstrator

Open `motion-demo.html` locally in a browser. This is a standalone, dependency-free animation of the intended process stations and forward crank. It is a **prescribed-motion surrogate**, not a rigid-body contact, stress, fatigue, coating-removal, or metallurgical simulation. All successful outputs are hypothetical. No CAD tooling, physical loads or hardware control are included.

Playback supports one, ten or 1,000 virtual cans, at 1×, 30×, 120× or 600× speed; pause, single-turn advance, rejected reverse, and simulated fault/reset. The 260 turns at 30 rpm are inherited illustrative assumptions, not measured targets. The stage allocations are arbitrary animation timing. The separate 1,000/100,000-cycle endurance loops test counting and ordered-stage invariants, not machinery wear or failure probability. They assume all feedstock and product acceptance outcomes; use the R0.2 sequence model for explicit simulated acceptance/fault gates.

Verification on 2026-12-14: Node ran 100,000 cycles / 26,000,000 turns / 600,000 stage transitions. Headless Chromium, using the HTML content directly, passed one and ten cycle playback (260 and 2,600 turns), reverse retains progress, simulated jam blocks playback, endurance button, and no script errors. No physical reliability or safety result.

Next: commission qualified mechanical engineering and material characterization to establish the actual cleaning/consolidation process and independently validated motion/force and fault models. Model non-load-bearing surrogate motion first; require physically measured evidence before modeling or claiming actual bonding, coating removal, life or safe public use. Continue to keep offline simulation independent of the all-mechanical physical machine.

## R0.5 owner directive — modular development and isolated material handoff (2026-12-14)

Supersedes the integrated-first development approach. Keep the electronics-free, forward-only human interface and indoor/public safety requirements. Build and validate separate modules before integrating them. No assumed-success end-to-end animation or endurance count is physical evidence.

- **Module A / preparation:** accept empty cans; automatic opening; separate nonmetal coatings, inks and sealants from all aluminum parts; contain residues; characterize residual organics and aluminum loss; reject unqualified feedstock. Cured coating removal is the first unresolved research question.
- **Intermediate chamber / handoff:** physically isolated, contained accepted feedstock buffer, with mass and lot traceability in research records, segregation of rejected material and independent engineering review of jam/overfill and access protection. Compare single-can versus multi-can batch handling as separate hypotheses; accumulation does not imply lower force or work. Default research reference remains one-can-equivalent mass. Do not assume that the original can identity persists in a mixed batch.
- **Module B / consolidation:** independently evaluate qualified prepared alloy using professionally rated guarded laboratory equipment; establish whether compaction produces actual metallurgical bonding rather than compressed scrap; characterize density, internal interfaces, material quality, measured work and time. Begin using independently characterized feedstock so Module A cannot obscure Module B results.
- **Integration:** only after independent physical acceptance evidence for both modules and the handoff. Preserve a single forward-only public handwheel, purely mechanical operation and progress indication. No load-bearing fabrication, public operation or physical safety approval from software tests. Maintain independent qualified engineering review and recorded failure evidence.

### Modular test order
1. Characterize liner and exterior coatings; compare enclosed low-hazard preparation concepts in appropriate qualified facilities. Record residue, captured waste, metal loss and mass closure.
2. Independently characterize consolidation outcomes for known material; distinguish compacted from metallurgically bonded material.
3. Validate the non-load-bearing handoff/interface and rejection/isolation logic with inert surrogates; measure actual handling results separately.
4. Integrate only validated modules; perform one credible full physical cycle before repeating ten cycles, then consider wear and endurance tests. Do not count hypothetical cycles as successful recycling.
5. Require independently reviewed safety, fault containment and applicable public installation acceptance before home/public metal-processing use.

Reusable `module-gates.js` is an offline evidence-bookkeeping model with self-tests. It cannot verify evidence authenticity, actuate machinery, certify bonding, or authorize operation. Its only positive status is eligibility for review of the next research step, not permission to build or run hardware.

## R0.6 owner directive — independent dual handwheels

The owner approves a two-wheel architecture, superseding the prior single-handwheel constraint. Use this as the preferred concept for investigation, not an approved mechanical construction design. All physical functions remain entirely mechanical, forward-only at each public wheel, without kickback or sudden energy release. Either module should be independently operable for research and sequential use by one person; two users may operate simultaneously only following independently validated isolation and guarding.

- Wheel A: automatic intake (guarded traction rollers are a candidate for investigation), opening, interior/exterior coating removal, separate collection of nonmetallic waste, feedstock acceptance, preliminary compaction and deposit into a contained intermediate buffer. Coating chemistry varies; do not assume the liner is polyurethane or peelable.
- Wheel B: accept independently qualified prepared material, controlled consolidation, product verification and dispensing. Distinguish simple compacted scrap from metallurgically bonded aluminum; no assumed bonding.
- Intermediate buffer: isolate each module and prevent cross-transmission of movement or hazardous energy. Require reviewed mechanical full/empty prevention, no access to hazardous material or moving parts, jam isolation, rejection segregation, material accounting, safe stopping and service-only recovery. A fault in either module must not expose the other operator to danger. No unverified load-bearing geometry or high-force fabrication.
- Progress: separate mechanical turn counters and stage indicators. Turning A must not mechanically advance B or vice versa; the buffer is a material handoff, not a shared hazardous drive.
- Capacity: measure independent cycle durations and buffer behavior before making throughput claims. Ideal steady-state throughput with two simultaneous operators is limited by the slower stage; compared with sequential operation, the ideal improvement is (tA+tB)/max(tA,tB), at most 2, excluding transfer, downtime and constraints. Do not infer a speedup or bonding success without measurements.
- Validation order: qualify A and B independently, use inert low-energy surrogates to study buffer interaction and simultaneous/uneven operation, then qualify the integrated machine with one credible full physical cycle, ten cycles and only subsequently endurance. Independent engineering and applicable public/home safety acceptance remain mandatory.

## R0.7 — two independent machines, CAD and physics workflow

Canonical names: Machine A / Input Machine; Machine B / Output Machine. Build and test separately. A accepts cans and produces a removable container of qualified prepared aluminum; B accepts independently characterized material. For early supervised tests use isolated manual transfer of a safe accepted feedstock container, not a mechanical connection. Later integration is optional. Use a shared handwheel and freely rotating grip concept, shared human-effort target (not a validated load), forward-only public motion, purely mechanical physical operation and replaceable subassemblies. This supersedes an integrated shared buffer as a requirement. Actual safe handoff, overload management and safeguarding remain engineering work.

### Reproduce
- With Python and CadQuery 2.8.0: run `python projects/cancycle/r07/generate_cad.py`. Outputs separate STEP space-claim assemblies and CAD mesh JSON. Twelve solids for A, eleven for B; both validated as CAD solids and round-tripped through STEP on 2026-12-14. Geometry is not load-rated, clearance-validated or a tooling design. All dimensions are illustrative.
- Run `python projects/cancycle/r07/material_benchmark.py` (standard library only). Six numerical checks passed for a dimensionless one-dimensional elastic-plastic material point. It is not calibrated aluminum, finite-element contact analysis or a prediction of machine force, bonding or safety.
- A standalone local HTML viewer was generated from CAD tessellations and the computed material-point curve; desktop/mobile Chromium content tests verified rotation, component visibility, A/B selection and no script errors. The viewer is not a machine simulation. Viewer generator and STEP binaries are local artifacts, not included in this commit.

Next engineering milestones: independent actual mechanisms and validated contact/large-deformation models. A requires thin-shell can handling and experimentally characterized liner adhesion/removal. B requires qualified screw/drive engineering, nonlinear structural/contact analysis with calibrated alloy behavior, measured feedstock compaction and metallurgical bonding evidence. Do not infer bonding from stress/strain or compaction alone. No machine safety or lifetime claim without physical validation, independent review and public-use acceptance. The project must not represent placeholder geometry or repeated state transitions as working mechanisms.

Reference tooling: CadQuery STEP assemblies (https://cadquery.readthedocs.io/en/latest/assy.html); CalculiX nonlinear FEA (https://calculix.de/); Abaqus/Explicit nonlinear contact and large-deformation simulation (https://www.3ds.com/products/simulia/abaqus/explicit). No external solver installation or license purchase authorized or performed.

## R0.8 — component-first redesign (current)

The owner explicitly releases R0.7 geometry as a constraint. Develop individual simple-machine mechanisms with independently testable motion and material-response evidence before selecting a final layout. Keep the canonical independent Machine A/Input Machine and Machine B/Output Machine, common handwheel concept, separate feedstock transfer, replaceable parts, entirely mechanical forward-only operation and strict household/public safety requirements. See [component options and evidence register](r08/component-options.md). No further placeholder-block assemblies or fictitious endurance progress.

## R0.9 — independent component laboratory (2026-12-14)

Open [component-lab.html](r09/component-lab.html) locally for two standalone inert-motion experiments. Machine A: opposed roller transport of a paper-like surrogate with a simplified assumed traction threshold, demonstrating motion versus slip. Machine B: guided screw-driven carriage with ideal normalized travel and soft-pad deformation; no actual screw/press sizing, metal loads, die geometry, or metal consolidation. Both controls are independent, forward-only models with finite travel and test-only reset. They do not implement the production mechanism, validate contact, or authorize fabrication.

Verification: JavaScript syntax check and ten core numerical model tests passed, including slip, forward-only state, finite travel, and pad response. The GitHub blob matches the tested local HTML. Browser local-file navigation was blocked; actual rendering and UI playback were not verified in this revision. Do not represent core tests as browser or physical tests.

Next candidate configurations: A, evaluate guarded rotary can-opening precedent and compare cylindrical versus flat-surface access for separately qualified coating-removal trials; B, compare independent qualified forming methods and characterize prepared alloy response, bonding, and voids. Existing opener patent US2647306A (https://patents.google.com/patent/US2647306A/en) and beverage-can thermomechanical study (https://doi.org/10.1080/25787616.2022.2158562) are references, not proof of a viable room-temperature CanCycle. Preserve all canonical module and safety requirements. No more placeholder whole-machine geometry, fake throughput, or autonomous authorization of hazardous physical tests.

## R0.10 — Machine C component development (2026-12-14)

Owner scope: Machine C is a secondary workstream within the same CanCycle development environment, not a separate scheduled task. Machines A / Input and B / Output remain primary. Preserve independent forward-only mechanical operation, shared handwheel/grip and effort philosophy, removable contained material handoffs, replaceable subassemblies, zero electronics in any eventual physical machine, and all earlier safety/physical-evidence gates. Earlier A decoating requirements remain a system requirement; C investigates a separate module without prematurely selecting which machine performs each preparation step. B continues research with independently characterized clean feedstock while C is unresolved.

| Component | Functional development contract | Evidence required before physical selection |
|---|---|---|
| C1 intake and isolation | Accept a traceable, contained batch from A; reject unsupported or uncertain feedstock; independent wheel, no transmitted hazardous energy. | Inert handoff and fault behavior; independent safety review. |
| C2 decoating | Investigate low-hazard surface access and nonabrasive coating detachment separately from loose-flake separation. Include lid, body, internal liner and exterior ink/varnish/sealant. | Qualified laboratory characterization of residual organics, metal loss and contained debris. No technique selected yet. |
| C3 classification | Compare enclosed rotary redistribution, gravity and mechanically driven air classification as conceptual alternatives. Keep separate metal-rich, polymer-rich and uncertain/reject streams. Size screening alone does not establish material identity; do not rely on a perfect density split. | Characterized samples, stream-specific mass and composition, recovery, purity, reject fraction, mass closure and uncertainty; no real mechanism settings inferred from synthetic scores. |
| C4 final wash | Compare dry-only baseline, plain water and mild aluminum-compatible pH-neutral aqueous cleaning as optional candidates. Separate the wash-water waste path from solid waste. Disinfection is optional, not proof of bonding readiness. | Residual organics, cleaner residue, corrosion and waste capture; qualified compatibility and safety review. No flammable alcohol bath, heat, hazardous acids/bases or uncontained waste. |
| C5 drain and dry | Isolated passive drainage and drying concepts; keep wet or uncertain material out of B. No powered heaters. | Residual moisture, recontamination, corrosion, retained liquid, elapsed time and independent acceptance method. |
| C6 acceptance and transfer | Distinguish the metal-rich classification stream from independently qualified clean/dry feedstock. Retain uncertain material; transfer only qualified feedstock through the established isolated removable container. | Independently reviewed cleanliness and moisture criteria, actual material characterization, rejection evidence, safe handoff and traceability. An entirely mechanical physical acceptance method remains unresolved. |

Research completion means independently inspectable component designs, qualified evidence and documented rejected alternatives, followed by engineering review; a drawn assembly or software test is not a complete physical machine. Continue A/B component development from R0.9 while incrementally researching C. Preserve every existing approval, cost, and safety hold. No new autonomous worker or separate project.

### C3 offline accounting benchmark

Run `python projects/cancycle/r010/separation_model.py` (Python standard library). Eight tests passed locally, including mass conservation, overlapping material classes, the reject/purity tradeoff, boundary rejection, empty product, absent metal, invalid inputs and no hardware release. The verified repository blob is `e09ac3de5af0a5cb9609ebef675207b56e3da3ab`.

The deliberately invented six-sample fixture yields the following accounting demonstration, NOT machine performance:

| Synthetic comparison | Metal recovery | Metal-stream purity | Total reject fraction |
|---|---:|---:|---:|
| Single decision boundary | 80% | 80% | 0% |
| Wider uncertain band | 50% | 100% | 50% |

Both conserve synthetic mass. No physical classifier settings, actual material response, coating removal or bonding are established. A nominally pure classified metal stream in this model is not verified clean metal. The next C increment is to compare cited detachment and sorting principles, establish a qualified measurement protocol for coating residue and classification, and reuse the existing trial evaluator for measured data when independently authorized. Dry/wet comparisons must separately account for water and cleaner so apparent wet mass does not inflate metal recovery. No new spending or physical fabrication authorized.

## Prototype sequence

| Stage | Physical deliverable | Advancement evidence |
|---|---|---|
| A | Non-load-bearing interaction demonstrator with inert surrogate and isolated progress display | Observed usability; stop/reset; backward-turn and interruption behavior; no hazardous processing |
| B | Supervised lab feedstock preparation research | Quantified residual coating and captured waste; measured aluminum loss; material traceability |
| C | Professionally guarded consolidation trials | Metallurgical bonding, cross sections, density, mechanical tests, actual energy and time; compare against known alloy reference |
| D | Integrated engineering prototype | Independent design review and verified fault containment, guarding, maintenance isolation and rejected-feedstock handling |
| E | Public/home pilot | Applicable local permissions, independent safety validation, accessible interface, abuse and lifecycle testing |

No stage authorizes the next by itself. No home metal-working or public installation before qualified engineering approval. Neither slower actuation nor an enclosure alone establishes safety. The system must not use a stored-energy burst. No geometry or force ratings are specified before engineering analysis.

The R0.1 demo is a static browser simulation, not a machine controller. Its turn count is arbitrary. An early physical demonstrator can use only a low-energy mock interaction and an inert output, clearly labeled. The actual product remains the original aluminum alloy; no assertion of elemental purity or suitability for structural uses.

## Reusable reproducibility workflow

Run from repository root with Python 3.10+ (standard library only):

```sh
python tools/evaluate_trial.py self-test
python tools/evaluate_trial.py evaluate projects/cancycle/trials/synthetic-demo.json
python tools/evaluate_trial.py compare trial-a.json trial-b.json
```

Each trial is an immutable JSON record (copy the synthetic example, change identifiers, and label actual observations as measured only when measured). Keep the protocol ID constant for comparable conditions, and record distinct trial IDs and revision IDs. Record masses in grams, elapsed time in seconds, whole turns, measurement uncertainty and optional measured work in joules. Product fraction is total product mass divided by total input mass; it is not aluminum purity or recovery efficiency. Record all waste and retained mass, and investigate closure errors. In evidence fields, reference actual independent records, not placeholders; software checks presence only. No software result is a safety approval.

Store test method, instrument and calibration details, feedstock composition, residual coating results, inspection records, failure reports, and independently reviewed safety evidence alongside measured trials. Keep original observations immutable. Use the same protocol to compare revisions, and change protocol ID when the procedure changes. Maintain a changelog with hypotheses, changes, test outcomes and reasons for rejection. Synthetic data must never be represented as physical outcomes.

Prioritize reliable cleanliness and bonding before speed; after that, compare measured cycle time, human energy, recovered mass and reject rate. Do not increase forces or speeds based on the bookkeeping tool. No hardware-control interface is included.

## Open research questions

- Can adherent cured coatings be removed and captured in a low-hazard enclosed process without generating airborne metal dust or significant material loss?
- Can real cleaned can alloy be bonded at room temperature with a suitable qualified process?
- Can a human-powered system achieve acceptable effort and cycle time with verified fault containment?
- Can the complete device satisfy both public-art accessibility and independent machinery safety requirements?

Each remains unverified. The 2022 can study used hot processes; the 2011 cold swarf study is not a proof of whole-can processing. See the root research charter for sources.
