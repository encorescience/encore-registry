**Verifier report, round 2: erb-2018-01 (Erb et al. 2019, EBRAINS 1CC5-0BE v1)**

### 1. Outcomes

The claims file has 34 claims: 28 `with_inputs`, 5 `elsewhere` and 1 `dataset`. The attempt record has 34 outcomes, all `blocked`:
- 28 are `metadata_insufficient`. These are the 28 `with_inputs` claims.
- `figs4-myelin-a1` is `data_missing`.
- The 5 human claims are `other`.

No outcome carries `assumed: true`. Cell 25 does name an assumption for a future run: that the macaque runs used the same protocol files as the humans. No outcome here rests on it.

- **28 `metadata_insufficient`: I agree.** Cell 15 shows only `.nii` files, header extensions of 0 bytes, empty `descrip` fields, and no onset or sound-identity files. The notes and the summary also say these claims are blocked by this run's lack of access to Dryad (cells 25, 29). That is the honest framing.
- **`figs4-myelin-a1` `data_missing`: I agree.** Cell 17 shows 187 of 187 files are 4-D runs and none has 0.4 mm voxels.
- **5 human claims `other`: I agree, and withdraw my round-1 `data_missing`.** The data are public on Dryad (cell 24 lists Exp1_S1a–S5b). The block is this run's access: HTTP 401 from the API and 403 from the website (cell 24). The author's protocol reasoning is sound. One gap: these 5 outcomes give no `notebook`/`output` cell, although cell 24 (tagged `sanity`) is what shows the 401/403.

### 2. Sentences the outputs do not support

- **Cell 12:** "The largest first-volume correlations (0.98 to 0.99) are between consecutive runs of one day."
  - Cell 11 shows this only for M1 (run12/run13).
  - The M2 pair is run16/run18 and the M3 pair is run05/run09. Neither pair is consecutive.
  - Only "of one day" holds.
- **Cell 20, finding 3, the Summary (cell 29) and my own round-1 point 4:** "Neither M1's nor M2's deposit is the set the paper reports … So the deposit cannot be read as 'the runs as deposited' are the analysed runs" and "The deposit is thus neither the collected nor the analysed set".
  - The Methods give 60/80/57 as runs *completed*, then say runs with too much movement were discarded, and give no number analysed for M1.
  - So M1's 53 could be exactly the analysed set after the movement exclusion. Nothing printed rules that out.
  - The statement holds for M2 only. 77 is neither 80 nor 60, and the 20 excluded runs are unmarked; even read as the set after the movement exclusion, dropping 20 from 77 gives 57, not 60.
  - I overstated this in round 1 and the author adopted my wording.
- **Cell 10:** "gives about 220 to 235 volumes; the printed lengths are 223 to 245."
  - This is offered as "consistent with the design". train4 (245) is outside the stated range.
  - The random jitter the paper mentions may account for it. As written, the arithmetic does not cover the printed range.
- **Cell 23:** "written by the DICOM converter". Nothing printed shows where the `db_name` field came from. Also, the field printed in cells 8 and 22 begins with a `?` byte, which goes unmentioned. This is minor.
- **README:** "(v1, the only version)". No cell prints the version list; cell 0 only asserts it. This is minor.
- **Record notes, myelin outcome:** "the T2-weighted one in neither". Cell 4 searches the descriptor for "T1-weighted" only, so its lack of T2w is not shown by any output. I believe it is true, but it is unprinted.
- **Record notes, macaque outcomes:** "the human stimulation protocols the paper says were identical".
  - The paper says the design was identical to Moerel et al. 2012/2013 and Santoro et al. 2014, not to Santoro et al. 2017.
  - The Dryad protocols are Santoro et al. 2017's.
  - Cell 25 quotes the paper correctly and treats this as an assumption. The notes should be worded the same way.

Everything else checks against the outputs: the counts (187; 53/77/57), the per-sequence lengths (cell 9), the days (M1 over 11 days, M3 on 3 days), the zero duplicate runs, the TR/slices/voxel size, the centre-of-mass figures (0.35–0.40 mm along y, steps of 0.19–0.44 mm), the 401/403 responses, and the 9BGG-8QU metadata and its 401 (cell 27). The Summary's table matches the record's counts.

**My round-1 reasons in the record:** they are stated faithfully, in my words. `agrees: false` on the 5 human claims correctly records that I had proposed `data_missing`.

### 3. Status of round-1 points

| Point | Status |
|---|---|
| 1. Pinned Dryad inputs not obtained | **Open, and it bears on every macaque conclusion.** It is now stated plainly (cells 25, 29; README). Whether the Dryad Exp1 `.prt` files fit the sequence lengths is still unchecked. |
| 2. `not_runnable` | Resolved (now `other`). |
| 3. Claims file says the paper names no archive for the human data | Passed to a reader (questions/erb-2018.yaml). It is still uncorrected in the claims file, as it should be. |
| 4. Run counts not interpreted | Addressed in cell 20, but overstated for M1 (see section 2). |
| 5. Sibling dataset 9BGG-8QU | Resolved (cells 26–28, `missing_datasets`). |
| 6. Echo time | No change, which is acceptable. |
| 7. Loose `NAME` regex | Resolved: it now uses the backreference `(m\d)/\1_`, and all 187 names parse (cell 8). |
| C. Raw or preprocessed | Partly resolved. Cell 13's centre-of-mass trace is suggestive; cell 14 correctly says it "does not show it". |

What still bears on a conclusion:
- Point 1: whether the macaque claims become testable with the Dryad protocols.
- The M1 overstatement in finding 3 and cell 20. It changes what a later attempt may take as O3(a) for M1.

### 4. Critical findings

No finding is rated `critical`. Findings 1 and 2 (no protocols, no anatomy) are rightly `major`. Finding 3 is fairly `major`, but its statement must be narrowed to M2. Finding 4 (echo time) is rightly `minor`. None of them shows data that are wrong in an undetectable way.
