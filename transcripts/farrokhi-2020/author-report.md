The Farrokhi & Erfanian (2020) attempt is finished: of 36 claims, 18 are reproduced, 15 partially reproduced, 2 not reproduced and 1 blocked. The entry passes its checks, runs from a clean environment, and is handed over for verification. Nothing is committed, and I have not verified my own work.

## 1. Outcomes

"A" marks an outcome that rests on an assumption, meaning the possible readings of the paper disagree.

| Claim | Outcome | A | Key result |
|---|---|---|---|
| fig4-informative-sites-low-bands | Reproduced | A | 10 of 10 regions; gamma1 only just (1.04, 1.05) |
| fig4-high-bands-widespread | Reproduced | | coverage 0.98 / 0.89 against 0.61 / 0.45 |
| fig4-ipsi-contra-maps-differ | Partial | A | gamma1 differs, theta-alpha does not |
| fig5-lda-patterns-differ | Reproduced | A | 7 of 7 bands |
| fig5-idle-weights-opposite-sign | Reproduced | | 7 of 7 bands |
| fig6-lda-separates-states | Reproduced | | 6 of 6 sessions |
| fig7-erd-theta-alpha-beta | Reproduced | | falls of 0.79 to 1.00 SD |
| fig7-weak-ers-delta | Partial | | contralateral only |
| fig7-ers-gamma-after-movement | Not reproduced | | 0 of 8 significant rises |
| fig8-contra-better-high-bands | Reproduced | A | all 4 bands, but confounded by mains noise |
| fig8-ipsi-better-low-bands | Partial | A | theta-alpha only |
| fig8-ipsi-best-bands | Partial | A | beta yes, gamma2 no |
| fig8-contra-best-bands | Partial | A | gamma3 yes, gamma2 no |
| fig9a-ipsi-example | Partial | | 14 of 18 values |
| fig9b-contra-example | Not reproduced | A | 3 of 15 values; PLSR much better than printed |
| fig10-contra-reach-example | Blocked (metadata insufficient) | | the reach cannot be identified |
| fig11ab-r-all-above-diagonal | Partial | A | 118 of 120 points |
| fig11ab-nrms-below-diagonal | Partial | A | contralateral 29 and 27 of 30 |
| fig12-ipsi-performance | Reproduced | | r 0.74 / 0.61 / 0.62 |
| fig12-ipsi-improvement | Partial | A | +0.129, +0.116; both significant |
| fig12-contra-performance | Partial | A | PLSR 0.72 against the paper's 0.62 |
| fig12-contra-improvement | Partial | | +0.067, +0.046 (paper 0.05, 0.16) |
| fig12-unilateral-nrms | Reproduced | | 0.133, 0.133 |
| fig12-unilateral-nrms-improvement | Reproduced | A | 4 of 4 comparisons |
| ipsi-contra-no-difference | Reproduced | A | p = 0.41, 0.15 |
| fig13-bilateral-example | Partial | A | 7 of 12 values, with the file's hand names exchanged |
| fig11c-bilateral-better-than-others | Reproduced | A | all comparisons p ≤ 1e-4 |
| fig14-right-hand-performance | Reproduced | A | 6 of 6 values |
| fig14-left-hand-performance | Reproduced | A | 6 of 6 values |
| fig14-average-performance | Reproduced | A | r 0.63, 0.61 |
| fig14-right-hand-improvement | Partial | A | significant, but gains too small |
| fig14-left-hand-improvement | Partial | | significant, but gains too small |
| left-right-hand-no-difference | Reproduced | A | p = 0.53, 0.97 |
| fig15-right-hand-lda-pls-better | Reproduced | A | two values at the edge of tolerance |
| fig15-left-hand-lda-pls-better | Partial | A | one gain just outside tolerance |
| fig15-lda-pca-no-difference | Reproduced | | all p ≥ 0.21 |

## 2. Dataset, assumptions and questions

**Dataset problems**
- **Hands (major):** the session matching Figure 13 (2018-07-12_(S1)) names the hands the other way round from the figure. Two more sessions show the same reversed Y signs. The files alone do not show whether the file or the figure is wrong.
- **Y axis (major):** its sign varies between sessions. In one ipsilateral session it is the opposite of Figure 7(a).
- **Mains noise (minor):** 50 Hz interference was not removed. It is about 30 times stronger in ipsilateral than contralateral sessions, so the high-band comparison in Figure 8 cannot be put down to the hand used.
- **Other minor problems:**
  - Recordings are longer than described.
  - Some ipsilateral channels are clipped.
  - Motion sampling is irregular.
  - There is no electrode map, channel order or ECoG unit.

**Assumptions**
- Movement is a wrist height more than 0.5 SD above its median.
- The 1 s window ends at the sample, and cross-validation folds are contiguous blocks.
- The state models have no constant term.
- The Kalman state is position, velocity and acceleration.
- Each session and direction counts as one value in the tests.
- Mutual information uses a 16-bin histogram.
- Testing data are minutes 10 to 15 (8 to 12 for bilateral sessions).
- Band power is the mean over the whole band.

**Questions for the paper's authors**
- How was movement labelled?
- What were the window position, folds, constant term, testing minutes and frequency grid, and was mains noise removed?
- What was the Kalman state?
- Which test and unit lie behind each p-value?
- Which mutual information estimator was used?
- Which session and reach does Figure 10 show, and what is Figure 7's baseline?

**Questions to a reader:** none.

## 3. Protocol points

1. **Which reading decides:** it does not say which reading counts as the base when they disagree. I used the first one the claims file lists.
2. **Seeds:** it does not cover a random method that is only an alternative reading. I ran all five seeds and marked nothing seed-sensitive.
3. **Recordings longer than described:** there is no rule for the testing stretch. I used the nominal minutes and ran two alternatives.
4. **Hand labels that contradict the paper:** there is no guidance. I kept the file's names and showed the exchanged version as a variant. For Figure 13 I matched hands by trajectory.
5. **Severity:** wrong labels count as critical, but unsettled cases are capped at major. I rated the hands finding major, so no verifier is required to review it.
6. **Finding cells that load only what they need:** this is impractical with a single 5.5 GB archive. They use the data already loaded.
7. **Blocked reason for an unidentified example:** either `metadata_insufficient` or `methods_underspecified` could apply. I chose the first.
8. **Numerical choices:** the protocol treats these as harmless standard choices, but one was not (see section 4). A convergence check would be a useful addition.

## 4. Runtime and failures

- The notebook takes about 13 minutes, and the whole run took about 2 h 20 min.
- **Numerical flaw, fixed:** my first full version averaged the spectrum on 40 frequencies per band, which misjudged the mains peak. I replaced it with an exact band mean, checked against 20,000 frequencies. An intermediate 160-point version was also not accurate enough.
- **Effect on outcomes:** I chose the exact method before seeing its results, but had already seen the 40- and 160-point ones. Compared with 40 points, two claims moved from partial to reproduced (`fig8-contra-better-high-bands`, `fig15-right-hand-lda-pls-better`) and one from reproduced to partial (`fig15-left-hand-lda-pls-better`). The 40-point version is still shown as a reading.
- No claim was dropped for time, and no spectral fits failed.

The analysis is in `entries/farrokhi-2020/`, the record is `attempts/farrokhi-2020-01.yaml`, and the verifier's package is in `executed/farrokhi-2020/handover/`.
