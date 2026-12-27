I did steps 1 to 5 of the Author section and ran the handover (step 6). The entry is `entries/vitale-2021/` and the record is `attempts/vitale-2021-01.yaml`. `entry.py check` gives 0 errors, `all` passed in a clean environment (741 s), and the handover package is in `executed/vitale-2021/handover/`. The claims file is unchanged and nothing is committed.

**1. Outcomes (29 claims)**

| Claim | Outcome |
|---|---|
| fig2e-tau-4m | reproduced (under the direct-fit reading; the eFEL reading gives only the partial case) |
| fig2e-tau-10m-faster | partially reproduced |
| fig2e-tau-falls-with-hyperpolarization | reproduced (4 of the 6 groups) |
| fig3a-sag-present | reproduced (4 groups) |
| fig3a-sag-1m-4m-unchanged | not reproduced (AD-4m sag is smaller at 3 of 4 currents) |
| fig3a-sag-10m-smaller | partially reproduced |
| table2-ih-model-10m | not reproduced (ModelDB 266848 used as an input) |
| fig4a-apwidth-4m-narrower | reproduced |
| fig4a-apwidth-10m-narrower | partially reproduced, rests on an assumption (one p = 0.049) |
| discussion-apwidth-narrowing-size | reproduced, rests on an assumption |
| fig4c-dvdt-unchanged | reproduced (4 and 10 months) |
| fig5b-spikecount-4m-normal | reproduced |
| fig5b-spikecount-10m-higher | not reproduced |
| fig6b-instfreq-4m-normal | reproduced |
| fig6b-instfreq-10m-lower | not reproduced (AD-10m fires faster) |
| tables3-first-isi-10m-higher | reproduced |
| supp-other-features-mostly-unchanged | reproduced (4 of 112 comparisons significant) |
| table3-classify-genotype-by-age | partially reproduced |
| fig1a, fig1b, fig2a, fig2b, the four 1-month claims, table2-ih-model-1m-4m, classify-pooled, classify-age (11 claims) | blocked, `data_missing` |

**2. The dataset, assumptions and questions**

- **What is missing:** there are 73 ABF files at 3-4 and 9-10 months only. The 1-month recordings, the resting potentials, the holding currents (0 in every file header) and the biochemistry are not there.
- **Counts:** the dataset has 6 more neurons than the paper (13/17/21/22 against 12/15/19/21) and nothing says which were left out, so all are used. There are no duplicate recordings.
- **The -15 mV shift:** the six traces deposited with the paper's model in ModelDB 266848 are two neurons of this dataset (200303001_S95 and 200120010_S87) shifted by exactly -15.000 mV. The paper's Table S2 voltages are also 15 mV below the files. The paper does not state this shift.
- **Main assumption:** the -10 mV spike threshold applies to the shifted traces. Every threshold-dependent claim also shows the unshifted reading. Only the two 10-month AP-width claims change with it, and they are marked `assumed`.
- **Other assumption:** the file-name suffix (S22 to S96) is read as the mouse. The suffixes give the paper's mouse counts.
- **Inconsistency in the paper:** at 10 months, Table S4 gives AD neurons a lower instantaneous frequency than WT, while Table S3 gives them a higher first-ISI frequency at the same current. The files agree with Table S3. For WT-10m they also match Table S4 (ratio 1.01), but AD-10m is 34% above Table S4.
- **Questions for the paper's authors** (recorded as `methods_unavailable` findings):
  - Was the shift a liquid junction potential correction, and was the threshold applied after it?
  - Which time-constant fit and which AP width were used?
  - How was Table S4 computed?
  - What was a classifier sample (a trace or a neuron)?
  - Which error measure did the Run Fitter report as below 0.3 mV?
  - Which six recordings were excluded?
  - What starting values and settings did the Run Fitter use? My refit of the model reached a lower error than the Table 2 parameters, with the AD/WT direction reversed.
- **Data descriptor errors:** it gives the steps as 50 to 400 pA (the files also hold -200 to -50 pA), a -60 mV resting-potential cutoff (the paper says -50 mV), and 31 C (the paper says 32 C).
- **Questions to a reader:** none. The claims file reads the paper correctly as far as I could tell.

**3. Where the protocol was unclear or missing something**

1. A claim covering several groups when the dataset holds only some of them (for example sag-present, tau-falls, dvdt, classify): the protocol has no rule. I tested the groups present, recorded the gap as a deviation, and blocked the claims whose criterion needs the missing age.
2. Outside data of the paper's own that settles an unstated method detail (the ModelDB traces show the -15 mV shift): it is not clear whether this counts as "code the paper links" or as an assumption. I cited it as evidence, still marked the outcomes that depend on it as assumed, and showed both readings.
3. Neither the protocol nor `archives/ebrains.md` covers a reader that only opens file paths (pyabf). I passed the streamed bytes through an in-memory file (`os.memfd_create`), so nothing is written to disk.
4. Model code that must be compiled (NEURON `.mod` files) has to sit on disk. The protocol forbids disk only for data, so I extracted the pinned ModelDB code to a temporary directory.
5. `measured` for a claim whose expected values include an age the dataset lacks: there is no rule, so I left it out.
6. Severity has no explicit rule for a missing age group. I rated it `major` ("a whole condition missing").

**4. Runtime and failures**

The notebook takes 12 to 15 minutes; 9 to 10 of those are the I_h refit, and peak memory is 0.74 GB. The analysis finished at about 02:05 UTC, well before the 04:43 cutoff, so no claim was blocked for time.

- modeldb.science timed out from the runner. I used the ModelDB GitHub mirror at commit 277d7106 instead.
- A first refit with Powell's method diverged, so the final refit uses least squares.
- NEURON prints harmless SWC parse messages for comment lines in the morphology file.
- There are untracked dotfiles and a `scripts/` folder in the repository root that I did not create and did not touch.
