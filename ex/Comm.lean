module

public import Mathlib.Data.Nat.Basic

/-! For any two natural numbers, reuse the library proof of commutativity. -/

public theorem add_swap (a b : ℕ) : a + b = b + a := by
  exact Nat.add_comm a b

#check add_swap
#print axioms add_swap
