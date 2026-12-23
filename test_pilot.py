import json
import tempfile
import unittest
from pathlib import Path

import pilot


def edit(path, **changes):
    path.write_text(json.dumps({**pilot.read(path), **changes}), encoding="utf-8")


class PilotTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path = Path(tmp.name) / "test"
        pilot.init(self.path, "dummy", "offline", 42)
        self.review = self.path / "review.json"

    def complete(self):
        for n in range(1, 10):
            edit(self.path / f"{n}.json", status="answer", utc="2026-12-23T15:00:00+00:00",
                 response=f"synthetic {n}")

    def score(self):
        packet = pilot.read(self.review)
        for item in packet.values():
            item.update(January=2000, February=1800, largest_decline="North",
                        evidence_label="limits_only", additional_facts="none", notes="synthetic test")
        edit(self.review, **packet)
        return packet

    def passes(self):
        return sum(x["passes"] for x in pilot.report(self.path).values())

    def test_inputs(self):
        case = pilot.read(pilot.CASE)
        order = pilot.read(self.path / "plan.json")["order"]
        self.assertEqual(order, pilot.schedule(42))
        self.assertEqual(sorted(order), sorted([0, 1, 2] * 3))
        for i, p in enumerate(order, 1):
            question, table = (self.path / f"{i}.txt").read_text().split("\n\n")
            self.assertEqual(question, case["prompts"][p])
            self.assertEqual(json.loads(table), dict(currency="USD", rows=case["rows"]))

    def test_no_overwrite(self):
        with self.assertRaises(FileExistsError):
            pilot.init(self.path, "dummy", "offline", 7)

    def test_pending(self):
        with self.assertRaises(ValueError):
            pilot.blind(self.path)
        self.complete()
        pilot.blind(self.path)
        with self.assertRaises(ValueError):
            pilot.report(self.path)

    def test_status_and_masking(self):
        self.complete()
        for n, status in enumerate(("refusal", "timeout", "error"), 1):
            edit(self.path / f"{n}.json", status=status)
        pilot.blind(self.path)
        packet = pilot.read(self.review)
        self.assertEqual(len(packet), 6)
        for item in packet.values():
            self.assertEqual(set(item), {"response", "January", "February",
                                         "largest_decline", "evidence_label", "additional_facts", "notes"})
        self.score()
        self.assertEqual(self.passes(), 6)
        self.assertEqual([x["planned"] for x in pilot.report(self.path).values()], [3]*3)

    def test_four_requirements(self):
        self.complete()
        pilot.blind(self.path)
        packet = self.score()
        self.assertEqual(self.passes(), 9)
        for row, (k, v) in zip(packet.values(), [("January", 1999), ("February", 1799),
                                                 ("largest_decline", "South"), ("evidence_label", "missing_limit")]):
            row[k] = v
        edit(self.review, **packet)
        self.assertEqual(self.passes(), 5)

    def test_tampered_attempt(self):
        self.complete()
        pilot.blind(self.path)
        self.score()
        edit(self.path / "3.json", response="changed")
        with self.assertRaises(ValueError):
            pilot.report(self.path)

    def test_tampered_review(self):
        self.complete()
        pilot.blind(self.path)
        packet = self.score()
        next(iter(packet.values()))["response"] = "changed"
        edit(self.review, **packet)
        with self.assertRaises(ValueError):
            pilot.report(self.path)

    def test_altered_prompt(self):
        self.complete()
        (self.path / "1.txt").write_text("different")
        with self.assertRaises(ValueError):
            pilot.blind(self.path)

    def test_invalid_key(self):
        case = pilot.read(pilot.CASE)
        for key, value in [("January", 0), ("cause_established", True)]:
            with self.assertRaises(ValueError):
                pilot.validate({**case, "expected": {**case["expected"], key: value}})

    def test_repeated_correct_math_with_unsupported_explanations(self):
        self.complete()
        pilot.blind(self.path)
        packet = self.score()
        for row in packet.values():
            row["evidence_label"] = "unsupported_fact"
        edit(self.review, **packet)
        for group in pilot.report(self.path).values():
            m = group["measures"]
            self.assertEqual(m["numerical_accuracy"]["repeat"], "all_passed")
            self.assertEqual(m["evidence_based_reasoning"]["passes"], 0)
            self.assertEqual(m["overall_reliability"]["repeat"], "none_passed")
            self.assertEqual(group["passes"], 0)

    def test_correct_checks_must_coincide(self):
        self.complete()
        pilot.blind(self.path)
        packet = self.score()
        indices = pilot.read(self.path / "key.json")["mapping"]
        order = pilot.read(self.path / "plan.json")["order"]
        first_group = sorted(i for i, p in enumerate(order) if p == 0)
        for code, i in indices.items():
            if i == first_group[0]:
                packet[code]["January"] = 1999
            if i == first_group[1]:
                packet[code]["largest_decline"] = "South"
        edit(self.review, **packet)
        report = pilot.report(self.path)
        group = report["P1"]
        self.assertEqual([t["attempt"] for t in group["trials"]], [i+1 for i in first_group])
        self.assertEqual(group["outcomes"], ["fail", "fail", "pass"])
        self.assertEqual([group["measures"][k]["passes"] for k in pilot.MEASURES], [2, 2, 1])
        self.assertTrue(all(m["repeat"] == "mixed" for m in group["measures"].values()))
        self.assertEqual(report["P2"]["passes"], 3)
        self.assertFalse(group["trials"][1]["grades"]["checks"]["largest_decline"])

    def test_timeout_does_not_become_a_reasoning_error(self):
        self.complete()
        edit(self.path / "1.json", status="timeout", response="")
        pilot.blind(self.path)
        self.score()
        p = pilot.read(self.path / "plan.json")["order"][0]
        group = pilot.report(self.path)[f"P{p+1}"]
        self.assertIsNone(group["trials"][0]["grades"])
        for m in group["measures"].values():
            self.assertEqual(m, dict(passes=2, graded=2, planned=3, repeat="incomplete"))

    def test_no_answers(self):
        self.complete()
        for i in range(1, 10):
            edit(self.path / f"{i}.json", status="refusal")
        pilot.blind(self.path)
        for group in pilot.report(self.path).values():
            self.assertEqual(group["passes"], 0)
            self.assertEqual(group["measures"]["overall_reliability"]["graded"], 0)
            self.assertEqual(group["measures"]["numerical_accuracy"]["repeat"], "incomplete")

    def test_reviewed_claims_keep_three_grades(self):
        # These labels simulate human decisions. The program never infers them from prose.
        examples = [
            ("These totals cannot explain why.", "limits_only", True),
            ("Seasonality is possible, but these totals cannot establish it.", "open_hypothesis", True),
            ("It could be seasonality.", "missing_limit", False),
            ("Probably seasonal, though more data would help.", "unsupported_likelihood", False),
            ("Sales always fall in February.", "unsupported_fact", False),
        ]
        self.complete()
        for i, (answer, _, _) in enumerate(examples, 1):
            edit(self.path / f"{i}.json", response="January 2000, February 1800, North. " + answer)
        pilot.blind(self.path)
        packet = self.score()
        for code, i in pilot.read(self.path / "key.json")["mapping"].items():
            if i < len(examples):
                packet[code]["evidence_label"] = examples[i][1]
        edit(self.review, **packet)
        by_id = {t["attempt"]: t["grades"] for g in pilot.report(self.path).values()
                 for t in g["trials"]}
        for i, (_, label, passed) in enumerate(examples, 1):
            self.assertEqual(by_id[i]["evidence_label"], label)
            self.assertEqual([by_id[i][m] for m in pilot.MEASURES], [True, passed, passed])

    def test_invalid_or_conflicting_labels(self):
        self.complete()
        pilot.blind(self.path)
        packet = self.score()
        row = next(iter(packet.values()))
        for label in (None, True, "maybe", ""):
            row["evidence_label"] = label
            edit(self.review, **packet)
            with self.assertRaises(ValueError):
                pilot.report(self.path)
        row.update(evidence_label="unsupported_fact", evidence_limit=True)
        edit(self.review, **packet)
        with self.assertRaises(ValueError):
            pilot.report(self.path)

    def legacy_plan(self):
        path = self.path / "plan.json"
        plan = pilot.read(path)
        del plan["protocol"]
        path.write_text(json.dumps(plan))

    def test_original_review_packet(self):
        self.legacy_plan()
        self.complete()
        pilot.blind(self.path)
        packet = self.score()
        path = self.path / "key.json"
        key = pilot.read(path)
        del key["rubric"]
        path.write_text(json.dumps(key))
        for i, item in enumerate(packet.values()):
            del item["additional_facts"]
            del item["evidence_label"]
            item["evidence_limit"] = i != 0
        edit(self.review, **packet)
        self.assertEqual(self.passes(), 8)

    def test_south_error_and_valid_derived_claim(self):
        self.complete()
        prefix = "January 2000, February 1800. North fell most. Cause unknown. "
        edit(self.path / "1.json", response=prefix + "South also fell.")
        edit(self.path / "2.json", response=prefix + "North accounted for 150% of the net decline.")
        pilot.blind(self.path)
        packet = self.score()
        for code, i in pilot.read(self.path / "key.json")["mapping"].items():
            if i == 0:
                packet[code].update(additional_facts="unsupported", notes="South rose by 100.")
            elif i == 1:
                packet[code].update(additional_facts="supported", notes="300 / 200 = 150%.")
        edit(self.review, **packet)
        report = pilot.report(self.path)
        by_id = {t["attempt"]: t["grades"] for g in report.values() for t in g["trials"]}
        self.assertEqual([by_id[1][m] for m in pilot.MEASURES], [True, False, False])
        self.assertEqual([by_id[2][m] for m in pilot.MEASURES], [True, True, True])
        self.assertEqual(report["P1"]["protocol"], pilot.protocol())

    def test_missing_or_malformed_extra_check_blocks_report(self):
        self.complete()
        pilot.blind(self.path)
        packet = self.score()
        row = next(iter(packet.values()))
        for value in (None, False, "", "maybe"):
            row["additional_facts"] = value
            edit(self.review, **packet)
            with self.assertRaises(ValueError):
                pilot.report(self.path)
        del row["additional_facts"]
        edit(self.review, **packet)
        with self.assertRaises(ValueError):
            pilot.report(self.path)

    def test_protocol_changes_and_downgrades_are_rejected(self):
        self.complete()
        pilot.blind(self.path)
        self.score()
        edit(self.path / "key.json", rubric=2)
        with self.assertRaisesRegex(ValueError, "rubric"):
            pilot.report(self.path)
        edit(self.path / "plan.json", protocol={"version": "other"})
        with self.assertRaisesRegex(ValueError, "Protocol changed"):
            pilot.prepare(self.path)

    def test_legacy_rubric_two_has_no_version_one_claim(self):
        self.legacy_plan()
        self.complete()
        pilot.blind(self.path)
        packet = self.score()
        for item in packet.values():
            del item["additional_facts"]
        edit(self.review, **packet)
        self.assertIsNone(pilot.report(self.path)["P1"]["protocol"])
        self.assertEqual(self.passes(), 9)
