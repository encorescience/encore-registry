**Verifier report, round 2: Jones et al. 2019 on CRCNS hc-26**

The claims file has 65 claims, and the attempt record gives an outcome for all 65: 15 reproduced, 8 partially reproduced, 41 not reproduced and 1 blocked (`table-s4-young-no-prediction`). Nine outcomes are marked `assumed: true`.

The main change since round 1 is that SG power now uses the claims file's 3 tapers. I checked the code: `RTspecgram3.m` at ca056a8 sets `params.tapers = [3 5]`. Chronux's help text reads this as [TW K], so the code uses 5 tapers. Claims method (B) ("3 tapers (time-bandwidth 3)") misreads the code. Following the claims file is the protocol, but two outcomes depend on that misreading (1b below).

### 1. Outcomes and assumptions

I agree with 61 of the 65 outcomes as stated, and with the assumptions they declare. The 9 assumed outcomes:
- `screen-features-independent`, `figs1d`, `fig2g`, `fig2h`: assumption is using all 16 labelled E4 mice; the 560-subset results are shown. Stated and reasonable.
- `fig2i-memory-precision-score`: rests on per-session SG timed from the 3 SD crossing.
- `cohort-swr-differences`: rests on 1 int16 unit = 1 µV. Stated and reasonable.
- `robust-single-point`: rests on the criterion's wording, reproduced claims only.
- `ca1-dg-not-predictive`: rests on taking every DG gc and hil site.
- `figs4ab-young-deficits`: rests on the 3 SD-crossing timing.

Four need changes:

a. **`fig3h-ca3-distance-per-bout`** is not reproduced and not marked assumed.
   - Claims method (D) names "Avg Travel Away from SZ (cm)", the all-bouts column.
   - Under that column, day 3 gives R = -0.764, p = 0.045 (cell 150), within -0.70 ± 0.07. By the cell 149 rule the claim would then be partially reproduced.
   - The outcome rests on the walk-bout column and should say so.

b. **`figs4ab-aging-increase`** is not reproduced and not marked assumed.
   - It changed from partially reproduced only because the main reading moved from 5 tapers to 3 tapers.
   - The 3-taper reading is the claims file's misreading of the code. The outcome should be marked as resting on it, and the 5-taper result should be shown for this claim (cell 165 runs only 3-taper readings).

c. **`ca1-dg-not-predictive`** (reproduced, assumed): the rests-on sentence names only the DG site reading. The 5-taper variant gives 1 of 44 (p = 0.045, cell 119), which would make it not reproduced. It rests on the taper reading as well.

d. **`fig2i-memory-precision-score`** (partially reproduced, assumed): the stated assumption is incomplete.
   - With the E4 z-score the per-session reading gives p = 0.052 (cell 88). The partial outcome also rests on z-score population (ii).
   - 475 of the 560 subsets are not reproduced.
   - The outcome is allowed by the criterion's "under one reading" wording, but it is borderline. The verification response repeats the incomplete statement.

`robust-single-point`: I agree on the literal wording, but the test covers only figs3fg. Its second-reading table (cell 210) leaves out two partially reproduced correlations:
- `figs3ij` learning: p = 0.047, 7 failing removals.
- `fig2i`'s z-score-(ii) reading: p = 0.046, 10 failing removals.

This doesn't change that reading's outcome.

### 2. Sentences the numbers do not support

- **Cell 92** (also in the record's notes): "timed from the 5 SD detection R = -0.532 and -0.538". Cell 91 prints R = -0.630 and -0.627.
- **Cell 196** (and notes): "the other readings give R from -0.077 to +0.009". Cell 195 prints -0.103 (per session, 5 SD timing, path length).
- **Cell 205** (and notes): "all three are SWR abundance, one with the opposite sign to the claims' direction (day 2 latency to first entrance, R = -0.926)". The claims file gives no direction for these comparisons. Judged against the paper's other relationships, all three run the wrong way: latency_d3 R = +0.78 and entrances_d2 R = +0.742 are opposite too (cell 204).
- **Cell 53** (and notes): "R = +0.512, p = 0.042 per session and +0.490, p = 0.054 pooled (not reproduced)". The per-session value is partially reproduced (p < 0.05, R outside tolerance). Only the pooled one is not reproduced.
- **Summary**, data findings: "seven Cohort 2 ephys mice (Cupcake, Honeycomb, Pavlova, IceCreamSandwich, Beta, Froyo, Lollipop, among others) are not in the APA manifest". Cell 15 lists ten unlinked mice (adding Eclair, Snickers and Xuixo), and so does the record's own finding ("Ten recorded Cohort 2 mice").
- **Record finding** (identifier_missing): "Its IDs match the Blind # of the March 2016 control runs". Cell 15 supports this only for the two Bumetanide-control lines: 10 of 12 and 3 of 6 matched on the Age-Matched Controls Blind #, against 0 of 13 for each of E3Ki and E4Ki. The blocked outcome stands either way.
- **Cell 89 and record response for fig2i**: "the partial outcome rests on the per-session reading". It also needs the z-score over all mice (1d).

Everything else checks out against the printed outputs:
- all other Result cells (fig1e through figs4i, robust-single-point);
- the Summary's method differences, the revision note (three outcomes changed: ca1-dg, figs4ab-aging-increase, robust-single-point) and its other data findings;
- the README;
- the record's other notes (identical to the Result cells, with one sentence about tapers added).

Unchecked: two statements in the Summary/findings that no printed output covers: Cohort 1 mouse 1585 having no MWM data, and ear tags 1386/1388 being shared by an E3 and an E4 mouse.

My round-1 reasons appear in the record in my own words. The B-point texts are added to each reason, sometimes shortened. For example, B1's sentence that Cohort 2's shortfall "points to missed sites" was dropped, but nothing is misstated.

### 3. Round-1 points

Resolved:
- **B2** (DG readings): run, and the assumption is declared.
- **B3** (5 SD-timed SG): run as a reading.
- **B4** (robust-single-point): both readings run.
- **B5** (distance-per-bout sign): the paper's own script matches the port exactly, including the direction.
- **B6** (LFP units): no scale field; stated as an assumption.
- **B7** (missing 5-8 month E4 mice): stated in the notes.
- **B8** (mice lost in linking): listed with reasons.
- **B9**: Holm-Sidak adjusted p now printed.
- **B10**: corrected to 10 of 36 not computed.
- **B11**: leave-one-out now counts only mice with both values.
- **B12**: second z-score population is now the whole behavior table.
- **B14**: age variant run.
- **B15**: 163 = 150 Cohort 1 + 13 Cohort 2 sessions.

Still open, and bearing on a conclusion:
1. **B1, CA3 selection in Cohort 2.** The comparison table and the screen-cohort subsets are done. But the "union" reading (every site labelled CA3 at any age) gives 7 E3 / 13 E4 at 13-17 months, against the 4 / 11 used. SG power was never computed for it, and the response's "no defensible site selection adds the missing mice" is not shown. This bears on every replication and Figure 4 CA3 claim.
2. **B13, tapers.** The claims file misreads the code (5 tapers, not 3); this should be reported to the claims reader. `figs4ab-aging-increase` and `ca1-dg-not-predictive` change outcome with the taper count and should carry it as an assumption (1b, 1c).
3. **B5, column choice.** The main distance-per-bout column is still the walk-bout one, where the claims file names the all-bouts column. `fig3h` changes outcome on this choice and isn't marked (1a).
4. The wrong numbers in cells 92 and 196, and the sign statement in cell 205, should be corrected in the notebook and the record. They don't change outcomes.
