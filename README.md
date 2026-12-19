# Jet Physics

This repository develops testable engineering hypotheses, reproducible analysis and clearly documented evidence. **Active focus: 3D printing**, as directed by the owner on December 19, 2026. CanCycle is canceled; its files and prior evidence are retained only as historical research, not as an approved physical machine or a fabrication guide. Slingfield remains on hold.

## Active development

Follow [issue #2](https://github.com/Johnetordoff/jet-physics/issues/2) for bounded printable-design validation, mesh integrity, units and dimensions, fit/tolerance fixtures, and reproducible printability evidence. Offline results do not establish physical print quality, structural strength, or printer compatibility. No hardware operation, purchases or fabrication without authorization.

## Archived CanCycle resources

| Resource | Purpose |
| --- | --- |
| [CanCycle requirements](projects/cancycle/README.md) | Historical mechanical operating requirements, research gates and acceptance evidence |
| [Browser demonstration](projects/cancycle/demo.html) | Offline interaction simulation, not hardware control |
| [Mechanical sequence model](projects/cancycle/mechanical-cycle.js) | State-machine model and deterministic checks |
| [Trial evaluation tool](tools/evaluate_trial.py) | Standard-library trial bookkeeping and comparison |
| [Synthetic example](projects/cancycle/trials/synthetic-demo.json) | Example trial record, not measured evidence |
| [Agent and contributor guide](AGENTS.md) | Development rules and verification |

### Historical reproducibility (offline; not an active development task)

Clone the repository, open the demo file locally in a browser, or run the documented deterministic checks from the repository root:

```sh
git clone https://github.com/Johnetordoff/jet-physics.git
cd jet-physics
python3 tools/evaluate_trial.py self-test
python3 tools/evaluate_trial.py evaluate projects/cancycle/trials/synthetic-demo.json
node projects/cancycle/mechanical-cycle.js
node --test projects/cancycle/demo.test.js
```

Python 3.10+ is documented for the evaluator. Node runs the sequence checks; no network services or physical apparatus are needed. Results of simulations and synthetic records do not validate physical safety or material bonding.

## Archived CanCycle R0.2 — entirely mechanical aluminum recycling sculpture

**Canceled December 19, 2026.** The following is preserved for provenance. It does not authorize further CanCycle work.

Goal: insert one empty beverage can, turn a handwheel with visible progress, and collect a smooth, genuinely consolidated aluminum-alloy piece. Automatically segregate interior liner, exterior coatings and sealant into contained waste. No melting, acid, plasma, fine combustible metal powder, or abrupt stored-energy release. Home/public use is a **future acceptance target**, not an established capability.

The physical machine must be entirely mechanical, including forward-only handwheel, retained cycle position, automatic sequential preparation/consolidation/reset, a mechanical progress indicator and independent mechanical safeguarding. No electricity or electronic parts. See `projects/cancycle/README.md` for binding R0.2 requirements; offline software is for research only.

### Research pipeline

1. Record feedstock, material provenance, assumptions and revision.
2. Test input/output ergonomics with a non-load-bearing surrogate (no metal-forming tooling).
3. Develop and verify low-hazard automatic decoating; quantify organic residue and capture all waste. No unvalidated cutting, abrasion or chemical treatment at home.
4. Partner with a qualified materials laboratory to evaluate consolidation using professionally rated and guarded equipment. Record actual effort, cycle time, yield, material tests and failure modes.
5. Check density, coating contamination and independent metallurgical bonding evidence; density alone is not evidence of bonding.
6. Compare measured revisions with the same test protocol; retain failures and uncertainty. Do not replace measured results with estimates.
7. Require independent engineering review, applicable machinery/public-installation compliance and physical abuse/fault testing before any public or domestic metal processing.

The initial public-facing interface is deliberately isolated from hazardous processing. The first physical demonstrator is a low-energy interaction mockup with inert surrogate output; never represent it as recycling metal. The actual scrap-processing module remains a laboratory research dependency. A recyclable scrap compact is not equivalent to a bonded engineering material.

### Safety requirements

No claim of zero risk. Foreseeable misuse: fingers in openings, reverse/fast cranking, jam, wet or sealed cans, incorrect objects, vandalism, child use, maintenance, stored energy and component failure. Require independently verified safeguards, contained debris, fail-safe stopping, no accessible sharp edges or pinch points, service isolation, and safe product handling. Turn count is a progress indicator, not a safety control or proof of bonding. No load-bearing construction dimensions or actuator settings are released by R0.1.

### Evidence

- Beverage-can thermomechanical consolidation (2022), DOI 10.1080/25787616.2022.2158562: demonstrated hot consolidation; cold public operation not established.
- Cold extrusion/rolling of machining swarf (2011), https://www.sciencedirect.com/science/article/pii/S0924013611001804: different feedstock, residual voids and lower ductility; not proof of an all-cold can recycler.
- PNNL ShAPE (2024), https://www.pnnl.gov/publications/metal-scrap-upcycling-shear-assisted-processing-and-extrusion-shape
- OSHA machine guarding guidance (workplace reference, not public-installation certification): https://www.osha.gov/etools/machine-guarding/introduction

### Development conventions

Use deterministic tools, versioned data, no external runtime dependencies where feasible, tests, recorded evidence, and explicit safety gates. Software simulations must never actuate a real machine or imply certification. Keep the project separate from unrelated physics work. No paid services or fabrication orders without authorization.
