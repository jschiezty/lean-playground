# Lean playground

This small Lean 4 project lets you compute a value, check a proof, and see what assumptions a proof uses. Lean is a programming language and proof assistant. Tactic scripts construct proofs, and Lean’s small trusted kernel checks them. The [interactive walkthrough](https://jackschaffer.com/lean/) uses the same examples.

## Build

Install [Elan](https://lean-lang.org/install/), then run:

```sh
git clone https://github.com/jschiezty/lean-playground
cd lean-playground
lake exe cache get
lake build
```

Elan selects Lean 4.36.0. Lake fetches the pinned Mathlib build. Run one example with `lake env lean ex/Comm.lean`. A failing exercise is meant to be run on its own.

## Examples

| File | What to look for |
| --- | --- |
| [ex/True.lean](ex/True.lean) | Compute four, prove the equality, and inspect its assumptions. |
| [ex/Comm.lean](ex/Comm.lean) | Use the library proof that natural-number addition commutes. |
| [ex/False.lean](ex/False.lean) | See why `decide` rejects an equality, then repair the numeral. |
| [ex/Sorry.lean](ex/Sorry.lean) | Compare a successful exit with the warning and the `sorryAx` dependency. |
| [ex/RH.lean](ex/RH.lean) | Print Mathlib’s Riemann hypothesis definition and audit a separate nonvanishing theorem. |
| [ex/Cheat.lean](ex/Cheat.lean) | See a later theorem inherit a placeholder from an earlier proof. |
| [ex/FalseRfl.lean](ex/FalseRfl.lean) | Try reflexivity on unequal natural numbers and inspect the error. |
| [ex/FalseSorry.lean](ex/FalseSorry.lean) | See what happens when a placeholder stands in for a proof of a false equality. |
| [ex/Lists.lean](ex/Lists.lean) | Prove a list identity by induction and print its axiom report. |
| [ex/Reduction.lean](ex/Reduction.lean) | Prove an arithmetic equality by reducing both sides. |
| [ex/Stmt.lean](ex/Stmt.lean) | Find a counterexample to a statement of Fermat’s last theorem that permits zero. |

The [pinned definition in Mathlib](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/NumberTheory/LSeries/RiemannZeta.lean#L185-L186) specifies a proposition. A proof would supply a term of that type.

## Clone this and have your agent teach you

Paste this prompt into your coding agent from the project directory.

```text
Teach me Lean using the examples in this README. Assume I can use a
terminal and have never read a proof script. Use the pinned toolchain.
Make edits in a temporary copy so I can keep my original files.

Take one file at a time, in this order: ex/True.lean, ex/Comm.lean,
ex/False.lean, ex/Sorry.lean, ex/RH.lean. Show me the claim and the
proof first. Ask me what will happen and wait for my answer. Then
run the file, show the actual command, output and exit status, and
help me read them. Pause before moving to the next file.

In ex/False.lean, show me why 2 + 2 = 5 fails. Let me change 5 to 4
and rerun the proof. For commutativity, ask me what a and b stand
for. Compare the axiom reports from the finished and unfinished
proofs. Finally, help me identify the exclusions and the conclusion
in Mathlib's definition. Ask what would count as a proof of it.
```
