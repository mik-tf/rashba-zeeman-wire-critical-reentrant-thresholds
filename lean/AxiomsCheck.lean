import RashbaZeemanWire

/-!
# Axiom Audit for Rashba-Zeeman Wire Critical Reentrant Thresholds

Verifies that all Challenge theorems compile cleanly with zero `sorry` and depend
solely on the standard Lean 4 axioms `[propext, Classical.choice, Quot.sound]`.
-/

#print axioms RashbaZeemanWire.sos_energy_identity
#print axioms RashbaZeemanWire.sos_potential_match
#print axioms RashbaZeemanWire.rotation_sandwich
#print axioms RashbaZeemanWire.pi_sq_lt_ten
#print axioms RashbaZeemanWire.critical_upper_lt_four_thirds
#print axioms RashbaZeemanWire.trial_gram_negative
#print axioms RashbaZeemanWire.v3_nonmonotone
#print axioms RashbaZeemanWire.v3_nonmonotone_unconditional
