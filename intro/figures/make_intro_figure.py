#!/usr/bin/env python3
"""Generate companion introduction figure for the 1D Rashba-Zeeman wire."""
import json
import math
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.labelsize": 10,
    "axes.titlesize": 10.5,
    "legend.fontsize": 8.0,
    "xtick.labelsize": 8.8,
    "ytick.labelsize": 8.8,
    "axes.linewidth": 0.8,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.06,
})


def main() -> None:
    intro_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    paper_dir = os.path.dirname(intro_dir)
    with open(os.path.join(paper_dir, "results", "spectral_sweep_data.json"), "r", encoding="utf-8") as f:
        data = json.load(f)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.8), gridspec_kw={"wspace": 0.28})

    # Panel (a): Criticality threshold v_2(alpha_R) collapse vs dispersion shape
    a_vals = np.linspace(0.0, 2.5, 250)
    v2_exact_zero = np.where(a_vals >= 1.0, 0.0, np.nan)
    # Approximate schematic + BS data for v_2 below 1
    rows = data["reentrant_curve"]
    a_diag = np.array([r["aR"] for r in rows if r["aR"] <= 2.0])
    v2_diag = np.array([r["v2"] for r in rows if r["aR"] <= 2.0])
    ax1.plot(a_diag, v2_diag, "o-", color="#1f5a8a", lw=1.7, ms=4.8, mfc="white", mew=1.3,
             label=r"Diagnostic $v_2(\alpha_R)$ ($\varepsilon = 10^{-7}$)")
    ax1.plot([1.0, 2.5], [0.0, 0.0], "-", color="#c0392b", lw=2.4,
             label=r"Exact $v_2(\alpha_R) = 0$ for $\alpha_R^2 \geq 2\Delta_Z$")
    ax1.axvline(1.0, color="#666666", lw=0.8, ls=":")
    ax1.annotate(r"Quartic criticality ($\alpha_R = 1$)", xy=(1.0, 0.0), xytext=(1.08, 0.92),
                 arrowprops=dict(arrowstyle="->", color="#c0392b", lw=0.85, shrinkB=0),
                 color="#c0392b", fontsize=8.3)
    ax1.set_xlim(-0.08, 2.5)
    ax1.set_ylim(-0.12, 2.3)
    ax1.set_xlabel(r"Rashba coupling $\alpha_R$ ($\Delta_Z = 1/2$)")
    ax1.set_ylabel(r"Second bound-state threshold $v_2$")
    ax1.set_title(r"(a) Collapse of the second threshold at $\alpha_R = 1$")
    ax1.legend(loc="upper right", frameon=True, framealpha=0.92)
    ax1.grid(alpha=0.22, lw=0.5)

    # Panel (b): Reentrant v_3(alpha_R) with certified anchors
    a_env = np.linspace(1.08, 5.0, 300)
    b_env = 0.5 * (a_env - 1.0 / a_env)
    c0_env = 0.5 * (a_env + 1.0 / a_env)
    lo_env = 2.0 * b_env / c0_env
    hi_env = np.minimum(2.0 * c0_env / b_env, 4.1)
    ax2.fill_between(a_env, lo_env, hi_env, color="#0f766e", alpha=0.14,
                     label=r"Certified envelope $[2b/c_0, 2c_0/b]$")
    ax2.plot(a_env, lo_env, color="#0f766e", lw=0.9, ls="--")
    ax2.plot(a_env[2.0 * c0_env / b_env <= 4.1], hi_env[2.0 * c0_env / b_env <= 4.1],
             color="#0f766e", lw=0.9, ls="--")

    a_num = np.array([r["aR"] for r in rows])
    v3_num = np.array([r["v3"] for r in rows])
    ax2.plot(a_num, v3_num, "-o", color="#d97706", lw=1.5, ms=4.4, mfc="white", mew=1.2,
             label=r"Diagnostic $v_3(\alpha_R)$ curve")

    crit_hi = 8.0 / (16.0 - math.pi**2)
    ax2.scatter([0.0], [2.0], color="#111827", s=40, zorder=6)
    ax2.errorbar([1.0], [0.5 * (0.4 + crit_hi)],
                 yerr=[[0.5 * (0.4 + crit_hi) - 0.4], [crit_hi - 0.5 * (0.4 + crit_hi)]],
                 fmt="none", ecolor="#c0392b", elinewidth=2.4, capsize=4.5, zorder=6,
                 label=r"Certified $v_3(1) \in [2/5, 8/(16-\pi^2)]$")
    ax2.errorbar([3.0], [2.05], yerr=[[0.45], [0.45]],
                 fmt="none", ecolor="#1f5a8a", elinewidth=2.4, capsize=4.5, zorder=6,
                 label=r"Certified $v_3(3) \in [8/5, 5/2]$")
    ax2.axhline(2.0, color="#666666", lw=0.75, ls=":")

    ax2.set_xlim(-0.15, 5.15)
    ax2.set_ylim(0.15, 4.1)
    ax2.set_xlabel(r"Rashba coupling $\alpha_R$ ($\Delta_Z = 1/2$)")
    ax2.set_ylabel(r"Third bound-state threshold $v_3$")
    ax2.set_title(r"(b) Reentrant nonmonotonicity of $v_3(\alpha_R)$")
    ax2.legend(loc="lower right", frameon=True, framealpha=0.95, fontsize=7.3)
    ax2.grid(alpha=0.22, lw=0.5)

    out_pdf = os.path.join(intro_dir, "figures", "fig1_wire_thresholds_intro.pdf")
    fig.savefig(out_pdf)
    plt.close(fig)
    print(f"Wrote {out_pdf}")


if __name__ == "__main__":
    main()
