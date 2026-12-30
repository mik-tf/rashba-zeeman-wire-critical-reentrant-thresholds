#!/usr/bin/env python3
"""Generate publication figures for Rashba-Zeeman wire critical weak-coupling laws
and reentrant third-state threshold nonmonotonicity. Pure matplotlib + numpy (no scipy).
"""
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
    "legend.fontsize": 8.2,
    "xtick.labelsize": 8.8,
    "ytick.labelsize": 8.8,
    "axes.linewidth": 0.8,
    "savefig.bbox": "tight",
    "savefig.pad_inches": 0.06,
})


def load_data(base_dir: str):
    path = os.path.join(base_dir, "results", "spectral_sweep_data.json")
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def make_fig1(base_dir: str, data: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.9), gridspec_kw={"wspace": 0.28})

    # Panel (a): Shifted lower-band dispersion E_-(k) - E_edge at Delta_Z = 0.5
    k = np.linspace(-2.2, 2.2, 600)
    DZ = 0.5
    configs = [
        (0.5, "#1f5a8a", "--", r"$\alpha_R = 0.5$ (subcritical, $k^2$)"),
        (1.0, "#c0392b", "-", r"$\alpha_R = 1.0$ (critical, $k^4$)"),
        (2.0, "#0f766e", "-.", r"$\alpha_R = 2.0$ (supercritical, double well)"),
    ]
    for aR, col, ls, lbl in configs:
        E_edge = -DZ if aR**2 <= 2 * DZ else -0.25 * aR**2 - DZ**2 / aR**2
        E_shift = k**2 - np.sqrt(aR**2 * k**2 + DZ**2) - E_edge
        ax1.plot(k, E_shift, color=col, linestyle=ls, linewidth=1.8, label=lbl)

    kstar = math.sqrt(0.25 * 4.0 - 0.25 / 4.0)
    ax1.scatter([-kstar, kstar], [0.0, 0.0], color="#0f766e", s=28, zorder=5)
    ax1.annotate(r"$\pm k_*$", xy=(kstar, 0.0), xytext=(kstar + 0.15, 0.35),
                 arrowprops=dict(arrowstyle="->", color="#0f766e", lw=0.9),
                 color="#0f766e", fontsize=8.5)
    ax1.axhline(0.0, color="#666666", lw=0.6, ls=":")
    ax1.set_xlim(-2.1, 2.1)
    ax1.set_ylim(-0.08, 2.8)
    ax1.set_xlabel(r"Momentum $k$")
    ax1.set_ylabel(r"$E_-(k) - E_{\mathrm{edge}}$")
    ax1.set_title(r"(a) Lower-band dispersion ($\Delta_Z = 1/2$)")
    ax1.legend(loc="upper center", frameon=True, framealpha=0.92)
    ax1.grid(alpha=0.22, lw=0.5)

    # Panel (b): Weak-coupling binding laws eps_1 ~ v^{4/3}, eps_2 ~ v^4 at criticality
    rows = data["critical_scaling"]
    eps = np.array([r["eps"] for r in rows])
    v1 = np.array([r["v1"] for r in rows])
    v1_pred = np.array([r["v1_pred"] for r in rows])
    v2 = np.array([r["v2"] for r in rows])
    v2_pred = np.array([r["v2_pred"] for r in rows])

    ax2.loglog(v1_pred, eps, color="#1f5a8a", lw=1.6, ls="-",
               label=r"Theorem 1.2 ($P=-1$): $\varepsilon_1 \propto v^{4/3}$")
    ax2.loglog(v1, eps, "o", color="#1f5a8a", ms=5.2, mfc="white", mew=1.4,
               label=r"Birman-Schwinger ($P=-1$)")

    ax2.loglog(v2_pred, eps, color="#c0392b", lw=1.6, ls="--",
               label=r"Theorem 1.2 ($P=+1$): $\varepsilon_2 \propto v^{4}$")
    ax2.loglog(v2, eps, "s", color="#c0392b", ms=4.8, mfc="white", mew=1.4,
               label=r"Birman-Schwinger ($P=+1$)")

    ax2.set_xlim(1.5e-9, 0.18)
    ax2.set_ylim(4e-11, 1.5e-3)
    ax2.set_xlabel(r"Potential strength $v$")
    ax2.set_ylabel(r"Binding energy $\varepsilon_j = E_{\mathrm{edge}} - E_j$")
    ax2.set_title(r"(b) Critical weak-coupling laws ($\alpha_R = 1, \Delta_Z = 1/2$)")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.95, fontsize=6.9)
    ax2.grid(True, which="major", alpha=0.2, lw=0.5)

    out_pdf = os.path.join(base_dir, "figures", "fig1_critical_dispersion_and_scaling.pdf")
    fig.savefig(out_pdf)
    plt.close(fig)
    print(f"Wrote {out_pdf}")


def make_fig2(base_dir: str, data: dict) -> None:
    fig, ax = plt.subplots(figsize=(7.6, 4.2))

    # Analytic rotation-conjugacy envelope for a > 1
    a_env = np.linspace(1.06, 5.0, 400)
    b_env = 0.5 * (a_env - 1.0 / a_env)
    c0_env = 0.5 * (a_env + 1.0 / a_env)
    lo_env = 2.0 * b_env / c0_env
    hi_env = np.minimum(2.0 * c0_env / b_env, 3.6)

    ax.fill_between(a_env, lo_env, hi_env, color="#0f766e", alpha=0.14,
                    label=r"Theorem 1.3 envelope $[2b/c_0,\, 2c_0/b]$ ($a > 1$)")
    ax.plot(a_env, lo_env, color="#0f766e", lw=1.0, ls="--")
    ax.plot(a_env[2.0 * c0_env / b_env <= 3.6], hi_env[2.0 * c0_env / b_env <= 3.6],
            color="#0f766e", lw=1.0, ls="--")

    # Certified analytic anchor points at a = 0, 1, 3
    ax.scatter([0.0], [2.0], color="#111827", s=46, zorder=6, label=r"Exact $v_3(0) = 2$")

    crit_hi = 8.0 / (16.0 - math.pi**2)
    ax.errorbar([1.0], [0.5 * (0.4 + crit_hi)],
                yerr=[[0.5 * (0.4 + crit_hi) - 0.4], [crit_hi - 0.5 * (0.4 + crit_hi)]],
                fmt="none", ecolor="#c0392b", elinewidth=2.6, capsize=5, capthick=1.6, zorder=6,
                label=r"Certified $v_3(1) \in [2/5,\, 8/(16-\pi^2)]$")

    ax.errorbar([3.0], [0.5 * (1.6 + 2.5)],
                yerr=[[0.5 * (1.6 + 2.5) - 1.6], [2.5 - 0.5 * (1.6 + 2.5)]],
                fmt="none", ecolor="#1f5a8a", elinewidth=2.6, capsize=5, capthick=1.6, zorder=6,
                label=r"Certified $v_3(3) \in [8/5,\, 5/2]$")

    # Finite-grid Birman-Schwinger diagnostic curve
    rows = data["reentrant_curve"]
    a_num = np.array([r["aR"] for r in rows])
    v3_num = np.array([r["v3"] for r in rows])
    ax.plot(a_num, v3_num, "-o", color="#d97706", lw=1.5, ms=4.5, mfc="white", mew=1.3,
            zorder=5, label=r"Birman-Schwinger diagnostic ($\varepsilon = 10^{-7}$)")

    ax.axhline(2.0, color="#666666", lw=0.8, ls=":", label=r"Large-$\alpha_R$ limit $v_3 \to 2$")
    ax.axhline(4.0 / 3.0, color="#c0392b", lw=0.8, ls="-.", alpha=0.65,
               label=r"Upper threshold $4/3$ ($> 8/(16-\pi^2)$)")

    ax.annotate(r"$v_3(0)=2$", xy=(0.0, 2.0), xytext=(0.14, 1.68),
                arrowprops=dict(arrowstyle="->", color="#111827", lw=0.8), fontsize=8.5)
    ax.annotate(r"$P=+1$ repulsion", xy=(0.55, 2.86), xytext=(0.10, 3.24),
                arrowprops=dict(arrowstyle="->", color="#d97706", lw=0.8),
                color="#b45309", fontsize=8.2)
    ax.annotate(r"Critical dip $< 4/3$", xy=(0.98, crit_hi), xytext=(0.06, 0.72),
                arrowprops=dict(arrowstyle="->", color="#c0392b", lw=0.8),
                color="#c0392b", fontsize=8.2)
    ax.annotate(r"$[8/5, 5/2]$", xy=(3.0, 2.05), xytext=(3.32, 1.18),
                arrowprops=dict(arrowstyle="->", color="#1f5a8a", lw=0.85, shrinkB=0),
                color="#1f5a8a", fontsize=8.2)

    ax.set_xlim(-0.15, 5.15)
    ax.set_ylim(0.15, 3.6)
    ax.set_xlabel(r"Rashba spin-orbit coupling $\alpha_R$ ($\Delta_Z = 1/2$)")
    ax.set_ylabel(r"Third bound-state threshold $v_3(\alpha_R)$")
    ax.set_title(r"Analytic reentrant brackets and Birman-Schwinger diagnostic for $v_3(\alpha_R)$", pad=72)
    ax.legend(loc="lower center", bbox_to_anchor=(0.5, 1.02), frameon=True, framealpha=0.96, ncol=2, fontsize=7.6)
    ax.grid(alpha=0.22, lw=0.5)

    out_pdf = os.path.join(base_dir, "figures", "fig2_reentrant_v3_brackets.pdf")
    fig.savefig(out_pdf)
    plt.close(fig)
    print(f"Wrote {out_pdf}")


def main() -> None:
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data = load_data(base_dir)
    make_fig1(base_dir, data)
    make_fig2(base_dir, data)


if __name__ == "__main__":
    main()
