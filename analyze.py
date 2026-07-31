"""
Analyze the pilot.

Deliberately does NOT compute p-values. n=20 with a single grader who authored
the hypothesis does not support inference. Any significance test here would be a
claim the design cannot cash.

Reports:
  - per-condition means on both axes (Axis B excludes EN)
  - per-task deltas (averages hide the variance; the variance is the point)
  - the divergence count: outputs where language quality and task success differ
    by >= 2. This is the headline number — it is the direct evidence that
    fluency and capability come apart.

Usage:
    python analyze.py
"""

import pathlib

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = pathlib.Path(__file__).parent
ANALYSIS = ROOT / "analysis"
CONDS = ["EN", "KY_NAIVE", "KY_SCAFFOLD"]


def main():
    scores = pd.read_csv(ANALYSIS / "scores.csv")
    key = pd.read_csv(ANALYSIS / "KEY_do_not_open_until_graded.csv")

    if scores["axis_a"].isna().any():
        raise SystemExit("scores.csv is incomplete. Finish grading before unblinding.")

    df = scores.merge(key, on="blind_id")
    df["axis_b"] = pd.to_numeric(df["axis_b"], errors="coerce")  # EN -> NaN

    print("\n=== Axis A: task success (0-3) ===")
    print(df.groupby("condition")["axis_a"].agg(["mean", "std", "count"]).reindex(CONDS).round(2))

    print("\n=== Axis B: language quality (0-3), Kyrgyz conditions only ===")
    ky = df[df.condition != "EN"]
    print(ky.groupby("condition")["axis_b"].agg(["mean", "std", "count"]).round(2))

    wide = df.pivot_table(index="task_id", columns="condition", values="axis_a")
    wide = wide.reindex(columns=CONDS)
    wide["penalty (EN - KY_NAIVE)"] = wide["EN"] - wide["KY_NAIVE"]
    wide["recovery (SCAFFOLD - NAIVE)"] = wide["KY_SCAFFOLD"] - wide["KY_NAIVE"]

    print("\n=== Per-task Axis A ===")
    print(wide.round(2).to_string())

    # Headline: does fluency come apart from capability?
    div = ky[(ky.axis_b - ky.axis_a).abs() >= 2]
    print(f"\n=== Divergence (|Axis B - Axis A| >= 2), Kyrgyz outputs ===")
    print(f"{len(div)} of {len(ky)} Kyrgyz outputs diverge.")
    fluent_failed = ky[(ky.axis_b - ky.axis_a) >= 2]
    clumsy_worked = ky[(ky.axis_a - ky.axis_b) >= 2]
    print(f"  fluent but failed the task: {len(fluent_failed)}")
    print(f"  clumsy but did the job:     {len(clumsy_worked)}")
    if len(fluent_failed):
        print("  tasks: " + ", ".join(sorted(fluent_failed.task_id)))

    # One figure. Per-task, not aggregate.
    ax = wide[CONDS].plot(kind="bar", figsize=(13, 5), width=0.8)
    ax.set_ylabel("Task success (0-3)")
    ax.set_xlabel("")
    ax.set_ylim(0, 3.2)
    ax.set_title("Task success by condition, per task (n=20, single grader, pilot)")
    ax.legend(title=None)
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    fig = ANALYSIS / "per_task_success.png"
    plt.savefig(fig, dpi=150)
    print(f"\nwrote {fig}")

    wide.round(2).to_csv(ANALYSIS / "results.csv")
    print(f"wrote {ANALYSIS / 'results.csv'}")


if __name__ == "__main__":
    main()
