"""CanCycle R0.7: illustrative CAD space claim, not load-bearing design."""
from __future__ import annotations

import json
from pathlib import Path

import cadquery as cq

OUT = Path(__file__).resolve().parent
# Arbitrary display units; not engineering dimensions, tolerances, or ratings.
COLORS = {"shell": "#61788b", "wheel": "#384c5b", "metal": "#b9c7d3",
          "prep": "#638e7e", "waste": "#b89262", "form": "#637fb0", "gap": "#d5a961"}


def box(w: float, d: float, h: float, x: float, y: float, z: float) -> cq.Shape:
    return cq.Workplane("XY").box(w, d, h).translate((x, y, z)).val()


def cylinder(r: float, length: float, x: float, y: float, z: float,
             axis: tuple[float, float, float] = (0, 0, 1)) -> cq.Shape:
    return cq.Solid.makeCylinder(r, length, cq.Vector(x, y, z), cq.Vector(*axis))


def machine(which: str) -> list[tuple[str, cq.Shape, str]]:
    if which not in ("A", "B"):
        raise ValueError(which)
    # The open display shell is only a spatial placeholder, NOT a protective guard.
    common = [("base_envelope", box(90, 70, 8, 0, 0, 4), "shell"),
              ("rear_envelope", box(90, 4, 108, 0, 33, 62), "shell"),
              ("service_side_envelope", box(4, 60, 108, -43, 0, 62), "shell"),
              ("common_handwheel_display", cylinder(23, 5, 0, -42, 75, (0, 1, 0)), "wheel"),
              ("rotating_grip_display", cylinder(3.5, 12, 15, -54, 88, (0, 1, 0)), "metal"),
              ("mechanical_indicator_envelope", box(30, 4, 11, 0, -32, 108), "metal")]
    if which == "A":
        modules = [("intake_envelope", box(39, 32, 15, 0, 5, 105), "prep"),
                   ("opening_research_envelope", box(49, 40, 15, 0, 6, 85), "prep"),
                   ("decoating_UNRESOLVED_envelope", box(49, 40, 20, 0, 6, 63), "gap"),
                   ("precompaction_research_envelope", box(49, 40, 15, 0, 6, 42), "prep"),
                   ("waste_container_envelope", box(22, 26, 20, -27, 0, 20), "waste"),
                   ("removable_feedstock_bucket_envelope", box(37, 30, 20, 18, 1, 20), "metal")]
    else:
        modules = [("prepared_feedstock_hopper_envelope", box(47, 36, 18, 0, 7, 105), "form"),
                   ("transfer_research_envelope", box(40, 33, 15, 0, 7, 84), "form"),
                   ("lead_screw_research_space_claim", box(28, 31, 21, 0, 7, 63), "gap"),
                   ("consolidation_UNRESOLVED_envelope", box(54, 41, 23, 0, 7, 37), "gap"),
                   ("output_collection_envelope", box(45, 34, 12, 0, 0, 14), "metal")]
    return common + modules


def mesh(parts: list[tuple[str, cq.Shape, str]]) -> list[dict]:
    result = []
    for name, shape, color in parts:
        if not shape.isValid() or shape.Volume() <= 0:
            raise ValueError(f"Invalid CAD solid: {name}")
        vertices, faces = shape.tessellate(0.8, 0.25)
        result.append(dict(name=name, color=COLORS[color],
                           vertices=[[round(v.x, 4), round(v.y, 4), round(v.z, 4)] for v in vertices],
                           faces=[list(f) for f in faces]))
    return result


def export(which: str) -> list[dict]:
    parts = machine(which)
    assembly = cq.Assembly(name=f"Machine_{which}_NONFABRICATION_CONCEPT")
    for name, solid, color in parts:
        assembly.add(solid, name=name, color=cq.Color(COLORS[color]))
    path = OUT / f"Machine-{which}-concept.step"
    assembly.export(str(path))
    readback = cq.importers.importStep(str(path)).val()
    if not readback.isValid() or len(readback.Solids()) != len(parts):
        raise RuntimeError(f"STEP round-trip failed: {which}")
    print(f"{which}: {len(parts)} named solids; STEP round-trip passed")
    return mesh(parts)


def main() -> None:
    data = {which: export(which) for which in ("A", "B")}
    (OUT / "cad_mesh.json").write_text(json.dumps(data, separators=(",", ":")), encoding="utf-8")


if __name__ == "__main__":
    main()
