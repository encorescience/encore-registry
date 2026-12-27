Round 2 verification report, Yasar et al. 2024 (doi:10.1038/s41467-024-49226-9), Zenodo record 11236154

Cell indices count from 0 in the round-2 notebook. I read the printed outputs and the histology figures. I did not re-run anything.

## 1. Outcomes and assumptions

I agree with all 40 outcomes. The claims file has 40 claims, and the attempt record has one outcome for each:

- 15 reproduced
- 7 partially reproduced
- 4 not reproduced
- 14 blocked (13 data_missing, 1 methods_underspecified)

None differs from my round-1 outcomes. All 26 tested outcomes name an output tag that exists in the notebook.

Seven outcomes have `assumed: true`. Each states its assumption under `deviations`.

| Claim | Assumption | Reasonable? |
|---|---|---|
| fig4c-impedance-course | "Stable" means within the paper's own printed change plus 10% | Yes. The record says that passing does not show stability. |
| suppfig7b-impedance-phase | Range read off the figure, widened by 2 degrees | Yes |
| suppfig9a-mouse-impedance | Bounds read off the figure | Yes, but it tests agreement with the figure, not stability |
| suppfig9c-mouse-snr | Bound is the figure's range | Yes, with the same limit |
| fig4g-no-glial-reaction | The KS test compares 1000 pixels of the first ring with 1000 of the last | Yes. Every variant in cell 45 also gives p < 0.05. |
| interareal-ensembles-silent-for-weeks | Reading (a), no condition on detectability | Yes, but it decides the outcome. Reading (b) gives none. |
| fig5e-swr-activation | Mean over ripples above 2 s.d. of the trace | Acceptable but strict. The notes say so and limit the result to Rat 2. |

Two outcomes without the flag also need care:

- **fig5a-ensemble-counts:** the partial credit depends on the two rat labels being exchanged. The notes say this.
- **fig5d-ensemble-vs-neuron-lifetime:** the 4-day median depends on counting the bins that straddle a session boundary (cell 64). The notes say this too.

Places where the claims file misreads the paper or is incomplete:

- D1 to D6 do not list the exchanged rat labels. The paper's 34 and 45 ensembles conflict with its own Rat #1 and Rat #2 in Figure 4c, given the deposit (cell 48).
- fig5f-lifetime-high-vs-low copies the threshold "2.9, mean + s.d." correctly but does not note that 2.9 is the mean alone (2.92, cell 71).
- No claim covers the Abstract's "months-long lifetimes" of inter-areal ensembles.

## 2. Sentences checked against the outputs

The numbers in the "Result" conclusions, Summary, README and notes match the outputs. These sentences are not fully supported:

1. **Cell 6:** "Everything stored for Rat 2 follows from its spikes."
   - Cell 90 (Summary) says "counts, activation, members and detectability all follow from its spikes", and the README says the same.
   - Cell 5 rebuilds the activation and the members from the stored `AssemblyTemplates`. The weights were not recomputed from spikes, and ripple times cannot come from spikes.
   - Counts and detectability do follow from the spikes. Activation and members follow from the spikes and the stored weights.
2. **Cell 80:** "The data show inter-areal lifetimes of about a month". Cell 79 shows that only 4 of 54 inter-areal ensembles reach 30 days, and the longest is 35. "At most about a month" would be correct.
3. **Cell 69:** "Merging ripples that may be listed twice changes none of this." In cell 68 the count above 3 s.e.m. falls from 15 to 13 and 12. The outcome and the three ensembles above 2 s.d. do not change.
4. **Cell 74:** "The activation medians depend on counting ripples that may be listed twice". Only the short-lived median changes. The long-lived one stays at 0.781, as the same paragraph later says.
5. **Cell 29:** "rising while Rat 2's fall". Rat 2's cortical yield first rises from 1.624 to 1.667, then falls to 1.607 and 1.060 (cell 28).
6. **Attempt record, fig5b-member-firing:** "with a true 5 ms Gaussian the responses are about half as large". This holds for PrL (0.118 against 0.260) and iHPC (0.071 against 0.136). IL falls to about a fifth (0.024 against 0.110, cell 54).

Three omissions:

- **Cell 86 and the fig3a-cell-attached notes** report the single 7.88 MOhm reading in Rat 1. Cell 85 also prints 7.87 MOhm in Rat 2 on day 59 at contact 145, which is an RSC contact. The code leaves that contact out of sorting (cell 3), so no unit can be matched to it. The claim stays blocked, but this near match in the named region should be mentioned.
- **Cell 65** does not say that assigning straddling bins by their middle leaves the median at 4 days (cell 64). The median depends on whether those bins are counted, not on which session gets them.
- **The README table** lists "Inter-areal ensembles silent for weeks: Reproduced" without the reading it depends on. It marks no outcome as resting on an assumption.

Some statements in the record cannot be checked from the outputs. These are the failed Source Data downloads, the archive's description of the `.npy` files, the wording of code comments, and which sorting files the scripts need.

My round-1 reasons are stated in my own words. Most are verbatim. The reasons for fig5c-silent-then-reactivated, interareal-ensembles-silent-for-weeks and suppfig9a-mouse-impedance are lightly adapted without a change of meaning. The cell numbers in all the reasons refer to the round-1 notebook and no longer match (cell 13, for example, is now a markdown cell). The record should say so.

## 3. Round-1 points

| Point | Status |
|---|---|
| 1. Rat 1 missing from yields, durations, violations | Scope now stated, binomial tests added (cell 31). The data limit remains. |
| 2. Scope of fig5e-swr-activation | Resolved. Narrowed to Rat 2 under reading (a). |
| 3. Exchanged rat labels | Reported as finding 9. The claims file is unchanged. |
| 4. Cell-attached unit | Resolved by cell 85, apart from the 7.87 MOhm omission |
| 5. Results left in the handover | Resolved |
| 6. Histology | Resolved. Findings 1, 7 and 8, with code lines quoted in cell 12. |
| 7. Printed 2.9 is the mean | Resolved (cell 74, finding 10) |
| 8, 9. P-values of Figures 5d and 5b | Resolved (cells 55 and 65, finding 11) |
| 10. Bins at session boundaries | Resolved by cells 58, 59 and 64. I had rated this as not affecting a conclusion. It does affect the 4-day median, which becomes 2 days. |
| 11. Duplicate ripples | Resolved by cells 68 and 73 |
| 12. Duplicate mouse session | Resolved (finding 2) |
| 13. Meaning of the stability bound | Resolved (cell 20) |
| 14. The 32.5 variant | Resolved (cell 88) |
| 15. Theta measure | Resolved (cell 83) |
| 16. Months-long lifetimes | Lifetimes shown (cell 79) and finding 19 added. Still no claim. |

What remains that bears on a conclusion:

- **Rat 2 only:** suppfig4b, both yields, fig4e, fig5a-ensemble-counts and fig5e do not test the paper's pooled or two-rat values.
- **fig5d:** the 4-day median holds only if straddling bins are counted. Ensembles are shorter-lived than their neurons in every variant.
- **fig5f-activation-short-vs-long:** the short-lived median falls to 23.11 with close ripples merged, outside the 26.5 ± 2.65 tolerance. The difference between groups remains. Rat 1's ripples cannot be merged.
- **interareal-ensembles-silent-for-weeks:** silence cannot be separated from lost units. The lowest detectable shares are 0.58, 0.45, 0.63 and 0.38 (cell 59).
- **fig5e:** the outcome depends on the meaning of "significant", which only the authors can settle.
- **Source Data:** the publisher's file has not been read and might open some blocked claims.

## 4. Critical findings

Two findings are rated critical. Neither gives `versions` or `fixed_in`, and the record has one version, so there is nothing to compare across versions.

**Finding 1, histology samples read with row and column swapped** (`finding-histology-swapped-pixels`, cell 42)

- The output shows what the finding states. For all three stains, every deposited value exists in the swapped rings and 0 of 20 rings differ from them. The samples differ from the ring's own pixels in 20 of 20 rings.
- Nissl is +10.90% in the deposited samples and -12.98% in the image.
- The figure in cell 41 shows that the swapped location is in another part of the slice.
- Critical is the right rating. The samples come from the wrong area, the files do not show it, and using them reverses the sign of the result.

**Finding 2, one mouse impedance measurement deposited as two sessions** (`finding-mouse-duplicate-session`, cell 8)

- The output shows what the finding states: 64 of 64 magnitudes and 64 of 64 phases are identical for 8/21/2020 and 9/4/2020. The day numbers 24 and 38 come from cells 34 and 37, not cell 8.
- Critical is right under the definition, which names one session deposited as two. The files carry no note of it, and it is seen only by comparing columns.
- The practical effect is small: one of 24 sessions, and no outcome changes.

No other finding needs to be critical. Finding 4 (duplicate ripples) is rated minor, and I would rate it major. The probable duplicates move a main Figure 5f value outside its tolerance (cell 73), and the field meant to say where each ripple was detected cannot be read outside MATLAB (cell 11).
