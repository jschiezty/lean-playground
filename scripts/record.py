"""Run the walkthrough variants with the project's pinned checker and capture its output."""
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

from line_goals import line_goals

ROOT = Path(__file__).resolve().parents[1]


def source(name):
    text = (ROOT / "ex" / (name + ".lean")).read_text()
    # Make the example a standalone editor buffer instead of a public Lake module.
    text = re.sub(r"^module\n|^public |^--[^\n]*\n|^/\-![^\n]*\-/\n", "", text, flags=re.M)
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def record(work, name, code, theorem, expected_exit, expected_axioms):
    file = work / (name + ".lean")
    file.write_text(code + "\n")
    process = subprocess.run(["lake", "env", "lean", str(file)], cwd=ROOT, text=True,
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    # Remove only the temporary file location. Preserve the diagnostic verbatim.
    output = re.sub(r"^.*?" + re.escape(file.name) + r":\d+:\d+: ", "", process.stdout, flags=re.M).strip()
    if process.returncode != expected_exit:
        raise RuntimeError(f"{name} exited {process.returncode}: {output}")
    axioms = None
    if expected_exit == 0:
        report = re.search(rf"^'{theorem}' depends on axioms: \[([^\]]+)\]$", output, re.M)
        if report:
            axioms = report[1].split(", ")
        elif f"'{theorem}' does not depend on any axioms" in output:
            axioms = []
        if axioms != expected_axioms or (("warning:" in output) != ("sorryAx" in expected_axioms)):
            raise RuntimeError(f"Unexpected axiom report or warning for {name}: {output}")
    elif "is false" not in output:
        raise RuntimeError(f"Missing rejection for {name}: {output}")
    return dict(code=code, output=output, theorem=theorem, exit=process.returncode, axioms=axioms)


def command_outputs(path):
    """Map #check and #print lines to their own Lean information messages."""
    lines = path.read_text().splitlines()
    commands = {i + 1: [] for i, line in enumerate(lines) if line.startswith(("#check ", "#print "))}
    result = subprocess.run(["lake", "env", "lean", "--json", str(path)], cwd=ROOT,
                            text=True, capture_output=True, check=True)
    for raw in result.stdout.splitlines():
        message = json.loads(raw)
        line = message["pos"]["line"]
        if line in commands and message["severity"] == "information":
            commands[line].append(message["data"])
    if any(not messages for messages in commands.values()):
        raise RuntimeError(f"Missing command output for {path.name}: {result.stdout}")
    return {str(line): "\n".join(messages) for line, messages in commands.items()}


def main():
    version = subprocess.check_output(["lake", "env", "lean", "--version"], cwd=ROOT, text=True).strip()
    if not version.startswith("Lean (version 4.36.0,"):
        raise RuntimeError(version)
    entries = {}
    with TemporaryDirectory(dir=ROOT, prefix="lean_record_") as directory:
        work = Path(directory)
        entries["comm"] = record(work, "Comm", source("Comm"), "add_swap", 0, [])
        for value in (5, 4, 6):
            code = source("False").replace("two_plus_two_is_five", "sum_check").replace("= 5", f"= {value}")
            if value == 4:
                code += "\n\n#print axioms sum_check"
            entries[f"sum{value}"] = record(work, f"Sum{value}", code, "sum_check",
                                            0 if value == 4 else 1, [] if value == 4 else None)
        hole = source("Sorry")
        entries["sorry"] = record(work, "Sorry", hole, "looks_done", 0, ["sorryAx"])
        entries["exact"] = record(work, "Exact", hole.replace("  sorry\n", "  exact Nat.add_comm a b\n"),
                                  "looks_done", 0, [])
        entries["zeta"] = record(work, "RH", source("RH"), "riemannZeta_ne_zero_of_one_le_re", 0,
                                 ["propext", "Classical.choice", "Quot.sound"])
        proof_files = {"comm": work / "Comm.lean", "sorry": work / "Sorry.lean", "exact": work / "Exact.lean"}
        for key, goals in line_goals(ROOT, proof_files).items():
            entries[key]["lineGoals"] = goals
        for key, path in {**proof_files, "zeta": work / "RH.lean"}.items():
            entries[key]["commandOutputs"] = command_outputs(path)
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "recordings.json"
    target.write_text(json.dumps(dict(lean="4.36.0", examples=entries), indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
