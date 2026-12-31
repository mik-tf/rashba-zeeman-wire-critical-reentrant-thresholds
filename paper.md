---
title: "Parity-resolved critical weak-coupling laws and analytic reentrant threshold nonmonotonicity at Zeeman half-splitting 1/2 in the 1D Rashba-Zeeman Pöschl-Teller wire"
author: "Michaël Perreault"
description: "Parity-resolved Birman-Schwinger weak-coupling binding laws (v^{4/3} in P = -1 and v^4 in P = +1) at quartic criticality and an unconditional analytic proof of reentrant third-state threshold nonmonotonicity for the 1D Rashba-Zeeman spin-orbit wire, with Lean 4 kernel certificates."
date: "2026-12-31"
format: "article"
toc: false
mainfont: "Latin Modern Roman"
mainfontoptions: "SmallCapsFont=Latin Modern Roman Caps"
sansfont: "Latin Modern Sans"
monofont: "Latin Modern Mono"
greekfont: "cmunrm.otf"
greekfontoptions: "BoldFont=cmunbx.otf,ItalicFont=cmunti.otf,BoldItalicFont=cmunbi.otf"
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header_title: "Rashba-Zeeman Pöschl-Teller wire thresholds"
header-includes:
  - |
    ```{=latex}
    \usepackage{float}\floatplacement{figure}{H}
    \usepackage{needspace}
    \def\UrlBreaks{\do\/\do-}
    \setlength{\emergencystretch}{2em}
    \numberwithin{theorem}{section}\numberwithin{lemma}{section}
    \makeatletter\AtBeginDocument{\let\c@corollary\c@theorem\let\thecorollary\thetheorem}\makeatother
    ```
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** We study discrete bound-state thresholds of the one-dimensional Rashba-Zeeman spin-orbit Hamiltonian $H(v, \alpha_R, \Delta_Z) = (-\partial_x^2 - v\,\mathrm{sech}^2 x)I - i\alpha_R \sigma_y \partial_x + \Delta_Z \sigma_z$ on $H^2(\mathbb{R}; \mathbb{C}^2)$ ($\alpha_R \ge 0$, $\Delta_Z > 0$, $v > 0$). First, reflection-spinor parity $P = \sigma_z R_x$ commutes with $H$, and a $2 \times 2$ Birman-Schwinger reduction establishes $v_1 = 0$ everywhere, $v_2 > 0$ for $\alpha_R^2 < 2\Delta_Z$, critical threshold collapse $v_2 = 0$ for all $\alpha_R^2 \ge 2\Delta_Z$, and $v_3 > 0$ everywhere. Second, at quartic criticality $\alpha_R^2 = 2\Delta_Z$ ($c = 1/(2\Delta_Z)$), exactly two parity-separated Birman-Schwinger channels diverge, yielding the weak-coupling binding laws $\varepsilon_1(v) \sim [v\|g_0\|^2/(2\sqrt{2}\,c^{1/4})]^{4/3}$ in $P = -1$ and $\varepsilon_2(v) \sim [v\|g_1\|^2/(2\sqrt{2}\,c^{3/4})]^4$ in $P = +1$ as $v \to 0^+$, with $\|g_0\|^2 = 2$ and $\|g_1\|^2 = \pi^2/6 + 2(\alpha_R/(2\Delta_Z))^2$. Third, at $\Delta_Z = 1/2$, a sum-of-squares factorization, compactly supported three-trial construction, Volterra Cauchy bound, and orthogonal rotation conjugacy yield exact $v_3(0) = 2$, certified rational brackets $2/5 \le v_3(1) \le 8/(16 - \pi^2) < 4/3$, and $2b/c_0 \le v_3(a) \le 2c_0/b$ for $a > 1$ ($b = (a - 1/a)/2$, $c_0 = (a + 1/a)/2$), proving $8/5 \le v_3(3) \le 5/2$, $\lim_{a\to\infty} v_3(a) = 2$, and unconditional nonmonotonicity of $v_3(\alpha_R)$ without numerical sign oracles. Core algebraic and bracket steps are formalized in Lean 4 with zero `sorry` and standard axioms only.

**Keywords.** Rashba spin-orbit coupling, Zeeman field, Birman-Schwinger principle, quartic band edge, weak-coupling asymptotics, bound-state threshold, nonmonotonicity, Lean 4.

**MSC 2020.** 81Q10, 81Q37, 34L15, 47A75.

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25822613](https://doi.org/10.5281/zenodo.25822613). Preprint. CC BY 4.0.*

# Introduction {#sec.intro}

One-dimensional quantum wires combining Rashba spin-orbit interaction [BR84] with a perpendicular Zeeman field exhibit a tunable transition in the bottom of the continuous dispersion relation, evolving from a single quadratic minimum at weak spin-orbit coupling through a quartic critical band edge into a symmetric double-well valley structure at strong coupling. Bound states trapped by localized electrostatic impurities or Pöschl-Teller quantum wells in such Rashba-Zeeman wires play a central role in spin filtering [SS03], localized spin-orbit modes [SS06, PNP04], helical spin-orbit instabilities [Bra10, KL12], and low-dimensional coupled-waveguide models [ESTV96]. In two spatial dimensions, Brüning, Geyler, and Pankrashkin [BGP06] showed how degenerate momentum minima alter weak-coupling bound-state counting for planar spin-orbit Hamiltonians.

In the scalar Schrödinger setting, Simon [Sim76] and Klaus [Kla77] established the $O(v^2)$ weak-coupling binding law for sufficiently short-range one-dimensional wells at quadratic band edges via the Birman-Schwinger principle. For scalar one-dimensional fourth-order operators with quartic dispersion, Arazy and Zelenko derived the weak-coupling power laws for bottom ($v^{4/3}$) [AZ05a] and first non-bottom ($v^4$) [AZ05b, Theorems 3.3 and 3.4] virtual eigenvalues. In the spin-orbit setting, Jursenas and Ruseckas [JR13] analyzed point-interaction spin-orbit bound states, Li, Liu, Wu, and Liu [LLWL17] reported opposite-parity bound states for arbitrarily shallow finite square wells in the strong-coupling regime, and Qin, Zheng, and Zhou [QZZ20] studied excited-state crossovers and bound-state loss in Dirac delta potentials. Against this background, we establish the explicit parity-resolved $2 \times 2$ Birman-Schwinger asymptotic expansion at quartic criticality resolving both diverging channels with their exact spinor-derivative coefficients, together with an unconditional analytic rational-bracketed proof of nonmonotonicity for the third bound-state threshold.

A literature search conducted on 30 December 2026 across arXiv, Crossref, Zenodo, GitHub, Hexagon, and the local static Lean Zulip archive through 25 October 2026 (with OpenAlex returning HTTP 429 rate-limit errors and one Zenodo query timing out; Google Scholar, MathSciNet, and zbMATH were not separately queried), and direct examination of Simon [Sim76], Klaus [Kla77], Arazy and Zelenko [AZ05a, AZ05b, Theorems 3.3 and 3.4], Brüning, Geyler, and Pankrashkin [BGP06], Li et al. [LLWL17], and Qin, Zheng, and Zhou [QZZ20], found no prior proof in those checked sources establishing the parity-resolved $P = \pm 1$ quartic-criticality spinor coefficient $\|g_1\|^2$ or an unconditional analytic rational-bracketed nonmonotonicity proof for the third smooth-well bound-state threshold.

We consider the self-adjoint Rashba-Zeeman Pöschl-Teller Hamiltonian
$$H(v, \alpha_R, \Delta_Z) = (-\partial_x^2 - v\,\mathrm{sech}^2 x) I_2 - i\alpha_R \sigma_y \partial_x + \Delta_Z \sigma_z \qquad \text{on } H^2(\mathbb{R}; \mathbb{C}^2),$$
where $\alpha_R \ge 0$ is the Rashba coupling, $\Delta_Z > 0$ is the Zeeman half-splitting, $v > 0$ is the attractive well depth, $I_2$ is the $2 \times 2$ identity, and $\sigma_y = \left(\begin{smallmatrix} 0 & -i \\ i & 0 \end{smallmatrix}\right)$, $\sigma_z = \left(\begin{smallmatrix} 1 & 0 \\ 0 & -1 \end{smallmatrix}\right)$ are Pauli matrices. By Kato-Rellich perturbation theory [RS78], $-i\alpha_R \sigma_y \partial_x$ is $(-\partial_x^2)$-bounded with relative bound $0$, while $-v\,\mathrm{sech}^2(x) I_2$ is $(-\partial_x^2)$-compact, so $H(v, \alpha_R, \Delta_Z)$ is self-adjoint on $H^2(\mathbb{R}; \mathbb{C}^2)$ with form domain $H^1(\mathbb{R}; \mathbb{C}^2)$ and essential spectrum $[E_{\mathrm{edge}}, \infty)$, where
$$E_{\mathrm{edge}}(\alpha_R, \Delta_Z) = \begin{cases} -\Delta_Z, & \alpha_R^2 \le 2\Delta_Z, \\ -\dfrac{\alpha_R^2}{4} - \dfrac{\Delta_Z^2}{\alpha_R^2}, & \alpha_R^2 > 2\Delta_Z. \end{cases}$$
For each integer $j \ge 1$, define the $j$-th bound-state coupling threshold by
$$v_j(\alpha_R, \Delta_Z) := \inf\bigl\{v > 0 : \mathrm{dim}\,\mathrm{Ran}\,\mathbf{1}_{(-\infty, E_{\mathrm{edge}})}\bigl(H(v, \alpha_R, \Delta_Z)\bigr) \ge j\bigr\},$$
counting discrete eigenvalues strictly below the continuum edge with multiplicity (a zero-energy threshold resonance alone does not qualify), and write $H_0(\alpha_R, \Delta_Z) := H(0, \alpha_R, \Delta_Z)$ for the unperturbed Rashba-Zeeman Hamiltonian. Our main results are three theorems.

```{=latex}
\begin{theorem}[Parity decomposition and critical threshold collapse]\label{thm.parity}
Let $\alpha_R \ge 0$ and $\Delta_Z > 0$. The reflection-spinor parity involution $P := \sigma_z R_x$, where $(R_x \psi)(x) := \psi(-x)$, commutes with $H(v, \alpha_R, \Delta_Z)$ for all $v > 0$, splitting $L^2(\mathbb{R}; \mathbb{C}^2) = \mathcal{H}_+ \oplus \mathcal{H}_-$ into $P = +1$ and $P = -1$ sectors. Via the $2 \times 2$ Birman-Schwinger operator $K(\varepsilon) := \mathrm{sech}(x)(H_0 - E_{\mathrm{edge}} + \varepsilon)^{-1}\mathrm{sech}(x)$ ($\varepsilon > 0$):
\begin{enumerate}[label=(\arabic*)]
\item $v_1(\alpha_R, \Delta_Z) = 0$ for all $\alpha_R \ge 0$ and $\Delta_Z > 0$;
\item $v_2(\alpha_R, \Delta_Z) > 0$ for all subcritical couplings $\alpha_R^2 < 2\Delta_Z$, whereas $v_2(\alpha_R, \Delta_Z) = 0$ for all critical and supercritical couplings $\alpha_R^2 \ge 2\Delta_Z$;
\item $0 < v_3(\alpha_R, \Delta_Z) < \infty$ for all $\alpha_R \ge 0$ and $\Delta_Z > 0$.
\end{enumerate}
\end{theorem}
```

<!-- statement
id: thm-parity
label: PROVED
certificate: [results/verify_analytic.txt, results/boundary_scan.txt]
-->

Theorem 1.1 establishes an exact critical collapse of the second bound-state threshold: turning on spin-orbit coupling to the quartic threshold $\alpha_R^2 = 2\Delta_Z$ eliminates the finite threshold barrier for a second bound state. Resolving the exact weak-coupling asymptotic orders at criticality requires splitting the divergent part of the Birman-Schwinger kernel across the two opposite parity sectors.

```{=latex}
\begin{theorem}[Quartic-criticality weak-coupling binding laws]\label{thm.quartic}
Suppose $\alpha_R^2 = 2\Delta_Z$ with $\Delta_Z > 0$, and put $c := 1/(2\Delta_Z)$. Near $k = 0$, the lower free dispersion branch satisfies $E_-(k) + \Delta_Z = c k^4 + O(k^6)$. Writing $K_-(\varepsilon)$ for the lower-band contribution of $K(\varepsilon)$ projecting the free resolvent onto the $E_-(k)$ branch, as $\varepsilon \to 0^+$ the operator $K_-(\varepsilon)$ admits two limiting diverging directions, one in $P = -1$ spanned by $g_0(x) = \mathrm{sech}(x)(0, 1)^T$ and one in $P = +1$ spanned by $g_1(x) = i\,\mathrm{sech}(x)\bigl(\frac{\alpha_R}{2\Delta_Z}, x\bigr)^T$, while its compression $Q K_-(\varepsilon) Q$ onto $(\mathbb{C} g_0 \oplus \mathbb{C} g_1)^\perp$ remains uniformly bounded in norm. Consequently, as $v \to 0^+$, the two bound-state binding energies $\varepsilon_j(v) := E_{\mathrm{edge}} - E_j(v) > 0$ satisfy
$$\begin{aligned}
\varepsilon_1(v) &= \left(\frac{v\,\|g_0\|^2}{2\sqrt{2}\,c^{1/4}}\right)^{4/3}\bigl(1 + o(1)\bigr) && (P = -1), \\
\varepsilon_2(v) &= \left(\frac{v\,\|g_1\|^2}{2\sqrt{2}\,c^{3/4}}\right)^4\bigl(1 + o(1)\bigr) && (P = +1),
\end{aligned}$$
with exact spinor norms
$$\|g_0\|^2 = 2, \qquad \|g_1\|^2 = \frac{\pi^2}{6} + 2\left(\frac{\alpha_R}{2\Delta_Z}\right)^2.$$
\end{theorem}
```

<!-- statement
id: thm-quartic
label: PROVED
certificate: [results/verify_analytic.txt, results/boundary_scan.txt]
-->

Notice that the spinor momentum derivative $\chi_-'(0) = (i\alpha_R/(2\Delta_Z), 0)^T$ contributes the additive spin-orbit term $2(\alpha_R/(2\Delta_Z))^2$ inside $\|g_1\|^2$, modifying the $O(v^4)$ prefactor by a factor $(1 + 12(\alpha_R/(2\Delta_Z))^2/\pi^2)^4$ relative to a scalar fourth-order operator with the same $c k^4$ dispersion. In addition, the supercritical bound-state pair in Theorem 1.1 matches the opposite-parity strong-coupling mechanism observed for finite square wells [LLWL17] (which transfers to the supercritical smooth well by interval domination on any fixed central interval), whereas the exact quartic-criticality spinor coefficient $\|g_1\|^2$ and the unconditional third-threshold brackets below are specific to the smooth Rashba-Zeeman wire. Figure 1 illustrates the dispersion transition at $\Delta_Z = 1/2$ and compares the parity-resolved $v^{4/3}$ and $v^4$ weak-coupling asymptotics against finite-grid Birman-Schwinger diagnostics on the finite-$\varepsilon$ range $\varepsilon \in [10^{-10}, 10^{-5}]$.

![Lower-band dispersion transition and quartic-criticality weak-coupling scaling. Panel (a) plots the shifted lower free band $E_-(k) - E_{\mathrm{edge}}$ at $\Delta_Z = 1/2$ for $\alpha_R = 0.5$ (quadratic subcritical), $\alpha_R = 1.0$ (quartic critical), and $\alpha_R = 2.0$ (double-well supercritical with minima at $\pm k_*$). Panel (b) compares the exact weak-coupling asymptotics of Theorem 1.2 against parity-resolved finite-grid Birman-Schwinger diagnostics at criticality ($\alpha_R = 1, \Delta_Z = 1/2$) on $\varepsilon \in \lbrack 10^{-10}, 10^{-5} \rbrack$, showing finite-$\varepsilon$ agreement with the predicted $v^{4/3}$ ($P = -1$) and $v^4$ ($P = +1$) scaling laws.](figures/fig1_critical_dispersion_and_scaling.pdf)

<!-- audio-description
Two-panel figure. Panel (a) plots the shifted lower free dispersion branch E_-(k) - E_edge at Delta_Z = 1/2 across k in [-2.1, 2.1], comparing the quadratic subcritical minimum (alpha_R = 0.5, dashed blue), the flat quartic critical valley (alpha_R = 1.0, solid red), and the double-well supercritical dispersion (alpha_R = 2.0, dot-dash teal) with minima marked at +-k_*. Panel (b) plots binding energy eps on log-log axes from 1e-10 to 1e-5 against potential strength v from 1.5e-9 to 0.18 at alpha_R = 1, Delta_Z = 1/2, showing exact Theorem 1.2 slopes v^{4/3} (solid blue, P = -1) and v^4 (dashed red, P = +1) closely matched by open-circle and open-square finite-grid Birman-Schwinger points.
-->

Turning from the critical weak-coupling regime to higher excited states, we next examine the third bound-state threshold $v_3(\alpha_R, \Delta_Z)$. Unlike the collapsed second threshold ($v_2 \equiv 0$ for $\alpha_R^2 \ge 2\Delta_Z$) and the zero-threshold ground state ($v_1 \equiv 0$), this third threshold exhibits reentrant nonmonotonic behavior as $\alpha_R$ varies. To establish nonmonotonicity unconditionally without numerical sign oracles or continuity or subcritical monotonicity assumptions on $v_3$, we fix $\Delta_Z = 1/2$ (so criticality lies at $a := \alpha_R = 1$) and prove explicit analytic brackets at $a = 0$, $a = 1$, and $a > 1$ with rational anchors $2$, $2/5$, $4/3$, $8/5$, and $5/2$.

```{=latex}
\begin{theorem}[Unconditional analytic proof of reentrant third-state nonmonotonicity]\label{thm.reentrant}
Fix $\Delta_Z = 1/2$ and write $v_3(a) := v_3(a, 1/2)$ for $a = \alpha_R \ge 0$. For $a > 1$, set $b := (a - 1/a)/2$ and $c_0 := (a + 1/a)/2$. Then:
\begin{enumerate}[label=(\arabic*)]
\item $v_3(0) = 2$;
\item at criticality $a = 1$, $\dfrac{2}{5} \le v_3(1) \le \dfrac{8}{16 - \pi^2} < \dfrac{4}{3}$;
\item for every $a > 1$, $\dfrac{2b}{c_0} \le v_3(a) \le \dfrac{2c_0}{b}$, which gives $\dfrac{8}{5} \le v_3(3) \le \dfrac{5}{2}$ at $a = 3$ and forces $\lim_{a \to \infty} v_3(a) = 2$.
\end{enumerate}
In particular, $v_3(0) = 2 > \frac{4}{3} > \frac{8}{16-\pi^2} \ge v_3(1)$ and $v_3(1) \le \frac{8}{16-\pi^2} < \frac{4}{3} < \frac{8}{5} \le v_3(3)$, so $v_3$ is neither monotone nondecreasing nor monotone nonincreasing on $\lbrack 0, \infty)$.
\end{theorem}
```

<!-- statement
id: thm-reentrant
label: PROVED
certificate: [results/verify_analytic.txt, results/boundary_scan.txt]
-->

The rest of the paper is organized as follows. Section 2 establishes the parity symmetry, free spectral edges, and $2 \times 2$ Birman-Schwinger framework, proving Theorem 1.1. Section 3 carries out the quartic-criticality asymptotic analysis in each parity sector to prove Theorem 1.2. Section 4 proves Theorem 1.3 via the sum-of-squares energy identity, compactly supported three-trial construction, Volterra Cauchy bound, and orthogonal rotation conjugacy. Section 5 documents the Lean 4 kernel certificates and supplementary pure-Python verifications.

# Parity symmetry and Birman-Schwinger reduction {#sec.parity}

We first diagonalize the free Rashba-Zeeman operator $H_0(\alpha_R, \Delta_Z) := -\partial_x^2 I_2 - i\alpha_R \sigma_y \partial_x + \Delta_Z \sigma_z$ and verify its reflection-spinor parity symmetry.

```{=latex}
\begin{lemma}[Parity involution and free dispersion]\label{lem.free}
Let $P = \sigma_z R_x$ on $L^2(\mathbb{R}; \mathbb{C}^2)$. Then $P = P^* = P^{-1}$ preserves $H^2(\mathbb{R}; \mathbb{C}^2)$ and $H^1(\mathbb{R}; \mathbb{C}^2)$ and satisfies $P H(v, \alpha_R, \Delta_Z) P = H(v, \alpha_R, \Delta_Z)$ for all $v, \alpha_R, \Delta_Z$. Under the Fourier transform $\hat{\psi}(k) = \int_{\mathbb{R}} e^{-ikx} \psi(x)\,dx$, $H_0$ becomes multiplication by $H_0(k) = k^2 I_2 + \alpha_R k \sigma_y + \Delta_Z \sigma_z$, whose eigenvalues are $E_\pm(k) = k^2 \pm \sqrt{\alpha_R^2 k^2 + \Delta_Z^2}$ with essential spectrum $\sigma_{\mathrm{ess}}(H(v)) = \lbrack E_{\mathrm{edge}}, \infty)$.
\end{lemma}
```

<!-- statement
id: lem-free
label: PROVED
certificate: [results/verify_analytic.txt, results/boundary_scan.txt]
-->

```{=latex}
\begin{proof}
```
Since $R_x^2 = I$, $\sigma_z^2 = I_2$, and $R_x \partial_x R_x = -\partial_x$, while $\sigma_z \sigma_y \sigma_z = -\sigma_y$, we obtain
$$P(-i\alpha_R \sigma_y \partial_x)P = -i\alpha_R (\sigma_z \sigma_y \sigma_z)(R_x \partial_x R_x) = -i\alpha_R (-\sigma_y)(-\partial_x) = -i\alpha_R \sigma_y \partial_x.$$
Both $-\partial_x^2 I_2 - v\,\mathrm{sech}^2(x)I_2$ and $\Delta_Z \sigma_z$ commute with $R_x$ and $\sigma_z$, so $P H P = H$. In Fourier space, $-i\partial_x \mapsto k$, giving $H_0(k) = k^2 I_2 + \alpha_R k \sigma_y + \Delta_Z \sigma_z$ with trace $2k^2$ and determinant $k^4 - (\alpha_R^2 k^2 + \Delta_Z^2)$, hence free eigenvalues
$$E_\pm(k) = k^2 \pm \sqrt{\alpha_R^2 k^2 + \Delta_Z^2}.$$
Differentiating $E_-(k)$ yields
$$E_-'(k) = k\left(2 - \frac{\alpha_R^2}{\sqrt{\alpha_R^2 k^2 + \Delta_Z^2}}\right).$$
When $\alpha_R^2 \le 2\Delta_Z$, the bracket is positive for $k \ne 0$, so $E_-(k)$ attains its unique global minimum $E_{\mathrm{edge}} = -\Delta_Z$ at $k = 0$. When $\alpha_R^2 > 2\Delta_Z$, the bracket vanishes at $\pm k_*$ where $k_* = \sqrt{\alpha_R^2/4 - \Delta_Z^2/\alpha_R^2} > 0$, giving two symmetric global minima $E_-(\pm k_*) = -\alpha_R^2/4 - \Delta_Z^2/\alpha_R^2 = E_{\mathrm{edge}}$. Because $V(x) = -v\,\mathrm{sech}^2(x)I_2$ is $(-\partial_x^2)$-compact, Weyl's theorem gives $\sigma_{\mathrm{ess}}(H(v)) = \sigma(H_0) = [E_{\mathrm{edge}}, \infty)$.
```{=latex}
\end{proof}
```

For any $\varepsilon > 0$, set $s(x) := \mathrm{sech}(x) > 0$ so that $V = -v s^2 I_2$, and define the Birman-Schwinger operator
$$K(\varepsilon) := s (H_0 - E_{\mathrm{edge}} + \varepsilon)^{-1} s \qquad \text{on } L^2(\mathbb{R}; \mathbb{C}^2).$$
Since $E_+(k) \ge E_-(k) \ge E_{\mathrm{edge}}$, the resolvent $G(q) := (H_0(q) - E_{\mathrm{edge}} + \varepsilon)^{-1}$ is strictly positive and bounded by $\varepsilon^{-1}$. Using the unitary Fourier operator $U := (2\pi)^{-1/2}\mathcal{F}$, we have $K(\varepsilon) = s U^* G U s = T^* T$ with $T := G^{1/2} U s$. In momentum space with Lebesgue measure $dq$, $K(\varepsilon)$ has integral kernel
$$K(\varepsilon; k, k') = \frac{1}{(2\pi)^2} \int_{\mathbb{R}} \hat{s}(k - q)\,G(q)\,\hat{s}(q - k')\,dq.$$
Because $\|T\|_{\mathrm{HS}}^2 = \frac{\|s\|_2^2}{2\pi} \int_{\mathbb{R}} \mathrm{tr}\,G(q)\,dq < \infty$ (as $s \in L^2(\mathbb{R})$ and $\mathrm{tr}\,G(q) \in L^1(\mathbb{R})$), $K(\varepsilon)$ is a positive self-adjoint trace-class operator that commutes with $P$.

```{=latex}
\begin{lemma}[Parity-resolved Birman-Schwinger principle]\label{lem.bs}
For every $\varepsilon > 0$ and $v > 0$, $E_{\mathrm{edge}} - \varepsilon$ is a discrete eigenvalue of $H(v, \alpha_R, \Delta_Z)$ of multiplicity $m$ (respectively $m_\pm$ in sector $\mathcal{H}_\pm$) if and only if $1/v$ is an eigenvalue of $K(\varepsilon)$ of multiplicity $m$ (respectively $m_\pm$ on $\mathcal{H}_\pm$). Moreover, if $\mu_1(\varepsilon) \ge \mu_2(\varepsilon) \ge \cdots > 0$ denote the ordered eigenvalues of $K(\varepsilon)$, each $\mu_j(\varepsilon)$ is strictly increasing as $\varepsilon \downarrow 0^+$, and
$$v_j(\alpha_R, \Delta_Z) = \lim_{\varepsilon \downarrow 0^+} \frac{1}{\mu_j(\varepsilon)}.$$
\end{lemma}
```

<!-- statement
id: lem-bs
label: PROVED
certificate: [results/verify_analytic.txt]
-->

```{=latex}
\begin{proof}
```
Standard Birman-Schwinger equivalence [Sim76, Kla77, RS78]: if $(H_0 - v s^2)\psi = (E_{\mathrm{edge}} - \varepsilon)\psi$ with $\psi \in H^2(\mathbb{R}; \mathbb{C}^2)$, then $\phi := s \psi \in L^2(\mathbb{R}; \mathbb{C}^2)$ is nonzero (since $s > 0$) and solves $v K(\varepsilon)\phi = \phi$; conversely, if $v K(\varepsilon)\phi = \phi$, setting $\psi := v (H_0 - E_{\mathrm{edge}} + \varepsilon)^{-1} (s\phi) \in H^2(\mathbb{R}; \mathbb{C}^2)$ recovers $(H_0 - v s^2)\psi = (E_{\mathrm{edge}} - \varepsilon)\psi$ with $s\psi = \phi$. Since $P$ commutes with both $H_0$ and $s$, the equivalence restricts identically to $\mathcal{H}_+$ and $\mathcal{H}_-$. Because $(H_0 - E_{\mathrm{edge}} + \varepsilon)^{-1}$ is operator-monotone increasing as $\varepsilon \downarrow 0^+$, each $\mu_j(\varepsilon)$ increases strictly as $\varepsilon \downarrow 0^+$, and the min-max principle yields $\mathrm{dim}\,\mathrm{Ran}\,\mathbf{1}_{(-\infty, E_{\mathrm{edge}} - \varepsilon]}(H(v)) = \#\{j : v \mu_j(\varepsilon) \ge 1\}$. Taking $\varepsilon \downarrow 0^+$ gives $v_j = (\lim_{\varepsilon \downarrow 0^+} \mu_j(\varepsilon))^{-1}$.
```{=latex}
\end{proof}
```

```{=latex}
\begin{proof}[Proof of Theorem \ref{thm.parity}]
```
Decompose $K(\varepsilon) = K_-(\varepsilon) + K_+(\varepsilon)$ via the spectral projections $\Pi_\pm(k) = |\chi_\pm(k)\rangle\langle\chi_\pm(k)|$ of $H_0(k)$, where
$$K_-(\varepsilon) = \int_{\mathbb{R}} \frac{|g(\cdot; k)\rangle\langle g(\cdot; k)|}{2\pi (E_-(k) - E_{\mathrm{edge}} + \varepsilon)}\,dk, \qquad g(x; k) := s(x) e^{ikx} \chi_-(k).$$
Since $E_+(k) - E_{\mathrm{edge}} \ge 2\Delta_Z > 0$ for all $k \in \mathbb{R}$, $\|K_+(\varepsilon)\| \le \|s\|_\infty^2 / (2\Delta_Z) = 1/(2\Delta_Z)$ uniformly in $\varepsilon > 0$.

1. **Subcritical regime ($\alpha_R^2 < 2\Delta_Z$).** Here $E_{\mathrm{edge}} = -\Delta_Z$ and $E_-(k) + \Delta_Z = (1 - \frac{\alpha_R^2}{2\Delta_Z}) k^2 + O(k^4)$ near $k = 0$, with $E_-(k) + \Delta_Z \ge c_1 \min(k^2, 1)$ for some $c_1 > 0$. Writing $g(x; k) = g_0(x) + r_1(x; k)$ where $g_0(x) = s(x)(0, 1)^T$, we have $\|r_1(\cdot; k)\|_{L^2} \le C |k|$ for $|k| \le 1$ because $x s(x) \in L^2$ and $\chi_-'(0)$ is finite. Evaluating on $g_0 \in \mathcal{H}_-$ gives $\langle g_0, K_-(\varepsilon) g_0 \rangle \sim c' \varepsilon^{-1/2} \to \infty$, so $\mu_1(\varepsilon) \to \infty$ and $v_1 = 0$. On the orthogonal complement $(\mathbb{C} g_0)^\perp$, we have $|\langle g(\cdot; k), \phi \rangle|^2 = |\langle r_1(\cdot; k), \phi \rangle|^2 \le C k^2 \|\phi\|^2$ on $|k| \le 1$, and by Plancherel on $|k| \ge 1$,
$$\int_{|k|\ge 1} |\langle g(\cdot; k), \phi\rangle|^2\,dk \le 2\pi \|\phi\|^2.$$
Hence $\langle \phi, K_-(\varepsilon)\phi \rangle \le C_2 \|\phi\|^2$ uniformly in $\varepsilon > 0$, so $\mu_2(\varepsilon)$ remains bounded as $\varepsilon \downarrow 0^+$ and $v_2(\alpha_R, \Delta_Z) > 0$.

2. **Critical regime ($\alpha_R^2 = 2\Delta_Z$).** As shown in detail in Section 3, $E_-(k) + \Delta_Z = c k^4 + O(k^6)$ produces two limiting diverging directions $g_0 \in \mathcal{H}_-$ ($\mu_1(\varepsilon) \asymp \varepsilon^{-3/4}$) and $g_1 \in \mathcal{H}_+$ ($\mu_2(\varepsilon) \asymp \varepsilon^{-1/4}$), while on $(\mathbb{C} g_0 \oplus \mathbb{C} g_1)^\perp$ the compressed kernel $Q K_-(\varepsilon) Q$ remains uniformly bounded in norm as $\varepsilon \downarrow 0^+$. Thus $v_1 = v_2 = 0$ and $v_3 > 0$.

3. **Supercritical regime ($\alpha_R^2 > 2\Delta_Z$).** Near the two nondegenerate minima $\pm k_*$ ($k_* > 0$), $E_-(k) - E_{\mathrm{edge}} = \kappa_2 (|k| - k_*)^2 + O((|k| - k_*)^3)$ at both $\pm k_*$ with $\kappa_2 = E_-''(k_*)/2 > 0$. Setting $u_\pm(x) := s(x) e^{\pm i k_* x} \chi_-(\pm k_*)$, the vectors $u_+$ and $u_-$ are linearly independent because their spinor overlap satisfies $|\langle \chi_-(k_*), \chi_-(-k_*)\rangle| = \Delta_Z / \sqrt{\Delta_Z^2 + \alpha_R^2 k_*^2} < 1$ and their spatial overlap satisfies
$$\left|\int_{\mathbb{R}} \mathrm{sech}^2(x) e^{-2ik_* x}\,dx\right| = \frac{2\pi k_*}{\sinh(\pi k_*)} < 2,$$
so $|\langle u_+, u_- \rangle| < 2 = \|u_+\| \|u_-\|$. Rescaling $k = \pm k_* + \varepsilon^{1/2} t$ gives $\varepsilon^{1/2} K(\varepsilon) \to \frac{1}{2\sqrt{\kappa_2}} (|u_+\rangle\langle u_+| + |u_-\rangle\langle u_-|)$ in operator norm (while on $\{u_+, u_-\}^\perp$ the Taylor remainder supplies $O((|k| - k_*)^2)$ cancellation near each minimum), so exactly two eigenvalues of $K(\varepsilon)$ diverge like $\varepsilon^{-1/2}$ and all remaining eigenvalues stay bounded. Hence $v_1 = v_2 = 0$ and $v_3 > 0$.

4. **Finiteness of $v_3$.** Taking three disjointly supported smooth test functions $\phi_1, \phi_2, \phi_3 \in C_c^\infty(\mathbb{R}; \mathbb{C}^2)$ on $(0, 1)$, $(1, 2)$, $(2, 3)$ yields $\langle \phi_m, (H_0 - E_{\mathrm{edge}})\phi_m \rangle < \infty$ and $\langle \phi_m, s^2 \phi_m \rangle > 0$ with zero cross terms, so $v_3(\alpha_R, \Delta_Z) \le \max_m \langle \phi_m, (H_0 - E_{\mathrm{edge}})\phi_m \rangle / \langle \phi_m, s^2 \phi_m \rangle < \infty$.
```{=latex}
\end{proof}
```

This completes the proof of Theorem 1.1 across all three coupling regimes; we now compute the exact weak-coupling exponents along the critical seam.

# Quartic-criticality weak-coupling laws {#sec.quartic}

We now specialize to the quartic critical curve $\alpha_R^2 = 2\Delta_Z$ ($\Delta_Z > 0$, $c = 1/(2\Delta_Z)$) and prove Theorem 1.2.

```{=latex}
\begin{proof}[Proof of Theorem \ref{thm.quartic}]
```
Let $r(k) := \sqrt{\alpha_R^2 k^2 + \Delta_Z^2} = \Delta_Z \sqrt{1 + \frac{2k^2}{\Delta_Z}}$. Expanding at $k = 0$ gives
$$E_-(k) + \Delta_Z = k^2 + \Delta_Z - \Delta_Z\left(1 + \frac{k^2}{\Delta_Z} - \frac{k^4}{2\Delta_Z^2} + \frac{k^6}{2\Delta_Z^3} + O(k^8)\right) = c k^4 - \frac{k^6}{2\Delta_Z^2} + O(k^8), \qquad c = \frac{1}{2\Delta_Z} > 0.$$
A normalized eigenvector for $E_-(k)$ is
$$\chi_-(k) = \frac{1}{\sqrt{\alpha_R^2 k^2 + (r(k) + \Delta_Z)^2}}\begin{pmatrix} i\alpha_R k \\ r(k) + \Delta_Z \end{pmatrix}.$$
At $k = 0$, $r(0) = \Delta_Z$, giving $\chi_-(0) = (0, 1)^T$, and differentiating once at $k = 0$ gives $\chi_-'(0) = (i\alpha_R/(2\Delta_Z), 0)^T$. Expanding $g(x; k) = s(x) e^{ikx} \chi_-(k)$ up to $k^2$ yields
$$g(x; k) = s(x) \left(1 + ikx - \frac{k^2 x^2}{2} + \cdots\right)\left[\begin{pmatrix} 0 \\ 1 \end{pmatrix} + k\begin{pmatrix} i\alpha_R/(2\Delta_Z) \\ 0 \end{pmatrix} + O(k^2)\right] = g_0(x) + k g_1(x) + r_2(x; k),$$
where
$$g_0(x) = \mathrm{sech}(x)\begin{pmatrix} 0 \\ 1 \end{pmatrix}, \qquad g_1(x) = i\,\mathrm{sech}(x)\begin{pmatrix} \alpha_R/(2\Delta_Z) \\ x \end{pmatrix}.$$

Let us check the parity of $g(x; k)$, $g_0$, and $g_1$. Observe from the explicit formula for $\chi_-(k)$ that $\sigma_z \chi_-(k) = \frac{1}{N(k)}\left(\begin{smallmatrix} i\alpha_R k \\ -(r(k)+\Delta_Z) \end{smallmatrix}\right) = -\chi_-(-k)$ (where $N(k) = \sqrt{\alpha_R^2 k^2 + (r(k)+\Delta_Z)^2}$). Consequently,
$$(P g(\cdot; k))(x) = \sigma_z s(-x) e^{-ikx} \chi_-(k) = s(x) e^{-ikx} \sigma_z \chi_-(k) = - s(x) e^{-ikx} \chi_-(-k) = -g(x; -k).$$
Therefore the even part $g_{\mathrm{even}}(x; k) := \frac{1}{2}(g(x; k) + g(x; -k))$ lies in $\mathcal{H}_-$ ($P = -1$) and satisfies $g_{\mathrm{even}}(x; k) = g_0(x) + k^2 \tilde{r}_-(x; k)$, while the odd part $g_{\mathrm{odd}}(x; k) := \frac{1}{2}(g(x; k) - g(x; -k))$ lies in $\mathcal{H}_+$ ($P = +1$) and satisfies $g_{\mathrm{odd}}(x; k) = k g_1(x) + k^3 \tilde{r}_+(x; k)$. Because $s(x) = \mathrm{sech}(x)$ decays exponentially, $(1 + |x|^3) s(x) \in L^2(\mathbb{R})$, so $\|\tilde{r}_\pm(\cdot; k)\|_{L^2} \le C$ uniformly for $|k| \le 1$.

Now compute the norms using $\int_{\mathbb{R}} \mathrm{sech}^2(x)\,dx = 2$ and $\int_{\mathbb{R}} x^2 \mathrm{sech}^2(x)\,dx = 8\sum_{n=1}^\infty (-1)^{n-1} n \int_0^\infty x^2 e^{-2nx}\,dx = 2\sum_{n=1}^\infty \frac{(-1)^{n-1}}{n^2} = \frac{\pi^2}{6}$:
$$\|g_0\|^2 = 2, \qquad \|g_1\|^2 = 2\left(\frac{\alpha_R}{2\Delta_Z}\right)^2 + \frac{\pi^2}{6}.$$
Because $P$ commutes with $K(\varepsilon)$, we analyze each parity sector independently:

1. **$P = -1$ sector ($\mathcal{H}_-$).** Decompose $\mathcal{H}_- = \mathbb{C} \hat{g}_0 \oplus (\mathbb{C} g_0)^\perp$ with limiting diverging direction $\hat{g}_0 = g_0 / \|g_0\|$, and let $Q_-$ denote the orthogonal projection onto $(\mathbb{C} g_0)^\perp \cap \mathcal{H}_-$. On $|k| \le 1$, $|E_-(k) + \Delta_Z - c k^4| \le C k^6$, so replacing $(E_-(k) + \Delta_Z + \varepsilon)^{-1}$ by $(c k^4 + \varepsilon)^{-1}$ incurs an error bounded on $\hat{g}_0$ by $\int_{|k|\le 1} \frac{C k^6}{(c k^4 + \varepsilon)^2}\,dk = O(\varepsilon^{-1/4})$. Using $k = (\varepsilon/c)^{1/4} t$ and $\int_{\mathbb{R}} (1 + t^4)^{-1}\,dt = \pi/\sqrt{2}$, we obtain
$$\langle \hat{g}_0, K_-(\varepsilon)\hat{g}_0 \rangle = \frac{\|g_0\|^2}{2\pi} \int_{\mathbb{R}} \frac{dk}{c k^4 + \varepsilon} + O(\varepsilon^{-1/4}) = \frac{\|g_0\|^2}{2\sqrt{2}\,c^{1/4}\,\varepsilon^{3/4}}\bigl(1 + O(\varepsilon^{1/2})\bigr).$$
On $Q_- \mathcal{H}_-$, for any unit vector $\phi \perp g_0$ we have $\langle g(\cdot; k), \phi \rangle = \langle g_{\mathrm{even}}(\cdot; k), \phi \rangle = k^2 \langle \tilde{r}_-(\cdot; k), \phi \rangle$ on $|k| \le 1$, so $|\langle g(\cdot; k), \phi \rangle|^2 / (E_-(k) + \Delta_Z + \varepsilon) \le C k^4 / (c k^4 + \varepsilon) \le C/c$ on $|k| \le 1$, while on $|k| \ge 1$ the denominator is bounded below by $c_1 > 0$ and Plancherel bounds the integral by $2\pi \|\phi\|^2 / c_1$. Combined with $\|K_+(\varepsilon)\| \le 1/(2\Delta_Z)$, this yields $\|Q_- K(\varepsilon) Q_-\| = O(1)$ uniformly in $\varepsilon > 0$. Meanwhile, because the $k^2$ term of $g_{\mathrm{even}}(\cdot; k)$ has a nonzero projection onto $Q_- \mathcal{H}_-$ (its first spinor component $-\frac{\alpha_R}{2\Delta_Z} x s(x)$ is odd and orthogonal to $g_0$), the off-diagonal block satisfies $\|Q_- K(\varepsilon) \hat{g}_0\| \le C \int_{|k|\le 1} \frac{k^2}{c k^4 + \varepsilon}\,dk + C = O(\varepsilon^{-1/4})$. Therefore the Schur complement term $\langle Q_- K(\varepsilon)\hat{g}_0, (1/v - Q_- K(\varepsilon) Q_-)^{-1} Q_- K(\varepsilon)\hat{g}_0 \rangle$ is $O(\varepsilon^{-1/2})$ (relative order $O(\varepsilon^{1/4})$ against the leading $\varepsilon^{-3/4}$ term), yielding the unique lowest eigenvalue equation
$$\frac{1}{v} = \frac{\|g_0\|^2}{2\sqrt{2}\,c^{1/4}\,\varepsilon_1^{3/4}}\bigl(1 + O(\varepsilon_1^{1/4})\bigr) \implies \varepsilon_1(v) = \left(\frac{v\,\|g_0\|^2}{2\sqrt{2}\,c^{1/4}}\right)^{4/3}\bigl(1 + o(1)\bigr).$$

2. **$P = +1$ sector ($\mathcal{H}_+$).** Decompose $\mathcal{H}_+ = \mathbb{C} \hat{g}_1 \oplus (\mathbb{C} g_1)^\perp$ with limiting diverging direction $\hat{g}_1 = g_1 / \|g_1\|$, and let $Q_+$ denote the orthogonal projection onto $(\mathbb{C} g_1)^\perp \cap \mathcal{H}_+$. Replacing $(E_-(k) + \Delta_Z + \varepsilon)^{-1}$ by $(c k^4 + \varepsilon)^{-1}$ on $|k| \le 1$ incurs an error bounded on $\hat{g}_1$ by $\int_{|k|\le 1} \frac{C k^8}{(c k^4 + \varepsilon)^2}\,dk = O(1)$. Using $k = (\varepsilon/c)^{1/4} t$ and $\int_{\mathbb{R}} t^2 (1 + t^4)^{-1}\,dt = \pi/\sqrt{2}$, we find
$$\langle \hat{g}_1, K_-(\varepsilon)\hat{g}_1 \rangle = \frac{\|g_1\|^2}{2\pi} \int_{\mathbb{R}} \frac{k^2\,dk}{c k^4 + \varepsilon} + O(1) = \frac{\|g_1\|^2}{2\sqrt{2}\,c^{3/4}\,\varepsilon^{1/4}}\bigl(1 + O(\varepsilon^{1/4})\bigr).$$
For any unit vector $\phi \in Q_+ \mathcal{H}_+$, $\langle g(\cdot; k), \phi \rangle = k^3 \langle \tilde{r}_+(\cdot; k), \phi \rangle$ on $|k| \le 1$, so the compressed integrand is bounded by $C k^6 / (c k^4 + \varepsilon) \le C k^2 / c$ on $|k| \le 1$ and by Plancherel on $|k| \ge 1$, giving $\|Q_+ K(\varepsilon) Q_+\| = O(1)$ uniformly in $\varepsilon > 0$. Moreover, the off-diagonal coupling satisfies $\|Q_+ K(\varepsilon)\hat{g}_1\| \le C \int_{|k|\le 1} \frac{|k|^4}{c k^4 + \varepsilon}\,dk + C = O(1)$ uniformly as $\varepsilon \to 0^+$. Thus the Schur complement on $\mathcal{H}_+$ gives
$$\frac{1}{v} = \frac{\|g_1\|^2}{2\sqrt{2}\,c^{3/4}\,\varepsilon_2^{1/4}}\bigl(1 + O(\varepsilon_2^{1/4})\bigr) \implies \varepsilon_2(v) = \left(\frac{v\,\|g_1\|^2}{2\sqrt{2}\,c^{3/4}}\right)^4\bigl(1 + o(1)\bigr).$$
Because the compressed operator $(Q_- \oplus Q_+) K(\varepsilon) (Q_- \oplus Q_+)$ is uniformly bounded in norm as $\varepsilon \downarrow 0^+$, $v_3 > 0$ holds at criticality, completing the proof.
```{=latex}
\end{proof}
```

Table 1 reports finite-grid parity-resolved Birman-Schwinger diagnostics ($N = 340$ composite nodes on $k \in \lbrack -14, 14 \rbrack$) at $\alpha_R = 1, \Delta_Z = 1/2$ ($c = 1$), showing finite-range agreement within $0.705\%$ for $v_1$ (limited by fixed quadrature discretization near $k = 0$) and $0.024\%$ for $v_2$ at $\varepsilon = 10^{-10}$ against Theorem 1.2's asymptotic formulas $\sqrt{2}\,\varepsilon^{3/4}$ and $2\sqrt{2}\,\varepsilon^{1/4} / (\pi^2/6 + 2)$.

| $\varepsilon$ | $v_1$ ($P = -1$) | $v_1^{\mathrm{asymp}}$ | $v_1 / v_1^{\mathrm{asymp}}$ | $v_2$ ($P = +1$) | $v_2^{\mathrm{asymp}}$ | $v_2 / v_2^{\mathrm{asymp}}$ |
|---:|---:|---:|---:|---:|---:|---:|
| $10^{-5}$ | $0.00024999$ | $0.00025149$ | $0.99404$ | $0.04691419$ | $0.04363704$ | $1.07510$ |
| $10^{-6}$ | $0.00004442$ | $0.00004472$ | $0.99329$ | $0.02551333$ | $0.02453891$ | $1.03971$ |
| $10^{-7}$ | $0.00000790$ | $0.00000795$ | $0.99306$ | $0.01407965$ | $0.01379924$ | $1.02032$ |
| $10^{-8}$ | $0.00000140$ | $0.00000141$ | $0.99298$ | $0.00783420$ | $0.00775989$ | $1.00958$ |
| $10^{-9}$ | $0.00000025$ | $0.00000025$ | $0.99296$ | $0.00437935$ | $0.00436370$ | $1.00359$ |
| $10^{-10}$ | $0.00000004$ | $0.00000004$ | $0.99295$ | $0.00245446$ | $0.00245389$ | $1.00023$ |

: Parity-resolved finite-grid Birman-Schwinger diagnostics ($N = 340$ composite quadrature nodes on $k \in \lbrack -14, 14 \rbrack$, $\alpha_R = 1, \Delta_Z = 1/2$, $c = 1$) compared against Theorem 1.2 asymptotic predictions $v_1^{\mathrm{asymp}} = \sqrt{2}\,\varepsilon^{3/4}$ and $v_2^{\mathrm{asymp}} = 2\sqrt{2}\,\varepsilon^{1/4}/(\pi^2/6 + 2)$.

These finite-grid diagnostic numbers confirm the predicted parity-separated scaling exponents before we turn to the variational brackets for $v_3$.

# Analytic proof of reentrant third-state nonmonotonicity {#sec.reentrant}

Throughout this section we fix $\Delta_Z = 1/2$ and write $a := \alpha_R \ge 0$, $W(x) := \mathrm{sech}^2 x$, and $E_{\mathrm{edge}}(a) := E_{\mathrm{edge}}(a, 1/2)$. We prove Theorem 1.3 via three independent analytic estimates at $a = 0$, $a = 1$, and $a > 1$.

## Exact threshold at $a = 0$ {#sec.a0}

At $a = 0$, $H_0 + \frac{1}{2} I_2 = \mathrm{diag}(-\partial_x^2 + 1, -\partial_x^2)$ decouples completely. For any $\psi = (u, w)^T \in H^1(\mathbb{R}; \mathbb{C}^2)$,
$$\langle \psi, (H(v, 0, 1/2) + \tfrac{1}{2})\psi \rangle = \int_{\mathbb{R}} \bigl(|u'|^2 + |u|^2 - v W |u|^2\bigr)\,dx + \int_{\mathbb{R}} \bigl(|w'|^2 - v W |w|^2\bigr)\,dx.$$
For the scalar Pöschl-Teller operator $L_v := -\partial_x^2 - v W$, the function $\phi_0(x) = \mathrm{sech}(x)$ satisfies $L_2 \phi_0 = -\phi_0$ (so $L_2 + 1$ has ground state $\phi_0$ at $0$), while $\phi_1(x) = \tanh x$ satisfies $L_2 \phi_1 = 0$ with $\phi_1(0) = 0$ and $\phi_1(x) > 0$ on $(0, \infty)$. For any $w \in C_c^\infty(\mathbb{R} \setminus \{0\})$, writing $w(x) = \tanh(x) g(x)$ and integrating by parts gives the exact Picone factorization
$$\int_{\mathbb{R}} \bigl(|w'|^2 - 2 W |w|^2\bigr)\,dx = \int_{\mathbb{R}} \tanh^2(x)\,|g'(x)|^2\,dx \ge 0.$$
By density of $C_c^\infty(\mathbb{R} \setminus \{0\})$ in $\{w \in H^1(\mathbb{R}) : w(0) = 0\}$, the bound $\int_{\mathbb{R}} (|w'|^2 - 2W|w|^2)\,dx \ge 0$ holds whenever $w(0) = 0$. Meanwhile, because $\phi_0(x) = \mathrm{sech}(x) > 0$ is the simple ground state of $L_2 + 1$ at eigenvalue $0$, we obtain $\int_{\mathbb{R}} (|u'|^2 + |u|^2 - 2W|u|^2)\,dx \ge 0$ on $\{u \in H^1(\mathbb{R}) : \langle u, \phi_0 \rangle = 0\}$. Hence on the codimension-two subspace $\{(u, w) \in H^1(\mathbb{R}; \mathbb{C}^2) : \langle u, \phi_0 \rangle = 0,\, w(0) = 0\}$, the shifted form $\langle \psi, (H(v, 0, 1/2) + \frac{1}{2})\psi \rangle$ is nonnegative for all $v \le 2$, so at most two eigenvalues lie strictly below $-1/2$ and $v_3(0) \ge 2$. Conversely, for any $v > 2$, take an even smooth cutoff $\eta_R(x) = \eta(x/R)$ so that $(0, \eta_R)$ and $(0, \eta_R \tanh x)$ have opposite parity and zero cross terms in both the energy and $W$-inner products. Their Rayleigh quotients in the lower channel converge to $0$ and $2$ as $R \to \infty$, while $(\mathrm{sech}\,x, 0)$ in the upper channel has quotient
$$\frac{\int_{\mathbb{R}} (\mathrm{sech}'^2 + \mathrm{sech}^2)\,dx}{\int_{\mathbb{R}} \mathrm{sech}^4\,dx} = \frac{2/3 + 2}{4/3} = 2 < v.$$
Thus $v_3(0) = 2$.

## Sum-of-squares factorization for $a \ge 1$ {#sec.sos}

```{=latex}
\begin{lemma}[Sum-of-squares representation]\label{lem.sos}
For every $a \ge 1$ at $\Delta_Z = 1/2$, put $b := (a - 1/a)/2$, $c_0 := (a + 1/a)/2$, and $B := \begin{pmatrix} 0 & b \\ -c_0 & 0 \end{pmatrix}$. Then for every $\psi = (u, w)^T \in H^1(\mathbb{R}; \mathbb{C}^2)$,
$$\langle \psi, (H_0(a, 1/2) - E_{\mathrm{edge}}(a))\psi \rangle = \int_{\mathbb{R}} |\psi'(x) + B\psi(x)|^2\,dx.$$
\end{lemma}
```

<!-- statement
id: lem-sos
label: PROVED
certificate: [results/verify_analytic.txt]
-->

```{=latex}
\begin{proof}
```
Observe that $c_0 + b = a$, $c_0^2 = \frac{1}{2} + \frac{a^2}{4} + \frac{1}{4a^2} = \frac{1}{2} - E_{\mathrm{edge}}(a)$, and $b^2 = -\frac{1}{2} + \frac{a^2}{4} + \frac{1}{4a^2} = -\frac{1}{2} - E_{\mathrm{edge}}(a)$. For real components (and by taking real parts of complex inner products), the algebraic identity
$$(u' + bw)^2 + (w' - c_0 u)^2 = (u')^2 + (w')^2 - 2a u w' + b^2 w^2 + c_0^2 u^2 + 2b (u w' + u' w)$$
holds pointwise. Integrating over $\mathbb{R}$, the boundary term $\int_{\mathbb{R}} 2b\,\mathrm{Re}(\bar{u} w)'\,dx$ vanishes for any $\psi \in H^1(\mathbb{R}; \mathbb{C}^2)$, and integrating the spin-orbit term
$$\langle \psi, (-i a \sigma_y \partial_x)\psi \rangle = \int_{\mathbb{R}} a(-\bar{u} w' + \bar{w} u')\,dx = -2a\,\mathrm{Re}\int_{\mathbb{R}} \bar{u} w'\,dx$$
yields $\int_{\mathbb{R}} |\psi' + B\psi|^2\,dx = \langle \psi, (H_0 - E_{\mathrm{edge}})\psi \rangle$.
```{=latex}
\end{proof}
```

## Critical brackets at $a = 1$ {#sec.a1}

At $a = 1$, $b = 0$ and $c_0 = 1$, so the shifted free energy is
$$E(\psi) := \int_{\mathbb{R}} \bigl(|u'|^2 + |w' - u|^2\bigr)\,dx, \qquad M(\psi) := \int_{\mathbb{R}} \mathrm{sech}^2(x)\,\bigl(|u|^2 + |w|^2\bigr)\,dx.$$

**Upper bound $v_3(1) \le 8/(16 - \pi^2)$.** Define three smooth ideal profiles:
$$\psi_1 = \begin{pmatrix} 0 \\ 1 \end{pmatrix}, \qquad \psi_2 = \begin{pmatrix} 1 \\ x \end{pmatrix}, \qquad \psi_3(x) = \begin{pmatrix} \tanh x \\ \log\cosh x - \mu_0 \end{pmatrix}, \qquad \mu_0 := 1 - \ln 2.$$
Let $I(p) := \int_{\mathbb{R}} \mathrm{sech}^p(x)\,dx = \sqrt{\pi}\,\Gamma(p/2)/\Gamma((p+1)/2)$ for $p > 0$. Since $\mathrm{sech}^p(x) = e^{-p\log\cosh x}$, differentiating $\ln I(p)$ at $p = 2$ gives
$$\frac{I'(2)}{I(2)} = \frac{1}{2}\bigl(\psi_{\Gamma}(1) - \psi_{\Gamma}(3/2)\bigr) = \ln 2 - 1 = -\mu_0, \qquad \frac{I''(2)}{I(2)} - \left(\frac{I'(2)}{I(2)}\right)^2 = (\ln I)''(2) = \frac{1}{4}\bigl(\psi_{\Gamma}'(1) - \psi_{\Gamma}'(3/2)\bigr) = 1 - \frac{\pi^2}{12},$$
where $\psi_{\Gamma}$ is the digamma function, using $\psi_{\Gamma}'(1) = \pi^2/6$ and $\psi_{\Gamma}'(3/2) = \pi^2/2 - 4$. Since $I(2) = 2$, it follows that $\int_{\mathbb{R}} W (\log\cosh x - \mu_0)\,dx = 0$ and $\int_{\mathbb{R}} W (\log\cosh x - \mu_0)^2\,dx = 2(1 - \pi^2/12)$. Centering gives $\langle \psi_3, \psi_1 \rangle_W = \int_{\mathbb{R}} W(\log\cosh x - \mu_0)\,dx = 0$ and parity gives $\langle \psi_3, \psi_2 \rangle_W = \int_{\mathbb{R}} W(\tanh x + x(\log\cosh x - \mu_0))\,dx = 0$ (odd integrand) as well as $\langle \psi_1, \psi_2 \rangle_W = \int_{\mathbb{R}} x W\,dx = 0$. Thus the three profiles are pairwise $W$-orthogonal with
$$M(\psi_1) = 2, \qquad M(\psi_2) = 2 + \frac{\pi^2}{6}, \qquad M(\psi_3) = \int_{\mathbb{R}} \mathrm{sech}^2(x)\tanh^2(x)\,dx + 2\left(1 - \frac{\pi^2}{12}\right) = \frac{2}{3} + 2 - \frac{\pi^2}{6} = \frac{16 - \pi^2}{6}.$$
Moreover, $w_j' = u_j$ identically for $j = 1, 2, 3$, so $E(\psi_1) = E(\psi_2) = 0$ and $E(\psi_3) = \int_{\mathbb{R}} \mathrm{sech}^4(x)\,dx = \frac{4}{3}$.

To realize a genuine compactly supported 3D subspace in $C_c^\infty(\mathbb{R}; \mathbb{C}^2)$, choose an even smooth cutoff $\eta \in C_c^\infty(\mathbb{R})$ with $0 \le \eta \le 1$, $\eta(y) = 1$ for $|y| \le 1$, and $\eta(y) = 0$ for $|y| \ge 2$, set $\eta_R(x) := \eta(x/R)$ for $R \ge 1$, and define
$$w_{j, R}(x) := \eta_R(x) w_j(x), \qquad u_{j, R}(x) := w_{j, R}'(x) \qquad (j = 1, 2, 3).$$
Crucially, $w_{j, R}' - u_{j, R} \equiv 0$ identically for every $R$, so $E(\psi_{j, R}) = \int_{\mathbb{R}} |u_{j, R}'|^2\,dx$. Computing the derivatives:
- $u_{1, R}' = \eta_R''$, so $E(\psi_{1, R}) = O(R^{-3}) \to 0$;
- $u_{2, R} = \phi(x/R)$ with $\phi(y) := \eta(y) + y\eta'(y)$, so $u_{2, R}' = R^{-1}\phi'(x/R)$ and $E(\psi_{2, R}) = O(R^{-1}) \to 0$;
- $u_{3, R}' - \eta_R \mathrm{sech}^2 x = 2R^{-1}\eta'(x/R)\tanh x + R^{-2}\eta''(x/R)(\log\cosh x - \mu_0)$, which is supported on $R \le |x| \le 2R$ with pointwise magnitude $O(R^{-1})$ (since $|\log\cosh x| \le |x|$), so its $L^2$-norm squared is $O(R^{-1}) \to 0$ and $E(\psi_{3, R}) \to 4/3$.

By Cauchy-Schwarz, all cross energies $E(\psi_{i, R}, \psi_{j, R})$ ($i \ne j$) vanish as $R \to \infty$, while by dominated convergence the Gram matrix $M_{ij, R} = \langle \psi_{i, R}, \psi_{j, R}\rangle_W$ converges to $\mathrm{diag}(2, 2 + \pi^2/6, (16 - \pi^2)/6)$. Hence the largest eigenvalue of $M_R^{-1/2} E_R M_R^{-1/2}$ converges to $E(\psi_3)/M(\psi_3) = \frac{4/3}{(16-\pi^2)/6} = \frac{8}{16 - \pi^2} = 1.30497288\dots < \frac{4}{3}$ (since $\pi < 3.15 \implies \pi^2 < 10$), where $\frac{8}{16 - \pi^2}$ is the sharper irrational upper bound and $\frac{4}{3}$ is the coarser rational upper endpoint. For every $v > \frac{8}{16 - \pi^2}$, sufficiently large $R$ makes $E(\psi) < v M(\psi)$ on $\mathrm{span}\{\psi_{1, R}, \psi_{2, R}, \psi_{3, R}\}$, proving $v_3(1) \le \frac{8}{16 - \pi^2} < \frac{4}{3}$.

**Lower bound $v_3(1) \ge 2/5$.** Restrict to the codimension-two subspace $\mathcal{D}_0 := \{\psi \in H^1(\mathbb{R}; \mathbb{C}^2) : \psi(0) = 0\}$. Writing $q_1 := u'$ and $q_2 := w' - u$ and $q := (q_1, q_2)^T$, for $x \ge 0$ we recover $\psi(x)$ via the Volterra integral
$$u(x) = \int_0^x q_1(t)\,dt, \qquad w(x) = \int_0^x \bigl(q_2(t) + u(t)\bigr)\,dt = \int_0^x q_2(t)\,dt + \int_0^x (x - t) q_1(t)\,dt.$$
In matrix form $\psi(x) = \int_0^x (I_2 - (x-t)B) q(t)\,dt$ with Frobenius norm squared $\|I_2 - sB\|_F^2 = 2 + s^2$. By Cauchy-Schwarz,
$$|\psi(x)|^2 \le \left(\int_0^x (2 + s^2)\,ds\right) \int_0^x |q(t)|^2\,dt \le \left(2x + \frac{x^3}{3}\right) \int_0^\infty |q(t)|^2\,dt \qquad (x \ge 0),$$
and symmetrically $|\psi(x)|^2 \le (2|x| + |x|^3/3) \int_{-\infty}^0 |q(t)|^2\,dt$ for $x \le 0$. Using $\mathrm{sech}^2(x) \le 4 e^{-2|x|}$, integrating over $x \ge 0$ and symmetrically over $x \le 0$ yields
$$\int_0^\infty W|\psi|^2\,dx \le \left(\int_0^\infty \left(2x + \frac{x^3}{3}\right) 4 e^{-2x}\,dx\right) \int_0^\infty |q(t)|^2\,dt = \frac{5}{2} \int_0^\infty |q(t)|^2\,dt,$$
and adding the identical half-line bound on $(-\infty, 0\rbrack$ gives $M(\psi) \le \frac{5}{2} E(\psi)$.
Hence $E(\psi) - v M(\psi) \ge (1 - \frac{5}{2} v) E(\psi) \ge 0$ on $\mathcal{D}_0$ for all $v \le 2/5$, so at most two eigenvalues lie below $-1/2$ and $v_3(1) \ge 2/5$.

## Rotation conjugacy envelope for $a > 1$ {#sec.gt1}

For $a > 1$, both $b = (a - 1/a)/2 > 0$ and $c_0 = (a + 1/a)/2 > b$ are strictly positive. Set $S := \mathrm{diag}(\sqrt{b}, \sqrt{c_0})$, $\omega := \sqrt{b c_0}$, and define the orthogonal rotation family
$$R(x) := \begin{pmatrix} \cos(\omega x) & -\sin(\omega x) \\ \sin(\omega x) & \cos(\omega x) \end{pmatrix} \in SO(2), \qquad R'(x) = -S^{-1} B S R(x).$$
Under the smooth change of variable $\psi(x) = S R(x) f(x)$, we compute
$$\psi'(x) + B\psi(x) = S\bigl(R'(x) + S^{-1} B S R(x)\bigr) f(x) + S R(x) f'(x) = S R(x) f'(x).$$
Because $R(x)$ is orthogonal at every $x \in \mathbb{R}$ and $0 < b \le c_0$, pointwise norm inequalities give
$$b |f'(x)|^2 \le |\psi'(x) + B\psi(x)|^2 \le c_0 |f'(x)|^2, \qquad b |f(x)|^2 \le |\psi(x)|^2 \le c_0 |f(x)|^2.$$
Integrating against $1$ and $W(x) = \mathrm{sech}^2(x)$ yields, for all $\psi = S R f \in H^1(\mathbb{R}; \mathbb{C}^2)$,
$$\frac{b}{c_0} \frac{\int_{\mathbb{R}} |f'|^2\,dx}{\int_{\mathbb{R}} W |f|^2\,dx} \le \frac{\langle \psi, (H_0 - E_{\mathrm{edge}})\psi \rangle}{\int_{\mathbb{R}} W |\psi|^2\,dx} \le \frac{c_0}{b} \frac{\int_{\mathbb{R}} |f'|^2\,dx}{\int_{\mathbb{R}} W |f|^2\,dx}.$$
The doubled scalar Pöschl-Teller problem $(-\partial_x^2 - v W) I_2$ on $H^1(\mathbb{R}; \mathbb{C}^2)$ has two threshold-zero ground resonances at $v = 0$ and two entry thresholds at $v = 2$ (by Section 4.1, $\int (|f_j'|^2 - 2 W |f_j|^2)\,dx \ge 0$ on $\{f_j(0) = 0\}$, while even compactly supported cutoffs of $1$ and $\tanh x$ give two modes per component above $v = 2$). Restricting to $\psi(0) = 0 \iff f(0) = 0$ (codimension 2, since $S R(0) = S$ is invertible) gives $v_3(a) \ge \frac{2b}{c_0}$, while lifting the 3D (indeed 4D) trial space of $(-\partial_x^2 - v W)I_2$ via $\psi = S R f$ gives $v_3(a) \le \frac{2c_0}{b}$.

```{=latex}
\begin{proof}[Proof of Theorem \ref{thm.reentrant}]
```
At $a = 3$, $b = 4/3$ and $c_0 = 5/3$, yielding $\frac{8}{5} \le v_3(3) \le \frac{5}{2}$. As $a \to \infty$, $\frac{2b}{c_0} = \frac{2(a^2 - 1)}{a^2 + 1} \to 2$ and $\frac{2c_0}{b} = \frac{2(a^2 + 1)}{a^2 - 1} \to 2$, forcing $\lim_{a \to \infty} v_3(a) = 2$. Combining $v_3(0) = 2 > \frac{4}{3} > \frac{8}{16 - \pi^2} \ge v_3(1)$ and $v_3(1) \le \frac{8}{16 - \pi^2} < \frac{4}{3} < \frac{8}{5} \le v_3(3)$ proves strict nonmonotonicity of $v_3$ unconditionally, completing Theorem 1.3.
```{=latex}
\end{proof}
```

Figure 2 displays the certified analytic brackets alongside the finite-grid Birman-Schwinger diagnostic curve for $v_3(\alpha_R)$ across $\alpha_R \in \lbrack 0, 5 \rbrack$, and Table 2 records these finite-energy ($\varepsilon = 10^{-7}$), finite-grid diagnostics against the analytic envelopes. At $a = 0$, the exact threshold-zero profiles at $v = 2$ are $(1, 0)^T \mathrm{sech}\,x$ (an $L^2$ eigenstate of the upper channel) and $(0, 1)^T \tanh x$ (a bounded threshold resonance of the lower channel), both carrying parity $P = +1$. On the sampled grid points $\alpha_R \in \{0.00, 0.25, 0.50, 0.75\}$, the finite-$\varepsilon$ diagnostic $v_3$ initially rises above $2$ before dropping to $1.261055$ at criticality; only the analytic brackets of Theorem 1.3 are asserted as proved.

![Certified analytic brackets and finite-grid Birman-Schwinger diagnostic for the third bound-state threshold $v_3(\alpha_R)$ at $\Delta_Z = 1/2$. The black circle shows the exact value $v_3(0) = 2$, the red bar shows the certified critical bracket $v_3(1) \in \lbrack 2/5, 8/(16 - \pi^2) \rbrack$ strictly below $4/3$ (red dash-dot line), the blue bar shows the certified bracket $v_3(3) \in \lbrack 8/5, 5/2 \rbrack$, and the shaded teal region plots the rotation-conjugacy envelope $\lbrack 2b/c_0, 2c_0/b \rbrack$ for $a > 1$ converging to the large-$\alpha_R$ asymptote $2$ (dotted gray line). The amber markers show finite-grid Birman-Schwinger diagnostics ($\varepsilon = 10^{-7}$) illustrating the initial $P = +1$ level-repulsion rise and reentrant dip.](figures/fig2_reentrant_v3_brackets.pdf)

<!-- audio-description
Line and bracket plot of the third bound-state threshold v_3 against Rashba coupling alpha_R from 0 to 5 at Delta_Z = 1/2. A black dot marks exact v_3(0) = 2. An orange finite-grid diagnostic curve (eps = 1e-7) rises through 2.41 at alpha_R = 0.25 and 3.04 at alpha_R = 0.75 before dropping to 1.26 at alpha_R = 1, staying strictly inside the vertical red certified bar [2/5, 8/(16-pi^2)] below the horizontal red dash-dot line at 4/3. For alpha_R > 1, a shaded teal region displays the analytic envelope [2b/c_0, 2c_0/b], narrowing around the horizontal dotted asymptote 2 through the vertical blue bar [8/5, 5/2] at alpha_R = 3 (carrying an attached arrow label below right).
-->

Table 2 compares these sampled finite-grid, finite-energy diagnostics ($\varepsilon = 10^{-7}$, $\Delta_Z = 1/2$) alongside the parity of the third threshold state and the exact analytic lower and upper bounds established by Theorem 1.3 across $\alpha_R \in \lbrack 0, 5 \rbrack$.

| $\alpha_R$ | $v_1$ | $v_2$ | $v_3$ | Parity of $v_3$ | Certified lower | Certified upper |
|---:|---:|---:|---:|:---:|---:|---:|
| $0.00$ | $0.000314$ | $1.992255$ | $2.004521$ | $+1$ | $2.0000$ | $2.0000$ |
| $0.25$ | $0.000304$ | $1.576685$ | $2.410609$ | $+1$ |  |  |
| $0.50$ | $0.000272$ | $1.140789$ | $2.813774$ | $+1$ |  |  |
| $0.75$ | $0.000208$ | $0.675568$ | $3.035469$ | $-1$ |  |  |
| $1.00$ | $0.000008$ | $0.014080$ | $1.261055$ | $-1$ | $0.4000$ | $1.3050$ |
| $1.50$ | $0.000190$ | $0.000303$ | $1.383235$ | $-1$ | $0.7692$ | $5.2000$ |
| $2.00$ | $0.000227$ | $0.000262$ | $1.579287$ | $-1$ | $1.2000$ | $3.3333$ |
| $3.00$ | $0.000244$ | $0.000249$ | $1.852477$ | $-1$ | $1.6000$ | $2.5000$ |
| $4.00$ | $0.000246$ | $0.000247$ | $1.959755$ | $-1$ | $1.7647$ | $2.2667$ |
| $5.00$ | $0.000247$ | $0.000247$ | $1.992109$ | $-1$ | $1.8462$ | $2.1667$ |

: Finite-grid, finite-energy ($\varepsilon = 10^{-7}$, $\Delta_Z = 1/2$) Birman-Schwinger diagnostic estimates compared against the exact analytic bounds of Theorem 1.3 (reported to four decimal places; at $\alpha_R = 0$, the exact finite-energy scalar couplings at $\varepsilon = 10^{-7}$ are $2.00000015$ and $2.00094878$, and the residual offset reflects momentum-grid discretization).

All sampled diagnostic points remain strictly inside the certified brackets across every supercritical coupling tested, corroborating the analytic nonmonotonicity proof.

# Lean 4 formal verification and Python checks {#sec.verification}

To eliminate algebraic and sign errors in the sum-of-squares factorization, rotation conjugacy, trial-space threshold gap, and nonmonotonicity deduction of Theorem 1.3, we formalized eight core algebraic and bracket theorems in Lean 4 (`v4.36.0` with Mathlib):

- The two-component sum-of-squares expansion with boundary term $2b(uw)'$ and the shifted Zeeman potential equalities $c_0^2 = \frac{1}{2} - E_{\mathrm{edge}}(a)$ and $b^2 = -\frac{1}{2} - E_{\mathrm{edge}}(a)$ (Lemma 4.1);
- The orthogonal rotation sandwich $b(f_1^2 + f_2^2) \le b y_1^2 + c_0 y_2^2 \le c_0(f_1^2 + f_2^2)$ for $(y_1, y_2) = R f$ when $0 < b \le c_0$;
- The bounds $\pi^2 < 10$ from $\pi < 3.15$, $8/(16 - \pi^2) < 4/3$, and negative definiteness of the critical three-trial Gram quadratic form at $v = 4/3$;
- The unconditional deduction $\neg\mathrm{Monotone}(v_3) \land \neg\mathrm{Antitone}(v_3)$ for any function $v_3 : \mathbb{R} \to \mathbb{R}$ satisfying the assumed bracket hypotheses $v_3(0) = 2$, $2/5 \le v_3(1) \le 8/(16-\pi^2)$, and $8/5 \le v_3(3) \le 5/2$.

All eight formalized theorems build successfully with zero `sorry` and depend solely on the three standard Lean 4 axioms (`propext`, `Classical.choice`, `Quot.sound`). The unbounded-operator spectral analysis, rotation ODE, cutoff convergence, and integral asymptotics are proved analytically in Sections 2 to 4 and cross-checked in Python.

We record both the certified analytical identities and the accompanying numerical diagnostics for full reproducibility across the workspace.

# Concluding remarks {#sec.concluding}

We have established a complete parity-resolved Birman-Schwinger and variational characterization of weak-coupling and reentrant bound-state thresholds for the one-dimensional Rashba-Zeeman Pöschl-Teller wire. Across the critical seam $\alpha_R^2 = 2\Delta_Z$, the second threshold collapses identically to $v_2 = 0$, the two diverging weak-coupling directions separate by reflection-spinor parity into $O(v^{4/3})$ ($P = -1$) and $O(v^4)$ ($P = +1$) binding laws with explicit spinor-derivative prefactor, and at $\Delta_Z = 1/2$ the third threshold $v_3(\alpha_R)$ is proved unconditionally nonmonotonic via selected rational brackets at $\alpha_R = 0$, $1$ ($2/5$ and $4/3$), and $3$ ($8/5$ and $5/2$), alongside the general envelope $[2b/c_0, 2c_0/b]$ for $a > 1$.

Two scope boundaries apply to these results. First, the analytic nonmonotonicity brackets of Theorem 1.3 are proved at $\Delta_Z = 1/2$ for the $\mathrm{sech}^2 x$ potential, while the finite-grid Birman-Schwinger computations in Tables 1 and 2 serve as numerical diagnostics corroborating the analytic theorems rather than interval-certified bounds on the precise location of the minimum of $v_3$. Second, the Lean 4 formalization certifies the sum-of-squares algebra, rotation sandwich, trial-space threshold gap, and nonmonotonicity deduction, leaving the unbounded-operator functional analysis and integral asymptotics to the analytic proofs and symbolic/50-digit checks.

# Code and data {#sec.code}

The code and data are archived at https://github.com/mik-tf/rashba-zeeman-wire-critical-reentrant-thresholds (DOI: 10.5281/zenodo.25822613).

The repository holds the Lean 4 formalization under `lean/` (`Core.lean`, `Challenge.lean`, `AxiomsCheck.lean`, covering the eight formalized theorems verified via `lake build`, `leanchecker`, and `#print axioms`), pure-Python checks under `code/` (`verify_analytic.py`, `verify_spectral_sweep.py`, `boundary_scan.py`), figure scripts in `figures/` and `intro/figures/`, and recorded logs in `results/`. Run `python3 -I code/verify_analytic.py` and `python3 -I code/verify_spectral_sweep.py` with `numpy`, `sympy`, `mpmath`, and `matplotlib`.

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to Yury A. Bychkov and Emmanuel I. Rashba, whose spin-orbit coupling model in *Oscillatory effects and the magnetic susceptibility of carriers in inversion layers*, J. Phys. C: Solid State Phys. **17** [BR84], is the starting point of the wire Hamiltonian studied here.

# Use of AI {#sec.ai .unnumbered}

ChatGPT (OpenAI), Gemini (Google), Grok (xAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for exploratory computation, derivations, code, Lean formalization, checks, literature search and drafting.

# References {#sec.refs .unnumbered}

**[AZ05a]** J. Arazy and L. Zelenko, *Virtual Eigenvalues of the High Order Schrödinger Operator I*, Integr. Equ. Oper. Theory **55** (2006), 189-231, doi:10.1007/s00020-005-1389-x.

**[AZ05b]** J. Arazy and L. Zelenko, *Virtual Eigenvalues of the High Order Schrödinger Operator II*, Integr. Equ. Oper. Theory **55** (2006), 305-345, doi:10.1007/s00020-005-1390-4.

**[BGP06]** J. Bruening, V. Geyler, and K. Pankrashkin, *On the number of bound states for weak perturbations of spin-orbit Hamiltonians*, arXiv:math-ph/0611080.

**[BR84]** Yu. A. Bychkov and E. I. Rashba, *Oscillatory effects and the magnetic susceptibility of carriers in inversion layers*, J. Phys. C: Solid State Phys. **17** (1984), 6039-6045, doi:10.1088/0022-3719/17/33/015.

**[Bra10]** B. Braunecker, G. I. Japaridze, J. Klinovaja, and D. Loss, *Spin-selective Peierls transition in interacting one-dimensional conductors with spin-orbit interaction*, Phys. Rev. B **82** (2010), 045127, arXiv:1004.0467.

**[ESTV96]** P. Exner, P. Šeba, M. Tater, and D. Vaněk, *Bound states and scattering in quantum waveguides coupled laterally through a boundary window*, J. Math. Phys. **37** (1996), 4867-4887, arXiv:cond-mat/9512088.

**[JR13]** R. Jursenas and J. Ruseckas, *Bound states of the spin-orbit coupled ultracold atom in a one-dimensional short-range potential*, arXiv:1305.2316.

**[KL12]** J. Klinovaja and D. Loss, *Giant spin orbit interaction due to rotating magnetic fields in graphene nanoribbons*, arXiv:1211.2739.

**[Kla77]** M. Klaus, *On the bound state of Schrödinger operators in one dimension*, Ann. Phys. **108** (1977), 288-300, doi:10.1016/0003-4916(77)90015-X.

**[LLWL17]** R. Li, Z.-H. Liu, Y. Wu, and C. S. Liu, *The impacts of the quantum-dot confining potential on the spin-orbit effect*, arXiv:1710.00816.

**[PNP04]** Yu. V. Pershin, J. A. Nesteroff, and V. Privman, *Effect of spin-orbit interaction and in-plane magnetic field on the conductance of a quasi-one-dimensional system*, Phys. Rev. B **69** (2004), 121306, arXiv:cond-mat/0311143.

**[QZZ20]** J. Qin, R. Zheng, and L. Zhou, *Bound states of spin-orbit coupled cold atoms in a Dirac delta-function potential*, arXiv:2005.14604.

**[RS78]** M. Reed and B. Simon, *Methods of Modern Mathematical Physics IV: Analysis of Operators*, Academic Press, New York, 1978.

**[Sim76]** B. Simon, *The bound state of weakly coupled Schrödinger operators in one and two dimensions*, Ann. Phys. **97** (1976), 279-288, doi:10.1016/0003-4916(76)90038-5.

**[SS03]** P. Středa and P. Šeba, *Antisymmetric Spin Filtering in One-Dimensional Electron Systems with Uniform Spin-Orbit Coupling*, Phys. Rev. Lett. **90** (2003), 256601, doi:10.1103/PhysRevLett.90.256601.

**[SS06]** D. Sánchez and Ll. Serra, *Fano-Rashba effect in a quantum wire*, Phys. Rev. B **74** (2006), 153313, arXiv:cond-mat/0608392.
