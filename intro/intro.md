---
title: "Why Does Spin-Orbit Coupling Collapse One Threshold and Reverse Another in a 1D Rashba-Zeeman Pöschl-Teller Wire?"
author: "Michaël Perreault"
description: "A plain-English companion to the parity-resolved critical weak-coupling binding laws and unconditional reentrant third-state threshold nonmonotonicity in the 1D Rashba-Zeeman spin-orbit wire."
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
    ```
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** In an ordinary one-dimensional quantum well, a sufficiently short-range weak attractive potential always traps one bound state, while trapping a second or third requires exceeding finite depth thresholds. Adding Rashba spin-orbit coupling and a perpendicular Zeeman field flattens the bottom of the energy band into a quartic valley at a critical coupling strength, collapsing the second bound-state threshold identically to zero while creating two distinct weak-coupling power laws for the binding energy (the distance of a trapped eigenvalue below the continuum edge), separated by reflection-spinor parity. At Zeeman half-splitting $\Delta_Z = 1/2$, the third threshold is proved unconditionally nonmonotonic: it equals two at zero spin-orbit coupling, drops below four-thirds at criticality, and returns toward two at large coupling. This companion article explains the parity splitting, the quartic binding exponents, and the analytic proof of reentrant nonmonotonicity.

**Keywords.** Rashba spin-orbit wire, Zeeman field, bound-state threshold, quartic dispersion, nonmonotonicity, Lean 4.

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25822613](https://doi.org/10.5281/zenodo.25822613). Preprint. CC BY 4.0.*

# From parabolic wells to quartic spin-orbit bands {#sec.intro}

In a standard one-dimensional Schrödinger wire, the free kinetic energy grows quadratically with momentum as $E(k) = k^2$. Any sufficiently short-range attractive potential well, no matter how shallow, traps at least one bound state whose binding energy $\varepsilon = E_{\mathrm{edge}} - E_0 > 0$ (the distance of the lowest bound eigenvalue below the continuous-spectrum edge $E_{\mathrm{edge}}$) scales like the square of the well depth, a classical theorem proved by Simon [Sim76] and Klaus [Kla77]. Binding a second state in a Pöschl-Teller well $-\partial_x^2 - v\,\mathrm{sech}^2 x$, however, demands overcoming a finite threshold $v > 2$.

When electrons move in a one-dimensional semiconductor wire with Rashba spin-orbit coupling [BR84] and a transverse Zeeman magnetic field, the spin-up and spin-down bands mix through the operator $H_0 = -\partial_x^2 I_2 - i\alpha_R \sigma_y \partial_x + \Delta_Z \sigma_z$. As the spin-orbit strength $\alpha_R$ grows from zero, the lower energy band $E_-(k) = k^2 - \sqrt{\alpha_R^2 k^2 + \Delta_Z^2}$ flattens at $k = 0$. At the exact critical line $\alpha_R^2 = 2\Delta_Z$, the quadratic term cancels completely, leaving a quartic minimum $E_-(k) + \Delta_Z \approx \frac{1}{2\Delta_Z} k^4$. Beyond criticality ($\alpha_R^2 > 2\Delta_Z$), the single minimum splits into two symmetric valleys at $\pm k_*$.

# Two parity channels at quartic criticality {#sec.parity}

Because reflection $x \mapsto -x$ reverses momentum while $\sigma_z$ flips the sign of $\sigma_y$, the combined reflection-spinor involution $P = \sigma_z R_x$ commutes with the full Hamiltonian for every potential depth $v$. Every bound state therefore can be chosen in an eigenbasis of definite parity $P = +1$ or $P = -1$.

At criticality $\alpha_R^2 = 2\Delta_Z$, the flat quartic band edge slows low-momentum particles so strongly that two independent scattering channels diverge at weak coupling. Parity keeps them completely separate: the fundamental bound state lives in $P = -1$ with binding energy scaling like $v^{4/3}$, while the second bound state lives in $P = +1$ with binding energy scaling like $v^4$. Because the second channel enters at arbitrarily small $v > 0$, the second bound-state threshold $v_2(\alpha_R)$ collapses identically to zero for all $\alpha_R^2 \ge 2\Delta_Z$. Unlike a purely scalar fourth-order operator [AZ05a, AZ05b], the spinor momentum derivative adds an explicit spin-orbit contribution $2(\alpha_R/(2\Delta_Z))^2$ to the $P = +1$ coupling coefficient.

![Collapse of the second bound-state threshold and reentrant nonmonotonicity of the third threshold at $\Delta_Z = 1/2$. Panel (a) shows finite-grid sampled diagnostic values of $v_2(\alpha_R)$ across $\alpha_R \in \lbrack 0, 2.0 \rbrack$ together with the certified critical collapse $v_2 = 0$ for $\alpha_R^2 \geq 2\Delta_Z$. Panel (b) compares the finite-grid diagnostic $v_3(\alpha_R)$ curve against the exact anchor $v_3(0) = 2$, the certified critical bracket $\lbrack 2/5, 8/(16-\pi^2) \rbrack$, and the rotation-conjugacy envelope $\lbrack 2b/c_0, 2c_0/b \rbrack$ for $\alpha_R > 1$.](figures/fig1_wire_thresholds_intro.pdf)

<!-- audio-description
Two-panel figure. Panel (a) plots the second bound-state threshold v_2 against Rashba coupling alpha_R from 0 to 2.5 at Delta_Z = 1/2, showing the blue finite-grid sampled diagnostic curve falling from 1.992255 at alpha_R = 0 to 0.014080 at alpha_R = 1 and staying tiny and positive above criticality (0.000303 at alpha_R = 1.5 and 0.000262 at alpha_R = 2.0), whereas the red exact analytic curve drops to zero at alpha_R = 1 and stays zero for alpha_R >= 1 (Theorem 1.1 proves v_2 > 0 for alpha_R < 1 and exact collapse v_2 = 0 for alpha_R >= 1). Panel (b) plots the third bound-state threshold v_3 against alpha_R from 0 to 5, showing the black dot at v_3(0) = 2, an orange diagnostic curve rising above 3 near alpha_R = 0.75 before plunging into the red certified vertical bar [2/5, 8/(16-pi^2)] at alpha_R = 1, and then climbing smoothly inside the shaded teal envelope [2b/c_0, 2c_0/b] through the blue bar [8/5, 5/2] at alpha_R = 3 toward the horizontal asymptote 2.
-->

These two panels summarize both the exact critical collapse of the second threshold and the dip-and-rebound trajectory of the third threshold.

# Why the third threshold dips and rebounds {#sec.reentrant}

Figure 1 illustrates why the third bound-state threshold $v_3(\alpha_R)$ cannot be monotone at $\Delta_Z = 1/2$. At $\alpha_R = 0$, two threshold states share $v = 2$ and parity $P = +1$, while finite-grid diagnostics on the sampled points $\alpha_R \in \{0.00, 0.25, 0.50, 0.75\}$ show $v_3$ rising initially before dropping at criticality (similarly, panel (a) displays sampled finite-grid values of $v_2(\alpha_R)$ falling toward zero across $(0, 1)$ with finite-$\varepsilon$ diagnostic value $0.014080$ at $\alpha_R = 1$, whereas Theorem 1.1 proves $v_2 > 0$ below criticality and exact collapse $v_2 = 0$ at and above criticality).

Instead of relying on delicate numerical root-finding or assuming subcritical monotonicity to prove nonmonotonicity, the accompanying paper proves exact analytic brackets at $\Delta_Z = 1/2$ across three couplings: $v_3(0) = 2$, $2/5 \le v_3(1) \le 8/(16 - \pi^2) < 4/3$ via a three-dimensional trial space and a Volterra Cauchy bound, and $2b/c_0 \le v_3(a) \le 2c_0/b$ for all $a = \alpha_R > 1$ (where $b = (a - 1/a)/2$ and $c_0 = (a + 1/a)/2$) via a position-dependent orthogonal rotation comparison against two decoupled scalar wells. At $a = 3$, this forces $v_3(3) \ge 8/5 > 4/3 > v_3(1)$, proving reentrant nonmonotonicity unconditionally, with the underlying real algebraic identities and bracket-conditional deduction verified in Lean 4.

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to Yury A. Bychkov and Emmanuel I. Rashba, whose spin-orbit coupling model in *Oscillatory effects and the magnetic susceptibility of carriers in inversion layers*, J. Phys. C: Solid State Phys. **17**, led us to the wire Hamiltonian on which the paper is built.

# Use of AI {#sec.ai .unnumbered}

ChatGPT (OpenAI), Gemini (Google), Grok (xAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for drafting, figures and checks.

# Read the research paper {#sec.read .unnumbered}

The full argument, including every theorem, Birman-Schwinger derivation, Lean 4 certificate, and pure-Python verification script, is given in the accompanying manuscript *Parity-resolved critical weak-coupling laws and analytic reentrant threshold nonmonotonicity at Zeeman half-splitting 1/2 in the 1D Rashba-Zeeman Pöschl-Teller wire*.

# References {#sec.refs .unnumbered}

**[AZ05a]** J. Arazy and L. Zelenko, *Virtual Eigenvalues of the High Order Schrödinger Operator I*, Integr. Equ. Oper. Theory **55** (2006), 189-231, doi:10.1007/s00020-005-1389-x.

**[AZ05b]** J. Arazy and L. Zelenko, *Virtual Eigenvalues of the High Order Schrödinger Operator II*, Integr. Equ. Oper. Theory **55** (2006), 305-345, doi:10.1007/s00020-005-1390-4.

**[BR84]** Yu. A. Bychkov and E. I. Rashba, *Oscillatory effects and the magnetic susceptibility of carriers in inversion layers*, J. Phys. C: Solid State Phys. **17** (1984), 6039-6045, doi:10.1088/0022-3719/17/33/015.

**[Kla77]** M. Klaus, *On the bound state of Schrödinger operators in one dimension*, Ann. Phys. **108** (1977), 288-300, doi:10.1016/0003-4916(77)90015-X.

**[Sim76]** B. Simon, *The bound state of weakly coupled Schrödinger operators in one and two dimensions*, Ann. Phys. **97** (1976), 279-288, doi:10.1016/0003-4916(76)90038-5.
