# CanCycle R0.1

## Intended user experience

A person inserts an empty can, turns an accessible, rounded handwheel, sees progress, and receives one smooth-edged aluminum-alloy piece. One separate service-only waste container captures removed internal/external coatings and sealant. A failed cleanliness, bonding or safety check must cause rejection, never a success indication. No user access to sharp edges, debris, moving tooling or hazardous energy.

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
