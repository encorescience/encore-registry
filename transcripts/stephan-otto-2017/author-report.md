The attempt on Stephan-Otto et al. (2017) is written, run from a clean environment and handed over for verification. Of 30 claims, 16 are reproduced, 4 partially, 9 not reproduced and 1 blocked. `entry.py all` passed with 0 errors. Nothing is committed or pushed, and I did not verify my own work.

## 1. Outcomes

"Assumed" means the outcome rests on a reading the paper leaves open.

| Claim | Outcome | Assumed |
|---|---|---|
| recall-scores | reproduced | |
| rt-false-memories-longer | reproduced | |
| imagery-subgroups | reproduced | |
| imagery-correlates-with-proneness | reproduced | |
| imagery-lower-than-norm | blocked (data missing) | |
| table1-pictures-over-words | reproduced | yes |
| table1-words-over-pictures | not reproduced | yes |
| table1-encoding-pictures-loc | partially reproduced | yes |
| table1-encoding-words-none | reproduced | |
| table1-encoding-words-over-pictures | partially reproduced (2 of 4) | yes |
| table1-false-memory-none-over-ww | reproduced | |
| table1-false-memory-over-pp | not reproduced | yes |
| table2-imagery-correct-none | not reproduced | yes |
| table2-imagery-wp-ww | not reproduced | yes |
| table2-imagery-wp-pp | not reproduced | yes |
| encoding-hallucination-none | reproduced | |
| encoding-delusion-none | not reproduced | yes |
| table3-recall-pp-pw | partially reproduced (1 of 5) | yes |
| table3-recall-pp-ww | partially reproduced (2 of 3) | |
| table3-recall-ww-none | reproduced | |
| table3-recall-false-none | reproduced | |
| table4-imagery-pp-ww | not reproduced | |
| table4-imagery-correct-none | reproduced | |
| table4-imagery-wp-ww | not reproduced | yes |
| table4-imagery-wp-pp | not reproduced | |
| recall-hallucination-none | reproduced | |
| recall-delusion-none | reproduced | |
| scores-not-associated-with-imagery | reproduced | |
| table5-imagery-slower-false-memories | reproduced | |
| table5-other-response-times | reproduced | |

Three of these are fragile:
- **encoding-delusion-none:** one cluster passes at T = 3.0 (p = 0.030), but none does at T = 3.1 (p = 0.21).
- **table3-recall-pp-pw:** its one cluster passes at p = 0.0495, and disappears if sub-24's recall run is left out in place of sub-21's.
- **table4-imagery-wp-ww:** with 3.5 s events and the non-verbal auditory score, all five regions are found under one matching rule and three to five under the other.

## 2. Dataset, assumptions and questions

**Dataset findings**
- **Event clock (critical):** the images fit the events best about 4 s earlier than the files say, in 24 of 26 participants at encoding. At recall this holds only for the group.
- **Short run (major):** sub-02's recall run stops before the last 7 trials. Other runs have 265 or 267 volumes, and what was removed is not described.
- **Excluded runs (major):** nothing marks the three runs the paper left out.
- **Missing behaviour (major):** there are no trial response times, encoding answers or label descriptions.
- **Minor:**
  - sub-13 has a false-memory response time but no false memories.
  - Trials start every 5.84 s on average, where the paper says 6.68 s.
  - The sidecar's echo time is ten times the paper's, and its multiband factor contradicts its slice times.
  - sub-11's recall run has unexplained signal steps of about 4%.

**Assumptions**
- The claims file's (a) readings decide where readings differ: impulse events, SRI24 space, unequal variances, matching by atlas label, and the summed auditory score.
- The runs left out are sub-23 at encoding, and sub-02 and sub-21 at recall.
- The 4 s shift is inferred from the images. The notebook also shows results with the times as given and with the other candidate runs.

**Questions for the paper's authors**
- Were events modelled as impulses or as 3.5 s?
- Which auditory score was the covariate?
- Which runs were left out?
- Which template was used, and at what voxel size?
- Which volume do the event times count from?

**Question for a reader:** should the non-verbal auditory score decide in place of the sum? Table 5 matches to within 0.01 only with that score. It would change four outcomes: table2-imagery-correct-none and encoding-delusion-none to reproduced, and table2-imagery-wp-pp and table4-imagery-wp-ww to partially reproduced.

## 3. Where the protocol was unclear or missing something

1. **When the data settle a reading the claims file decides otherwise.** The protocol doesn't cover this. I followed the file, showed every reading and asked a reader.
2. **Absence claims with open readings.** Absence is judged once, but the protocol doesn't say when that counts as assumed. I marked it assumed where any reading gave a different outcome.
3. **Undocumented exclusions.** Nothing says how to treat them. I inferred the runs from the paper's subgroup sizes, treated that as an assumption, and ran the alternative.
4. **Software that can't be installed.** There is no guidance for tools such as SPM8 under MATLAB. I wrote a Python port and recorded it as a deviation.
5. **Numerical sensitivity.** The seed rules cover random draws, not rounding. I made the fits stable across thread counts and reported how close the marginal results are.
6. **Reading files by `urls[0]`.** This returned HTTP 500 for the dataset's README. I read the same file, with a matching hash, from the snapshot address and the GitHub mirror.

## 4. Runtime and failures

- **Runtime:** the final clean run took 16 minutes, above the protocol's ten-minute aim but well under its limit of sixty.
- **First full run:** it took 58 minutes because parallel processes competed for CPUs. Fixed.
- **Second full run:** checking it showed small numerical drift between runs. The fix changed one outcome, encoding-delusion-none, from reproduced to not reproduced. I kept the change, since the fix was made before I saw its effect. The final run then matched my separate development run on every claim's numbers.
- **SRI24 atlas:** its home page blocks scripts, so I used a public GitHub mirror.
- **Denied command:** one attempt to read a saved tool output was refused. I fetched the metadata again from the archive.

The entry is in `entries/stephan-otto-2017/`, the record is `attempts/stephan-otto-2017-01.yaml`, and the reader question is `questions/stephan-otto-2017.yaml`. The handover is in `executed/stephan-otto-2017/handover/`, which git ignores.
