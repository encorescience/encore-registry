No outcome changed, as round 2 requires. I re-ran the entry with `python tools/entry.py all entries/jercog-2019`: the checks report 0 errors and the notebook passes in 771 s. The executed copy matches the entry as it now stands, and nothing is committed.

## What changed in the outcomes

- **fig1f-not-behavioural** stays `reproduced`, now with `assumed: true` and a deviation saying what was assumed. I also wrote a change to `blocked` (`methods_underspecified`) under `proposed`, for round 3 to review. The notebook now checks every reading against the paper's other numbers:
  - The match only works with velocity at about 11.2% and direction of motion at about 13.4%. Only the Fig. 1f legend can be read that way; the Results, Methods and Supp. Fig. 5 give velocity 13.4% and direction 11.2%, and no reading meets that pairing.
  - The one matching reading where cells with no heading tuning come out near the paper's 5% analyses 593 cells, outside 697 ± 69.7.
  - No reading with a cell count inside that range (703 to 731 cells) meets the criterion under either pairing.
  - On those readings, cells with no heading tuning come out significant in 9.2% to 15.0% of cases with the cosine measure, against the paper's 5%. That is the same reason fig1d-hd-tuning is blocked.
- I recorded the verifier as agreeing on fig1f. Its table says "not as stated", but it also says the numbers meet the claims file's rule and it named no other outcome. Its full reasoning is quoted in the record.
- No finding is rated critical, and the verifier would rate none critical, so there was nothing to record under the round's `findings`.

## Added or corrected

- **Frame rate:** the 29.97 Hz figure now rests on printed numbers. Of the 164 bins with at least 100 spikes, 76.2% give a whole spike count at 29.97 Hz and 3.7% at 30 Hz.
- **Clock check:** I removed the argument that a peak at zero time shift shows one clock. It was circular, since a zero shift rebuilds the stored map by construction. The notebook and README now say the shared clock of spikes and positions cannot be established for any session.
- **Text fixes:**
  - 13 sessions are longer than 40 min, not four.
  - xyH_visit_dropH keeps a median of 3 used spatial bins per cell, not 5; this is now printed.
- **fig3b:** the text now says the fit inflates the peak at zero but does not make all of it: 33% to 40% of fitted angles fall within 18° of zero from uniform true values, against 63.1% in the data.
- **fig3f:** the one south-east bin is now called marginal and dependent on the draw. Drawn again under five seeds, it is above the limit in 5 of 5 draws with distal points beyond 150 cm and 3 of 5 beyond 75 cm.
- **fig3e:** I computed how many bins come out above the limit by chance in 1000 uniform surrogates: median 3, 95th percentile 18, largest 32. Only 0.6% reach the data's 27. Under reading (b), 169 of the 175 bins above lie outside the box.
- **supfig9c:**
  - I added a null that keeps each place-field centre's distance from the middle, which addresses the verifier's concern about cells with more compact fields. The true distances are still below its bands.
  - The y correlations and their p-values are printed, and centre positions are printed: a median 3.0 to 3.7 cm from the box centre.
  - Rate maps of the same cell are compared across environments: none identical, and the same cell's maps correlate at a median of 0.055, against -0.010 for other cells.
- **Assumption marks:** supfig9c and supfig9d are now marked as resting on an assumption in the summary and README. I also updated fig1f's row in both.
- **Record:** round 2 is recorded under `verifications`. The fig1a, fig1f, fig3b, fig3e, fig3f and supfig9c notes and the speed-rule finding now match the new numbers.
- **`questions/jercog-2019.yaml`:** I added the claims file's misreading of the fig1f pairing as a question for a reader, and updated the fig3e question with the chance counts.

## Not done

- I did not change any claim's statement, expected values or criterion; the pairing goes to a reader as a question.
- I did not correct the round-1 `response` for fig1f, which repeats the wrong pairing attribution. I left it because it records what was said in that round; the round-2 entry corrects it.
