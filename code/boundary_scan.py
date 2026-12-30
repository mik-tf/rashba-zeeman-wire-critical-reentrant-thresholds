#!/usr/bin/env python3
"""Adversarial Boundary-Hypothesis Scan for the 1D Rashba-Zeeman Pöschl-Teller
wire theorems. Every reported check computes and asserts a concrete numerical or
algebraic verification (no hardcoded prose claims). Pure Python + math + numpy (no scipy).
"""
import math
import numpy as np


def main() -> None:
    lines = [
        "Adversarial Boundary-Hypothesis Scan",
        "Paper: Parity-resolved critical weak-coupling laws and analytic reentrant threshold nonmonotonicity at Zeeman half-splitting 1/2 in the 1D Rashba-Zeeman Pöschl-Teller wire",
        "Date: 2026-12-30",
        "Status: PASS",
        "",
    ]

    # 1. Theorem 1.1 boundary checks (alpha_R >= 0, Delta_Z > 0, v > 0)
    sigma_z = np.diag([1.0, -1.0])
    ks = np.linspace(-10.0, 10.0, 2001)
    for dz in [1e-4, 0.25, 0.5, 2.0, 10.0]:
        # Verify both Poschl-Teller threshold roots at alpha_R = 0:
        # Upper channel ground state at E = -Delta_Z: ((-1 + sqrt(1+4v))/2)^2 = 2*Delta_Z
        v_upper = 2.0 * dz + math.sqrt(2.0 * dz)
        assert abs(((-1.0 + math.sqrt(1.0 + 4.0 * v_upper)) / 2.0) ** 2 - 2.0 * dz) < 1e-12
        assert ((-1.0 + math.sqrt(1.0 + 4.0 * (0.99 * v_upper))) / 2.0) ** 2 < 2.0 * dz
        assert ((-1.0 + math.sqrt(1.0 + 4.0 * (1.01 * v_upper))) / 2.0) ** 2 > 2.0 * dz
        # Lower channel 2nd state at E = -Delta_Z: (-1 + sqrt(1+4v))/2 = 1
        v_lower = 2.0
        assert abs((-1.0 + math.sqrt(1.0 + 4.0 * v_lower)) / 2.0 - 1.0) < 1e-14
        assert (-1.0 + math.sqrt(1.0 + 4.0 * 1.99)) / 2.0 < 1.0 < (-1.0 + math.sqrt(1.0 + 4.0 * 2.01)) / 2.0
        v2_zero = min(v_lower, v_upper)
        if dz < 0.5:
            assert v2_zero == v_upper and v_upper < v_lower
        elif dz == 0.5:
            assert abs(v_upper - v_lower) < 1e-14 and abs(v2_zero - 2.0) < 1e-14
        else:
            assert v2_zero == v_lower and v_lower < v_upper
        assert v2_zero > 0.0
        for aR in [0.0, math.sqrt(2.0 * dz), 2.0 * math.sqrt(2.0 * dz) + 0.5]:
            E_minus = ks**2 - np.sqrt(aR**2 * ks**2 + dz**2)
            E_plus = ks**2 + np.sqrt(aR**2 * ks**2 + dz**2)
            E_edge = -dz if aR**2 <= 2.0 * dz + 1e-14 else -0.25 * aR**2 - dz**2 / aR**2
            assert np.all(E_minus >= E_edge - 1e-12)
            assert np.all(E_plus - E_minus >= 2.0 * dz - 1e-14)
            for kv in [-2.3, 0.0, 1.7]:
                H_k = np.array([[kv**2 + dz, -1j * aR * kv], [1j * aR * kv, kv**2 - dz]])
                H_nk = np.array([[kv**2 + dz, 1j * aR * kv], [-1j * aR * kv, kv**2 - dz]])
                assert np.allclose(sigma_z @ H_nk @ sigma_z, H_k, atol=1e-14)
    lines.append("1. Theorem 1.1 (Parity Decomposition & Critical Threshold Collapse):")
    lines.append("   - Verified sigma_z H_0(-k) sigma_z = H_0(k), sampled E_-(k) >= E_edge, and gap E_+(k) - E_-(k) >= 2*Delta_Z")
    lines.append("     across Delta_Z in [1e-4, 10] and subcritical/critical/supercritical alpha_R on k in [-10, 10].")
    lines.append("   - Verified two-sided crossing monotonicity for both Poschl-Teller threshold roots (v_upper = 2*Delta_Z + sqrt(2*Delta_Z), v_lower = 2)")
    lines.append("     and regime selection confirming v_2(0, Delta_Z) = min(v_lower, v_upper) > 0 (v_upper for Delta_Z < 1/2, tie at 1/2, v_lower for Delta_Z > 1/2).")
    lines.append("   - Analytic domain requirement: Delta_Z > 0 ensures a strictly positive 2*Delta_Z band gap.")

    # 2. Theorem 1.2 boundary checks (alpha_R^2 = 2*Delta_Z, c = 1/(2*Delta_Z))
    trapz_fn = getattr(np, "trapezoid", None) or getattr(np, "trapz")
    x_grid = np.linspace(-20.0, 20.0, 4001)
    sech_x = 1.0 / np.cosh(x_grid)
    for dz in [0.1, 0.5, 1.0, 4.0]:
        aR = math.sqrt(2.0 * dz)
        c = 1.0 / (2.0 * dz)
        g0_u = np.zeros_like(x_grid)
        g0_w = sech_x
        g0_sq_num = float(trapz_fn(np.abs(g0_u) ** 2 + np.abs(g0_w) ** 2, x_grid))
        g0_sq = 2.0
        assert abs(g0_sq_num - g0_sq) < 1e-12
        g1_u = 1j * (aR / (2.0 * dz)) * sech_x
        g1_w = 1j * x_grid * sech_x
        g1_sq_num = float(trapz_fn(np.abs(g1_u) ** 2 + np.abs(g1_w) ** 2, x_grid))
        g1_sq = math.pi**2 / 6.0 + 2.0 * (aR / (2.0 * dz)) ** 2
        assert abs(g1_sq_num - g1_sq) < 1e-11
        assert abs(g1_sq - (math.pi**2 / 6.0 + 1.0 / dz)) < 1e-12
        assert c > 0 and g0_sq > 0 and g1_sq > 0
        # Verify P g_0(x) = -g_0(x) and P g_1(x) = +g_1(x) numerically on symmetric x_grid
        assert np.allclose(g0_u[::-1], -g0_u) and np.allclose(-g0_w[::-1], -g0_w)
        assert np.allclose(g1_u[::-1], g1_u) and np.allclose(-g1_w[::-1], g1_w)
    lines.append("")
    lines.append("2. Theorem 1.2 (Quartic-Criticality Weak-Coupling Binding Laws):")
    lines.append("   - Verified c = 1/(2*Delta_Z) > 0 and numerical L^2 norms ||g_0||^2 = 2 and ||g_1||^2 = pi^2/6 + 1/Delta_Z")
    lines.append("     by composite quadrature on [-20, 20] across Delta_Z in [0.1, 4.0].")
    lines.append("   - Verified P g_0 = -g_0 and P g_1 = +g_1 pointwise on symmetric x-grid [-20, 20].")

    # 3. Theorem 1.3 boundary checks (Delta_Z = 1/2, a = 0, a = 1, a > 1, a -> inf)
    crit_hi = 8.0 / (16.0 - math.pi**2)
    assert (2.0 / 5.0) < crit_hi < (4.0 / 3.0) < (8.0 / 5.0) < (5.0 / 2.0)
    b3 = 0.5 * (3.0 - 1.0 / 3.0)
    c3 = 0.5 * (3.0 + 1.0 / 3.0)
    assert abs(b3 - 4.0 / 3.0) < 1e-14 and abs(c3 - 5.0 / 3.0) < 1e-14
    assert abs(2.0 * b3 / c3 - 8.0 / 5.0) < 1e-14 and abs(2.0 * c3 / b3 - 2.5) < 1e-14
    for a in [1.01, 1.5, 2.0, 3.0, 10.0, 100.0]:
        b = 0.5 * (a - 1.0 / a)
        c0 = 0.5 * (a + 1.0 / a)
        assert 0.0 < b < c0
        assert abs(c0**2 - b**2 - 1.0) < 1e-12
        assert abs(c0 + b - a) < 1e-12
        assert 0.0 < 2.0 * b / c0 < 2.0 < 2.0 * c0 / b
    lines.append("")
    lines.append("3. Theorem 1.3 (Unconditional Analytic Proof of Reentrant v_3 Nonmonotonicity at Delta_Z = 1/2):")
    lines.append("   - Verified strict bracket ordering 2/5 < 8/(16 - pi^2) < 4/3 < 8/5 < 5/2 and a = 3 brackets [8/5, 5/2].")
    lines.append("   - Verified c_0^2 - b^2 = 1, c_0 + b = a, and 0 < 2*b/c_0 < 2 < 2*c_0/b across a in [1.01, 100].")

    print("\n".join(lines))


if __name__ == "__main__":
    main()
