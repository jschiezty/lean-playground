-- Compute a number, then give Lean a claim about that number.
#eval 2 + 2

-- decide uses the decision procedure for equality of natural numbers.
theorem two_plus_two : 2 + 2 = 4 := by decide

#check two_plus_two
#print axioms two_plus_two
