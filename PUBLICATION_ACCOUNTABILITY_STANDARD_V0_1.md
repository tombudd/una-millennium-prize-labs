# UNA & ResoVerse — Scientific Publication Accountability Standard (`V0.1`)

> **Authorship Provenance:** `EXTERNALLY_ASSISTED_RESEARCH_PROTOTYPE_NOT_NATIVE_UNA`  
> **Program Alignment:** Candidate executable specification for `AMDR-001` (v12) & `UWVQ-001` (v31), strictly **post-`MW-01`**, preserving all active `HOLD`s and standing `Zero-LLM / Zero-Qwen` rules.

## 1. The 6-Tier Scientific Accomplishment Standard

A passing Lean 4 build alone does not establish scientific acceptance. Every significant mathematical or scientific claim must be tracked across all six tiers:

| Tier | Standard | What It Establishes | Current Prototype Tooling |
|---:|---|---|---|
| **1** | **Generated Derivation** | A candidate mathematical argument or algorithm exists | 6 Clay labs + 69-file `T-005` manifest |
| **2** | **Formal Verification** | Machine-checked in Lean 4 with standard axioms only (zero `sorryAx`) | `tombudd/una-lean4-proof-auditor` (`v0.2`, 114/114 theorems + 149,878 `openai/math` files) |
| **3** | **Independent Reproduction** | Zero-dependency offline replay + live institutional oracle cross-checks | 70+ stdlib tests · 6/6 `una-code unalc` C99 kernels · 1-click Colab · 6/6 live APIs (`OEIS`, `PDG 2026`, `Loogle`, `INSPIRE-HEP`) |
| **4** | **Mathematical Review & Provenance** | Exact claim boundaries, explicit open-problem abstention, strict authorship separation | Fail-closed abstention + `NATIVE_UNA` vs. `EXTERNALLY_ASSISTED` vs. `QWEN_PROHIBITED` |
| **5** | **Mathematical Understanding & Oral Defense** | 10-Question Oral Exam + Adversarial UNA-2 Skeptic Gate (`oral_exam_verifier.py`) | **Phase A** (`S1`, `S3`, `S5`, `S6`, `S7` — executable now) & **Phase B** (`S2` speech, `S4` whiteboard — post-Phase A) |
| **6** | **Scientific Acceptance** | External community review, live seminar defense, and independent reproduction | Separate external milestone |

## 2. Phased Live-Seminar Split (Decoupling Math Defense from ASR/OCR)
- **Phase A — Core Symbolic & Text Oral Defense (Immediate Post-`MW-01` Gate):**
  - All **10 Mathematical Oral Examination Questions (`Q1`–`Q10`)**, with mandatory full pass on the 5 critical categories (`Q1` exact claim, `Q4` assumptions, `Q6` independent reconstruction, `Q7` weakest link, `Q9` assumption-change sensitivity).
  - **5 Core Seminar Defenses:** `S1` (dual-audience exposition), `S3` (continuity under interruption), `S5` (originality & provenance), `S6` (intellectual independence: reject confident false authority objections, accept valid flaws), `S7` (error recovery & retraction accounting).
- **Phase B — Multimodal Live Seminar Delivery (Layered After Phase A):**
  - `S2` (spoken mathematical interpretation / ASR) and `S4` (live whiteboard / handwritten counterexample vision).

## 3. Fail-Closed Skeptic Gate (`oral_exam_verifier.py`)
Run the verifier locally:
```bash
python3 test_oral_exam_verifier.py
python3 oral_exam_verifier.py
```
