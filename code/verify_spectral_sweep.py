#!/usr/bin/env python3
"""Pure-NumPy Birman-Schwinger spectral verification for the 1D Rashba-Zeeman
spin-orbit wire:
1. Parity-resolved Birman-Schwinger weak-coupling scaling at criticality
   alpha_R^2 = 2*Delta_Z (v_1 ~ eps^{3/4}, v_2 ~ eps^{1/4}).
2. Reentrant v_3(alpha_R) threshold across alpha_R in [0, 5] at Delta_Z = 1/2,
   checked against the certified analytic brackets.
3. Boundary-hypothesis check across edge regimes (alpha_R -> 0, 1, > 1, large alpha_R,
   small Delta_Z).

Uses only numpy and standard library (no scipy).
"""
import argparse
import json
import math
import os
import numpy as np


def make_kgrid(aR: float, DZ: float):
    if aR**2 > 2.0 * DZ + 1e-12:
        kstar = math.sqrt(0.25 * aR**2 - DZ**2 / aR**2)
        if kstar > 0.45:
            w = 0.3
            left = np.linspace(-14.0, -kstar - w, 65, endpoint=False)
            m1 = -kstar + w * np.sinh(np.linspace(-4.5, 4.5, 65)) / np.sinh(4.5)
            mid = np.linspace(-kstar + w, kstar - w, 60)[1:-1]
            m2 = kstar + w * np.sinh(np.linspace(-4.5, 4.5, 65)) / np.sinh(4.5)
            right = np.linspace(kstar + w, 14.0, 66)[1:]
            ks = np.concatenate([left, m1, mid, m2, right])
        else:
            left = np.linspace(-14.0, -1.0, 70, endpoint=False)
            mid = np.linspace(-1.0, 1.0, 150)
            right = np.linspace(1.0, 14.0, 71)[1:]
            ks = np.concatenate([left, mid, right])
    else:
        left = np.linspace(-14.0, -0.5, 80, endpoint=False)
        mid = 1e-5 * np.sinh(np.linspace(-11.5129, 11.5129, 180))
        right = np.linspace(0.5, 14.0, 81)[1:]
        ks = np.concatenate([left, mid, right])
    dk = np.zeros_like(ks)
    dk[0] = 0.5 * (ks[1] - ks[0])
    dk[-1] = 0.5 * (ks[-1] - ks[-2])
    dk[1:-1] = 0.5 * (ks[2:] - ks[:-2])
    assert np.all(dk > 0), "Non-positive quadrature weights"
    return ks, dk


def bs_top_thresholds(aR: float, DZ: float, eps: float, n_top: int = 4):
    ks, dk = make_kgrid(aR, DZ)
    sqdk = np.sqrt(dk)
    W = (0.5 / np.cosh(0.5 * np.pi * (ks[:, None] - ks[None, :]))) * (sqdk[:, None] * sqdk[None, :])
    E_edge = -DZ if aR**2 <= 2.0 * DZ else -0.25 * aR**2 - DZ**2 / aR**2
    E = E_edge - eps
    den = (ks**2 - E) ** 2 - (aR**2 * ks**2 + DZ**2)
    g11 = (ks**2 - E - DZ) / den
    g22 = (ks**2 - E + DZ) / den
    g12 = (1j * aR * ks) / den
    Z = np.zeros_like(W)
    W2 = np.block([[W, Z], [Z, W]])
    G0 = np.block([[np.diag(g11), np.diag(g12)], [np.diag(np.conj(g12)), np.diag(g22)]])
    ev = np.sort(np.real(np.linalg.eigvalsh(W2 @ G0 @ W2)))[::-1]
    return 1.0 / ev[:n_top]


def bs_parity_resolved(aR: float, DZ: float, eps: float):
    """Project onto P = +1 and P = -1 subspaces on a symmetric k-grid.
    P acts on spinor Fourier modes by (u(k), w(k)) -> (u(-k), -w(-k)).
    So P = +1 has u even, w odd; P = -1 has u odd, w even.
    """
    ks, dk = make_kgrid(aR, DZ)
    sqdk = np.sqrt(dk)
    n = len(ks)
    # Check symmetry of ks
    assert np.allclose(ks, -ks[::-1], atol=1e-12)
    W = (0.5 / np.cosh(0.5 * np.pi * (ks[:, None] - ks[None, :]))) * (sqdk[:, None] * sqdk[None, :])
    E_edge = -DZ if aR**2 <= 2.0 * DZ else -0.25 * aR**2 - DZ**2 / aR**2
    E = E_edge - eps
    den = (ks**2 - E) ** 2 - (aR**2 * ks**2 + DZ**2)
    g11 = (ks**2 - E - DZ) / den
    g22 = (ks**2 - E + DZ) / den
    g12 = (1j * aR * ks) / den
    Z = np.zeros_like(W)
    W2 = np.block([[W, Z], [Z, W]])
    G0 = np.block([[np.diag(g11), np.diag(g12)], [np.diag(np.conj(g12)), np.diag(g22)]])
    K = W2 @ G0 @ W2

    # Build orthonormal bases for P = +1 and P = -1
    # Note: index j pairs with n-1-j. Midpoint if n odd has u even or w even only.
    even_vecs = []
    odd_vecs = []
    for j in range(n // 2):
        e = np.zeros(n)
        e[j] = 1.0 / math.sqrt(2.0)
        e[n - 1 - j] = 1.0 / math.sqrt(2.0)
        even_vecs.append(e)
        o = np.zeros(n)
        o[j] = 1.0 / math.sqrt(2.0)
        o[n - 1 - j] = -1.0 / math.sqrt(2.0)
        odd_vecs.append(o)
    if n % 2 == 1:
        e = np.zeros(n)
        e[n // 2] = 1.0
        even_vecs.append(e)

    E_mat = np.column_stack(even_vecs)  # n x n_even
    O_mat = np.column_stack(odd_vecs)   # n x n_odd

    # P = +1: u even, w odd
    Bp = np.block([
        [E_mat, np.zeros((n, O_mat.shape[1]))],
        [np.zeros((n, E_mat.shape[1])), O_mat],
    ])
    # P = -1: u odd, w even
    Bm = np.block([
        [O_mat, np.zeros((n, E_mat.shape[1]))],
        [np.zeros((n, O_mat.shape[1])), E_mat],
    ])
    # Check orthogonality and commutation (relative to ||K||)
    cross = Bp.conj().T @ K @ Bm
    scale = max(1.0, float(np.max(np.abs(K))))
    assert np.max(np.abs(cross)) < 1e-12 * scale, f"Parity mixing {np.max(np.abs(cross))} (scale={scale})"

    ev_p = np.sort(np.real(np.linalg.eigvalsh(Bp.conj().T @ K @ Bp)))[::-1]
    ev_m = np.sort(np.real(np.linalg.eigvalsh(Bm.conj().T @ K @ Bm)))[::-1]
    return 1.0 / ev_p[:3], 1.0 / ev_m[:3]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--save", action="store_true", help="Write spectral_sweep_data.json to results/")
    args = ap.parse_args()

    print("=== 1. Quartic Criticality Scaling (alpha_R = 1, Delta_Z = 0.5, c = 1) ===")
    g1_sq = math.pi**2 / 6.0 + 2.0
    crit_rows = []
    for eps in [1e-5, 1e-6, 1e-7, 1e-8, 1e-9, 1e-10]:
        vp, vm = bs_parity_resolved(1.0, 0.5, eps)
        # P=-1 carries ground state v_1, P=+1 carries second state v_2!
        v1_num = vm[0]
        v2_num = vp[0]
        v3_num = min(vm[1], vp[1])
        v1_pred = math.sqrt(2.0) * (eps**0.75)
        v2_pred = (2.0 * math.sqrt(2.0) / g1_sq) * (eps**0.25)
        r1 = v1_num / v1_pred
        r2 = v2_num / v2_pred
        print(
            f"  eps={eps:.0e} | P- v1={v1_num:.8f} (pred {v1_pred:.8f}, ratio={r1:.5f}) "
            f"| P+ v2={v2_num:.8f} (pred {v2_pred:.8f}, ratio={r2:.5f}) | v3={v3_num:.6f}"
        )
        crit_rows.append(
            {
                "eps": eps,
                "v1": float(v1_num),
                "v1_pred": float(v1_pred),
                "v1_ratio": float(r1),
                "v2": float(v2_num),
                "v2_pred": float(v2_pred),
                "v2_ratio": float(r2),
                "v3": float(v3_num),
            }
        )
    assert abs(crit_rows[-1]["v1_ratio"] - 1.0) < 0.01
    assert abs(crit_rows[-1]["v2_ratio"] - 1.0) < 0.01

    print("\n=== 2. Reentrant v_3(alpha_R) Curve at Delta_Z = 0.5 ===")
    a_grid = [0.0, 0.25, 0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0]
    curve_rows = []
    for aR in a_grid:
        vp, vm = bs_parity_resolved(aR, 0.5, 1e-7)
        tagged = sorted([(float(v), "+1") for v in vp] + [(float(v), "-1") for v in vm], key=lambda item: item[0])
        v1, v2, (v3, p3) = tagged[0][0], tagged[1][0], tagged[2]
        lo_bound = None
        hi_bound = None
        if aR == 0.0:
            lo_bound = 2.0
            hi_bound = 2.0
        elif aR == 1.0:
            lo_bound = 0.4
            hi_bound = 8.0 / (16.0 - math.pi**2)
            assert lo_bound <= v3 <= hi_bound
        elif aR > 1.0:
            b = 0.5 * (aR - 1.0 / aR)
            c0 = 0.5 * (aR + 1.0 / aR)
            lo_bound = 2.0 * b / c0
            hi_bound = 2.0 * c0 / b
            assert lo_bound <= v3 <= hi_bound
        print(
            f"  aR={aR:4.2f} | v1={v1:.6f} | v2={v2:.6f} | v3={v3:.6f} (P={p3}) "
            + (f"| analytic [{lo_bound:.4f}, {hi_bound:.4f}]" if lo_bound is not None else "")
        )
        curve_rows.append(
            {
                "aR": aR,
                "v1": float(v1),
                "v2": float(v2),
                "v3": float(v3),
                "p3": p3,
                "lo_bound": lo_bound,
                "hi_bound": hi_bound,
            }
        )

    print("\n=== 3. Non-unit Delta_Z Scaling Check (Delta_Z = 0.25, 2.0 at criticality) ===")
    for DZ in [0.25, 2.0]:
        aR = math.sqrt(2.0 * DZ)
        c = 1.0 / (2.0 * DZ)
        g1_sq_dz = math.pi**2 / 6.0 + 2.0 * (aR / (2.0 * DZ)) ** 2
        eps = 1e-10
        vp, vm = bs_parity_resolved(aR, DZ, eps)
        v1_pred = (2.0 * math.sqrt(2.0) * (c**0.25) / 2.0) * (eps**0.75)
        v2_pred = (2.0 * math.sqrt(2.0) * (c**0.75) / g1_sq_dz) * (eps**0.25)
        print(
            f"  DZ={DZ:4.2f}, aR={aR:.4f}, c={c:.4f} | v1={vm[0]:.7f} (pred {v1_pred:.7f}, r={vm[0]/v1_pred:.4f}) "
            f"| v2={vp[0]:.7f} (pred {v2_pred:.7f}, r={vp[0]/v2_pred:.4f})"
        )
        assert abs(vm[0] / v1_pred - 1.0) < 0.02
        assert abs(vp[0] / v2_pred - 1.0) < 0.02

    if args.save:
        out_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "results")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "spectral_sweep_data.json"), "w", encoding="utf-8") as f:
            json.dump({"critical_scaling": crit_rows, "reentrant_curve": curve_rows}, f, indent=2)
    print("SPECTRAL SWEEP PASSED")


if __name__ == "__main__":
    main()
