The attempt on Meng et al. (2026) is finished through step 6. The clean run of all three notebooks passed, `check` reports 0 errors, and the handover package is in `executed/meng-2026/handover/`. Nothing is committed.

## 1. Outcomes

There are 78 claims: the 76 in the file plus two link claims I added. An asterisk marks an outcome that rests on a stated assumption (17).

| Outcome | Claims |
|---|---|
| Reproduced (52) | **Links:** v1-nemo-link, m1-mini-atlas-link<br>**Figures 1 and S1, Discussion:** fig1a-sst-adapt-more-than-pv, fig1a-sst-wider-spikes-than-pv, fig1a-dadap-stable-above-1p5-rheobase\*, discussion-pv-higher-rheobase, fig1b-hw-dadap-classifier, fig1b-classifier-better-than-markers<br>**Figures 2 and S2 to S4:** fig2c, fig2d, figs2e, fig2e, fig2i-kcnc1\*, fig2i-cacna1b, figs3e, fig2m, figs4c, figs4i, figs4g<br>**Figures 3 and S5 to S7:** fig3a, fig3b-dadap-genes, fig3-hva, fig3b-no-sk, fig3b-cacna1a, figs5b, figs6\*, fig3c, figs7a\*, tables2<br>**Figures 4 and S8, Results:** fig4b, fig4c\*, figs8a, figs8de\*, results-hcn1, results-sk-accessory, fig4e<br>**Motor cortex:** fig5a\*, fig5c, fig5d\*, fig5g\*, fig5f, results-m1-higher-currents, fig5-m1-chandelier, figs9e, figs9f, figs9gh\*, figs10bc<br>**Model:** fig7bcf, fig7d, fig7g, fig7h, figs12 |
| Partially reproduced (10) | figs1a-marker-gene-agreement, figs1b-no-laminar-difference\*, fig2h\*, fig2l, fig2-chandelier-v1\*, figs4-lamp5, fig4a, fig4d\*, figs9b\*, fig5e |
| Not reproduced (7) | fig2ab, fig2b, figs4a-f\*, fig3d, figs7-cacna1h, figs7-sk, figs10a\* |
| Blocked, `data_missing` (6) | figs1c, fig6a, fig6b (two), figs11c, fig6cd |
| Blocked, `other` (2) | fig6e (two) |
| Blocked, `methods_underspecified` (1) | fig2g |

The seven that were not reproduced:
- **fig2ab:** 28.7% of cells pass quality control, against 35% in the text. The paper's own Table S1 also gives 28%.
- **fig2b:** 14 of 3,369 dissociated cells score at or above the 0.08 limit.
- **figs4a-f:** Cacna1c misses significance (p = 0.081). All five relations hold under the scripts' rules.
- **fig3d and figs7-sk:** the model selection drops the SK term. The scripts' rules keep it.
- **figs7-cacna1h:** Cacna1g is also kept in the four-subtype model.
- **figs10a:** Kcnc1 and Kcnc2 are significant over single pyramidal cells, but with small positive slopes. This does not contradict the paper's point.

## 2. The datasets, assumptions and questions

**Dandisets**
- **Duplicates (critical):** one recording in 000020 is deposited as two cells of two mice. Three in 000008 are each deposited as two cells of one mouse. All sweeps in each pair are identical, and I left out the second copy.
- **000020 (major):** the files hold no T-type and no reference to the transcriptome.
- **000008 (minor):** millivolts and picoamperes are labelled as volts and amperes, start times are NaN, and one cell is missing.

**Main assumptions**
- **Noisy sweeps are kept.** The claims file drops sweeps that fail ipfx's limits. Dropping them leaves 187 PV and 604 SST cells, against 277 and 1145 in Table S1; keeping them gives 242 and 1193. Results without them are shown for every V1 claim that uses the recordings.
- **M1 follows the paper's script,** because a 0.6 s step cannot meet the Methods' 0.8 s rule. Six M1 outcomes change under the other reading.
- **Two tests the paper does not give** are taken from the claims file: the stability of dAdap, and the difference between layers.

**Questions for the paper's authors** (recorded as findings)
- Were the noisy sweeps kept?
- How was M1 measured?
- Which settings gave the onset-bursting fractions? I get 16.3% of SST cells in V1 against about 10%, and 51.4% of PV cells in M1 against 18.7%.
- How were the classifier and the marker agreement scored, and which test was used for layers?
- How was the stability of dAdap judged?
- Is `class_markers.csv` the patchseqtools file?
- Where do the values in Figure 2G come from?

I asked the readers no questions.

## 3. Where the protocol was unclear or incomplete

1. **Link claims.** The claims file had none, so I wrote two and added them to `depends_on`. I wrote their criteria after seeing that the matches worked, so the verifier should look at them closely.
2. **A method detail that conflicts with the paper's own counts.** The protocol does not cover a claims-file comment (here, dropping failed sweeps) that disagrees with a published table. I treated it as an open detail, ran both ways and marked the outcomes that change.
3. **Criteria without a "partially reproduced" rule.** I used the general definition, for example for figs1a and fig4a.
4. **Public data that cannot be read.** No `blocked_by` reason fits the macaque transcriptome. The folders I checked list only checksum files, and the portal needs credentials I was not given. I used `other`.
5. **An expected value for a dropped term.** I recorded 0 for the SK term in fig3d and said so.
6. **Findings from a search of the whole dataset.** A short cell can show a duplicate pair but not the search that found it. I ran the search while preparing. It covered all of 000008, but not 214 files of 000020.
7. **Summary with several notebooks.** I put the full outcome table in the first notebook and partial ones in the others.
8. **Changing text forces a full rerun.** The hash covers the notebook text, so a wording fix means streaming everything again. I collected the fixes into one second run.
9. **`lock` needs `entry.yaml` to exist.** The protocol does not say so. I wrote it first.

## 4. Runtime and failures

- **Final run:** V1 took 18.7 minutes, M1 17.4 and the model 0.7. The first two are above the 10-minute aim because V1 streams about 134 GB and M1 reads the V1 PV and SST files again.
- **Development:** the first M1 pass took 25 minutes and failed on 97 cells that have no RNA type. I fixed both the speed and the failure.
- **Clean runs:** both passed, and no claim was blocked for time.
