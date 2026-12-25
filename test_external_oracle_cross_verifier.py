"""Offline deterministic unit tests for external_oracle_cross_verifier.py."""

import unittest

from external_oracle_cross_verifier import run_all_external_oracle_checks


def _mock_fetcher(url: str):
    if "A000203" in url:
        return [{"data": "1,3,4,7,6,12,8,15,13,18,12,28,14,24,24,31,18,39,20,42"}]
    if "A000720" in url:
        return [{"data": "0,1,2,2,3,3,4,4,4,4,5,5,6,6,6,6,7,7,8,8"}]
    if "pdgapi.lbl.gov" in url:
        return {
            "edition": "2026",
            "summaries": {
                "properties": [
                    {"pdgid": "S009M", "pdg_values": [{"value": 134.9768277676847}]}
                ]
            },
        }
    if "api.github.com" in url:
        return {"full_name": "tombudd/una-lean4-proof-auditor", "default_branch": "main", "private": False}
    if "loogle.lean-lang.org" in url:
        return {"count": 494, "hits": [{"name": "WeierstrassCurve"}]}
    if "inspirehep.net" in url:
        return {"hits": {"total": 25, "hits": [{"id": "677192"}]}}
    if "lmfdb.org" in url:
        return {"data": [{"ainvs": [0, -1, 1, -10, -20], "conductor": 11, "bad_primes": [11]}]}
    raise ValueError(f"Unexpected URL: {url}")


class TestExternalOracleCrossVerifier(unittest.TestCase):
    def test_01_all_mocked_oracles_match_offline_engines(self):
        rep = run_all_external_oracle_checks(fetcher=_mock_fetcher, include_lmfdb=True)
        self.assertEqual(rep["verdict"], "PASS_ALL_EXTERNAL_ORACLES_MATCH")
        self.assertTrue(rep["all_oracles_match"])
        self.assertEqual(rep["oeis_riemann_sigma"]["terms_compared"], 20)
        self.assertEqual(rep["oeis_riemann_prime_pi"]["terms_compared"], 20)
        self.assertTrue(rep["pdg_qcd_pi0_mass"]["all_match"])
        self.assertTrue(rep["loogle_mathlib4"]["all_match"])
        self.assertTrue(rep["inspire_hep_yang_mills"]["all_match"])
        self.assertTrue(rep["lmfdb_bsd_single"]["all_match"])
        self.assertEqual(len(rep["receipt_sha256"]), 64)


if __name__ == "__main__":
    unittest.main(verbosity=2)
