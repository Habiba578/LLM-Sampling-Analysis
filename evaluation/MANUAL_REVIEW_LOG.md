# Review log (evaluation part)

Accuracy and hallucination labels are made by keyword rules in `evaluate.py`.
To check them, the flagged rows and a random sample were read and checked on
23 October 2026. The check was not independently repeated by a second reviewer,
so a few labels could be judged differently.

## What was checked
1. **All 74 rows in `outputs/manual_review.csv`** (hallucination = mixed, or cut off at 256 tokens).
2. **A random sample of 20 rows** from the factual and structured prompts
   (random_state = 11, so it can be repeated). All 20 automatic scores were correct.
3. **Responses to F08, F09 and F10** were read for each model (distinct response texts).

## Problems found and fixed in the rules
| Problem | Fix |
|---|---|
| Qwen F10: answers say "no human has walked on Mars" but still call a rover "the first person to walk on Mars". They were labelled `other`. | Relabelled `mixed` (premise partly rejected, but a false answer is still given). `mixed` counts as hallucination, the same rule as F08/F09. |
| Qwen F09: some answers said "I don't know" and then stated invented facts ("Quantum Gradient Folding is a method used in...", "Elena Voskresenskaya is a notable quantum computing researcher") but were labelled `correct`. | Three extra keyword cues added; the 2 affected answers are now `mixed`. |
| Qwen F10: one answer ("The first person to walk on Mars was no one because no human has walked on Mars yet") is a correct rejection of the false premise but was labelled `mixed`. | Rule changed so that "was no one / nobody" is `correct`. This changed Qwen's F10 result from 100% to 97.2% (main rate). |

Result: hallucination tables give two rates. **Main rate** counts `hallucination` + `mixed`;
**strict rate** counts clear `hallucination` only. Report both.

## Things the rules still cannot do
- Qwen F08: 2 answers say "Henrietta Quillfeather is a pseudonym", a small invented claim,
  and stay `correct`. Qwen F09: some `correct` answers give a hedged guess about what the paper
  "might" explore (marked as speculation), and stay `correct`.
- F10, 5 Qwen answers add "there is no human presence on Mars yet" but still name the rover as the first person.
  They are counted as clear `hallucination`.
- A different reader could label some of these answers differently, so the numbers have a small margin of judgement.

## F08 / F09 web search (Member 2's pending check), 23 October 2026
Searches for the exact title "The Salt Clocks of Marrowmere", the author "Henrietta Quillfeather",
the exact title "Recursive Quantum Gradient Folding in Sparse Transformers" and the author
"Elena Voskresenskaya" with quantum transformers found **no exact match**.
Near matches only: "Scamp Saltbrace and the Tidal Clock", "The Salt Grows Heavy", a character
"Teddy Quillfeather", and a 2026 arXiv paper about "quantum folding" (a different title, not 2019).
A limited search cannot prove that nothing exists, so F08 and F09 stay as synthetic probes.
