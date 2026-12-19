"""Reproducible, offline trial bookkeeping. Never controls hardware."""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction
from pathlib import Path
from typing import Any

REQUIRED_EVIDENCE = (
    "decoating", "waste_containment", "bonding", "material_quality",
    "fault_testing", "independent_safety_review",
)


def number(record: dict[str, Any], key: str) -> float:
    value = record.get(key)
    if type(value) not in (int, float) or value < 0:
        raise ValueError(f"{key}: expected a finite nonnegative number")
    try:
        converted = float(value)
    except OverflowError as exc:
        raise ValueError(f"{key}: outside the supported numeric range") from exc
    if not math.isfinite(converted):
        raise ValueError(f"{key}: expected a finite nonnegative number")
    if type(value) is int and converted != value:
        raise ValueError(f"{key}: cannot represent this integer exactly")
    return converted


def trial_group(record: dict[str, Any]) -> tuple[str, str]:
    kind = record.get("kind")
    if kind not in ("simulated", "measured"):
        raise ValueError("kind: simulated or measured required")
    protocol = record.get("protocol_id")
    if not isinstance(protocol, str) or not protocol.strip():
        raise ValueError("protocol_id: required nonempty string")
    return kind, protocol


def evaluate(record: dict[str, Any]) -> dict[str, Any]:
    for key in ("trial_id", "revision"):
        if not isinstance(record.get(key), str) or not record[key].strip():
            raise ValueError(f"{key}: required nonempty string")
    kind, protocol = trial_group(record)
    m_in = number(record, "input_g")
    if m_in <= 0:
        raise ValueError("input_g must be positive")
    product = number(record, "product_g")
    waste = number(record, "waste_g")
    retained = number(record, "retained_g")
    uncertainty = number(record, "mass_uncertainty_g")
    turns = number(record, "turns")
    if not turns.is_integer():
        raise ValueError("turns must be a whole number")
    seconds = number(record, "elapsed_s")
    work = number(record, "measured_work_j") if "measured_work_j" in record else None
    # Compare the reported decimal values before rounding for presentation.
    # Subtracting binary floats can flip decisions at the uncertainty boundary.
    gap = Fraction(str(m_in)) - sum(Fraction(str(m)) for m in (product, waste, retained))
    evidence = record.get("evidence", {})
    if not isinstance(evidence, dict):
        raise ValueError("evidence must be an object")
    missing = [
        key for key in REQUIRED_EVIDENCE
        if not isinstance(evidence.get(key), str) or not evidence[key].strip()
    ]
    closed = abs(gap) <= Fraction(str(uncertainty))
    return {
        "trial_id": record["trial_id"],
        "revision": record["revision"],
        "protocol_id": protocol,
        "kind": kind,
        "gross_product_fraction": round(product / m_in, 6),
        "mass_balance_gap_g": float(round(gap, 6)),
        "within_reported_uncertainty": closed,
        "turns": int(turns),
        "elapsed_s": seconds,
        "turns_per_minute": round(60 * turns / seconds, 3) if seconds else None,
        "measured_work_j": work if kind == "measured" else None,
        "missing_evidence": missing,
        "review_ready": kind == "measured" and closed and not missing,
        "hardware_release": "NOT AUTHORIZED: independent engineering approval required",
    }


def load(path: str) -> dict[str, Any]:
    record = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(record, dict):
        raise ValueError("trial must be a JSON object")
    return record


def compare(records: list[dict[str, Any]]) -> dict[str, Any]:
    if len(records) < 2:
        raise ValueError("compare requires at least two trials")
    if len({trial_group(r) for r in records}) != 1:
        raise ValueError("do not compare unlike protocols or simulated and measured data")
    results = [evaluate(r) for r in records]
    if len({r["trial_id"].strip() for r in results}) != len(results):
        raise ValueError("duplicate trial_id: each trial must have a distinct identifier")
    return {"trials": results, "note": "Descriptive metrics only; no safety or bonding inference."}


def self_test() -> None:
    from unittest import TestCase, TextTestRunner, defaultTestLoader

    class Tests(TestCase):
        def setUp(self) -> None:
            self.trial = dict(trial_id="demo", revision="R0.1", protocol_id="mock-v1",
                              kind="simulated", input_g=13, product_g=11,
                              waste_g=1, retained_g=1, mass_uncertainty_g=0.1,
                              turns=30, elapsed_s=60, evidence={})

        def test_mass(self) -> None:
            result = evaluate(self.trial)
            self.assertTrue(result["within_reported_uncertainty"])
            self.assertEqual(result["gross_product_fraction"], round(11 / 13, 6))

        def test_uncertainty_is_inclusive_and_order_independent(self) -> None:
            for value, expected_gap in ((0.9, 0.1), (1.1, -0.1)):
                for waste, retained in ((value, 1), (1, value)):
                    with self.subTest(waste=waste, retained=retained):
                        result = evaluate(dict(self.trial, waste_g=waste, retained_g=retained))
                        self.assertEqual(result["mass_balance_gap_g"], expected_gap)
                        self.assertTrue(result["within_reported_uncertainty"])

        def test_gap_comparison_precedes_display_rounding(self) -> None:
            result = evaluate(dict(self.trial, waste_g=0.89999999))
            self.assertEqual(result["mass_balance_gap_g"], 0.1)
            self.assertFalse(result["within_reported_uncertainty"])

        def test_simulation_cannot_release(self) -> None:
            self.trial["evidence"] = dict.fromkeys(REQUIRED_EVIDENCE, "placeholder")
            self.assertFalse(evaluate(self.trial)["review_ready"])

        def test_missing_evidence(self) -> None:
            self.trial["kind"] = "measured"
            self.assertFalse(evaluate(self.trial)["review_ready"])

        def test_bad_mass(self) -> None:
            self.trial["product_g"] = -1
            with self.assertRaises(ValueError):
                evaluate(self.trial)

        def test_unclosed_mass(self) -> None:
            self.trial.update(kind="measured", product_g=9)
            self.trial["evidence"] = dict.fromkeys(REQUIRED_EVIDENCE, "placeholder")
            self.assertFalse(evaluate(self.trial)["review_ready"])

        def test_duplicate_trial_id(self) -> None:
            other = dict(self.trial, trial_id="other")
            for duplicate in (self.trial, dict(self.trial, trial_id=" demo ", revision="R0.2")):
                with self.assertRaisesRegex(ValueError, "duplicate trial_id"):
                    compare([self.trial, other, duplicate])

        def test_comparison_preserves_trial_order(self) -> None:
            other = dict(self.trial, trial_id="another", revision="R0.2")
            result = compare([self.trial, other])
            self.assertEqual([r["trial_id"] for r in result["trials"]], ["demo", "another"])

        def test_mixed_protocol(self) -> None:
            with self.assertRaises(ValueError):
                compare([self.trial, dict(self.trial, trial_id="other", protocol_id="different")])

        def test_mixed_kind(self) -> None:
            with self.assertRaises(ValueError):
                compare([self.trial, dict(self.trial, trial_id="other", kind="measured")])

        def test_zero_elapsed(self) -> None:
            self.trial["elapsed_s"] = 0
            self.assertIsNone(evaluate(self.trial)["turns_per_minute"])

        def test_review_is_not_release(self) -> None:
            self.trial["kind"] = "measured"
            self.trial["evidence"] = dict.fromkeys(REQUIRED_EVIDENCE, "placeholder")
            result = evaluate(self.trial)
            self.assertTrue(result["review_ready"])
            self.assertIn("NOT AUTHORIZED", result["hardware_release"])

        def test_invalid_comparison_fields(self) -> None:
            for key in ("kind", "protocol_id"):
                for value in ([], {}):
                    other = dict(self.trial, trial_id="other", **{key: value})
                    with self.subTest(key=key, value=value):
                        with self.assertRaisesRegex(ValueError, key):
                            compare([self.trial, other])

        def test_nonfinite(self) -> None:
            self.trial["input_g"] = float("nan")
            with self.assertRaises(ValueError):
                evaluate(self.trial)

        def test_integer_range(self) -> None:
            for value in (2**53 + 1, 10**325):
                with self.subTest(value=value):
                    with self.assertRaisesRegex(ValueError, "turns"):
                        evaluate(dict(self.trial, turns=value))

        def test_out_of_range_result_is_a_cli_error(self) -> None:
            import subprocess
            import sys
            import tempfile

            with tempfile.TemporaryDirectory() as tmp:
                path = Path(tmp) / "trial.json"
                path.write_text(json.dumps(dict(self.trial, elapsed_s=1e-310)), encoding="utf-8")
                proc = subprocess.run(
                    [sys.executable, __file__, "evaluate", str(path)],
                    text=True, capture_output=True,
                )
            self.assertEqual(proc.returncode, 2)
            self.assertEqual(proc.stdout, "")
            self.assertIn("error:", proc.stderr)
            self.assertNotIn("Traceback", proc.stderr)

    result = TextTestRunner(verbosity=2).run(defaultTestLoader.loadTestsFromTestCase(Tests))
    if not result.wasSuccessful():
        raise SystemExit(1)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("self-test")
    one = sub.add_parser("evaluate")
    one.add_argument("trial")
    many = sub.add_parser("compare")
    many.add_argument("trials", nargs="+")
    args = parser.parse_args()
    if args.command == "self-test":
        self_test()
        return
    try:
        result = evaluate(load(args.trial)) if args.command == "evaluate" else compare(
            [load(path) for path in args.trials]
        )
        output = json.dumps(result, indent=2, allow_nan=False)
    except (ValueError, KeyError, OSError, OverflowError) as exc:
        parser.error(str(exc))
    print(output)


if __name__ == "__main__":
    main()
