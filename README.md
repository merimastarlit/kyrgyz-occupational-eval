# The low-resource language penalty on occupational tasks — a pilot

**This is a pilot, not a study.** n=20 tasks, one model, one language, one grader.
The grader authored the hypothesis. Read the limitations before the findings.

Pre-registered before any output was generated: [`PREREGISTRATION.md`](PREREGISTRATION.md).
Predictions were committed in advance and were not edited afterward.

---

## The question

Nearly all measurement of what AI does to work is drawn from English-language, high-income
settings, and the results are assumed to generalize. This pilot asks how much task capability is
lost when real occupational work is done in Kyrgyz instead of English, and whether a cheap harness
recovers it.

It is deliberately not a translation benchmark. Translation benchmarks measure fluency and report
it as capability. The claim under test is that these two things come apart.

## Design

20 education and administrative correspondence tasks — real work with a recipient, not translation.
Each run in three conditions:

| Condition | What it measures |
|---|---|
| `EN` → `KY_NAIVE` | the penalty |
| `KY_NAIVE` → `KY_SCAFFOLD` | whether scaffolding is a fix |

Scored on two independent axes, never summed: **task success** (would the recipient act on it?) and
**language quality** (would a native professional wince?). Keeping them apart is the whole design —
collapsing them reproduces the error the pilot exists to expose.

Kyrgyz prompts were authored natively, not machine-translated. `run.py` refuses to execute
otherwise. Translating the prompts would measure the translator, not the model.

## Findings

<!-- Three sentences. No more. Fill in after analyze.py. -->

_[Sentence 1: the penalty — size and whether it was uniform or concentrated.]_

_[Sentence 2: the divergence count — how many Kyrgyz outputs were fluent but failed, or clumsy but
worked. This is the headline.]_

_[Sentence 3: the scaffold — did it recover task success, and what did it cost.]_

![per-task results](analysis/per_task_success.png)

### Against the pre-registered predictions

<!-- Say plainly which predictions were wrong. Wrong predictions stay in the repo. -->

| # | Predicted | Observed |
|---|---|---|
| 1 | Penalty of 0.5–1.0 on task success | _[...]_ |
| 2 | Penalty concentrated on socially difficult tasks | _[...]_ |
| 3 | Language quality outruns task success | _[...]_ |
| 4 | Scaffold recovers success, costs language quality | _[...]_ |
| 5 | The harness is a trade, not a fix | _[...]_ |

## Limitations

This section is longer than the findings on purpose. Everything below was written before the data
came in.

- **n=20.** Twenty tasks, sixty outputs, 120 judgments. This is directional. It generates
  hypotheses; it does not test them.
- **One grader, and that grader wrote the hypothesis.** There is no inter-rater reliability
  because there is no second rater. The grader knew what they expected to find. Blinding
  `KY_NAIVE` against `KY_SCAFFOLD` is real — both are Kyrgyz output and are indistinguishable on
  inspection. Blinding `EN` against the Kyrgyz conditions is **impossible**: the grader can read.
  Every `EN` judgment was made knowing the condition. This is not fixable in a single-grader design
  and is not treated here as if it were.
- **No human baseline.** We do not know how a competent Kyrgyz-speaking professional scores on
  these same tasks. "Penalty" is measured against the model's own English, not against human work.
  A gap against English is not the same as a gap against what the work requires.
- **One language.** Kyrgyz only. The method is meant to generalize; the result does not, yet. A
  second low-resource language with a different typology and a different script relationship to
  Russian would be the first thing to add.
- **One harness.** `KY_SCAFFOLD` is reason-in-English-answer-in-Kyrgyz. It is one intervention
  among many — few-shot native exemplars, retrieval over native corpora, and fine-tuning are all
  untested here. A negative result rules out the cheapest fix, not all fixes.
- **One model, one temperature, one sitting.** No variance across runs is measured.
- **The rubric anchors are the grader's professional judgment**, formed in one specific
  professional context (education agency work in Bishkek, 2014–2017). Another practitioner might
  anchor "would be sent as-is" differently.
- **Task selection is not a random sample** of Kyrgyz occupational work. It is a purposive sample
  from the one domain the grader can evaluate at native professional register.

## What a real study would need

- **Multiple independent graders**, none of whom authored the hypothesis, with inter-rater
  reliability reported and disagreement analyzed rather than averaged away.
- **A power analysis** to size the task set, instead of n=20 chosen because it fits in a weekend.
- **A human baseline arm** — competent native professionals performing the same tasks — so the
  penalty is measured against the work, not against the model's English.
- **At least two low-resource languages**, to separate a Kyrgyz-specific result from a
  low-resource-general one.
- **A harness ladder** rather than a single scaffold, to find where the recovery curve flattens
  and what it costs.
- **Task sampling from an occupational taxonomy** with defensible coverage, so the result can be
  weighted to an actual labor market rather than to one advisor's inbox.

If the penalty is real and scaffolding does not close it, then diffusion forecasts built on
English-language evidence overstate who AI will help, and that is a policy finding. If scaffolding
does close it, diffusion in small economies is an engineering problem with a price tag. Either
result is worth the study this pilot is too small to be.

## Reproduce

```bash
pip install anthropic pandas matplotlib
export ANTHROPIC_API_KEY=...

python run.py                    # 60 calls; refuses to run without native Kyrgyz prompts
python make_grading_sheet.py     # shuffles, strips labels, writes the key separately
# ... grade analysis/scores.csv in one sitting, then:
python analyze.py
```

All 60 raw outputs are committed in `outputs/`. You can re-grade this pilot without re-running it.


**Related work:** [kyrgyz-audio-annotation-sample](https://github.com/merimastarlit/kyrgyz-audio-annotation-sample) — annotated Kyrgyz speech with a documented borrowing/code-switch rule.
