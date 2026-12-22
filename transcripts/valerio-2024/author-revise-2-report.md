I've finished the round 2 revision of `valerio-2024-01`. The entry re-runs from a clean environment with 0 errors, and the conclusions match the new numbers. No outcome changed: 19 reproduced, 6 partially reproduced, 3 not reproduced and 18 blocked. Nothing is committed.

## One change proposed for round 3
**`fig2d-standard-flat-within-sequence`: partially reproduced to not reproduced.** The criterion has no partial outcome and says "not reproduced when any does" depart.
- **For the change:** if the first standard counts, as this record assumes, 4 of 12 groups fall below it. Three still do after a further correction over the 12 groups. Other claims of absence that failed in only some groups are already recorded as not reproduced.
- **Against it:** the drop is small (5 to 10%), and the verifier still finds "partial" the fairer description. The proposal states both.

## Added
- **`figs3-bf-sampling`:** the assumption that CSI and best-frequency rows are the same units is now stated, and the outcome is marked as resting on it. A new check supports it in part: best frequency relates to spontaneous activity and bandwidth more strongly as deposited than under any of 42 row rotations.
- **`fig6h-l6-corticothalamic`:** the stricter reading (light-on CSI above 0) was run over all 2,485 pairings. It gives p = 0.058 and 0.043 under the two best-correlated ones, and p < 0.05 in 0.4% of all.
- **`figs6d-genotypes-similar`:** with realistic spread, the limit for the 16 missing units is 0.410, close to the verifier's estimate of 0.41.
- **`fig6f-icc-unaffected`:** row rotations were also run on units with light-on CSI above 0, and none gives p below 0.11.
- **Findings 4 and 5:** each now has its own notebook cell showing what is missing.

## Corrected
- All five sentences the verifier said went further than the outputs. The "one per unit" wording was also fixed in `entry.yaml`.
- The README and summary now say what the four Figure 6 claims would become under the other reading.
- The round 1 record now includes the two omitted points and warns that its cell numbers are out of date. Cell numbers shifted again in this revision, and the round 2 record says so.

## Not done
- **Reader questions:** none added, because the verifier found no misreading in the passages it compared.
- **Critical findings:** none are rated critical, so there was no review to record.
- **Open from the deposited files:** which Figure 6H rows pair, the light-off CSI of the 16 missing P20 units, and dependence between units of one mouse.
