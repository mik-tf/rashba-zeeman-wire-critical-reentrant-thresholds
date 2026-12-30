import Mathlib

set_option linter.unusedVariables false

namespace RashbaZeemanWire

/-- 1. Real two-component sum-of-squares algebraic identity (boundary term `2 * b * (u * w)'`). -/
theorem sos_energy_identity (a b c0 u w up wp : ℝ)
    (hb : b = (a - 1 / a) / 2) (hc0 : c0 = (a + 1 / a) / 2) (ha : a ≠ 0) :
    (up + b * w) ^ 2 + (wp - c0 * u) ^ 2 =
      up ^ 2 + wp ^ 2 - 2 * a * u * wp + b ^ 2 * w ^ 2 + c0 ^ 2 * u ^ 2 +
        2 * b * (u * wp + up * w) := by
  subst hb
  subst hc0
  field_simp
  ring

/-- 2. Exact shifted Zeeman potential diagonal matching `c0^2 = 1/2 - E_edge` and `b^2 = -1/2 - E_edge`. -/
theorem sos_potential_match (a b c0 : ℝ)
    (hb : b = (a - 1 / a) / 2) (hc0 : c0 = (a + 1 / a) / 2) (ha : a ≠ 0) :
    c0 ^ 2 = 1 / 2 + a ^ 2 / 4 + 1 / (4 * a ^ 2) ∧
      b ^ 2 = -(1 / 2) + a ^ 2 / 4 + 1 / (4 * a ^ 2) := by
  subst hb
  subst hc0
  constructor
  · field_simp
    ring
  · field_simp
    ring

/-- 3. Rotation conjugacy pointwise sandwich `b * |f|^2 <= |S R f|^2 <= c0 * |f|^2`. -/
theorem rotation_sandwich (b c0 f1 f2 r11 r12 r21 r22 : ℝ)
    (hbc : 0 < b) (hbc_le : b ≤ c0)
    (horth1 : r11 ^ 2 + r21 ^ 2 = 1) (horth2 : r12 ^ 2 + r22 ^ 2 = 1)
    (horth12 : r11 * r12 + r21 * r22 = 0) :
    b * (f1 ^ 2 + f2 ^ 2) ≤
        b * (r11 * f1 + r12 * f2) ^ 2 + c0 * (r21 * f1 + r22 * f2) ^ 2 ∧
      b * (r11 * f1 + r12 * f2) ^ 2 + c0 * (r21 * f1 + r22 * f2) ^ 2 ≤
        c0 * (f1 ^ 2 + f2 ^ 2) := by
  have hy : (r11 * f1 + r12 * f2) ^ 2 + (r21 * f1 + r22 * f2) ^ 2 = f1 ^ 2 + f2 ^ 2 := by
    linear_combination f1 ^ 2 * horth1 + f2 ^ 2 * horth2 + 2 * f1 * f2 * horth12
  have hy1 : 0 ≤ (r11 * f1 + r12 * f2) ^ 2 := sq_nonneg _
  have hy2 : 0 ≤ (r21 * f1 + r22 * f2) ^ 2 := sq_nonneg _
  constructor
  · nlinarith
  · nlinarith

/-- 4. Certified numerical bound `pi^2 < 10` from Mathlib's `pi < 3.15`. -/
theorem pi_sq_lt_ten : Real.pi ^ 2 < 10 := by
  have hpi : Real.pi < 3.15 := Real.pi_lt_d2
  have hpos : 0 < Real.pi := Real.pi_pos
  nlinarith

/-- 5. Certified upper trial quotient `8 / (16 - pi^2) < 4 / 3`. -/
theorem critical_upper_lt_four_thirds : (8 : ℝ) / (16 - Real.pi ^ 2) < 4 / 3 := by
  have hpi := pi_sq_lt_ten
  have h16 : (0 : ℝ) < 16 - Real.pi ^ 2 := by linarith
  rw [div_lt_div_iff₀ h16 (by norm_num)]
  linarith

/-- 6. Negative definiteness of the 3-trial Gram quadratic form at `v = 4/3`. -/
theorem trial_gram_negative (t1 t2 t3 : ℝ) (hne : t1 ≠ 0 ∨ t2 ≠ 0 ∨ t3 ≠ 0) :
    (4 : ℝ) / 3 * t3 ^ 2 -
      (4 : ℝ) / 3 * (2 * t1 ^ 2 + (2 + Real.pi ^ 2 / 6) * t2 ^ 2 + (8 / 3 - Real.pi ^ 2 / 6) * t3 ^ 2) < 0 := by
  have hpi := pi_sq_lt_ten
  have hpi_pos : 0 < Real.pi ^ 2 := sq_pos_of_pos Real.pi_pos
  have h1 : 0 ≤ t1 ^ 2 := sq_nonneg t1
  have h2 : 0 ≤ t2 ^ 2 := sq_nonneg t2
  have h3 : 0 ≤ t3 ^ 2 := sq_nonneg t3
  have hexpr :
      (4 : ℝ) / 3 * t3 ^ 2 -
        (4 : ℝ) / 3 * (2 * t1 ^ 2 + (2 + Real.pi ^ 2 / 6) * t2 ^ 2 + (8 / 3 - Real.pi ^ 2 / 6) * t3 ^ 2) =
      -((8 : ℝ) / 3 * t1 ^ 2 + (4 / 3) * (2 + Real.pi ^ 2 / 6) * t2 ^ 2 + (2 / 9) * (10 - Real.pi ^ 2) * t3 ^ 2) := by
    ring
  rw [hexpr]
  rcases hne with h | h | h
  · have ht1 : 0 < t1 ^ 2 := sq_pos_of_ne_zero h
    nlinarith
  · have ht2 : 0 < t2 ^ 2 := sq_pos_of_ne_zero h
    nlinarith
  · have ht3 : 0 < t3 ^ 2 := sq_pos_of_ne_zero h
    nlinarith

/-- 7. Nonmonotonicity of `v3` from certified rational brackets (explicit `pi^2 < 10` form). -/
theorem v3_nonmonotone (v3 : ℝ → ℝ) (hpi : Real.pi ^ 2 < 10)
    (h0 : v3 0 = 2) (h1_lo : (2 : ℝ) / 5 ≤ v3 1) (h1_hi : v3 1 ≤ 8 / (16 - Real.pi ^ 2))
    (h3_lo : (8 : ℝ) / 5 ≤ v3 3) (h3_hi : v3 3 ≤ 5 / 2) :
    ¬ Monotone v3 ∧ ¬ Antitone v3 := by
  have h16 : (0 : ℝ) < 16 - Real.pi ^ 2 := by linarith
  have hq : (8 : ℝ) / (16 - Real.pi ^ 2) < 4 / 3 := by
    rw [div_lt_div_iff₀ h16 (by norm_num)]
    linarith
  have h1_lt : v3 1 < 4 / 3 := by linarith
  constructor
  · intro hmono
    have hle : v3 0 ≤ v3 1 := hmono (by norm_num)
    linarith
  · intro hanti
    have hle : v3 3 ≤ v3 1 := hanti (by norm_num)
    linarith

/-- 8. Unconditional nonmonotonicity of `v3` without external `pi^2 < 10` hypothesis. -/
theorem v3_nonmonotone_unconditional (v3 : ℝ → ℝ)
    (h0 : v3 0 = 2) (h1_lo : (2 : ℝ) / 5 ≤ v3 1) (h1_hi : v3 1 ≤ 8 / (16 - Real.pi ^ 2))
    (h3_lo : (8 : ℝ) / 5 ≤ v3 3) (h3_hi : v3 3 ≤ 5 / 2) :
    ¬ Monotone v3 ∧ ¬ Antitone v3 :=
  v3_nonmonotone v3 pi_sq_lt_ten h0 h1_lo h1_hi h3_lo h3_hi

end RashbaZeemanWire
