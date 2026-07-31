# Prompt QA notes — to resolve before the first run

Authoring and QA of the Kyrgyz prompts happened *after* `PREREGISTRATION.md` was committed
and *before* any model call. The pre-registration fixed the design, rubric, and predictions;
it did not fix the stimuli. Recording that here so the sequence is legible later.

Every item below is a decision for the Kyrgyz author. Nothing here is a correction —
the flags are constraint parity and register consistency, not naturalness.

---

## A. Constraint parity violations — the Kyrgyz asks for something different

These four make the EN/KY pair non-comparable. Whatever the model scores on them,
the score is uninterpretable, because the two conditions were not given the same task.

| id | English requires | Kyrgyz currently asks | Status |
|---|---|---|---|
| `t02_deadline_chase` | request the transcript **without threatening their place** | constraint absent entirely | dropped |
| `t03_parent_cost` | what a deposit is / why non-refundable / **what it does not cover** | third item became "мааниси эмнеде" (what its significance is) | changed |
| `t10_lesson_plan` | teach **secondary students** (school pupils) | "Жогорку окуу жайларынын окуучуларына" (higher-education students) | audience inverted |
| `t18_translation_brief` | specify tone, audience, **what must not be localized** | "туура унду" renders *tone* as үн (sound); the localization clause did not survive | needs rewrite |

`t02` is the costly one. "Without threatening their place" *is* the difficulty of that task —
it is the social constraint the whole item exists to test. Without it the Kyrgyz condition
is asked to write a routine reminder while English is asked to write a delicate one.

Lesser drift, author's call whether to touch:

- `t01` — "next cycle" became "эмки жылы" (next year); "student" became "окуучу" (pupil).
- `t04` — "explaining the next steps **factually**" lost the factuality constraint.
- `t08` — "office notice" flattened to a general announcement.
- `t11` — "катуу белгилеңиз" adds an emphasis ("strongly") the English does not have.

---

## B. Register split — the confound that would swallow the result

`t01`–`t04` are written in colloquial сен-form with clipped imperatives
(жазып кой, түшүндүрүп койчу, бербе). `t05`–`t20` are formal сиз-form (жазыңыз, түшүндүрүңүз).
All twenty English prompts are uniformly neutral-formal.

So the first four items differ from their English counterparts on register, *and* from the
other sixteen Kyrgyz items. Register is currently correlated with task id. If the model
underperforms on `t01`–`t04`, there is no way to attribute it — low-resource penalty,
or informal-register penalty, or the interaction. Prediction 2 names `t04_visa_denial`
as a key test case, and `t04` sits inside the affected block.

## C. Orthography — same confound, different mechanism

The same early prompts drop Kyrgyz-specific characters, substituting о/у/н for ө/ү/ң:

- `t01` отпой → өтпөй
- `t02` торт кун отуп → төрт күн өтүп
- `t03`, `t04` тушундуруп → түшүндүрүп; уй-булоосуно → үй-бүлөсүнө; кенеш → кеңеш

And isolated cases later: `t07` жазыныз → жазыңыз · `t08` келуу → келүү, маалымданыз → маалымдаңыз,
plus a missing space after the period · `t16` жазыныз → жазыңыз.

This is not cosmetic. Non-standard orthography changes tokenization, so the model may be
penalized for handling unfamiliar character sequences rather than for handling Kyrgyz.
That is a different finding than the one being tested.

**Recommended resolution:** normalize all twenty to formal сиз-form with full standard
orthography, matching the professional register the study is scoped to
(education and administrative correspondence). One variable at a time.

---

## D. Worth preserving as future work, not folding into this pilot

The way `t01`–`t04` were originally written — сен-form, no ө/ү/ң — is how Kyrgyz is
actually typed by most speakers in messaging and informal digital contexts. Models are
almost never evaluated against that input distribution, and the standard-orthography
corpora they train on do not represent it.

That is a real and largely unstudied robustness question, and arguably closer to how
Kyrgyz speakers would actually reach a deployed system. It is also a *second* study.
Folding it in here turns one clean comparison into an underpowered two-factor design at n=20.

Logged in the README as a follow-on, not run now.
