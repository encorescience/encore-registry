## Round 2 revision of memar-2026-01

**No outcome changed, and none is proposed.** The verifier agreed with all 20: 7 reproduced, 1 partially reproduced, 3 not reproduced and 9 EEG claims blocked. `entry.py all` passed on all three notebooks (32, 36 and 35 minutes), and `entry.py check` gives 0 errors.

**What I added**
- **Seed check for Local against Non-local (`fig5a-coverage-ieeg`, preprocessing b).** Local is below Non-local under all five seeds, by 0.0014 to 0.0031. The claim stays not reproduced, and the text now calls this nearly a tie.
- **Outputs the verifier found missing:**
  - Total signal size is 923 GB, not 845.
  - Behaviour labels last about 2 minutes, not "seconds to hours".
  - Apart from the mismatches already reported, all events in the two event tables agree within 1 ms.

**What I corrected**
- **Finding 1 (the `reaches` table)** is now `major` instead of `critical`, as the verifier rated it. It says the files do show the disagreement, and that the clock evidence is clear only for sub-06.
- **Assumptions:** `fig4a-mask-sweep-ieeg`, `lagged-ieeg-no-gain` and `surrogate-ieeg` are now marked `assumed`.
- **Preprocessing:** the summary, README and record now say that no single preprocessing reading gives the whole set of outcomes.
- **Stale figures:** these were replaced throughout, and sub-12's Table II SD is now 0.007. My round 1 responses are left as written, so they still quote the earlier run.
- **Speed:** cross-subject fits now run in parallel with a lower-memory correlation, and a worker crash at start-up is fixed.

**Things to know**
- **The run stamp no longer matches.** Last digits shift between executions (averages by up to 0.002, single cross-subject values by about 0.01). After the full run I corrected a few sentences in the notebooks and their executed copies, plus a docstring in `smr.py`. No code or outputs changed, but the next `entry.py run` will execute everything again.
- **The record still names `claude-opus-5-5` as the model.** This revision was made with `claude-opus-5-6`.

**What I did not do**
- **Movement plus rest trials:** not run, because the paper never defines a rest trial. The three not-reproduced outcomes and the partial one could differ under that reading.
- **Skipped for time, as disclosed in the record:** under preprocessing (b), the middle mask steps, the lagged model and end-matched surrogates; also the code's round-rule variant.
- **EEG claims:** still blocked as `not_runnable`, which the verifier accepted.
- **Question for a reader:** none added, since the verifier found no misreading that changes a test.
