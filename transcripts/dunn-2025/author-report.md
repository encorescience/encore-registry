The blind repeat attempt on `dunn-2025` is finished. Of 30 claims, 15 are reproduced, 7 partially reproduced, 7 not reproduced and 1 blocked. The entry, the record `attempts/dunn-2025-02.yaml` and the handover are written, and `entry.py check` gives 0 errors. I did not verify my own work or commit anything, and I met no earlier attempt's results.

## 1. Outcomes

| Claim | Outcome | Main result |
|---|---|---|
| `zenodo-recordings-link` (added by me) | reproduced | 95 of 95 names and frame counts match; pixels against dF/F r 0.990 to 0.999 in 4 recordings |
| `awa-recording-sample` | reproduced | 39 worms with curated trials |
| `fig1b-directed-turns` | blocked, `data_missing` | freely crawling recordings are in neither deposit |
| `figs1-ventral-turn-bias` | reproduced | ventral share 0.669; also holds without FC121 |
| `fig2c-command-projection` | reproduced | 50 of 50 recordings |
| `fig2d-command-complex` | reproduced | 9 and 11 classes (paper: 10) |
| `fig2f-headswing-complex` | partially | 3 classes above 0.45 (paper: 6) |
| `fig2h-turn-split` | reproduced | AUROC 0.09 and 0.16 against 0.52 for the command projection |
| `fig2j-period-nesting` | reproduced | D 0.162, but much of the enrichment appears without nesting |
| `figs1d-nesting-correct-trials` | not reproduced | p 0.102 and 0.085; near the threshold |
| `fig3c-awa-response` | reproduced | t -8.123 |
| `fig3ef-awa-shifts-rev-timing` | partially | D 0.206 and 0.237 (paper: 0.29) |
| `fig3g-turn-delay` | reproduced | median 47 s |
| `fig3h-phase-biases-turn` | not reproduced | no reading matches in both size and p |
| `fig3i-decode-at-stim` | reproduced, seed sensitive | only on the paper's own feature table |
| `fig3j-decode-with-rev-onset` | reproduced | only on the paper's own feature table |
| `figs4a-reversal-delay` | not reproduced | 25% and 30% (paper: 19% and 44%) |
| `fig4bc-fwd-rev-amplitude-frequency` | partially | frequency r 0.252 matches in one setting; amplitude 0.283 is weaker |
| `rev-headswing-internalized` | reproduced | the attenuation depends on the settings |
| `fig4d-fwd-rev-phase-uncorrelated` | reproduced, on an assumption | p 0.422 and 0.783 |
| `fig4fgh-early-late-rev` | not reproduced | at most one of three correlations within tolerance |
| `fig4jk-phase-stratifies-turn` | partially | both tests significant, but both statistics below the paper's |
| `fig5cg-stimulation-terminates-rev` | partially | all four D match; SMDD p 0.053 |
| `fig5g-riv-terminates-rev` | not reproduced | D 0.365 (paper 0.248; its notebook printed 0.368) |
| `fig5l-no-turn-bias` | reproduced, on an assumption | p 0.298 |
| `fig5i-termination-loading` | not reproduced | r 0.02 (paper: 0.517) |
| `fig5ij-command-neurons-predict-halt` | partially | OLQV and RMEV predict; URX does not |
| `fig5k-ramp-time-constant` | not reproduced | r -0.08 (paper: 0.62) |
| `fig5m-headswing-predicts-turn` | reproduced | accuracy 0.67 (paper: 0.693) |
| `fig6c-model-nesting` | partially | D 0.343, but durations cluster between integers |

## 2. Dataset, assumptions and questions

**Dandiset (version 0.251015.0312):**
- **Critical:** in the 27 half-brain files the axis labelled z holds 12 consecutive volumes in time. The frame counts show this in all 27; I confirmed it from pixels in two.
- **Major:** the files hold only images, with no traces, identities, command states or stimulation times.
- **Major:** strain, sex, birth date and descriptions are template values in every file.

**Authors' Zenodo files and code:**
- The stored turn directions of strain FC121 are unreliable: 14 of 15 recordings have only one direction.
- 73 of the 147 stimulations listed as "halt" start after the stored turn state has begun. 63% of these are within one volume of its onset, so their order is unclear.
- Six curated trials carry two different turn directions.
- Three tables that the notebooks read are not deposited.
- The headswing projection in the paper's fit table is the code's version, not the one in the Methods.
- The Figure 4H test gives p < 0.05 for every random pairing I tried.

**Assumptions:**
- Figure 4D uses the fit windows recorded in the paper's own fit table. The claims file's reading gives the opposite outcome.
- Figure 5L uses the manual turn labels. The stored states of the RIA recordings give p 0.020.

**Questions for the paper's authors**, recorded as findings:
- the settings of the Figure 4 sine fits and the rule for removing recordings
- how the Figure 3H phase was computed
- which stimulations Figure S6A counts
- the exponential used in Figure 5K and how its reversals were chosen
- which trials Figure S4A holds
- how the loadings in Figure 5I were averaged

I asked a reader nothing, as I found no misreading in the claims file.

## 3. Protocol points

1. **Zenodo deposit not listed.** The claims need Zenodo 17353307, but `papers/datasets/dunn-2025.yaml` lists only the dandiset. I put it under `inputs`; the paper should also be listed on ZENODO:17353307.
2. **Findings about an unlisted deposit.** There is no place for these. I recorded them as findings about the paper, so they carry no severity.
3. **Variants against readings.** One Figure 3E and 3F combination falls within tolerance (D 0.317), but it uses the variant control and uncurated trials. I recorded the claim as partial.
4. **Criteria without a partial level.** Several name only "reproduced". I used the protocol's general definition of partial.
5. **Absence claims with open methods.** The protocol says to use the paper's test as written, but the fits behind Figure 4D are not specified. I followed step 1.6.
6. **Seeds.** Some criteria give seed 0 and the protocol gives a seed per claim. I used the protocol's.
7. **Figure 4J and 4K wording.** "The REV test alone holds" does not say whether the statistic must also be within tolerance. I read it as the p-value only.

## 4. Runtime and failures

- **Final run:** passed in 1895 s (32 minutes), of which 1147 s was loading.
- **First full run:** failed the 60-minute limit by one minute because Zenodo was slow. I changed the loader to make fewer, larger requests with more in parallel; the results were the same.
- **Risk for the verifier:** Zenodo's speed varies a lot, so a re-run could take much longer than 32 minutes.
