import Mathlib

theorem looks_done (a b : ℕ) : a + b = b + a := by
  sorry

theorem uses_it (a b : ℕ) : b + a = a + b := looks_done b a

#print axioms uses_it
