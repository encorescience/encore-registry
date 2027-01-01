I've finished the round 1 revision of `kim-2022-03`. Five of the 25 outcomes changed, all to not reproduced. The full clean run passed in 455 s, the entry check gives 0 errors, and every conclusion was compared with the new outputs. Nothing was committed.

The outcomes are now 6 reproduced, 4 partially reproduced, 14 not reproduced and 1 blocked.

## Outcomes that changed

The main cause is the background rule (problem 1). The paper takes the background "within the electrodes' footprints", in the plural. My reason for using only the lower footprint held only for microsecond dishes.

Nanosecond dishes now use the mean of both footprints, which agree there (median ratio 1.05). Microsecond dishes keep the lower one, because one footprint is stained in 13 of 14 of them. I made this change knowing the results of both rules, and the notebook says so.

| Claim | Before | Now | Why |
|---|---|---|---|
| `fig2b-exponential-same-slope` | reproduced | not reproduced | Exponential better for 3 of 5 amplitudes; the 50% case is a tie (3333 against 3332) |
| `fig2c-inhibition-flat-above-8-7` | reproduced | not reproduced | p = 0.041, was 0.066 |
| `fig4d-1200ns-tenfold` | reproduced | not reproduced | 11.1%, was 11.0%; the limit is 11% |
| `fig6cf-833khz-thirtyfold` | partial | not reproduced | 4.8%, level with 100 kHz (5.0%); agrees with the verifier |
| `fig2a-vertical-scales` | partial | not reproduced | The 75% limit fails under every reading; agrees with the verifier |

The first three now differ from the verifier's round 1 outcomes. They are close calls, and the conclusions name the readings that would reverse them.

## Added or corrected

- **Pole region (problem 2):** `fig7-charging-time-constant` stays not reproduced, marked as resting on an assumption. The 8-pixel depth now has support from the images, because the membrane band peaks 7 to 9 pixels inside the outline. A 4-pixel rim would still reproduce the claim.
- **Pulse onset and 25-point fits (problem 3):** these were run for every pole reading and do not change that outcome.
- **`fig2c-weaker-at-6-7` (problem 4):** stays reproduced on the criterion's pooled test. With one value per dish, the 50% case gives p = 0.045 and misses 0.01.
- **`fig5-ns-symmetric-along-aa` (problem 9):** its one failing comparison rests on the damaged dish. Without that dish, none of 24 fails.
- **Other points:**
  - Microsecond ROI selection now follows the criterion.
  - Per-dish and per-cell tables are added.
  - The assumed cathode, low power, and the overlap of 833 kHz with one session are stated.
- **Question for a reader:** `questions/kim-2022.yaml` asks whether 425 data points means 25 points per segment and 17 cells.

## Not done

- **Cited strobe methods paper (ref. 44):** I could not open its text. A search summary mentioned a 3-pixel circle at the pole, so I ran that as an unconfirmed variant. It does not decide any outcome.
- **Two of the verifier's remarks on the claims file:** I did not send these to a reader, because they are not misreadings of the paper. They are the listing of Figs. 3 to 6 under 000489 and the missing partial grades.
- **Critical finding (wrong YO-PRO-1 channel in 000489):** it stays rated critical with updated numbers. The verifier reviews it in round 2.
