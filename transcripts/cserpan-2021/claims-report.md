I wrote `claims/cserpan-2021.yaml` with 20 claims. The checker reports 0 problems.

## What was read
- **Paper:** the full published article as served by PubMed Central (PMC8042248), including Methods, Tables 1 and 2, and the figure legends. The text cites no supplement. There was no PDF, so I read the legends but did not see the figures.
- **Code:** the linked HFO detector, `ZurichNCH/Automatic-High-Frequency-Oscillation-Detector`, commit `4632ee5`. It has the detector, a scalp parameter file and the test-retest function. It has no scripts for the figures, group tests or linear model.
- **Reference 28 (Fedele et al. 2017), Methods:** the paper gives its reliability measure only by citing this article.

## Counts
- All 20 claims have a quote and a criterion.
- 14 have statistics (17 entries) and 14 have expected values.
- 5 are claims of absence judged on the paper's test alone.

## Details the paper leaves open
| Detail | Readings named |
|---|---|
| One HFO rate per patient | channel with the highest rate; all channels added |
| HFO frequency (no formula) | spacing of crests and troughs; Stockwell peak, as in the code |
| Window for ripple band activity | each 5-min interval; the whole selection |
| Patients used for SNR and ripple band activity | more than 3 HFOs (n = 29, which fits the printed P values); all 30 |
| Random distribution for reliability | pooled over interval pairs, as in the code; per pair |
| Forming 10-min intervals | odd last 5-min interval kept, which fits the Table 1 percentages; dropped |
| The 26 patients with 10-min reliability | those with a value in Table 1; all recorded longer than 20 min |
| Hemispherotomy patients to exclude | those classed "Focal: hemispheric" removed; kept |
| SPSS linear model settings | plain least squares; automatic data preparation, if the author can cite it |
| Base of the logarithm | base 10; natural (P values unaffected) |

If HFOs are detected again from the EEG, the code's filter is for 2000 Hz but the recordings are at 1024 Hz. Neither source explains this, and I named no readings for it. The criteria use the authors' deposited HFO markings first.

## Where the paper disagrees with itself
These are noted in the file:
- Table 1 amplitudes are half those in the text (median 10.3 against 20.5 µV).
- Table 1 shows 16 patients at 100% reliability, and a median of 100% in older children. The text says 15 and 80%.
- Only 24 patients have more than 15 min of data, although the text says 26 had more than 20 min.
- Patient 13 has two intervals, although the Methods require more than two.

## Missing from the paper
- which patients had a hemispherotomy, and the size of that subgroup
- coefficients for duration and amplitude against age
- the number of patients in the 5-min against 10-min comparison
- the SPSS settings

None of these stopped a claim from being written.
