I wrote `claims/ewell-2019.yaml` with 38 claims. The analysis code was not read, because it sits inside the Dryad record, whose files I was not to open.

**Text read**
- I read the version of record in full (PMC6386518, JATS flattened): Results, Discussion, Methods, and the legends of all figures, figure supplements and source data.
- No PDF or images were supplied, so I saw no figures.

**Claims**
- All 38 have quotes and criteria, 21 have statistics, and 19 have expected values.
- The checker finds every quote and reports no schema errors, but it still exits non-zero on four p-values whose printed form it does not recognise. I confirmed each in the text: 2.1 *10⁻⁶, 1.5 *10⁻⁶, 3.0×10⁻⁸ and 1.6 * 10⁻⁸.

**Left open by the paper, with the readings named (O1 to O14 in the file)**

| Detail | Readings |
|---|---|
| Detection channel | one CA1 tetrode, or all pooled |
| Stretch for mean and SD | session, or epoch |
| Event time | largest filtered peak, or middle of the event |
| FFT segment | 500 ms, or the event alone |
| k-means normalization | epileptic events only, or with controls; the by-eye starting centroids are not given |
| ROC | sliding threshold, or `patternnet` |
| Running speed at events | between position samples, or 500 ms mean |
| "Modulated" | either direction, or increases only |
| Modulation bins; the period needing 10 events | exact 100 ms, or six bins; session, or epoch |
| Principal neuron selection | no rule given; the authors' labels, otherwise an assumption |
| Mean rate in the information score | occupancy-weighted, or plain mean |
| "100% coverage"; smoothing at unvisited bins | every bin visited, or all epochs; renormalized, or not |
| Spikes "during pHFOs" | detected period, or 100 ms |
| Unit for cluster quality | neuron and epoch, or sorted cluster |

Some criteria name further open details:
- **With readings:** artifact duration, speed per foraging period, rate averaging, spike onset for theta phase, unit of waveform change, arena epochs, pHFO shuffling, which epochs count as having pHFOs, and the down-sampling cutoff.
- **With a standard choice:** wavelet width and coherence settings.

**Where the paper disagrees with itself**
- **Figure 1D:** the text reports a t-test, the legend a rank-sum test.
- **Figure 4E:** 34/153 is 22%, printed as 21%.
- **Figure 5D:** the 60, 12 and 28% shares fit 67 neurons, not the stated 59.
- **Figure 7H:** the printed p fits all 21 maps, not the 10 the legend describes.

**Missing**
- **Deposited code:** it may settle some of the open detection details. The file tells the author to follow it where it does.
- **Source data tables for Figures 4 and 6:** only their legends were supplied. The Results give the counts and tests, so I did not stop. The group medians for Figure 6E to 6G are absent, so those claims have no expected values.
