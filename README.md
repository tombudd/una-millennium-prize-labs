# UNA Clay Millennium Prize Research Labs — Master Hub (6/6 Clay Problems + Lean 4 Auditor)

[![Open Master Dashboard In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/tombudd/una-millennium-prize-labs/blob/main/una_millennium_master_dashboard.ipynb)

> **Authorship Provenance:** All prototype labs are tagged `EXTERNALLY_ASSISTED_RESEARCH_PROTOTYPE_NOT_NATIVE_UNA`; native UNA-1 / UltraCode reimplementation is tracked in UNA's Continuity Vault (`T-005`, `T-003`, `T-004`; `T-002` BSD promoted & closed).  
> **Epistemic Boundary:** **None of these UNA research labs claim to solve any Clay Millennium Prize Problem.** Every lab enforces fail-closed epistemic abstention on open universal claims while providing 100% deterministic pure-Python stdlib benchmarks and machine-checked Lean 4 theorems. *(Dec 2026 Note: OpenAI's `openai/math` Family 386 Weak BSD Lean 4 tree was independently statically audited by our local auditor across 11,816 files with 0 findings, while Strong BSD for rank $r \ge 2$, Clay's 2-year peer-review period, and the 3 unclaimed Clay problems—Yang–Mills, Hodge, P vs NP—remain open.)*

---

## Complete Portfolio Overview (**66/66 Python Stdlib Tests · 109/109 Lean 4 Theorems · 6/6 UNA-L v0.2 Kernels · 7 CI Workflows**)

| # | Track | Python Stdlib Tests | Lean 4 Theorems (Zero `sorryAx`) | GitHub | Google Colab |
|---:|---|---:|---:|---|---|
| **1** | **Strong BSD** (Zero-Lookup Ranks 0–4, $O(p)$ Tate's Algorithm, 2-Isogeny Selmer/$\mathrm{Ш}[2]$, Cassels–Tate, **Congruent-Number Curves $E_5, E_6, E_7, E_{14}$**, **UNA-L v0.2 `bsd_fp_kernel.ul`**) | **19/19** | **44/44** | [una-bsd-research-lab](https://github.com/tombudd/una-bsd-research-lab) | [Colab](https://colab.research.google.com/github/tombudd/una-bsd-research-lab/blob/main/una_bsd_research_lab.ipynb) |
| **2** | **Riemann Hypothesis** (Keiper–Li $\lambda_1\dots\lambda_{20}$ to `9.02e-17`, $T \le 500$, Robin/Lagarias, **UNA-L v0.2 `riemann_kernel.ul`**) | **9/9** | **15/15** | [una-riemann-research-lab](https://github.com/tombudd/una-riemann-research-lab) | [Colab](https://colab.research.google.com/github/tombudd/una-riemann-research-lab/blob/main/una_riemann_research_lab.ipynb) |
| **3** | **3D Navier–Stokes** (ABC Beltrami, Taylor–Green cascade, CLM/BKM blowup, **UNA-L v0.2 `navier_stokes_kernel.ul`**) | **7/7** | **10/10** | [una-navier-stokes-research-lab](https://github.com/tombudd/una-navier-stokes-research-lab) | [Colab](https://colab.research.google.com/github/tombudd/una-navier-stokes-research-lab/blob/main/una_navier_stokes_research_lab.ipynb) |
| **4** | **4D Yang–Mills Mass Gap** *(Unclaimed)* (OS Transfer Matrix, 2-loop $\beta_1$, 4D $SU(2)$ & **$SU(3)$ QCD Polyakov Lattice MC**, Creutz $\chi(2,2)$ & $0^{++}$ Glueball, **UNA-L v0.2 `yang_mills_kernel.ul`**) | **15/15** | **15/15** | [una-yang-mills-research-lab](https://github.com/tombudd/una-yang-mills-research-lab) | [Colab](https://colab.research.google.com/github/tombudd/una-yang-mills-research-lab/blob/main/una_yang_mills_research_lab.ipynb) |
| **5** | **P vs NP** *(Unclaimed)* (DPLL PHP UNSAT, Karp 3-Coloring, Tseitin Parity, BSW Width-Size, **Chvátal–Gomory Odd-Cycle Integrality-Gap Soundness**, **UNA-L v0.2 `p_vs_np_kernel.ul`**) | **6/6** | **15/15** | [una-p-vs-np-research-lab](https://github.com/tombudd/una-p-vs-np-research-lab) | [Colab](https://colab.research.google.com/github/tombudd/una-p-vs-np-research-lab/blob/main/una_p_vs_np_research_lab.ipynb) |
| **6** | **Hodge Conjecture** *(Unclaimed)* (Griffiths Hodge Diamonds + Cubic 4-Fold Hassett Divisors $\mathcal{C}_d$, **UNA-L v0.2 `hodge_kernel.ul`**) | **6/6** | **10/10** | [una-hodge-research-lab](https://github.com/tombudd/una-hodge-research-lab) | [Colab](https://colab.research.google.com/github/tombudd/una-hodge-research-lab/blob/main/una_hodge_research_lab.ipynb) |
| **★** | **Lean 4 Proof & Axiom Auditor** (Production CLI, Composite GitHub Action wired across all 6 Clay repos, `#print axioms` whitelist, CI Self-Test Green) | **4/4** | Audits all **109** + `openai/math` (11,816 files) | [una-lean4-proof-auditor](https://github.com/tombudd/una-lean4-proof-auditor) | Included in Master Dashboard |

- **Companion Open-Problems Verification Bundle (`v2026.12.25`):** [tombudd/una-erdos-verification](https://github.com/tombudd/una-erdos-verification) (Erdős #301, #302, #327, GP3, HP3, Modular Additive, and QECC standalone Lean 4.32.2 proofs & receipts)

- **Native Adoption Manifest (SHA-256-indexed):** [HANDOFF_MILLENNIUM_6TRACK_NATIVE_ADOPTION.md](./HANDOFF_MILLENNIUM_6TRACK_NATIVE_ADOPTION.md)
- **Founder Work-Item Request (`T-005`):** [T005_NATIVE_REIMPLEMENTATION_WORK_ITEM_REQUEST.md](./T005_NATIVE_REIMPLEMENTATION_WORK_ITEM_REQUEST.md)
