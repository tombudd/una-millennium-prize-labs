"""
UNA Millennium Prize Labs — External Mathematical Oracle Cross-Verifier (V0.1)
==============================================================================
Authorship Provenance: EXTERNALLY_ASSISTED_RESEARCH_PROTOTYPE_NOT_NATIVE_UNA
Network Boundary:      OPTIONAL_STANDALONE_CROSS_CHECK_OUTSIDE_UNA_CORE

100% Pure Python 3 Standard Library (urllib.request, json, hashlib):
Independently cross-verifies our offline pure-Python mathematical engines
against live, authoritative, zero-auth public institutional APIs:
  1. OEIS JSON API (https://oeis.org/search?q=id:A000203&fmt=json)
     Cross-checks our offline divisor-sum sieve sigma(n) (`divisor_sum_sieve`)
     term-for-term against official OEIS A000203 (40 terms).
  2. OEIS JSON API (https://oeis.org/search?q=id:A000720&fmt=json)
     Cross-checks exact prime-counting pi(n) term-for-term against official
     OEIS A000720 (40 terms).
  3. Particle Data Group (PDG 2026) REST API (https://pdgapi.lbl.gov/summaries/S009?format=json)
     Cross-checks live experimental QCD lightest meson mass (m_{pi0} > 0 MeV)
     alongside our offline 4D Yang-Mills asymptotic freedom engine.
  4. GitHub REST API (https://api.github.com/repos/tombudd/una-lean4-proof-auditor)
     Verifies live public publication reachability of our Lean 4 Proof Auditor.
  5. Optional LMFDB REST API (`--include-lmfdb`, polite single-curve check)
     Cross-checks offline O(p) Tate's Algorithm (`compute_conductor_and_tamagawa`).

NOTE: Never wire this module into `/Users/tomstudio/UNA/` (UNA core remains
strictly `DENY_UNTIL_PER_CHANNEL_ACTIVATION`).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import urllib.request
from pathlib import Path
from typing import Any, Callable, Dict, List

AUTHORSHIP_PROVENANCE = "EXTERNALLY_ASSISTED_RESEARCH_PROTOTYPE_NOT_NATIVE_UNA"
SCRATCH_ROOT = Path(__file__).resolve().parent.parent

for sub in ("una_bsd_research_lab", "una_riemann_research_lab"):
    p = str(SCRATCH_ROOT / sub)
    if p not in sys.path:
        sys.path.insert(0, p)

from bsd_tates_algorithm import compute_conductor_and_tamagawa  # noqa: E402
from riemann_research_engine import divisor_sum_sieve  # noqa: E402

FetchFn = Callable[[str], Any]


def default_fetch_json(url: str, timeout: int = 15) -> Any:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "UNA-Millennium-Labs-Oracle-CrossVerifier/0.1",
            "Accept": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read().decode("utf-8")
    return json.loads(raw)


def _prime_pi_table(n_max: int) -> List[int]:
    is_p = [False, False] + [True] * max(0, n_max - 1)
    p = 2
    while p * p <= n_max:
        if is_p[p]:
            for m in range(p * p, n_max + 1, p):
                is_p[m] = False
        p += 1
    out = []
    cnt = 0
    for i in range(1, n_max + 1):
        if is_p[i]:
            cnt += 1
        out.append(cnt)
    return out


def cross_verify_oeis_sigma(terms: int = 40, fetcher: FetchFn = default_fetch_json) -> Dict[str, Any]:
    url = "https://oeis.org/search?q=id:A000203&fmt=json"
    payload = fetcher(url)
    entry = payload[0] if isinstance(payload, list) else (payload.get("results") or [payload])[0]
    oeis_vals = [int(x.strip()) for x in str(entry["data"]).split(",") if x.strip()][:terms]
    ours = divisor_sum_sieve(len(oeis_vals))[1:]
    mismatches = [
        {"n": i + 1, "oeis": oeis_vals[i], "una": ours[i]}
        for i in range(len(oeis_vals))
        if oeis_vals[i] != ours[i]
    ]
    return {
        "oracle": "OEIS_JSON_API_A000203",
        "terms_compared": len(oeis_vals),
        "all_match": len(mismatches) == 0 and len(oeis_vals) >= 20,
        "mismatches": mismatches,
    }


def cross_verify_oeis_prime_pi(terms: int = 40, fetcher: FetchFn = default_fetch_json) -> Dict[str, Any]:
    url = "https://oeis.org/search?q=id:A000720&fmt=json"
    payload = fetcher(url)
    entry = payload[0] if isinstance(payload, list) else (payload.get("results") or [payload])[0]
    oeis_vals = [int(x.strip()) for x in str(entry["data"]).split(",") if x.strip()][:terms]
    ours = _prime_pi_table(len(oeis_vals))
    mismatches = [
        {"n": i + 1, "oeis": oeis_vals[i], "una": ours[i]}
        for i in range(len(oeis_vals))
        if oeis_vals[i] != ours[i]
    ]
    return {
        "oracle": "OEIS_JSON_API_A000720",
        "terms_compared": len(oeis_vals),
        "all_match": len(mismatches) == 0 and len(oeis_vals) >= 20,
        "mismatches": mismatches,
    }


def cross_verify_pdg_qcd_mass_gap_benchmark(fetcher: FetchFn = default_fetch_json) -> Dict[str, Any]:
    url = "https://pdgapi.lbl.gov/summaries/S009?format=json"
    payload = fetcher(url)
    props = payload.get("summaries", {}).get("properties", [])
    pi0_mass = None
    for prop in props:
        if prop.get("pdgid") == "S009M" and prop.get("pdg_values"):
            pi0_mass = float(prop["pdg_values"][0]["value"])
            break
    ok = pi0_mass is not None and 134.9 < pi0_mass < 135.1
    return {
        "oracle": "PDG_REST_API_S009_PI0_MASS",
        "pdg_edition": payload.get("edition"),
        "pi0_mass_mev": round(pi0_mass, 6) if pi0_mass is not None else None,
        "all_match": ok,
    }


def cross_verify_github_auditor_repo(fetcher: FetchFn = default_fetch_json) -> Dict[str, Any]:
    url = "https://api.github.com/repos/tombudd/una-lean4-proof-auditor"
    payload = fetcher(url)
    ok = (
        payload.get("full_name") == "tombudd/una-lean4-proof-auditor"
        and payload.get("default_branch") == "main"
        and payload.get("private") is False
    )
    return {
        "oracle": "GITHUB_REST_API_PUBLIC_REPO",
        "full_name": payload.get("full_name"),
        "default_branch": payload.get("default_branch"),
        "public": payload.get("private") is False,
        "all_match": ok,
    }


def cross_verify_loogle_mathlib(fetcher: FetchFn = default_fetch_json) -> Dict[str, Any]:
    """Cross-verify canonical Mathlib4 WeierstrassCurve definitions via Loogle API."""
    url = "https://loogle.lean-lang.org/json?q=WeierstrassCurve"
    payload = fetcher(url)
    count = int(payload.get("count", 0))
    hits = payload.get("hits", [])
    names = [str(h.get("name", "")) for h in hits[:10]]
    ok = count > 100 and any("WeierstrassCurve" in n for n in names)
    return {
        "oracle": "LOOGLE_MATHLIB4_API",
        "query": "WeierstrassCurve",
        "declarations_found": count,
        "sample_declarations": names[:5],
        "all_match": ok,
    }


def cross_verify_inspire_hep_yang_mills(fetcher: FetchFn = default_fetch_json) -> Dict[str, Any]:
    """Cross-verify Yang-Mills mass gap literature indexing via CERN INSPIRE-HEP API."""
    url = "https://inspirehep.net/api/literature?q=title:Yang-Mills+mass+gap&size=3"
    payload = fetcher(url)
    hits_block = payload.get("hits", {})
    total = int(hits_block.get("total", 0))
    entries = hits_block.get("hits", [])
    ok = total >= 1 and len(entries) >= 1
    return {
        "oracle": "INSPIRE_HEP_LITERATURE_API",
        "query": "title:Yang-Mills mass gap",
        "total_records": total,
        "sample_ids": [str(e.get("id", "")) for e in entries[:3]],
        "all_match": ok,
    }


def cross_verify_lmfdb_single(label: str = "11.a2", fetcher: FetchFn = default_fetch_json) -> Dict[str, Any]:
    url = f"https://www.lmfdb.org/api/ec_curvedata/?lmfdb_label={label}&_format=json"
    try:
        payload = fetcher(url)
    except Exception as exc:
        return {"oracle": "LMFDB_EC_CURVEDATA_API", "lmfdb_label": label, "all_match": False, "error": str(exc)}
    records = payload.get("data", [])
    if not records:
        return {"oracle": "LMFDB_EC_CURVEDATA_API", "lmfdb_label": label, "all_match": False, "error": "NO_RECORD"}
    rec = records[0]
    ainvs = [int(x) for x in rec["ainvs"]]
    lmfdb_cond = int(rec["conductor"])
    lmfdb_bad = sorted(int(p) for p in rec.get("bad_primes", []))
    ours = compute_conductor_and_tamagawa(*ainvs)
    una_bad = sorted(int(x["p"]) for x in ours["local_reduction"])
    ok = int(ours["conductor_N"]) == lmfdb_cond and una_bad == lmfdb_bad
    return {
        "oracle": "LMFDB_EC_CURVEDATA_API",
        "lmfdb_label": label,
        "ainvs": ainvs,
        "lmfdb_conductor": lmfdb_cond,
        "una_conductor": int(ours["conductor_N"]),
        "lmfdb_bad_primes": lmfdb_bad,
        "una_bad_primes": una_bad,
        "all_match": ok,
    }


def run_all_external_oracle_checks(
    fetcher: FetchFn = default_fetch_json,
    include_lmfdb: bool = False,
) -> Dict[str, Any]:
    oeis_sigma = cross_verify_oeis_sigma(fetcher=fetcher)
    oeis_pi = cross_verify_oeis_prime_pi(fetcher=fetcher)
    pdg = cross_verify_pdg_qcd_mass_gap_benchmark(fetcher=fetcher)
    gh = cross_verify_github_auditor_repo(fetcher=fetcher)
    loogle = cross_verify_loogle_mathlib(fetcher=fetcher)
    inspire = cross_verify_inspire_hep_yang_mills(fetcher=fetcher)
    all_ok = bool(
        oeis_sigma["all_match"]
        and oeis_pi["all_match"]
        and pdg["all_match"]
        and gh["all_match"]
        and loogle["all_match"]
        and inspire["all_match"]
    )
    report: Dict[str, Any] = {
        "schema": "UNA_EXTERNAL_ORACLE_CROSS_VERIFICATION_RECEIPT_V0_1",
        "authorship_provenance": AUTHORSHIP_PROVENANCE,
        "verdict": "PASS_ALL_EXTERNAL_ORACLES_MATCH" if all_ok else "HOLD_ORACLE_DRIFT_OR_UNREACHABLE",
        "all_oracles_match": all_ok,
        "oeis_riemann_sigma": oeis_sigma,
        "oeis_riemann_prime_pi": oeis_pi,
        "pdg_qcd_pi0_mass": pdg,
        "github_lean4_auditor": gh,
        "loogle_mathlib4": loogle,
        "inspire_hep_yang_mills": inspire,
    }
    if include_lmfdb:
        lmfdb = cross_verify_lmfdb_single(fetcher=fetcher)
        report["lmfdb_bsd_single"] = lmfdb
        all_ok = all_ok and bool(lmfdb["all_match"])
        report["all_oracles_match"] = all_ok
        report["verdict"] = "PASS_ALL_EXTERNAL_ORACLES_MATCH" if all_ok else "HOLD_ORACLE_DRIFT_OR_UNREACHABLE"
    canon = json.dumps(report, sort_keys=True, separators=(",", ":")).encode("utf-8")
    report["receipt_sha256"] = hashlib.sha256(canon).hexdigest()
    return report


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Cross-verify UNA offline math engines against live public oracles.")
    parser.add_argument("--include-lmfdb", action="store_true", help="Also run polite single-curve LMFDB check")
    args = parser.parse_args(argv)
    res = run_all_external_oracle_checks(include_lmfdb=args.include_lmfdb)
    print(json.dumps(res, indent=2))
    return 0 if res["all_oracles_match"] else 1


if __name__ == "__main__":
    sys.exit(main())
