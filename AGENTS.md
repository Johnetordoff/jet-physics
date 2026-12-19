# AGENTS.md — Jet Physics

## Active owner direction (December 19, 2026)

CanCycle is canceled; preserve historical source and evidence without developing, retesting or fabricating it. Slingfield remains on hold. Work on 3D printing only, following [issue #2](https://github.com/Johnetordoff/jet-physics/issues/2). Use reproducible offline geometry/printability checks and verified dimensions; no actual printer operation, paid services or purchases without authorization. The remaining CanCycle-specific instructions below apply only as historical records and do not authorize new work.

Read [README.md](README.md) and the relevant project charter before changing anything. For CanCycle, [R0.2 requirements](projects/cancycle/README.md) supersede earlier electronic-control concepts.

## Repository map

- `projects/cancycle/demo.html`: offline browser interaction model.
- `projects/cancycle/mechanical-cycle.js`: forward-only state-machine model and checks.
- `projects/cancycle/trials/`: trial data; distinguish measured from synthetic.
- `tools/evaluate_trial.py`: reusable standard-library trial validation and comparison.

## Engineering and evidence rules

Prefer deterministic, offline tools and narrow changes without new runtime dependencies. Record units, protocol, revision, instrument/calibration, uncertainty and data provenance. Preserve original observations; do not overwrite failures or replace measured results with estimates. Compare only matching protocols; distinguish fraction of product mass from purity and metallurgical bonding.

The physical CanCycle concept is unvalidated. Software must not actuate hardware or claim machine certification. No public or domestic metal processing, hazardous fabrication detail, or physical trial escalation on the strength of a simulation. Follow project safety gates and qualified independent review. The first interaction mockup uses inert material and low energy; no real processing. No paid services or fabrication orders without authorization.

## Checks (repository root)

```sh
python3 tools/evaluate_trial.py self-test
python3 tools/evaluate_trial.py evaluate projects/cancycle/trials/synthetic-demo.json
node projects/cancycle/mechanical-cycle.js
node --test projects/cancycle/demo.test.js
```

Report exact checks run and results, revision, changed hypotheses and next evidence needed. Avoid presenting synthetic data as measured results. Keep unrelated physics efforts in their own project directories. Do not grant reuse rights absent an applicable license; this repository currently has no root license file.
