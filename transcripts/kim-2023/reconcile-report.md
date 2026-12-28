The reconciliation block is in `attempts/kim-2023-05.yaml`, and `python tools/entry.py check entries/kim-2023` reports 0 errors. The only file I changed is the record. The `tools/` changes were already there before this run. Nothing is committed.

**1. Blind: yes.** The audit printed 6 lines, and none of them shows an earlier attempt:
- links to encorescience.org in the repository README the author read;
- the protocol's link to pilot-notes;
- this run's own GitHub Actions URL.

The transcripts never name kim-2023-01 to -04, run `git log` or `git show`, or use the web tools.

**2. Earlier findings**

| kim-2023-04 | Problem | Status | Now |
|---|---|---|---|
| 1 | BPAE-03 and BPAE-18 are the same image | still_present | 1 |
| 2 | 1 Hz dish 04 filed as both co- and cross-directional | still_present | 2 |
| 3 | BPAE-13 is the same image as the 000633 paired-pulse file, with the wrong description and start time | still_present | 4 |
| 4 | 000633 single-pulse file has a 000632 description and start time | still_present | 5 |
| 5 | 000632 files say "triangular array" | still_present | 5 |
| 6 | group sizes differ from the paper's n = 6 | still_present | 3 |
| 7 | 5 distinct 1 Hz controls against n = 3 | still_present | 10 |
| 8 | strobe rate of 40 MHz and 300 frames | still_present | 8 |
| 9 | 000634 location of each file not stated | still_present | 9 |
| 10 | no pixel size, electrodes or ROIs | still_present | 6 |
| 11 | question: which files are Cell 1 and Cell 2 | still_present | 12 |
| 12 | question: which electrode is E1, how the region was outlined | still_present | 12 |
| 13 | question: background and ROI angles | still_present | 11 |

Every earlier finding is reported by a finding of kim-2023-05, so no `earlier_findings.ipynb` was needed. Finding 12's note says that the new attempt does not ask again how the electroporated region was outlined.

**3. New findings:** 7, the stitched two-channel image is stored as an ImageSeries of 2-pixel-wide frames.

**4. Outcomes that differ**
- **fig2-60-fold-co-counter**: partially_reproduced before, not_reproduced now. Cause `label`, confidence medium. Both measure below 60 +/- 6: 37.4 before and 45.1 now under reading (a). The earlier attempt called the effect present but weaker; this one did not. The numbers differ through the 833 kHz fold at 180 degrees (11.82 against 13.61), from slightly different background discs and image scale. I left `supports` out, because the new attempt's value reaches 57.8 or 111.0 under other background regions.
- **fig4-comet-shape**: reproduced before, partially_reproduced now. Cause `label`, confidence high. Both attempts find the half-maximum reading fails and the quarter-maximum reading holds. The earlier attempt took the quarter maximum as an assumption, which is the protocol's rule when readings disagree. This one recorded the split as partial, at its first verifier's request. I left `supports` out, since the outcome depends on a threshold the paper does not give.

**5. What did not fit the protocol**
- **The earlier entry was hard to reach.** The checkout is a shallow clone with one commit, and `earlier-entry/` was empty. The prompt's recipe (`git log -1 -- attempts/kim-2023-04.yaml`) gives 07bb034, which is this attempt's own latest commit, so it holds the new entry. I found the earlier entry in commit 2de35f4 on `attempt/kim-2023`, using a separate blobless clone under `$TMPDIR`, and copied its notebook, helper, README and entry.yaml into `earlier-entry/`. A first `git fetch` inside the repo timed out, and the retry was refused by sandbox locks on `.git/config`.
- **The earlier attempt was not verified.** kim-2023-04 was committed by an author run marked "author (failure)" on 2026-12-09, and its record has no `verifications` block. That contradicts the prompt's "both have been through their verification rounds". Its notebook in that commit also appears to have no saved outputs, so I compared against the numbers in its record.
- **The protocol's rule for split readings was applied differently.** When readings give different outcomes, the protocol says to adopt one as an assumption or block the claim. kim-2023-05 recorded the comet-shape split as partially_reproduced, an option the rule does not name, and its verifiers agreed.
