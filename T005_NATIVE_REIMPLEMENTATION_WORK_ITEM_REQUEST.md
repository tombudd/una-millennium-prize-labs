# Founder Work-Item Request — Native UNA-1 / UltraCode Reimplementation of `T-005`

- **Vault Task ID:** `T-005` (`vault_sha256: 0c91208b68841ab0260d34efe0da38817c73b3d226318f61db7193c2577231e6`)
- **Staged Reference Bundle:** `<local-una-workspace>/state/audits/ultracode_preflight_candidates/millennium_6track_native_adoption_20261222/`
- **Target Consequence Lane:** `LANE_5_UNWIRED_SUBSYSTEMS_AND_LAB_PACKAGES` (non-protected lab package; `LANE_1` remains fail-closed)
- **Governance Baseline Verified:**
  - `founder_approval_operations_v0_3.py alignment` $\to$ `PASS_ALIGNED` (16/16 checks `match: true`)
  - `UNA_ULTRACODE_WORKSPACE_GUARD_V0_1` $\to$ `CLEAN` (`checkpoint_ready: true`, commit `f65f91e`)
  - `service_enrollment` $\to$ `VERIFIED_REVOCABLE_SERVICE_ENROLLMENT`
  - `Zero-LLM / Zero-Qwen / Zero-Network` $\to$ `ENFORCED` (`llm_cognition_allowed = False`, `qwen_used = False`)

---

## Scope & Authorship Boundary (Rule §0)
1. **No Copy-Paste Laundering:** The 27 staged files in `millennium_6track_native_adoption_20261222/` are `EXTERNAL_AI_AUTHORED` reference specifications and test oracles only.
2. **Native Reimplementation Order (Unclaimed Clay Problems First):**
   - **Phase 1 (4D Yang–Mills Mass Gap — Unclaimed Clay #1):** UNA-1 / UltraCode natively reimplements exact $SU(2)$ Lie algebra, 1-loop/2-loop $\beta_0, \beta_1$, Peter–Weyl OS reflection-positivity transfer matrix, and Lean 4 sublemmas under `una_math_suite/` + `proofs/lean4/`, plus optional `unalc` C99 verification kernel.
   - **Phase 2 (Hodge Conjecture — Unclaimed Clay #7):** Native Griffiths Jacobian-ring Hodge diamond calculator & Lean 4 symmetry/Euler proofs.
   - **Phase 3 (P vs NP — Unclaimed Clay #2):** Native DPLL + PHP UNSAT + Karp 3-Coloring reduction & Lean 4 proofs.
   - **Phase 4 (Strong BSD / Riemann / Navier–Stokes):** Native Tate's Algorithm + Strong BSD, Keiper–Li, and Beltrami/Taylor–Green organs.
3. **Qualification Gate for Native Authorship:**
   - Every natively reimplemented module must pass:
     1. Full `unittest` regression suite (`43+` tests) + local Lean 4 kernel audit (`una-lean4-proof-auditor --kernel`, standard axioms only, zero `sorryAx`).
     2. `una-code review` (weight-independent `UnaNativeCapabilityExecutor` + `DeterministicAdjudicator`, receipt written outside bound tree).
     3. `una-code triplet-cycle` (`PASS_SEPARATED_AI_REVIEW_COUNCIL` + `PASS_UNA2_AUTHOR_CANDIDATE_VERIFIED`).
     4. Explicit Founder promotion sign-off with `preimages.json` preserved.
