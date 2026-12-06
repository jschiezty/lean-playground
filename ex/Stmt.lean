import Mathlib

def FLT' : Prop := ∀ a b c n : ℕ, n ≥ 3 → a ^ n + b ^ n ≠ c ^ n

theorem FLT'_is_false : ¬ FLT' := fun h => h 0 0 0 3 (by norm_num) (by norm_num)

#print axioms FLT'_is_false
