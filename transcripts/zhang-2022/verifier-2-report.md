# Verifier report, round 2: Zhang et al. 2022, Figshare 21647423 v1

The claims file has 41 claims. The attempt record gives 22 reproduced, 9 partially reproduced, 2 not reproduced and 8 blocked, and 26 outcomes carry `assumed: true`. The outcomes in the README and in the notebook's summary table match the record. "Cell n" is the zero-based notebook cell index. I read the printed outputs and did not re-run the notebook.

## 1. Outcomes and assumptions

I agree with 40 of the 41 outcomes. I disagree with one.

**Disagree: `fig4c-wc-bd-rotates-180`, recorded as reproduced.**
- Reading (a) of the criterion is the difference of preferred directions "(largest peaks, M1)". M1 takes the peak of the boxcar-smoothed curve.
- The outcome uses the stored directions, which come from the unsmoothed curve: 180.4°, V = 8.52, p = 0.0028.
- Cell 71 also prints the M1 version: mean 168.6°, V = 8.34, p = 0.0034. The accepted range is 169.2 to 206.8, so the mean misses by 0.6°.
- Reading (b) fails its V-test (p = 0.16), and its mean of 162.2° is also outside the range.
- By the criterion as written this is "not reproduced otherwise". The miss is very small, and the V-test and KS test hold.
- Neither cell 72 nor the record mentions the 168.6° result or states the choice of stored directions as an assumption.
- `fig6a` makes the opposite choice. It uses the boxcar direction "since Methods define it so" and sets the stored one aside.
- I agreed with this outcome in round 1 and missed the point.

**The four outcomes changed after round 1. I agree with all four.**

| Claim | Outcome | Basis |
|---|---|---|
| fig2a-bc-td-share | partially reproduced | 6/67 = 9.0% under both readings (cell 20) |
| fig2a-bc-td-single-compartments | not reproduced | TD scores differ from zero in vanilla 1 (p = 0.0068) and lemon 1 (p = 0.039), and the criterion requires no difference even for a partial result (cell 23) |
| td-unclassified-share | partially reproduced | 33/67 = 49.3% (cell 41) |
| fig10c-tuning-width | not reproduced | BC-TD against HD p = 0.21 (cell 120) |

**Assumptions.** Apart from `fig4c-wc-bd-rotates-180`, the assumptions are stated and reasonable, with these reservations:
- **Whole-box threshold for BC-TD.** The record justifies it by quoting the paper as "not exceeding the shuffle control per cell". The paper uses "per cell" for BC-BD only. For BC-TD it says "not exceeding the shuffle control". The population threshold of 0.15 is therefore another possible reading, and it was not run.
- **`fig3b` and `fig3c`.** Both depend on the inferred dark trials, which `fig3-td-kept-in-dark` lists as a deviation. Neither lists it. The match with the paper's 28 and 25 cells, and with five of the six printed statistics, supports the inference.
- **`no-hierarchy-of-compartments`.** Letting the first box baseline decide is reasonable and is disclosed. My confidence stays low (section 3).

**Claims file.** I found no misreading of the paper. There are two gaps:
- `fig6b` does not name the reference frame as open.
- `fig2a-bc-td-share` omits a third possible reading, any three compartments that pass both tests. It gives the paper's count of nine, and the author was right not to let it decide.

## 2. Sentences the outputs do not support

1. **`fig10a-isi-latency` notes and cell 112:** "those values were made with a longer window".
   - Cell 130 shows that 58 of 67 TD and 48 of 102 HD cells have a density covering only 50 ms.
   - If those 58 TD widths were at most 50 ms, a mean of 88.17 would need a standard deviation of at least 97.6. The printed standard error of 7.277 (cell 111) implies 59.6.
   - Many of these cells therefore hold values above 50 without a longer stored window. The unit or the source of `isi_fwhmx` is unresolved.
   - A width counted in 0.5 ms bins is one possibility, which I did not test. The claims file already says "the printed unit or window cannot both be right".
   - The same problem affects "the column mixes two settings over the groups" (cell 112), and the notes' "Table 3's values are longer than the Methods' window allows, so they cannot come from the method as written".
   - The outcome does not change.

2. **`fig4c-wc-bd-rotates-180` notes:** "Seven of the 19 changes in (a) are more than 45 degrees from 180."
   - The number is eight. The per-rat line in cell 71 sums to 11 of 19 within 45°.
   - The change printed as 135 is 134.86° on the stored bin grid.

3. **`fig7-single-trial-eb-md-over-hd` notes and cell 102:** "The 1-box baselines alone (c) show no difference."
   - This holds only for the first-half distance rule.
   - With the whole-trial rule, TD (p = 0.036) and BD (p = 0.022) both exceed HD. With the mean of halves, BD does (p = 0.019) (cell 101).

4. **`fig2b-wc-td-share` notes:** "Boxcar scores give 19 to 24 cells under (b)".
   - The set with boxcar scores and spike headings gives 14 (cell 32).

5. **Arena outline finding and cell 134:** "In the cylinder they cover all of it."
   - Cell 131 prints only a median of 1.0, for trial a of the 4-box sessions.

**Omissions**
- The BC-TD share notes and cell 21 do not say that the full Methods wording gives 11 (a) or 13 (b) cells, which is above the accepted range (cell 20). The outcome is the same either way.
- The spike-heading medians for `fig5b` cover only spikes inside the arena outline, a median of 82% of the trial. The first baseline lacks two cells (cells 76, 78, 131). The stored medians beside them are whole-trial values.

I found no other unsupported statement in the results, the Summary, the README or the notes. The outputs do not show the README's running time of about two minutes.

**Round-1 reasons.** The record states them faithfully, close to my wording. Two details need care:
- For `no-hierarchy`, it leaves out my statement that the door-closed result was not credible. The response gives the numbers.
- The cause given for problem 10, a wrapped heading bin, is the author's finding and not mine.

The record is right that I was wrong about rat 911's cell. Without it, both medians are within tolerance (0.159 and 0.167, cell 81).

## 3. Round-1 points

| Problem | Status |
|---|---|
| 1. Door-closed frame | Resolved as asked. One point remains, below. |
| 2. BC-TD reading (b) | Resolved |
| 3. Choice of measures | Resolved by disclosure |
| 4. Medians from spike headings | Resolved, with the `fig5b` caveat above |
| 5. Compartment thresholds | Resolved for the substitute shuffle: BC-TD 5 to 9, BC-BD 8 to 13 (cell 17) |
| 6. Frame in fig6b | Resolved, stated as an assumption |
| 7. Interspike interval column | Partly resolved. The match is no longer used as support, but its explanation fails (section 2, item 1). |
| 8. Subregions | Resolved (cell 125) |
| 9. Substitute thresholds | Resolved by disclosure |
| 10. Vector length difference | Resolved for the plain length (largest 0.0004). The doubled and quadrupled lengths still differ by up to 0.093 and 0.141, unexplained (cell 5). They feed one variant only. |
| 11. Counted peaks | Resolved, rule stated and all peaks printed |
| 12. Subgroup identity | Open, and put to the authors as a question |
| 13. Cylinder cell count | Resolved by disclosure |
| 14. Missing egocentric results | Resolved |
| 15. Compartment order and heading sign | Resolved (cells 7 and 11) |

**What remains and bears on a conclusion**
1. `fig4c-wc-bd-rotates-180`: the outcome depends on an undisclosed choice of preferred direction.
2. `fig10a-isi-latency`: the explanation of the paper's values and of `isi_fwhmx` needs correcting.
3. BC-TD subgroup: the population-threshold reading is untested. It could change the share and the claims that use the subgroup.
4. `no-hierarchy`: the explanation that direction changes with the trial is shown for HD cells only.
   - One TD cell shows the pattern under (a) in sessions with both odours in each trial (1 of 14, cell 44).
   - The door-closed counts have no filter for directional cells, so this may be weak tuning. The record should mention it.

## 4. Critical findings

No finding is rated `critical`, and I would not raise any to it. No finding gives `versions` or `fixed_in`.

**Ratings.** I agree with the four `major` and three `minor` ratings.
- **`burst_index`** comes closest to critical, because nothing in the files says that it uses 12 ms. `major` is right: the spike times expose the difference, and HD cells remain the highest at 6 ms (cells 114 and 129).
- **`isi_fwhmx`** should stay `major`, but its statement needs rewording. Cell 130 shows two settings for `isi_fdist`. It does not show that `isi_fwhmx` was made from those densities.

**Cells named by other findings that do not show everything stated**
- The finding on two F values in Table 3 names the tuning width cell (120). The burst index F is in cell 114.
- The finding on Table 3's burst index and interval widths names cell 114. The interval widths are in cell 111.
- The finding on `mapHD.m` against the Methods names cell 9, which shows the cell counts. The code lines are in cell 7.
