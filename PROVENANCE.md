# Provenance

Paper: "Parity-resolved critical weak-coupling laws and analytic reentrant threshold nonmonotonicity at Zeeman half-splitting 1/2 in the 1D Rashba-Zeeman Pöschl-Teller wire", author Michaël Perreault. Dates are local time (UTC-5). Commits are those of the research repository.

Author model family: Gemini (Google)
Priority auditor model family: ChatGPT (OpenAI)
Referee model family: ChatGPT (OpenAI)

## Timeline

| Date | Step | Commit |
|---|---|---|
| 2026-12-30 | Symbolic (`SymPy`) and 50-digit (`mpmath`) verification (`code/verify_analytic.py`, `results/verify_analytic.txt`); pure-`NumPy` parity-resolved Birman-Schwinger diagnostic sweep (`code/verify_spectral_sweep.py`, `results/verify_spectral_sweep.txt`); boundary-hypothesis scan (`code/boundary_scan.py`, `results/boundary_scan.txt`); Lean 4 (`v4.36.0` with Mathlib) formalization of eight core theorems (`lean/RashbaZeemanWire/Core.lean`, `lean/Challenge.lean`, `lean/AxiomsCheck.lean`, `results/lean_build.txt`). | `525b89f1001b6cdf4357999e9dcc36df84a22662` |
| 2026-12-30 | Verification of `leanchecker` exit 0 (`results/lean_build.txt`) and analytical, numerical, and manuscript refinements. | `d6d88a4ba1322da525913c24e66428a4dfd8118d` |
| 2026-12-30 | Clarified Birman-Schwinger limiting projections and bounded orthogonal compression, finite-grid diagnostic labeling, and boundary-scan quadrature checks. | `45f101a04874e6185fb9e660e13cb9c39dc70f19` |
| 2026-12-30 | Re-ran updated `code/boundary_scan.py` (`results/boundary_scan.txt`) and rebuilt PDFs (`rashba-zeeman-wire-critical-reentrant-thresholds.pdf`, `intro/intro.pdf`). | `ec27a71770707ce8397a2a9c16ed74fb18151959` |
| 2026-12-30 | Strengthened `code/boundary_scan.py` two-sided upper-root and regime assertions (`results/boundary_scan.txt`), qualified companion figure descriptions, and clarified cited vs. proof-checked scope. | `558237ab2b73e0db979798991f4a506274af2dba` |
| 2026-12-30 | Split finite-grid diagnostic description from exact critical collapse in `intro/intro.md` and synchronized priority comparison records across manuscript and provenance. | `787d5f810a637f1165b2630f9385933f7ae510b6` |

Verification outputs are archived in `results/`. Detailed literature logs and working review records remain in the research repository outside the public release file list.

## Cross-family adversarial priority audit

- **Priority auditor:** ChatGPT (OpenAI).
- **Scope checked:** Proof bodies and intermediate estimates of adjacent literature in the documented comparisons: Simon (1976) and Klaus (1977) (1D quadratic-edge $O(v^2)$ Birman-Schwinger scaling); Arazy and Zelenko (2006, Part I and Part II Theorems 3.3 and 3.4) (1D scalar fourth-order virtual-eigenvalue exponents $v^{4/3}$ and $v^4$, no spinor derivative coefficient $\|g_1\|^2$); Brüning, Geyler, and Pankrashkin (2006) (2D planar momentum-ring mechanism, not 1D smooth-well parity resolution or reentrant brackets); Li et al. (2017) (strong-coupling square-well opposite-parity bound states) and Qin, Zheng, and Zhou (2020) (delta-well crossovers, neither proving smooth-well rational brackets for $v_3$). The remaining cited background papers (Bychkov and Rashba 1984; Středa and Šeba 2003; Pershin, Nesteroff, and Privman 2004; Sánchez and Serra 2006; Braunecker et al. 2010; Klinovaja and Loss 2012; Jursenas and Ruseckas 2013; Exner et al. 1996) were verified at scope/topic level for spin splitting, waveguide coupling, or point interactions rather than intermediate proof estimates.
- **Verdict:** CLEAR. No prior proof of the parity-resolved smooth-well quartic-criticality spinor coefficient `||g_1||^2 = pi^2/6 + 2(alpha_R / (2 Delta_Z))^2` or an unconditional analytic rational-bracketed nonmonotonicity proof for `v_3(alpha_R)` was found in these documented comparisons and searched sources.

## Unformalized-prose lemma inventory

| Lemma / Result | Status | Verified by |
|---|---|---|
| Standard Kato-Rellich self-adjointness and Weyl essential spectrum (Kato, *Perturbation Theory for Linear Operators*; Reed and Simon IV) | cited | Standard operator theory applied in Lemma 2.1, audited by ChatGPT (OpenAI) |
| Standard Birman-Schwinger correspondence for compact non-negative operators (Simon 1976; Klaus 1977; Reed and Simon IV) | cited | Standard spectral theory applied in Lemma 2.2, audited by ChatGPT (OpenAI) |
| Lemma 2.1 (`lem.free`, parity involution commutation and explicit free-dispersion branch factorization) | new | Symbolic check (`code/verify_analytic.py`), ChatGPT (OpenAI) |
| Lemma 2.2 (`lem.bs`, parity-resolved Birman-Schwinger equivalence and counting limit on `P = +/-1` sectors with trace-class `K = T^* T`) | new | Symbolic/diagnostic checks (`code/verify_analytic.py`, `code/verify_spectral_sweep.py`), ChatGPT (OpenAI) |
| Theorem 1.1 (`thm.parity`, critical threshold collapse `v_2 = 0` and finite `v_3`) | new | Symbolic/diagnostic checks (`code/verify_analytic.py`, `code/verify_spectral_sweep.py`, `code/boundary_scan.py`), ChatGPT (OpenAI) |
| Theorem 1.2 (`thm.quartic`, quartic-criticality weak-coupling laws and spinor norm `||g_1||^2`) | new | `SymPy` + `mpmath` + `NumPy` (`code/verify_analytic.py`, `code/verify_spectral_sweep.py`, `code/boundary_scan.py`), ChatGPT (OpenAI) |
| Lemma 4.1 (`lem.sos`, sum-of-squares representation and complex integration by parts) | new | Algebraic identity formalized in Lean 4 (`sos_energy_identity`, `sos_potential_match`), `SymPy` (`code/verify_analytic.py`), ChatGPT (OpenAI) |
| Theorem 1.3 (`thm.reentrant`, analytic calculus, compact cutoff convergence, Volterra integral, and rotation ODE; algebraic SOS, rotation sandwich, trial Gram gap, and bracket-conditional nonmonotonicity formalized in Lean 4) | new | Lean 4 (`lean/RashbaZeemanWire/Core.lean`), `SymPy` + 50-digit `mpmath` (`code/verify_analytic.py`), ChatGPT (OpenAI) |

## Authorship

- Named author: Michaël Perreault, ORCID 0009-0003-0017-7658.
- AI tools were used under the author's direction, as described in the paper (`ChatGPT (OpenAI)`, `Gemini (Google)`, `Grok (xAI)`, and `Qwen (Alibaba)`). None of them is a named author.
- Prior work by others is cited in the paper.
