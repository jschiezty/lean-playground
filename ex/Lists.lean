-- Appending an empty list preserves every element, for any type of list.
theorem appendNothing {α : Type} (xs : List α) : xs ++ [] = xs := by
  induction xs with
  | nil => rfl
  | cons x rest ih =>
    -- Unfold append at the head, then use the result for the shorter list.
    simp only [List.cons_append, ih]

#print axioms appendNothing
