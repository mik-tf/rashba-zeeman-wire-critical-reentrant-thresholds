#!/usr/bin/env python3
"""Exact symbolic (SymPy) and 50-digit (mpmath) analytic verification for
1D Rashba-Zeeman spin-orbit wire critical weak-coupling laws and reentrant
third-state threshold nonmonotonicity.

Uses only sympy, mpmath, numpy (no scipy).
"""
import math
import mpmath as mp
import numpy as np
import sympy as sp

mp.mp.dps = 50


def main() -> None:
    print("=== 1. Symbolic Parity, Dispersion, and Quartic Criticality ===")
    k, x, v, a, dz, eps = sp.symbols("k x v alpha_R Delta_Z eps", real=True)
    dz_pos = sp.Symbol("Delta_Z", positive=True)
    a_nn = sp.Symbol("alpha_R", nonnegative=True)

    sigma_y = sp.Matrix([[0, -sp.I], [sp.I, 0]])
    sigma_z = sp.Matrix([[1, 0], [0, -1]])
    I2 = sp.eye(2)

    # Parity conjugation: sigma_z * (-i * sigma_y * d_x) * sigma_z with x -> -x (d_x -> -d_x)
    # In Fourier space: P acts on (u(k), w(k)) -> sigma_z * (u(-k), w(-k)).
    H0_k = k**2 * I2 + a_nn * k * sigma_y + dz_pos * sigma_z
    H0_negk_conj = sigma_z * H0_k.subs(k, -k) * sigma_z
    assert sp.simplify(H0_negk_conj - H0_k) == sp.zeros(2, 2), "Parity commutation failed"
    print("PASS: [P, H_0] = 0 symbolically (sigma_z H_0(-k) sigma_z = H_0(k))")

    # Dispersion eigenvalues
    tr = sp.trace(H0_k)
    det = sp.det(H0_k)
    E_minus = k**2 - sp.sqrt(a_nn**2 * k**2 + dz_pos**2)
    E_plus = k**2 + sp.sqrt(a_nn**2 * k**2 + dz_pos**2)
    assert sp.simplify(E_minus + E_plus - tr) == 0
    assert sp.simplify(E_minus * E_plus - det) == 0

    # At criticality alpha_R^2 = 2 * Delta_Z
    E_crit = E_minus.subs(a_nn, sp.sqrt(2 * dz_pos)) + dz_pos
    series_crit = sp.series(E_crit, k, 0, 8)
    expected_c = 1 / (2 * dz_pos)
    c4 = sp.simplify(series_crit.removeO().coeff(k, 4))
    c6 = sp.simplify(series_crit.removeO().coeff(k, 6))
    assert sp.simplify(c4 - expected_c) == 0, f"Unexpected k^4 coeff: {c4}"
    assert sp.simplify(series_crit.removeO().coeff(k, 2)) == 0
    print(f"PASS: Critical dispersion E_-(k)+Delta_Z = ({c4})*k^4 + ({c6})*k^6 + O(k^8)")

    # Lower-band eigenvector chi_-(k) = (i*a*k, r + dz)^T / norm
    r_k = sp.sqrt(a_nn**2 * k**2 + dz_pos**2)
    chi_unnorm = sp.Matrix([sp.I * a_nn * k, r_k + dz_pos])
    res_vec = (H0_k - E_minus * I2) * chi_unnorm
    assert sp.simplify(res_vec[0]) == 0
    assert sp.simplify(res_vec[1].subs(r_k**2, a_nn**2 * k**2 + dz_pos**2)) == 0
    # Verify exact cancellation using explicit algebraic check
    norm_sq = (a_nn**2 * k**2) + (r_k + dz_pos) ** 2
    chi0 = chi_unnorm.subs(k, 0) / sp.sqrt(norm_sq.subs(k, 0))
    dchi0 = sp.simplify(sp.diff(chi_unnorm / sp.sqrt(norm_sq), k).subs(k, 0))
    assert chi0 == sp.Matrix([0, 1])
    assert sp.simplify(dchi0 - sp.Matrix([sp.I * a_nn / (2 * dz_pos), 0])) == sp.zeros(2, 1)
    print("PASS: chi_-(0) = (0, 1)^T and chi_-'(0) = (i*alpha_R/(2*Delta_Z), 0)^T")

    # Verify g_0, g_1 norms and parity:
    # d/dx tanh(x) = sech^2(x), lim_{+oo} tanh(x) - lim_{-oo} tanh(x) = 2 => ||g_0||^2 = 2
    assert sp.simplify(sp.diff(sp.tanh(x), x) - sp.sech(x) ** 2) == 0
    g0_sq_sym = sp.limit(sp.tanh(x), x, sp.oo) - sp.limit(sp.tanh(x), x, -sp.oo)
    assert sp.simplify(g0_sq_sym - 2) == 0
    # int_{-oo}^{oo} x^2 sech^2(x) dx = 8 * sum_{n>=1} (-1)^{n-1} n / (2n)^3 = pi^2 / 6
    n_idx = sp.Symbol("n", integer=True, positive=True)
    x2_sech2_series = sp.summation(4 * (-1) ** (n_idx - 1) * n_idx * sp.integrate(x**2 * sp.exp(-2 * n_idx * x), (x, 0, sp.oo)) * 2, (n_idx, 1, sp.oo))
    assert sp.simplify(x2_sech2_series - sp.pi**2 / 6) == 0, f"Series failed: {x2_sech2_series}"
    g1_sq_expected = sp.pi**2 / 6 + 2 * (a_nn / (2 * dz_pos)) ** 2
    # Also cross-check to 50 digits with mpmath
    g0_mp = mp.quad(lambda xv: 1 / mp.cosh(xv) ** 2, [-60, 0, 60])
    g1_x_mp = mp.quad(lambda xv: xv**2 / mp.cosh(xv) ** 2, [-60, 0, 60])
    assert abs(g0_mp - 2) < mp.mpf("1e-45")
    assert abs(g1_x_mp - mp.pi**2 / 6) < mp.mpf("1e-45")
    print(f"PASS: ||g_0||^2 = {g0_sq_sym}, ||g_1||^2 = {g1_sq_expected}")

    # Verify quartic Birman-Schwinger integrals
    t = sp.Symbol("t", real=True)
    I_0 = sp.integrate(1 / (1 + t**4), (t, -sp.oo, sp.oo))
    I_2 = sp.integrate(t**2 / (1 + t**4), (t, -sp.oo, sp.oo))
    assert sp.simplify(I_0 - sp.pi / sp.sqrt(2)) == 0
    assert sp.simplify(I_2 - sp.pi / sp.sqrt(2)) == 0
    print("PASS: int (1+t^4)^{-1} dt = int t^2 (1+t^4)^{-1} dt = pi/sqrt(2)")

    print("\n=== 2. Symbolic Sum-of-Squares & Rotation Conjugacy Identities (Delta_Z = 1/2) ===")
    a_gt, u, w, up, wp = sp.symbols("a u w up wp", real=True)
    b_sym = (a_gt - 1 / a_gt) / 2
    c0_sym = (a_gt + 1 / a_gt) / 2
    sos = (up + b_sym * w) ** 2 + (wp - c0_sym * u) ** 2
    expanded_rhs = up**2 + wp**2 - 2 * a_gt * u * wp + b_sym**2 * w**2 + c0_sym**2 * u**2 + 2 * b_sym * (u * wp + up * w)
    assert sp.simplify(sos - expanded_rhs) == 0
    assert sp.simplify(c0_sym**2 - (sp.Rational(1, 2) + a_gt**2 / 4 + 1 / (4 * a_gt**2))) == 0
    assert sp.simplify(b_sym**2 - (-sp.Rational(1, 2) + a_gt**2 / 4 + 1 / (4 * a_gt**2))) == 0
    print("PASS: Exact SOS identity and potential offset match c_0^2 = 1/2 - E_edge, b^2 = -1/2 - E_edge")

    # Rotation matrix generator A_rot = -S^{-1} B S (with b > 0, c0 > 0)
    b_pos, c0_pos = sp.symbols("b_pos c0_pos", positive=True)
    S = sp.diag(sp.sqrt(b_pos), sp.sqrt(c0_pos))
    B = sp.Matrix([[0, b_pos], [-c0_pos, 0]])
    A_rot = sp.simplify(-S.inv() * B * S)
    omega = sp.sqrt(b_pos * c0_pos)
    assert sp.simplify(A_rot - sp.Matrix([[0, -omega], [omega, 0]])) == sp.zeros(2, 2)
    print("PASS: -S^{-1} B S = [[0, -sqrt(b*c0)], [sqrt(b*c0), 0]] is skew-symmetric")

    print("\n=== 3. Exact 50-Digit Analytic Integrals for Trial Space & Volterra Bound ===")
    # Check E(psi_3) = 4/3, <p3,p1>_W = 0, <p3,p2>_W = 0, M(psi_3) = 2/3 + 2*(1 - pi^2/12)
    mu0 = 1 - mp.log(2)
    # Use substitution t = tanh(x), dt = sech^2(x) dx, x = atanh(t), log(cosh(x)) = -0.5*log(1 - t^2)
    # Wait: near t = +/-1, log(1-t^2) is integrable; integrate in x over [-60, 60] at 50 digits
    def w3(xv):
        return abs(xv) + mp.log1p(mp.exp(-2 * abs(xv))) - mp.log(2) - mu0

    def sech(xv):
        return 1 / mp.cosh(xv)

    o31 = mp.quad(lambda xv: sech(xv) ** 2 * w3(xv), [-60, 0, 60])
    o32 = mp.quad(lambda xv: sech(xv) ** 2 * (mp.tanh(xv) + xv * w3(xv)), [-60, 0, 60])
    E3 = mp.quad(lambda xv: sech(xv) ** 4, [-60, 0, 60])
    M3 = mp.quad(lambda xv: sech(xv) ** 2 * (mp.tanh(xv) ** 2 + w3(xv) ** 2), [-60, 0, 60])
    M3_exact = mp.mpf(2) / 3 + 2 * (1 - mp.pi**2 / 12)
    upper_exact = 8 / (16 - mp.pi**2)
    volterra_exact = mp.quad(lambda xv: (2 * xv + xv**3 / 3) * 4 * mp.exp(-2 * xv), [0, 60])

    assert abs(o31) < mp.mpf("1e-45"), f"o31={o31}"
    assert abs(o32) < mp.mpf("1e-45"), f"o32={o32}"
    assert abs(E3 - mp.mpf(4) / 3) < mp.mpf("1e-45"), f"E3={E3}"
    assert abs(M3 - M3_exact) < mp.mpf("1e-45"), f"M3={M3}, exact={M3_exact}"
    assert abs(E3 / M3_exact - upper_exact) < mp.mpf("1e-45")
    assert abs(volterra_exact - mp.mpf("2.5")) < mp.mpf("1e-45")

    print(f"  <psi_3, psi_1>_W = {mp.nstr(o31, 5)} (exact 0)")
    print(f"  <psi_3, psi_2>_W = {mp.nstr(o32, 5)} (exact 0)")
    print(f"  E(psi_3)         = {mp.nstr(E3, 35)} (exact 4/3)")
    print(f"  M(psi_3)         = {mp.nstr(M3, 35)} (exact 2/3 + 2*(1 - pi^2/12))")
    print(f"  v_3(1) upper     = {mp.nstr(upper_exact, 35)} (< 4/3 = {mp.nstr(mp.mpf(4)/3, 15)})")
    print(f"  Volterra int     = {mp.nstr(volterra_exact, 35)} (exact 5/2 => v_3(1) >= 2/5 = 0.4)")

    # Check a = 3 analytic bracket
    b3 = mp.mpf(4) / 3
    c3 = mp.mpf(5) / 3
    print(f"  At a=3, Delta_Z=1/2: b = 4/3, c0 = 5/3 => v_3(3) in [8/5, 5/2] = [{float(2*b3/c3):.6f}, {float(2*c3/b3):.6f}]")
    print("ALL ANALYTIC VERIFICATIONS PASSED")


if __name__ == "__main__":
    main()
