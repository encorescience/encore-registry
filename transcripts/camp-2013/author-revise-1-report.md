The round 1 revision of `camp-2013-01` is finished, and one outcome changed. The entry passes its checks and runs from a clean environment in 98 s. Its results came out the same in two runs, and the notebook summary, README and attempt record agree. Nothing is committed.

## Outcomes
- **Changed:** `fig10-unit1-first-sugar-only` goes from reproduced to partially reproduced. The file's own markers now name the stimuli for both n90122b claims, and they call the first one linalool, not sugar.
- **Unchanged:** the other 26 claims already matched the verifier's outcomes. The totals are now 6 reproduced, 11 partially reproduced, 8 not reproduced and 2 blocked.

## Added or corrected
- **Comparison with the author's sorting:** I found the traces of Figures 6C, 7F and 11C in the recordings.
  - My sort gives 18 of the 28 spikes labelled in Figures 6C and 7F the author's unit. Sorting on height alone gives 12, so I kept the main sort.
  - The spike totals implied by Table 1 are close to mine, but the division into units is not. Conclusions now say when an outcome depends on the sort.
- **n90122b labels:** the times of texts, keys and pulses are printed. The pulse codes support the linalool labels.
- **Amplitude scale:** Figure 11C uses the same scale as the file, so any scale error would be in both.
- **New controls:**
  - moved dye masks for the colocalization claim
  - synthetic clusters for the separation rule
  - the single neuron cut into several clusters, which also gives "antisynchrony"
- **Stricter rule for `fig7-response-trends-over-trials`:** a unit with no positive mean response no longer counts as "growing". The claim still holds on one reading and is described as fragile.
- **Text errors:** several counts in the old conclusions did not match the outputs and are corrected. K-means now runs to full convergence, so results should vary less between machines.

## Not done
- `fig3-dye-coupling` stays blocked as `other`, not `data_missing` as the verifier put it, because the protocol forbids that reason for data in another archive. The part that can be checked is now shown.
- There is no questions file, because the verifier found no misreading that changes an outcome.
- The repository's own tests were not run, because `pytest` is not installed here.
