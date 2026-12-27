The attempt on Peterson et al. 2020 is finished. Of 16 claims, 6 were reproduced, 1 partially reproduced, 4 not reproduced and 5 blocked. The entry passes its checks, runs from a clean environment, and the handover package is built. Nothing was committed, and I didn't verify my own work.

## 1. Outcomes

| Claim | Outcome | Key numbers |
|---|---|---|
| mcat-trial-counts | reproduced | 150 and 160 trials; 56.67% and 56.25% |
| emg-one-subject-excluded | blocked, metadata insufficient | kept subjects 0% contaminated; S13 at 36 to 56%, depending on unpublished cue times |
| fig7-filter-removes-50hz | reproduced, assumed | holds in 50 of 50 runs under reading (b), 28 of 50 under (a) |
| fig7-50hz-noise-2-to-4-times | reproduced, assumed | runs of at least 4 subjects in range |
| fig8-csp-variance-separation | reproduced narrowly, assumed | 6 of 10 subjects; 5 of 10 under the adopted reading |
| fig9-csp-accuracy | not reproduced, assumed, seed-sensitive | 75.59% against 73.15 ± 2.12, so higher than the paper |
| fig9-pfbcsp-accuracy | reproduced, assumed | 75.65% against 77.21 ± 1.82 |
| fig9-ptfbcsp-accuracy | not reproduced, assumed | 74.07% (72.84 to 80.34 over 32 readings) against 83.80 ± 3.08 |
| fig9-time-frequency-improves | not reproduced, assumed | PTFBCSP is 1.52 points below CSP; it is above CSP in 13 of 32 readings |
| fig9-subject9-below-mcat | not reproduced, seed-sensitive | 57.50 to 60.94%, threshold 56.25% |
| comparable-to-clinical-grade | blocked, data missing | no public copy of the clinical recordings found |
| noisy-signals-same-accuracy | reproduced, assumed | differences of -0.36, -0.07 and +0.14 points |
| fig10-maps-contralateral-motor | partially reproduced, assumed | PFBCSP up to 70 of 100 training sets (25 under the adopted reading), CSP at most 30 |
| fig11-kviq-no-correlation | blocked, data missing | KVIQ-10 scores not public |
| cost-10-to-20-percent | blocked, data missing | no prices given |
| unstable-communication | blocked, data missing | no log or count |

## 2. Dataset, assumptions and questions

**Problems in the dataset**
- **Missing data (major):** the KVIQ-10 scores, the EMG and the two excluded subjects are not in it.
- **Undocumented 31.25 Hz line (minor):** it is in every run of sub-09 and sub-10, and in sub-03 run 0. It lies inside the analysed band, but removing it moves average accuracies by at most 0.51 points.
- **Short run (minor):** the 30-trial run is run 3 of sub-02, not RUN4 as the paper says.
- **Metadata (minor):** there are no `events.tsv` files or EDF units, the acquisition filter is listed as "n/a", and the header dates are all 3 November 2021.

**Problems outside the dataset**
- The epochs the authors released elsewhere as "filtered 1 to 40 Hz" are the unfiltered signal.
- The paper and its linked repository count the excluded subjects differently.

**Assumptions:** the adopted reading cuts each window and then filters it forward and backward. It uses variance features, the example settings from the first author's GSDA code, and stratified folds. The other readings were run too.

**Questions for the paper's authors**
- Were the CSP filters learned inside the training folds? Learning them on all trials gives PTFBCSP 91.6 to 97.0%, so this matters a lot.
- Were features variances or logarithms, what was the filtering order, which GSDA penalties were used, and how were folds formed?
- How were the 50 Hz ratio, the Figure 8 example, the "most significant feature" of Figure 10 and the clean-against-noisy comparison defined?

**Questions to a reader:** none.

## 3. Where the protocol was unclear

1. **Reproduced under a non-adopted reading.** Some criteria accept any one reading, while step 1.6 adopts a single one. I followed the criterion and noted where the adopted reading disagrees (Figures 8 and 10).
2. **Seed sensitivity over many readings.** The protocol does not say how it applies. I applied the whole criterion under each seed.
3. **Blocked `elsewhere` claim with a partial analysis.** I blocked the EMG claim as `metadata_insufficient` and kept its results in the notebook.
4. **Claims recordings cannot test (cost, communication).** No blocking reason fits well. I used `data_missing`.
5. **Outside data used only as a check.** The rules cover outside data for claims only. I listed the authors' released epochs under `inputs` and based no outcome on them.
6. **Seeds for data checks.** None is defined. I used the same formula with the name `sanity`.
7. **`assumed` on a not-reproduced outcome.** Its use is unclear when every reading fails. I set it where the recorded value comes from the adopted reading.
8. **Wording edits force a full re-run.** Changing only markdown invalidates the previous run, which cost 13 minutes here.

## 4. Runtime and failures

- **Runtime:** the final notebook takes 13 minutes, over the ten-minute aim but under the limit. Most of that is PTFBCSP under 32 readings and five seeds. The session ran from 09:33 to 11:06 UTC.
- **First full run:** it took 27 minutes because of linear-algebra thread oversubscription, now fixed.
- **Second full run:** it failed on a string error in one cell, also fixed. The last two runs gave identical numbers.
- **Not obtained:** the paper's reference 26, which describes the PTFBCSP settings. The repository page returned no readable copy.
