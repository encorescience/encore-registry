There was one open question in `questions/su-2026.yaml`. It is now answered, and the claims file changed.

**`lc-definition`: are the neuron counts per mouse or per hemisphere? Claims file changed.**
- **What was wrong:** the paper prints 1,507 ± 55 and 367 ± 95 without a unit. "Per mouse" was the claims file's own addition.
- **Answer:** 1,507 reads as per hemisphere. The paper's "34,998 cells, 8 mice" gives about 2,187 cells per hemisphere and 4,375 per mouse. 1,507 is 69% of the first, matching the paper's "approximately two-thirds", but only 34% of the second.
- **Supporting evidence:** the Methods reflect all points into one hemisphere, and the paper's mesh code plots counts by brain and hemisphere.
- **What changed:**
  - The statement now gives the counts without a unit, as the paper does, and adds "about two-thirds".
  - The two expected quantities say per hemisphere.
  - The criterion says the unit is inferred, and how.
  - Values, tolerances, source and quote are unchanged.
- **Still an assumption:** the sub-coeruleus count (367) is taken to have the same unit because the two are reported together. Nothing in the paper settles it separately.

I did not use the counts from the deposited nuclei that the question quotes; the answer rests on the paper and its code.

**Quote check:** `tools/claims_check.py` found no problem with any quote. It exits with 6 "value not found" notices, all in other claims (`ed9h`, `figs17i`, `ed15c`). These are the same six the file's earlier check confirmed by reading as correct.

Nothing was committed or pushed.
