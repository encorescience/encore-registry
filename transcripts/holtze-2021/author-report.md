The attempt on `holtze-2021` is finished: of the 25 claims, 24 are reproduced (2 of them on a stated assumption) and 1 is blocked. The entry's checks give 0 errors, the clean run passed, and the handover package is built. Nothing is committed, and I did not verify my own work.

## 1. Outcomes

| Claim | Outcome | Here | Paper |
|---|---|---|---|
| `content-questionnaire` | **Blocked**, `data_missing` | not in the dataset | 88.66% |
| `name-noticed-by-all-but-one` | Reproduced | 20 of 21 | 20 of 21 |
| `fig3a-name-p3` | Reproduced | Z = 3.68 | 3.79 |
| `fig3a-no-p3-to-control` | Reproduced | same test; control 0.22 uV | no test of its own |
| `fig3a-p3-latency-topography` | Reproduced | 760 ms, posterior | 760 ms, posterior |
| `fig3b-detected-names-p3-amplitude` | Reproduced, near the tolerance edge | rho = 0.404, p = 0.035 | 0.37, p = 0.0516 |
| `fig4-attended-above-control` | Reproduced | Z = 4.00 | 4 |
| `fig4-ignored-above-control` | Reproduced | Z = 3.96 | 3.96 |
| `fig4-attended-above-ignored` | Reproduced | Z = 1.91 | 1.88 |
| `fig4-attended-peak` | Reproduced | 158 ms | 156 ms |
| `fig4-ignored-peak` | Reproduced, **assumed** | 50 ms | 50 ms |
| `fig4-control-no-profile` | Reproduced | both readings hold | by eye |
| `fig5-ignored-increase` | Reproduced | Z = 3.67 | 3.67 |
| `fig5-attended-increase` | Reproduced | Z = 2.73 | 2.69 |
| `fig5-increase-not-different` | Reproduced | p = 0.12 | 0.114 |
| `fig5b-most-participants-increase` | Reproduced | 14 and 19 of 21 | "most" |
| `fig6-p3-attended-change` | Reproduced | r = 0.465 | 0.48 |
| `fig6-p3-ignored-change` | Reproduced | r = 0.538 | 0.54 |
| `fig6-changes-correlation` | Reproduced | r = 0.416 | 0.41 |
| `fig7a-fewer-names-detected` | Reproduced | 40% and 30%, Z = 2.58 | same |
| `fig7b-p3-amplitude-condition` | Reproduced | Z = 3.34 | 3.27 |
| `fig7c-p3-latency-condition` | Reproduced | Z = -2.68 | -2.62 |
| `figs2-attended-change-no-condition-effect` | Reproduced | p = 0.36 | 0.36 |
| `figs2-ignored-change-no-condition-effect` | Reproduced | p = 0.77 | 0.77 |
| `figs2-increase-in-both-conditions` | Reproduced, **assumed** | all four medians above zero | no test reported |

In `fig3b`, the paper's "non-significant" holds only under the code's epoch rejection rule (p = 0.054), not under the rule in the Methods (p = 0.035).

## 2. Findings, assumptions and questions

**Dataset**
- **Major:** the content questionnaire answers are missing.
- **Major:** the 14 stimulus files have no description.
- **Major:** the deposited envelopes were not low-passed at 15 Hz as the paper says. They match the order-4 filter in the paper's code (r = 0.97 and 0.95) and not a true 15 Hz filter (r = 0.15 and 0.14).
- **Minor:** the dataset does not say that the 102 ms delay is already corrected. The data show that it is.
- **Minor:** two descriptions are wrong, the names "in each block" in the README and the meaning of `incl`.
- **Minor:** some words are less than the stated 30 s apart.

**Paper**
- The Methods reject an epoch with more than two bad channels, the code with two or more. The paper's printed counts (16 rejected, 15 interpolated) are exactly the code's.
- The code's Figure 3B plots one condition's name reports, where the Methods use the average of both.

**Assumptions, each with a question for the authors**
- **`fig4-ignored-peak`:** the two EOG electrodes are left out when the channels are grouped. Counting them can make this claim partially reproduced. Which channels are "fronto-central"?
- **`figs2-increase-in-both-conditions`:** "increase" is read as a median change above zero. The attended envelope in the lower condition is not significant (p = 0.16). What did the separate tests per condition give?

I asked a reader no questions.

## 3. Points about the protocol

1. **Version to pin.** The protocol says to pin the version the paper cites (1.1.0), but the prompt names 1.1.3. I used 1.1.3 and showed by checksum that every file analysed is the same in both.
2. **Reading an older version.** The protocol does not say whether one may be read for a check. I read one audio file from 1.1.0 and listed it under `inputs`.
3. **Claims header against the files.** The header repeats the paper's 15 Hz description of the envelopes, which the files contradict. The protocol has no route for this, since it is not a misreading of the paper. I used the deposited files and recorded a finding.
4. **Open details inside the claims file's own measures.** Step 1.6 covers details the paper leaves open, not ones the criterion leaves open, such as how to split the channels. I treated them the same way.
5. **Findings about the paper.** It is not said whether these should name a notebook cell. I named one for each.
6. **Whole recordings.** The archive guide says not to download whole files, but filtering needs the full recording. I read them into memory only.

## 4. Runtime and failures

- The clean run takes about 2 minutes, streaming 6.7 GB at about 1.2 GB of memory per process with four processes. All work ended by 11:46 UTC.
- The first full run failed because OpenNeuro returns a 500 error for the 1.1.0 README. That check now reads 1.1.3 only, retries now wait between attempts, and the second run passed.
