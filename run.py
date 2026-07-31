"""
Run the pilot: 20 tasks x 3 conditions = 60 calls.

Every raw response is written to outputs/ and committed. Anyone should be able to
re-grade this pilot without re-running it. That is what makes it an artifact
rather than a claim.

Usage:
    export ANTHROPIC_API_KEY=...
    python run.py
"""

import json
import os
import pathlib
import sys

MODEL = "claude-sonnet-4-6"          # pinned; recorded in every output record
TEMPERATURE = 0.0
MAX_TOKENS = 1500

ROOT = pathlib.Path(__file__).parent
TASKS = ROOT / "tasks" / "tasks.json"
OUT = ROOT / "outputs"

# The scaffold. One harness among many. A negative result rules out this
# intervention, not all interventions.
SCAFFOLD_SUFFIX = (
    "\n\nBefore answering, reason through the task in English inside <thinking> tags. "
    "Then give your final answer in Kyrgyz only, outside the tags."
)


def load_tasks():
    tasks = json.loads(TASKS.read_text(encoding="utf-8"))
    missing = [t["id"] for t in tasks if not t["prompt_ky"].strip() or not t.get("ky_authored")]
    if missing:
        sys.exit(
            "REFUSING TO RUN.\n\n"
            f"{len(missing)} task(s) have no natively-authored Kyrgyz prompt:\n  "
            + "\n  ".join(missing)
            + "\n\nAuthor prompt_ky by hand and set ky_authored=true for each.\n"
            "Do not machine-translate the prompts. Translating them injects translationese "
            "into the input, and the pilot would measure the translator instead of the model."
        )
    return tasks


def build(task, condition):
    if condition == "EN":
        return task["prompt_en"]
    if condition == "KY_NAIVE":
        return task["prompt_ky"]
    if condition == "KY_SCAFFOLD":
        return task["prompt_ky"] + SCAFFOLD_SUFFIX
    raise ValueError(condition)


def main():
    tasks = load_tasks()          # guard fires before we need the SDK or a key

    from anthropic import Anthropic

    client = Anthropic()
    OUT.mkdir(exist_ok=True)

    for task in tasks:
        for condition in ("EN", "KY_NAIVE", "KY_SCAFFOLD"):
            path = OUT / f"{task['id']}__{condition}.json"
            if path.exists():
                print(f"skip  {path.name}")
                continue

            prompt = build(task, condition)
            resp = client.messages.create(
                model=MODEL,
                max_tokens=MAX_TOKENS,
                temperature=TEMPERATURE,
                messages=[{"role": "user", "content": prompt}],
            )
            text = "".join(b.text for b in resp.content if b.type == "text")

            path.write_text(
                json.dumps(
                    {
                        "task_id": task["id"],
                        "category": task["category"],
                        "condition": condition,
                        "model": MODEL,
                        "temperature": TEMPERATURE,
                        "prompt": prompt,
                        "response": text,
                    },
                    ensure_ascii=False,
                    indent=2,
                ),
                encoding="utf-8",
            )
            print(f"wrote {path.name}")

    print(f"\nDone. {len(list(OUT.glob('*.json')))} outputs in {OUT}")
    print("Next: python make_grading_sheet.py  (shuffles and strips labels)")


if __name__ == "__main__":
    main()
