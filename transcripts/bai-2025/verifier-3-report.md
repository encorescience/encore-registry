# Verifier report, round 3

The attempt record holds 30 outcomes, and two carry a `proposed` entry. **I agree with both.**

| Claim | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|
| `fig2c-occurrence-a-decrease` | not_reproduced | Yes | – | The criterion needs SD lower with p < 0.05. Under the claim's own seed t = 1.86, p = 0.067. Its next four seeds also miss (p = 0.051 to 0.076), and 29 of all 31 seeds give not reproduced (cell 51). Correction can only raise these p-values. |
| `mood-change-no-correlation` | not_reproduced, `seed_sensitive` kept | Yes, narrowly | – | The criterion says not reproduced when a class B parameter is significant with PANAS-PA. Under the claim's own seed, coverage of B has r = -0.33, p = 0.048, n = 36 (n from cell 99). Three of its own five seeds give this outcome (cell 51). |

## Checks common to both

- **The numbers derive from the data.**
  - Cell 51 re-clusters the cleaned recordings, backfits the grand mean maps, and applies the same `evaluate` function as the main reading (cell 48). No result is typed in.
  - I read the code but did not re-run it.
  - I recomputed p from the printed t (assuming 64 degrees of freedom) and r (n = 36). They match within rounding.
- **The criteria are applied as written.** The rules in cell 48 match the claims file for both claims, including the order of the mood rule: a class B hit with PANAS-PA decides before any other hit.
- **The seed was not picked for its result.**
  - It is `zlib.crc32` of the paper key and the claim id (cell 1), so it leaves no free choice.
  - The rule was applied to all 18 microstate claims in the cell, and 16 keep their outcome.
  - The other reading choices are those of the main reading, unchanged.
- **Two things I could not check.**
  - `docs/protocol.md` is not in my materials. That the protocol lets a claim's own seed decide rests on the record and the notebook.
  - "This rule was fixed before these runs were made" is a statement in cell 51 that no output can show. The author already knew the results under the shared seed.
- **My agreement does not depend on the protocol rule alone.** The majority-of-seeds rule I used in rounds 1 and 2, applied to each claim's own five seeds, gives the same two outcomes.
- **Claims file:** I found no misreading of the paper in either claim.

## `fig2c-occurrence-a-decrease`

- **Other support for the change:** all 100 starts together (p = 0.066) and the stricter cleaning (p = 0.097) also miss (cell 65). This is the outcome I gave in rounds 1 and 2.
- **It is a near miss, not evidence of no change.**
  - The fall is in the paper's direction under all 31 seeds (lowest t = 0.88, cell 51).
  - It is significant under all five shared seeds in three variants: without sub-06, among the 51 participants whose names needed no correction, and with the names as stored (cell 65).
  - The notes say this, but the `proposed` reason does not. The notes should keep it if the change is made.
- **`seed_sensitive`:** the claim's own five seeds agree, so dropping the mark is consistent if the protocol defines it by those five. The notes should still say that 2 of the 31 seeds reproduce the claim.

## `mood-change-no-correlation`

- **Change from round 2:** I then agreed with reproduced, because three of the five shared seeds had no hit. The claim's own seeds were not available. Three of those five now have a class B hit with PANAS-PA.
- **It is at the threshold.**
  - At n = 36, |r| must exceed about 0.329, and the deciding value prints as -0.33.
  - The second seed prints p = 0.050 but is counted as significant, so the unrounded value is below 0.05.
  - All 31 seeds split into 14 not reproduced, 12 reproduced and 5 partially reproduced. No outcome has a majority, so `seed_sensitive` must stay.
- **Evidence on both sides (cell 99):**
  - *For not reproduced:* all 100 starts (p = 0.042), the stricter cleaning (p = 0.029), and all five seeds among participants whose names needed no correction.
  - *Against:* only 1 of the 48 readings gives not reproduced; 28 give partially reproduced and 19 reproduced. With the names as stored, all five seeds give reproduced. Without sub-06, four of five give partially reproduced.
  - The `proposed` reason lists only the first group. The notes give both.
- **It is weak evidence against the paper.** The test is one of 24 without correction, and about one is expected below 0.05 by chance. It uses 36 participants because 31 PANAS scores are overwritten. The conclusion should not present it as an established link between mood and class B.

## Points to fix, none changing an outcome

1. Cell 51 finds label conflicts in the grand mean maps of 2 of its 26 clusterings but does not say which seeds. If one belongs to either claim's own seeds, its class labels are less certain. Print the labels per seed.
2. If both changes are accepted, the counts become 16 reproduced, 1 partially reproduced, 12 not reproduced and 1 blocked. They are now 18, 1, 10 and 1.
3. These places would then need updating:
   - the outcome and notes of both claims in the record;
   - the README table and its paragraph on the two outcomes;
   - cells 0, 52, 66, 100 and 121.
4. The main values shown for both claims (t = 2.09, p = 0.040; smallest p = 0.052) come from the shared seed. They should give way to the own-seed values, or be labelled as the shared seed's.
