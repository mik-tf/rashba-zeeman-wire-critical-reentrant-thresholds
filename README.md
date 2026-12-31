# Parity-resolved critical weak-coupling laws and analytic reentrant threshold nonmonotonicity at Zeeman half-splitting 1/2 in the 1D Rashba-Zeeman Pöschl-Teller wire

Michaël Perreault (ORCID 0009-0003-0017-7658), Independent researcher

Version 1.0.1, 2026-12-31.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25822613.svg)](https://doi.org/10.5281/zenodo.25822613)

Analytic Birman-Schwinger, variational, and Lean 4 formalization package for the one-dimensional Rashba-Zeeman spin-orbit Pöschl-Teller Hamiltonian $H(v, \alpha_R, \Delta_Z) = (-\partial_x^2 - v\,\mathrm{sech}^2 x)I_2 - i\alpha_R \sigma_y \partial_x + \Delta_Z \sigma_z$ on $H^2(\mathbb{R}; \mathbb{C}^2)$ ($\alpha_R \ge 0$, $\Delta_Z > 0$, $v > 0$).

## Main results

- **Parity decomposition and critical threshold collapse (Theorem 1.1):** Reflection-spinor parity $P = \sigma_z R_x$ commutes with $H$, splitting $K(\varepsilon)$ into $P = +1$ and $P = -1$ sectors and proving $v_1 = 0$ everywhere, $v_2 > 0$ for $\alpha_R^2 < 2\Delta_Z$, critical collapse $v_2 = 0$ for all $\alpha_R^2 \ge 2\Delta_Z$, and $0 < v_3 < \infty$ everywhere.
- **Quartic-criticality weak-coupling laws (Theorem 1.2):** At $\alpha_R^2 = 2\Delta_Z$ ($c = 1/(2\Delta_Z)$), the two diverging Birman-Schwinger channels separate by parity into $\varepsilon_1(v) \sim [v\|g_0\|^2 / (2\sqrt{2}\,c^{1/4})]^{4/3}$ ($P = -1$) and $\varepsilon_2(v) \sim [v\|g_1\|^2 / (2\sqrt{2}\,c^{3/4})]^4$ ($P = +1$), with $\|g_0\|^2 = 2$ and $\|g_1\|^2 = \pi^2/6 + 2(\alpha_R/(2\Delta_Z))^2$.
- **Unconditional reentrant third-state nonmonotonicity (Theorem 1.3):** At $\Delta_Z = 1/2$, sum-of-squares factorization, compactly supported three-trial bounds, Volterra Cauchy estimation, and orthogonal rotation conjugacy certify $v_3(0) = 2$, $2/5 \le v_3(1) \le 8/(16 - \pi^2) < 4/3$, and $2b/c_0 \le v_3(a) \le 2c_0/b$ for $a > 1$ ($b = (a - 1/a)/2$, $c_0 = (a + 1/a)/2$), giving $8/5 \le v_3(3) \le 5/2$ and $\lim_{a\to\infty} v_3(a) = 2$.

## Contents

- `rashba-zeeman-wire-critical-reentrant-thresholds.pdf` and `paper.md`: the research paper.
- `intro/`: companion plain-language introduction (`intro/intro.md`, `intro/intro.pdf`, and `intro/figures/make_intro_figure.py`).
- `figures/`: manuscript figures and `figures/make_figures.py`.
- `lean/`: Lean 4 formalization (`lean/RashbaZeemanWire/Core.lean`, `lean/Challenge.lean`, `lean/AxiomsCheck.lean`, `lean/lakefile.lean`, `lean/lake-manifest.json`, `lean/lean-toolchain`).
- `code/`: pure-Python verification scripts (`code/verify_analytic.py`, `code/verify_spectral_sweep.py`, `code/boundary_scan.py`).
- `results/`: verification outputs (`results/verify_analytic.txt`, `results/verify_spectral_sweep.txt`, `results/boundary_scan.txt`, `results/lean_build.txt`).
- `PROVENANCE.md` and `Makefile`.

## Verification

With Python 3 (`numpy >= 2.0`, `sympy`, `mpmath`, `matplotlib`) and Lean 4 (`v4.36.0`):

```bash
python3 -I code/verify_analytic.py
python3 -I code/verify_spectral_sweep.py
python3 -I code/boundary_scan.py
cd lean && lake exe cache get && lake build && lake env lean AxiomsCheck.lean
```

## Licenses

The manuscripts and figures are under CC BY 4.0 (`LICENSE-paper.md`). The code and Lean files are under the MIT license (`LICENSE`).
