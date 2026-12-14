"""Dimensionless 1-D elastoplastic material-point benchmark; no machine loads."""
from __future__ import annotations

import json
from pathlib import Path

OUT = Path(__file__).resolve().parent


def solve(strains: list[float], stiffness: float = 100.0,
          initial_yield: float = 1.0, hardening: float = 2.0) -> list[dict]:
    """Small-strain associated plasticity with linear isotropic hardening.

    Arbitrary normalized parameters, not a calibrated aluminum alloy model.
    Stress/strain use a sign convention of positive compression.
    """
    if stiffness <= 0 or initial_yield <= 0 or hardening < 0:
        raise ValueError("Invalid model parameters")
    plastic = accumulated = 0.0
    result = []
    for strain in strains:
        trial = stiffness * (strain - plastic)
        gap = abs(trial) - (initial_yield + hardening * accumulated)
        if gap > 0:
            increment = gap / (stiffness + hardening)
            plastic += increment if trial >= 0 else -increment
            accumulated += increment
        stress = stiffness * (strain - plastic)
        assert abs(stress) <= initial_yield + hardening * accumulated + 1e-10
        result.append(dict(strain=strain, stress=stress, plastic_strain=plastic,
                           accumulated_plastic_strain=accumulated))
    return result


def path(segments: list[float], intervals: int) -> list[float]:
    return [segments[0]] + [a + (b-a)*i/intervals for a,b in zip(segments, segments[1:])
                             for i in range(1, intervals+1)]


def main() -> None:
    e, y, h = 100., 1., 2.
    peak = 0.06
    peak_plastic = (e*peak-y)/(e+h)
    history = [0., peak, peak_plastic, 0.09]
    coarse = solve(path(history, 20), e, y, h)
    fine = solve(path(history, 200), e, y, h)
    first_peak, unloaded = fine[200], fine[400]
    checks = {
        "elastic_response": abs(solve([0.005])[0]["stress"]-0.5)<1e-12,
        "analytic_first_peak": abs(first_peak["plastic_strain"]-peak_plastic)<1e-12,
        "unloads_to_zero_stress": abs(unloaded["stress"])<1e-10,
        "permanent_deformation": unloaded["plastic_strain"]>0,
        "hardening_on_reload": fine[-1]["stress"]>first_peak["stress"],
        "increment_refinement": abs(coarse[-1]["stress"]-fine[-1]["stress"])<1e-10,
    }
    assert all(checks.values()), checks
    report = {"model":"dimensionless material point; illustrative parameters, not aluminum calibration",
              "parameters":{"elastic_stiffness":e,"initial_yield":y,"hardening":h},
              "checks":checks,"first_peak":first_peak,"unloaded":unloaded,"final":fine[-1],
              "curve":fine,"limits":["no contact geometry","no oxide or polymer","no bonding",
                                       "no forces, machine loads, stress certification or fatigue"]}
    (OUT/"material-benchmark.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
    print(json.dumps({"checks":checks,"first_peak":first_peak,"unloaded":unloaded,"final":fine[-1]},indent=2))


if __name__=="__main__":
    main()
