The attempt is recorded and handed over, but it is mostly blocked: 26 of 30 claims are blocked and 4 are not reproduced. **Only 100 of the version's 226 files had been staged, although the task said all were there.** The 126 missing files are all monkey Y's; Dryad lists them, so this is a fault of the run, not of the dataset. The cause is probably Dryad's limit of 100 downloads an hour. I did not try to fetch them.

**Stage the remaining files and re-run the author step before verification.** The notebook groups neurons by what is staged, so it will then cover both monkeys. The conclusions and the record would still need rewriting.

## 1. Outcomes

| Claim | Outcome | Main numbers |
|---|---|---|
| `stms-responsive-neurons` | Not reproduced | 22 of monkey A's 35 recordings pass (16 to 22 over the readings); at least 31.5 needed |
| `fig2a-immediate-reduction-recovery` | Not reproduced, on an assumption | Drop and recovery are there, but the 60 min response is above pre (p = 0.042). Without baseline subtraction it is reproduced |
| `fig2b-delayed-reduction-hyperexcitability` | Not reproduced | The 40 min increase is not significant under any of six readings (p = 0.14 to 0.47) |
| `figs4-effect-similar-in-both-monkeys` | Not reproduced | Monkey A's largest reduction is 51.2% at 20 min; the paper gives 29% at 40 min. No reading is within tolerance |
| `fig3b-waveform-stable` | Blocked, `data_missing` | The raw signal was not deposited |
| The other 25 claims | Blocked, `other` | Monkey Y not staged; monkey A's partial results are given for all but `fig3a-growing-reduction-no-recovery` |

I decided `stms-responsive-neurons` and `figs4-effect-similar-in-both-monkeys` on monkey A alone. Their criteria need each monkey's value to match, so monkey Y's files cannot change them.

## 2. The dataset, assumptions and questions

**Main problems in the data (14 findings recorded):**
- **cTBS time:** no file records when cTBS was given. The gap around it is 1.2 to 52.3 min in monkey A.
- **Missing files:** the README names four files that are not in the version. One is the only post-cTBS file of a monkey A neuron.
- **File used twice:** `AbuStim_70C_10_04_18_17h18` is listed for two different neurons.
- **Not deposited:** the raw signal, and the analysis code the paper says is on Dryad.
- **Table 1 mismatch:** 7 to 15 of 33 monkey A neurons have a changed response at 60 min, where the paper prints 35 of 35. My reading of the method may be part of the cause.
- **Smaller issues:** pre-cTBS files last a median of 10.3 min, not 20. The README also gives the wrong condition code for stimulation.

**Assumption:** for Figure 2A, the response is net of baseline and aligned 12 ms after light onset. The Methods define the net response, and the README's code gives the 12 ms.

**Questions for the paper's authors:**
- Which window, alignment and baseline subtraction gave the z values printed for the example neurons?
- Is p = 0.08 at 60 min in Figure 2B a misprint? The printed z of -2.61 gives p = 0.009.

I had no questions for a reader.

## 3. Protocol points

1. **Incomplete staging has no block reason.** I used `other`, because `data_missing` would wrongly blame the dataset.
2. **Nothing says what to do when part of the data settles a claim.** I decided a claim only when no value of the missing data could change its outcome.
3. **`measured` needs one value per expected value.** I left it out where monkey Y's values were not obtained.
4. **An unstated threshold can decide a claim that is mostly there.** Figure 2A fails on a small overshoot at 60 min. I applied the criterion as written and said so in the notes.
5. **The claims file did not foresee the README's 12 ms realignment.** I adopted it as the paper's own code and ran light onset as the other reading.
6. **"Nearest z values" picked a neuron the README does not name for Figure 2B.** I used the README's neuron and showed the other as a variant; it fails too.
7. **A mismatch between the files and the paper has no finding kind of its own.** I used `other`, about the data.

## 4. Runtime

The notebook runs in about 21 s, and the final lock, check, run and handover all passed with 0 errors. Nothing failed apart from the staging. The work finished at 17:32 UTC, and the staging folder still held 100 files then.
