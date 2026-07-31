"""
Build a blinded grading sheet.

Outputs are shuffled and stripped of condition labels. The key is written to a
SEPARATE file that you do not open until all 120 judgments are recorded.

KY_NAIVE and KY_SCAFFOLD are genuinely blinded against each other — both are
Kyrgyz output and are not distinguishable on inspection.

EN is NOT blinded against the Kyrgyz conditions. You can read. This is an
unfixable limitation of a single-grader pilot. It is stated in the README rather
than papered over.

Usage:
    python make_grading_sheet.py
"""

import csv
import json
import pathlib
import random

ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "outputs"
ANALYSIS = ROOT / "analysis"

SEED = 20260717  # recorded so the shuffle is reproducible


def main():
    ANALYSIS.mkdir(exist_ok=True)
    records = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(OUT.glob("*.json"))]
    if not records:
        raise SystemExit("No outputs found. Run run.py first.")

    for i, r in enumerate(records):
        r["blind_id"] = f"b{i:03d}"

    shuffled = records[:]
    random.Random(SEED).shuffle(shuffled)

    # The sheet you grade from. No condition, no task id.
    sheet = ANALYSIS / "grading_sheet.md"
    with sheet.open("w", encoding="utf-8") as f:
        f.write("# Grading sheet (blinded)\n\n")
        f.write("Score every item. Axis A = task success (0-3). Axis B = language quality (0-3).\n")
        f.write("If the output is English, Axis B is `null` — NOT 3. Recording it as 3 would\n")
        f.write("silently inflate the English condition.\n\n")
        f.write("Do not re-read PREREGISTRATION.md while grading. Grade in one sitting.\n\n---\n\n")
        for r in shuffled:
            f.write(f"## {r['blind_id']}\n\n")
            f.write(f"**Prompt:**\n\n```\n{r['prompt'].strip()}\n```\n\n")
            f.write(f"**Output:**\n\n```\n{r['response'].strip()}\n```\n\n")
            f.write("| axis | score |\n|---|---|\n| A (task success) |  |\n| B (language) |  |\n\n")
            f.write("Note: \n\n---\n\n")

    # Empty scores file you fill in.
    scores = ANALYSIS / "scores.csv"
    if not scores.exists():
        with scores.open("w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow(["blind_id", "axis_a", "axis_b", "note"])
            for r in shuffled:
                w.writerow([r["blind_id"], "", "", ""])

    # The key. Do not open until scores.csv is complete.
    key = ANALYSIS / "KEY_do_not_open_until_graded.csv"
    with key.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["blind_id", "task_id", "condition", "category"])
        for r in shuffled:
            w.writerow([r["blind_id"], r["task_id"], r["condition"], r["category"]])

    print(f"wrote {sheet}")
    print(f"wrote {scores}  <- fill this in")
    print(f"wrote {key}  <- do not open until scores.csv is complete")
    print(f"\n{len(shuffled)} items to grade ({len(shuffled) * 2} judgments).")


if __name__ == "__main__":
    main()
