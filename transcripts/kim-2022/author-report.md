The repeat attempt on `kim-2022` is finished. Of 25 claims, 9 are reproduced, 6 partially reproduced, 9 not reproduced and 1 blocked. The final run passed, `entry.py check` gives 0 errors, and the handover is built. Nothing was committed, and I did not verify my own work.

## 1. Outcomes

"Assumed" marks an outcome that rests on a method choice the paper leaves open.

| Claim | Outcome | Key result |
|---|---|---|
| fig2a-uptake-rises-with-field | partially reproduced | p < 0.05 for 4 of 5 amplitudes; 25% has p = 0.098 |
| fig2a-vertical-scales | partially reproduced | unipolar 1028 (limit 1200); 75% 296 (limit 250) |
| fig2b-exponential-same-slope | reproduced, assumed | exponential better for 4 of 5; smallest slope p 0.323; close call |
| fig2c-max-inhibition-50-75 | not reproduced | 32.4% of unipolar, paper about 20% |
| fig2c-inhibition-flat-above-8-7 | reproduced, assumed | smallest p 0.066 |
| fig2c-weaker-at-6-7 | reproduced, assumed | pooled unpaired p ≤ 0.0001 |
| fig3-uptake-linear-in-pulse-number | not reproduced | unipolar 1.63 and 3.87 times, expected 2 and 3 |
| fig3d-cancellation-independent-of-number | not reproduced | 34.1, 55.5, 31.4%; one bipolar dish at 10 pulses |
| fig4ac-ns-bipolar-20-25pct | not reproduced | 29.8 and 34.1% |
| fig4d-1200ns-tenfold | reproduced, assumed | 11.0%, at the edge of the tolerance |
| fig4eg-us-bipolar-30-50pct | not reproduced | 17.5, 57.5, 25.2% |
| fig4h-us-stronger-at-low-field | partially reproduced, assumed | 100 us reverses |
| fig5-ns-symmetric-along-aa | not reproduced | 1 of 24 tests has p = 0.03, as chance would give |
| fig5-us-anode-stronger | not reproduced | no p < 0.01; 2 or 3 dishes per duration |
| fig6ad-unipolar-833khz-enhanced | not reproduced | mean 3.2 times; 23 of 33 comparisons in range |
| fig6be-bipolar-khz-less-than-1hz | partially reproduced | 2.48 times at the highest field, but 2.91 at the next |
| fig6cf-833khz-thirtyfold | partially reproduced | 5.2%, paper 3 to 4% |
| fig6cf-cancellation-stronger-at-high-field | reproduced | 9.4 to 5.1%, p = 0.003 |
| fig7-unipolar-pole-polarization | reproduced | +29.9 and -39.6% |
| fig7-charging-time-constant | not reproduced, assumed | discharge 457 ns (lower limit 468); the other three values fit |
| fig7-later-pulses-same-tau-difference | partially reproduced, assumed | ratios 2.66, 2.95, 2.57, 2.50; pulse 3 is out of range |
| fig7-bipolar-overshoot | reproduced | -14.9% in the second phase |
| fig7-bipolar-alternation | reproduced | 5 of 5 pulses |
| fig7-summation-without-buildup | reproduced | peaks 29.9 to 30.4% |
| fig1e-heating | blocked, data missing | photographs are in none of the datasets |

## 2. Datasets, assumptions and questions

**Problems found in the data**
- **000489, wrong image:** the YO-PRO-1 channel of `Fig2-0-03` is a copy of `Fig2-25-04`. As deposited, the best inhibition would read 68% of unipolar uptake, not 32%. The correct image is in 000548 as `Fig3-Uni5-03`, and I used that.
- **000489, `Fig1F`:** both channels are the same image.
- **Repeated dishes:** 000549 holds dish `Uni50us-03` twice. All eight 5-pulse dishes of 000548 are also in 000489, and neither dataset says so.
- **Missing data:** there are no 500 kHz files. Seven conditions have fewer than the paper's minimum of three dishes.
- **Missing metadata:** pixel size, voltage, electrode polarity and strobe delay are not given.
- **Wrong metadata:** two unipolar dishes are described as bipolar. The image axes and tile descriptions are also wrong.

**Main assumptions**
- The background comes from the electrode footprint with the lower YO-PRO-1 signal.
- ROI are contiguous, with the two sides of the centre averaged.
- For Figs. 4 and 6, each curve uses the better of the exponential and polynomial fits.
- The 600 ns, 1 Hz dishes of Fig. 2 are reused for Figs. 4 to 6.
- The t-test is unpaired.
- Pixels are 0.65 um. The electrode spacing supports this.
- The field comes from a closed form, giving 15.4 kV/cm at the centre where the paper has 15.1.
- Cell poles are 8 pixels deep and 30 degrees wide. A rim half as deep would reproduce the time constants claim.

**Questions for the paper's authors** (recorded as findings)
1. Where were the ROI placed, and how were the two footprints combined?
2. Which curves were fitted with an exponential, and which with a polynomial?
3. How large were the poles, was background subtracted, and how were cells chosen?
4. Were the t-tests paired, and were the Fig. 2 dishes reused in Figs. 4 to 6?

I asked no reader questions.

## 3. Protocol points

1. **Claims file predates three datasets.** It lists Figs. 3 to 6 under 000489. I tested them on 000548, 000549 and 000550 and recorded a deviation for each.
2. **Blinding left files behind.** A directory listing showed `summaries/kim-2022-01.md` and `summaries/kim-2022-02.md`. I did not open them and saw no earlier results.
3. **No rule for a partial result in some criteria.** I used "partially reproduced" where a stated part holds, and said so (fig2a-vertical-scales, fig6be, fig6cf-833khz).
4. **Claims of no difference judged on many uncorrected tests.** One p < 0.05 is enough to fail them (fig5-ns, fig3d). I applied the criterion as written and noted the chance rate.
5. **Choices shared by many claims.** `assumed` is set per claim, but the background and ROI choices affect most monolayer claims. I marked only the outcomes that rest on an open choice.
6. **Caching during development is not covered.** I kept reduced arrays in the temporary directory while developing. The entry itself streams everything.

## 4. Runtime and failures

- The final run took 589 s for the notebook and 606 s in total. Streaming was 8.6 minutes of that.
- **Misplaced electrodes:** the first full run had them in at least two dishes. I corrected the detection by looking at the images. This shifted the numbers, and fig2b and fig4d became reproduced.
- **Stale notebook:** a later run used old notebook text after a failed build. I rebuilt it, and the last two runs give identical results.
- **Unread sources:** the full text of cited references 36 and 44 was not openly available.

The entry is in `entries/kim-2022`, the record is `attempts/kim-2022-03.yaml`, and the handover is in `executed/kim-2022/handover/`.
