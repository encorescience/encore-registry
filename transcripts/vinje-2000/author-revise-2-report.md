The round 2 revision of `vinje-2000-01` is done, and no outcome changed. One claim is partially reproduced (at 4x only) and 19 are blocked. The verifier agreed with all 20 outcomes, so nothing is proposed for a third round. The entry was re-run from a clean environment in 75 s, the entry check reports 0 errors, and all earlier numbers came out the same.

**Outcomes**
- `fixation-average-lowers-sparseness` is now marked `assumed: true`. It rests on three choices the paper leaves open:
  - fixations are found from the movies;
  - sizes are assigned to the nearest nominal size;
  - peak latencies are measured from the movies.
- The deviations now state each assumption, and the finding with questions for the paper's authors asks about all three.

**Corrected text**
- **Few repeats:** they explain the high frame-based sparseness only in the 16 later cells, which are probably not the paper's. The 24.3-point drop in the most paper-like sample now stands beside the 19.7.
- **Arithmetic argument:** it is now limited to the case where it holds exactly, and the exceptions are named.
- **Seeds:** the conclusion gives the range over five seeds, not one value.
- **Minor points:** I fixed the README runtime and its missing claim, and the notes for `fig4-example-neurons`, `fig4-diverse-ncrf-domains` and `ring-control`.

**Added outputs**
- **Repeats and cell group:** a new cell splits the 4x sample by both. With 10 or more repeats, S is 70.5% in the earlier cells and 49.3% in the later ones, close to the verifier's estimates of 70.6 and 49.0%.
- **Critical finding (r0217B):** the verifier agreed with the rating.
  - The cell now measures the file's shape and how far each trial extends.
  - Each of the 20 non-identical trials follows the patamonks response more closely than the file's own trials (20 of 20). The finding says these 20 are inferred.
  - The stored average is shown to include the foreign trials.
- **Data checks:** new outputs cover:
  - missing response and stimulus files, counted separately (19 of each);
  - a search of the summary fields for the missing conditions;
  - the text of `CONDITIONS.txt`;
  - the grating sizes, and a test that each grating movie holds one grating, not a compound one.

**Not done, and why**
- The verifier's round 1 reason with the outdated cell number is kept as written; my response there names the current cell.
- The finding does not cite cell 16, because its own cell now shows the stored-average result.
- No question was added for a reader, since the verifier found no misreading in the claims file.
- The new cell moves every cell after 25 up by one. The round 2 record says its cell numbers refer to the notebook the verifier read.
