# Report: `su-2026-02` after the reader's answer

The reader's answer is applied to `lc-definition`, whose outcome stays **partially reproduced**. Re-running the entry also changed a claim the answer doesn't touch: `fig5g-switch-dorsal` goes from partially reproduced to **not reproduced**.

The entry passes its checks, all three notebooks ran in a clean environment, and the handover package is built. I did not verify my own work, and nothing is committed or pushed.

## The question: `lc-definition`
**Asked:** are the neuron counts per mouse, as the claims file said, or per hemisphere?

**Answer:** per hemisphere, inferred from the paper's own totals. The expected values and tolerances are unchanged.

| Value | Paper | Measured | Before | Now |
|---|---|---|---|---|
| LC volume (mm3) | 0.13 +- 0.013 | 0.1255 | matches | matches |
| Neurons in LC | 1,507 +- 55 | 1,506.9 per hemisphere (3,013.8 per mouse) | outside, read per mouse | **matches** |
| Neurons in sub-coeruleus | 367 +- 95 | 488.4 per hemisphere | outside | outside |

**Outcome: partially reproduced (earlier: partially reproduced).** It still rests on an assumption, because the paper gives no outline of sub-coeruleus. I kept the outline chosen before the answer. Two of the five other outlines shown would match all three values, and the notes say so.

## The other change: `fig5g-switch-dorsal`
**Outcome: not reproduced (earlier: partially reproduced).** The criterion needs p < 0.05 even for a partial result. This run gives p = 0.056, and 0.096 with the other definition of a switch; my first run gave 0.047.

- **Cause:** the refitted behaviour model decides which sessions count, and its sampling varies between machines even with fixed seeds. Session 785956 of 2025-05-23 sits on the side-bias cut (1.218 against 1.25). Other seeds and longer chains put it on either side.
- **Check:** leaving that session out gives back the first run's result. The notebook now shows the main numbers with each such borderline session that has recorded units switched in or out.
- **Knock-on:** part 1 now has 210 neurons, not 207, so I updated the numbers in most of its claims. No other outcome changed.
- **Two other fragile outcomes:**
  - `fig5c-ignore-ventral` (partial) loses significance if one borderline session is added (p = 0.062).
  - `fig6f-outcome-angles-nonuniform` (reproduced) would become partial if either of two is added.

A run on another machine could shift these numbers again, so the verifier should look at `fig5g` first.

**Totals for the 51 claims:** 34 reproduced, 13 partially reproduced (was 14), 3 not reproduced (was 2), 1 blocked.

## Running the entry
- **Failed run:** one full run failed when the EBI server refused a download. I made the downloads retry for longer and use fewer connections, and the next full run passed.
- **Tool mismatch:** `entry.py lock` still writes a `python` field into `entry.yaml` that the entry schema rejects. I removed the field again; the tool or the schema needs fixing.
