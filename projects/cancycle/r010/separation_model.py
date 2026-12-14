"""Offline classification of inert synthetic samples; not a machine model."""
from __future__ import annotations

from dataclasses import dataclass
from math import isfinite
from typing import Literal
import unittest

Material = Literal["metal", "polymer"]
Stream = Literal["metal", "polymer", "reject"]


@dataclass(frozen=True)
class Sample:
    material: Material
    mass: float  # arbitrary mass units
    score: float  # invented classifier response, not a physical setting

    def __post_init__(self) -> None:
        if self.material not in ("metal", "polymer"):
            raise ValueError("unknown synthetic material")
        if not isfinite(self.mass) or self.mass <= 0:
            raise ValueError("mass must be finite and positive")
        if not isfinite(self.score):
            raise ValueError("score must be finite")


def classify(score: float, low: float, high: float) -> Stream:
    if not all(map(isfinite, (score, low, high))) or low > high:
        raise ValueError("invalid classifier interval")
    if score < low:
        return "polymer"
    if score > high:
        return "metal"
    return "reject"


def evaluate(samples: tuple[Sample, ...], low: float, high: float) -> dict:
    if not samples:
        raise ValueError("no samples")
    if not all(map(isfinite, (low, high))) or low > high:
        raise ValueError("invalid classifier interval")
    masses = {stream: {"metal": 0.0, "polymer": 0.0}
              for stream in ("metal", "polymer", "reject")}
    for sample in samples:
        masses[classify(sample.score, low, high)][sample.material] += sample.mass
    feed = {material: sum(s.mass for s in samples if s.material == material)
            for material in ("metal", "polymer")}
    accepted = sum(masses["metal"].values())
    total = sum(feed.values())
    return {"kind": "synthetic", "masses": masses,
            "metal_recovery": masses["metal"]["metal"] / feed["metal"] if feed["metal"] else None,
            "metal_stream_purity": masses["metal"]["metal"] / accepted if accepted else None,
            "reject_fraction": sum(masses["reject"].values()) / total,
            "mass_balance_error": total - sum(sum(m.values()) for m in masses.values()),
            "physical_release": False}


# Deliberately overlapping synthetic scores: no claim of physical separability.
FIXTURE = (Sample("metal", 5, 0.85), Sample("metal", 3, 0.6),
           Sample("metal", 2, 0.35), Sample("polymer", 2, 0.15),
           Sample("polymer", 1, 0.55), Sample("polymer", 1, 0.7))


class Tests(unittest.TestCase):
    def test_three_stream_mass_conservation(self) -> None:
        self.assertAlmostEqual(evaluate(FIXTURE, 0.4, 0.75)["mass_balance_error"], 0)

    def test_overlap_not_perfect(self) -> None:
        self.assertLess(evaluate(FIXTURE, 0.5, 0.5)["metal_stream_purity"], 1)

    def test_reject_tradeoff(self) -> None:
        baseline = evaluate(FIXTURE, 0.5, 0.5)
        reject = evaluate(FIXTURE, 0.3, 0.75)
        self.assertGreater(reject["metal_stream_purity"], baseline["metal_stream_purity"])
        self.assertLess(reject["metal_recovery"], baseline["metal_recovery"])
        self.assertGreater(reject["reject_fraction"], 0)

    def test_boundary_rejected(self) -> None:
        self.assertEqual(classify(0.3, 0.3, 0.75), "reject")
        self.assertEqual(classify(0.75, 0.3, 0.75), "reject")

    def test_empty_accepted_stream(self) -> None:
        self.assertIsNone(evaluate(FIXTURE, 0, 1)["metal_stream_purity"])

    def test_absent_metal(self) -> None:
        self.assertIsNone(evaluate((Sample("polymer", 1, 0.1),), 0.3, 0.75)["metal_recovery"])

    def test_invalid(self) -> None:
        with self.assertRaises(ValueError):
            Sample("metal", -1, 0.5)
        with self.assertRaises(ValueError):
            evaluate(FIXTURE, 1, 0)
        with self.assertRaises(ValueError):
            classify(float("nan"), 0, 1)

    def test_never_releases_hardware(self) -> None:
        self.assertFalse(evaluate(FIXTURE, 0.3, 0.75)["physical_release"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
