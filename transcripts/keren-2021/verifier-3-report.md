# Verifier report, round 3: doi:10.7554/elife.62051 on ds003709 v1.0.0

"Beh [n]" is a cell index in `reproduce_keren_2021_behavior.ipynb`. I re-ran nothing. `docs/protocol.md` is not in the directory, so I worked from your instructions.

The record holds 32 claims: 12 reproduced, 12 partially reproduced, 5 not reproduced, 3 blocked. One outcome carries a `proposed` change, and I reviewed only that one.

| Claim | Current outcome | Proposed outcome | Agree | My outcome if different | Reason |
|---|---|---|---|---|---|
| `primacy-expectation-weight-exceeds-rpe-weight` | reproduced | partially_reproduced | **Yes** | – | Beh [91]: beta_E exceeds beta_R with p < 0.05 in every sample. The size agrees with the paper in only one listed reading, and only if all 78 structured files count as separate people. With one file per participant number, no pooled sample reaches the printed interval, and no sample gives t within 2.6 ± 0.26. |

## Checks behind this

**The numbers derive from the data.**
- Beh [7] builds the three alternative samples from the participant number and file time in each table: 64 first files, 64 later files and 50 numbers used once.
- Beh [91] refits the Primacy model to each sample with the same function as the main analysis, then runs a paired two-sided t-test. Nothing is hard-coded except the printed bounds.

| Structured files used | Three online samples, 80 adaptive adults | With 77 adaptive adults |
|---|---|---|
| All 78 | 0.00803 (t = 6.65), inside | 0.00799, outside |
| First file of each number (64) | 0.00734 (t = 6.11), outside | 0.00729, outside |
| Later file (64) | 0.00696 (t = 5.95), outside | 0.00691, outside |
| Numbers used once (50) | 0.00616 (t = 5.35), outside | 0.00609, outside |

- All 16 poolings that add the adolescents are also outside, at 0.0055 to 0.0072. "One of 24 pooled samples" is therefore correct.
- The figures in the proposal's reason agree with the output.

**The choice was not made to reach the result.**
- I asked for this repeat in round 2, before its result was known. I had estimated about 0.0075.
- All three ways of handling the repeated numbers are reported, and all give the same answer.
- The change moves the outcome away from agreement with the paper.
- The rule has a basis in the paper: "Participants were restricted to doing the task just once" (Materials and methods, the paragraph on the online participants).

**The criterion is applied as written, with one judgment.**
- "Reproduced" needs significance and, "under one reading", t within tolerance or the difference inside 0.008 to 0.059. Taken literally, the 78-file pooling meets this, so the current outcome was defensible.
- The criterion also asks for a test "across participants". Its readings concern which samples are pooled, not whether one number may count twice. Once repeated numbers count once, no listed reading meets the size condition. Direction and significance remain, which is the rule for partially reproduced.

**The argument against the change does not overturn it.**
- Two of the 14 pairs have file times 0.9 and 3.6 minutes apart (Beh [7]), so those numbers may cover two people. The other 12 pairs are 27 to 261 minutes apart, and the files do not settle who did them.
- The 78-file result has almost no margin. By my calculation from the printed values, the summed difference over 226 people exceeds the bound by about 0.007. One average structured participant contributes about 0.016, so removing one typical repeat would put the result outside.
- Keeping both files of only the two overlapping pairs was not run. By my calculation, those two extra files would need differences averaging about 0.08 each to reach the bound, about five times the structured mean. That is unlikely.

**The change is consistent with the other claims.** `structured-primacy-beats-recency` also uses all 78 files, but its outcome holds with the first file of each number, both for the tests and for the medians (Beh [63]). Using the first file therefore does not force a change there.

## Points to report

None of these changes my answer.

1. **Structured task alone.** Its difference is inside the interval for every choice of files (0.0132 to 0.0161, Beh [91]). The proposal's reason does not say so. It is not a listed reading, since the claims file names five samples and this is not one, and its t is 4.5 to 6.3. The notes give only the 78-file value.
2. **Scope of "24 pooled samples".** This counts only the second table of Beh [91]. The pooling of the two structured-adaptive samples, a listed reading, is in the first table and is also outside (0.0030 to 0.0033).
3. **Code variant.** With the deposited package's penalty, which matches the authors' printed weights best (Beh [20]), the four samples pooled give 0.00485, outside. The three online samples pooled were not run under that variant.
4. **Claims file.** I found no misreading of the paper in this claim. The quote, t, p and interval agree with the text. The file does not mention the one-time rule or the three exclusions, and both bear on this claim.
5. **If the change is accepted.** The outcome in the record, the README table and its paragraph on the repeated numbers, and Beh [92] and [99] still say "reproduced" or "proposed" and need updating. The counts become 11 reproduced, 13 partially reproduced, 5 not reproduced and 3 blocked.
