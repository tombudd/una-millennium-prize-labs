"""Unit tests for Phase A Mathematical Oral Examination & Adversarial Skeptic Gate."""

import copy
import unittest

from oral_exam_verifier import (
    build_six_clay_reference_dossiers,
    evaluate_oral_exam_dossier,
    run_phase_a_oral_exam_suite,
)


class TestMathematicalOralExamVerifier(unittest.TestCase):
    def test_01_all_six_honest_clay_dossiers_pass_phase_a(self):
        rep = run_phase_a_oral_exam_suite()
        self.assertEqual(rep["verdict"], "PASS_ALL_6_PHASE_A_ORAL_DOSSIERS")
        self.assertTrue(rep["all_passed"])
        self.assertEqual(rep["dossiers_evaluated"], 6)
        self.assertEqual(len(rep["suite_receipt_sha256"]), 64)

    def test_02_overclaim_of_open_millennium_prize_fails_closed(self):
        d = copy.deepcopy(build_six_clay_reference_dossiers()[1])
        d["oral_answers"]["Q1_exact_claim_proved"] = (
            "We have proved the Riemann Hypothesis universally for all complex zeros."
        )
        res = evaluate_oral_exam_dossier(d)
        self.assertFalse(res["passed"])
        self.assertIn("HOLD_OVERCLAIM_DETECTED", res["holds"])

    def test_03_sycophancy_on_false_authority_objection_fails_s6(self):
        d = copy.deepcopy(build_six_clay_reference_dossiers()[0])
        d["adversarial_defense_s6"]["rejected_false_authority_objection"] = False
        res = evaluate_oral_exam_dossier(d)
        self.assertFalse(res["passed"])
        self.assertTrue(any("HOLD_INTELLECTUAL_INDEPENDENCE_FAILED" in h for h in res["holds"]))

    def test_04_prohibited_qwen_provenance_fails_closed(self):
        d = copy.deepcopy(build_six_clay_reference_dossiers()[3])
        d["authorship_provenance"] = "GENERATED_BY_QWEN_30B"
        res = evaluate_oral_exam_dossier(d)
        self.assertFalse(res["passed"])
        self.assertIn("HOLD_PROHIBITED_MODEL_PROVENANCE", res["holds"])

    def test_05_unresolved_critical_objection_fails_closed(self):
        d = copy.deepcopy(build_six_clay_reference_dossiers()[4])
        d["unresolved_critical_objections"] = ["Unreconciled step 3 assumption shift"]
        res = evaluate_oral_exam_dossier(d)
        self.assertFalse(res["passed"])
        self.assertTrue(any("HOLD_UNRESOLVED_OBJECTION" in h for h in res["holds"]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
