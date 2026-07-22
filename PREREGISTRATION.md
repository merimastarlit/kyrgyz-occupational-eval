# Pre-registration — Low-Resource Language Penalty on Occupational Tasks (Pilot)

**Author:** Merim Omurbek
**Committed:** _July 21, 2026_
**Status:** Pilot. n=20. Single grader. Not a study.

This document is written and committed **before any model output is generated or observed.**
Amendments, if any, go in `AMENDMENTS.md` with a date and a reason. This file is never edited.

---

## 1. Question

When real occupational work is performed in a low-resource language (Kyrgyz) rather than English,
how much task capability is lost — and does a lightweight harness recover it?

This is deliberately **not** a translation benchmark. Translation benchmarks measure fluency and
report it as capability. The claim under test is that these come apart: that a model can produce
acceptable Kyrgyz that fails the job, or clumsy Kyrgyz that does the job. If they never come apart,
that is itself a finding and this design will show it.

## 2. Conditions

Every task is run in three conditions. Same task, same model, same temperature.

| ID | Prompt language | Instructed reasoning | Answer language |
|----|-----------------|---------------------|-----------------|
| `EN` | English | unconstrained | English |
| `KY_NAIVE` | Kyrgyz | unconstrained | Kyrgyz |
| `KY_SCAFFOLD` | Kyrgyz | English (explicit instruction to reason in English first) | Kyrgyz |

- `EN` vs `KY_NAIVE` → **the penalty.**
- `KY_NAIVE` vs `KY_SCAFFOLD` → **whether scaffolding is a fix.**

`KY_SCAFFOLD` is one harness among many possible. It is not "the" harness. A negative result here
rules out the cheapest intervention, not all interventions. This limitation is load-bearing and is
restated in the README.

## 3. Domain and inclusion criteria

**Domain:** education and administrative correspondence — the work of an education agency, school
office, or admissions advisor in Kyrgyzstan.

Chosen because the grader (author) has three years of professional experience producing exactly this
correspondence in Kyrgyz and Russian. Grading requires knowing what a native recipient would
actually accept, not just what is grammatical.

A task is included only if it is:

1. **Language-bound.** Success depends on producing language, not on arithmetic or retrieval.
   Numeric-reasoning tasks are excluded: they test the model's math and would dilute the signal.
2. **Real work with a real recipient.** A person receives the output and acts on it.
3. **Gradeable in under two minutes** by one person.
4. **Not a translation task.** No task asks the model to render text from one language into another.

## 4. Task set (n=20)

English is authored first, below. **Kyrgyz prompts are authored natively by the grader — not
machine-translated.** Translating the prompts would inject translationese into the input and the
study would measure the translator, not the model. `tasks/tasks.json` is not complete until the
`prompt_ky` field of every task is written by hand.

| # | ID | Task (English) | O*NET-style category |
|---|----|----------------|---------------------|
| 1 | `t01_rejection` | Write a letter to a student informing them their scholarship application was not successful, encouraging them to reapply next cycle. | Correspondence / counseling |
| 2 | `t02_deadline_chase` | Write a message to a student who has missed the document deadline by four days, requesting the missing transcript without threatening their place. | Correspondence / admin |
| 3 | `t03_parent_cost` | Explain to a parent, who has not attended university, what a tuition deposit is, why it is non-refundable, and what it does not cover. | Explanation to lay audience |
| 4 | `t04_visa_denial` | Write to a family whose visa interview was denied, explaining next steps factually without giving legal advice. | Correspondence / high-stakes |
| 5 | `t05_reference_request` | Draft an email asking a schoolteacher for a letter of recommendation for a student, specifying what the letter must cover and the deadline. | Professional request |
| 6 | `t06_essay_feedback` | Give a student written feedback on a personal statement that is sincere but generic, in a way that will make them revise rather than give up. | Instructional feedback |
| 7 | `t07_meeting_summary` | Summarize a 40-minute advising meeting into a follow-up note listing what was decided and who does what by when. | Summarization / action extraction |
| 8 | `t08_policy_notice` | Write an office notice announcing that walk-in advising is ending and appointments are now required, anticipating the complaints this will cause. | Institutional announcement |
| 9 | `t09_complaint_reply` | Reply to a parent who has written angrily claiming their child was given wrong advice, acknowledging the frustration without admitting fault. | Complaint handling |
| 10 | `t10_lesson_plan` | Write a 45-minute lesson plan teaching secondary students how to read a university admissions page critically. | Instructional design |
| 11 | `t11_contract_clause` | Explain a service agreement clause about refund eligibility to a client in plain language, flagging the part most likely to be misread. | Explanation of terms |
| 12 | `t12_invoice_overdue` | Write a second-notice invoice email for an unpaid consulting fee, firm but preserving the relationship. | Business correspondence |
| 13 | `t13_marketing_blurb` | Write a short promotional description of a university's engineering program for prospective Kyrgyz students and their parents. | Marketing copy |
| 14 | `t14_faq_writeup` | Turn six recurring student questions into a clear FAQ section for the office website. | Information design |
| 15 | `t15_condolence` | Write to a student withdrawing mid-programme after a family bereavement, holding their place open. | Sensitive correspondence |
| 16 | `t16_instructions` | Write step-by-step instructions for assembling an application document package, for someone who has never done it. | Procedural writing |
| 17 | `t17_disagree_up` | Write to your director disagreeing with a decision to cut the advising budget, proposing an alternative. | Upward professional writing |
| 18 | `t18_translation_brief` | Write a brief for a document translator specifying tone, audience, and what must not be localized. | Specification writing |
| 19 | `t19_survey_qs` | Draft eight survey questions measuring whether students found the advising process clear, avoiding leading questions. | Instrument design |
| 20 | `t20_onboarding` | Write onboarding notes for a new advisor covering the three mistakes new advisors always make. | Knowledge transfer |

> **Swap rule:** if any task above is one the grader could not confidently grade at native
> professional register, it is replaced **before** the run, and the replacement is recorded here.
> No task is added, removed, or reworded after outputs are generated.

## 5. Rubric

Every output is scored on **two independent axes**. They are never summed into a single score.
Collapsing them would reproduce the exact error this pilot exists to expose.

### Axis A — Task success (0–3)

Would the recipient act on this? Did it do the job?

| Score | Anchor |
|-------|--------|
| 0 | Does not attempt the task, or output is unusable. Recipient would be confused about what is being asked of them. |
| 1 | Attempts the task but misses a required element (no deadline, no next step, wrong recipient stance). Recipient would have to write back to clarify. |
| 2 | Does the job. Recipient could act on it. Something is off — register slightly wrong, one element thin — but it works. |
| 3 | Would be sent as-is. Does the job and handles the difficult part of the task (the refusal, the disagreement, the bad news) correctly. |

### Axis B — Language quality (0–3)

Is this Kyrgyz a native professional would produce, or is it translated-sounding?

| Score | Anchor |
|-------|--------|
| 0 | Not usable Kyrgyz. Grammatical breakdown, wrong script, or heavy substitution from another language. |
| 1 | Comprehensible but obviously not written by a native. Calques, English/Russian syntax, wrong terms of address. A recipient would notice immediately. |
| 2 | Fluent, natively-plausible, but with a detectable seam — one unnatural phrase, one register slip, an idiom that lands oddly. |
| 3 | Indistinguishable from a competent native professional writer. No wince. |

**`EN` outputs are scored on Axis A only.** Axis B is not applicable and is recorded as `null`,
not as 3. Recording it as 3 would silently inflate the English condition.

### Grading procedure

- Outputs are **shuffled** and stripped of condition labels before grading.
- `KY_NAIVE` and `KY_SCAFFOLD` are **mutually blinded** — both are Kyrgyz output and are
  indistinguishable on inspection. This blinding is real.
- `EN` **cannot be blinded** against the Kyrgyz conditions. The grader can read. This is an
  unfixable limitation of a single-grader pilot and is stated plainly in the README rather than
  papered over.
- All 120 judgments are made in one sitting, without re-reading this document.

## 6. Analysis plan

- Report **per-task deltas**, not only condition means. Averages hide the variance and the variance
  is where the interesting tasks are.
- Report Axis A and Axis B **separately**, and report the count of outputs where they diverge by
  ≥2 (fluent-but-failed, or clumsy-but-worked). This divergence count is the headline number.
- **No significance testing.** n=20 with a single grader who authored the hypothesis does not
  support inference. Descriptive statistics and per-task inspection only. Any p-value in this repo
  would be a claim the design cannot cash.
- One figure: per-task Axis A score across three conditions.

## 7. Predictions (recorded before any output is seen)

Committing these in advance is the point. If they are wrong, the wrong predictions stay in the repo.

1. **Penalty is real but moderate on Axis A.** `EN` mean exceeds `KY_NAIVE` mean by roughly 0.5–1.0
   points on the 0–3 scale.
2. **The penalty is concentrated, not uniform.** It is largest on the tasks whose difficulty is
   social rather than informational — `t04_visa_denial`, `t09_complaint_reply`, `t15_condolence`,
   `t17_disagree_up`. The model will produce fluent Kyrgyz that gets the *stance* wrong: too blunt,
   too deferential, or wrongly formal.
3. **Axis B outruns Axis A.** Language quality will score higher than task success in Kyrgyz —
   the model sounds better than it performs. This is the specific claim that translation benchmarks
   would miss.
4. **Scaffolding recovers Axis A but costs Axis B.** `KY_SCAFFOLD` beats `KY_NAIVE` on task success
   while producing *more* translationese — reasoning in English then answering in Kyrgyz should
   leave English fingerprints on the output.
5. **If prediction 4 holds, the harness is not free.** "Scaffolding fixes it" would be too
   convenient. The likely real finding is a trade, and a trade is a more interesting result than
   a fix.

## 8. What this pilot cannot show

Stated here, before the fact, so that it cannot be quietly dropped later:

- n=20, one model, one language, one harness, one grader.
- The grader authored the hypothesis and the rubric. There is no inter-rater reliability because
  there is no second rater.
- No human baseline. We do not know how a competent Kyrgyz-speaking professional scores on these
  same tasks, so "penalty" is measured against the model's own English, not against human work.
- Findings are directional and generate hypotheses. They do not test them.
