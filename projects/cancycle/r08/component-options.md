# CanCycle R0.8 — component-first research register
Date: 2026-12-14

R0.7 exterior geometry is not a design constraint. Keep Machine A / Input Machine and Machine B / Output Machine independent, with manual transfer of qualified feedstock in a removable container for supervised trials. Shared handwheel and human-effort concept, forward-only public rotation, no electronics, replaceable modules. No fabrication approval or load-bearing design.

| Function | Candidate families | First evidence needed |
|---|---|---|
| A: intake and opening | commercial rotary can-opening principle; compliant traction rollers | independently review applicability to thin beverage-can rims, capture lid/body, eliminate exposed edges and pinch hazards |
| A: expose coated surfaces | cylindrical handling versus opening/flattening | compare accessible surface coverage and waste capture; use inert sheet surrogate first |
| A: decoating | enclosed mechanical cleaning concepts; detachable test fixture | measure residue and alloy loss in qualified facility, assess debris/combustible dust, reject if household safety ceiling cannot be met |
| A: collection | removable segregated containers; gravity handoff | traceability, no mixed waste, accessible safe handling with inert surrogate |
| B: forming | professionally rated guarded press; cold extrusion versus rolling | measured actual prepared feedstock response, density, metallography, mechanical testing and uncertainty; no press capacity or tooling geometry selected |
| Common: handwheel interface | rotating grip; one-way input; mechanical counter | non-load-bearing motion test, forward-only and stop behavior; independent overload/isolation design later |
| Common: motion conversion | crank-slider, cam/follower, screw/nut principle | dimensionless/inert kinematics only; choose separately for each purpose after requirements |

## Evidence and decisions
- Rotary opening is an established mechanical principle, e.g. US4833783A and EP1156010A1. It does not establish reliable beverage-can handling in this machine.
- Chiba et al. 2011, https://doi.org/10.1016/j.jmatprotec.2011.06.010: cold extrusion of aluminum machining swarf showed bonding but voids and reduced ductility; not evidence of all-cold can recycling. Subsequent rolling in the study included an annealing stage, so do not claim all-cold success.
- EPA cleaning guidance https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=50000A3J.TXT documents mechanical coating removal in industrial settings; no inference of domestic safety or suitability for thin cans. Dry abrasive dust, sharp tools, hazardous chemicals and plasma are not accepted shortcuts.
- No measured successful decoating or metal consolidation exists for CanCycle.

## Iteration rule
For each run, pick one unresolved component; compare candidate principles; create independently inspectable geometry or a bounded numerical/inert-motion model where useful; record what was actually tested, assumptions, limits, failures, and decision. Do not redraw boxes or report hypothetical throughput as progress. Keep the R0.7 CAD as an archived space claim only. No need to preserve its geometry. Build component libraries and repeatable tests rather than whole-machine mockups. Use one verified full physical cycle before considering ten-cycle and endurance testing. Any real metal handling/processing, load-bearing design and public use require appropriately qualified engineering and validation, not autonomous authorization. No new spending. No unsafe home trials.
