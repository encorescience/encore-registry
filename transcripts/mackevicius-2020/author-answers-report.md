I re-ran the four claims covered by the three answered questions. Two outcomes changed: two claims went up to reproduced, and the two population-peak claims stay partially reproduced. The full notebook ran with no errors but took 64 minutes, over the 60-minute limit, so `entry.py all` reports FAIL. I did not run it again, because a second run would have gone past 22:11. The stream of the data took 26 minutes, against about 15 in the earlier run, and the unit tests 27 minutes against about 10, so the extra time came mostly from today's slower runner. The executed copy's outputs match, cell for cell, the earlier run I wrote the conclusions from. `check` gives 0 errors and `handover` was written. Nothing is committed.

**Question 1, fig3-subsong-onset-bursts.** The reader added a second way to decide which recordings count as subsong: (b) the song stage label in the dataset's spreadsheet, beside (a) singing at 50 dph or younger. The claim holds when either gives six units, four projectors, with at least five song-locked.

| Claim | Earlier outcome | Now |
|---|---|---|
| fig3-subsong-onset-bursts | partially reproduced (17 units by age) | **reproduced** under reading (b) |

The "subsong" label marks 6 units, 4 of them projectors, and 5 are locked. That holds under every smoothing and window reading and under all five seeds. Two of the six were recorded at 57 dph.

**Question 2, fig4e-example-neuron-singing.** The example neuron is now the unit the paper's figure code plots for Fig. 4d,e (row 31), not one picked from the 8 neurons of Fig. 4f.

| Claim | Earlier outcome | Now |
|---|---|---|
| fig4e-example-neuron-singing | not reproduced (nearest F among the 8 was 72.5) | **reproduced** |

Row 31 has six syllable types, F = 83.7 (paper 83.6) and p = 1.8 x 10^-65. It fires more before M than before H, with t-test p = 8.2 x 10^-34, under the legend's bound. The spreadsheet does not label row 31 a putative projector, so the statement's "NIfHVC" is not supported by the dataset's labels; this was already a recorded finding.

**Question 3, fig2e-projector-population-peak and fig5g-tutoring-population-peak.** The reader added a second comparison for the population peak: (b) every value of the control averages, beside (a) each control's peak. I ran (b) with the Methods' random shifts of -100 to +100 ms. The paper's figure code (`Figure5_revised.m`) shifts each unit by any amount over the whole plotted range instead. The Methods take precedence, so the code's version is shown only as a variant.

| Claim | Earlier outcome | Now |
|---|---|---|
| fig2e-projector-population-peak | partially reproduced (p about 1.2 x 10^-4) | partially reproduced |
| fig5g-tutoring-population-peak | partially reproduced (projectors' p about 0.011) | partially reproduced |

- **Singing projectors:** the peak is at -19 ms as in the paper. Under (b), 3,640 of 995 x 10^6 control values reach it, p about 3.7 x 10^-6, which is not below the paper's 2 x 10^-6. Over the five seeds p is 2.9 to 3.8 x 10^-6.
- **Tutoring projectors:** under (b), p is about 2.9 x 10^-4, short of the paper's 10^-4. The all-units and non-identified groups meet their bounds under both comparisons.
- **The code's shuffle** would meet both bounds: none of 998,000 values above the singing peak, and 14 above the tutoring peak (p about 1.4 x 10^-5). The question had expected reading (b) to reproduce both claims, but that expectation came from this variant.

I added a finding to the record that the Methods and the code disagree on the shift range.

**Other changes:**
- `nif.py` now also counts every control value above the peak, from the same random draws as before.
- The code's shuffle variant uses 2000 shuffles instead of 1000, so it has the 5 x 10^5 values the amended criterion asks for.
- The notebook, README and attempt record are updated. Each affected claim's notes say what the answer changed.
- `entry.yaml` gives the runtime as 55 minutes, but this run took 64. I left it alone because editing the entry after the run would have made the stamp on the executed copies stale.
