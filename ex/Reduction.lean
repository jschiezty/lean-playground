-- #eval asks Lean to compute a value.
#eval 2 + 2

-- A theorem asks for a proof. Both sides reduce to the same natural number.
theorem twoPlusTwo : (2 : Nat) + 2 = 4 := by
  rfl

#check twoPlusTwo
