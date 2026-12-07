# Teaching with this playground

Install [Elan](https://lean-lang.org/install/). From the project root, Elan reads `lean-toolchain` and Lake uses the Mathlib revision in `lake-manifest.json`.

```sh
lake exe cache get
lake build
lake env lean ex/Comm.lean
```

## Example files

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

## Walkthrough recordings

Run `python3 scripts/record.py recordings.json` from this checkout. It runs the pinned Lean checker on variants derived from the example files and asks Lean’s language server for the goal at each line of the two proof exercises. Use the generated artifact for the walkthrough’s output and goals.

## Clone this and have your agent teach you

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
