The verifier agreed with all 10 proposed changes. All 10 are applied and no proposals stand. The final clean run passed in 64.5 minutes with 0 check errors. Apart from timings, its printed output is identical to the run the verifier reviewed. Nothing is committed.

## Outcomes changed

| Claim | Was | Now | Same in the round 2 notebook and the noise run? |
|---|---|---|---|
| `fig3e-ko-spontaneous-decrease-p16` | reproduced | not reproduced | no, both differ |
| `fig4c-responsive-vrc-low-velocities-p21` | reproduced | partially | no, both differ |
| `table1-threshold-same-p16` | not reproduced | partially | noise run differs |
| `table1-threshold-lower-ko-wd-p21` | not reproduced | reproduced | round 2 notebook differs |
| `fig5d-wt-recruitment-p21` | not reproduced | partially | no, both differ |
| `fig5g-ko-responsive-vrc-increase-p21` | not reproduced | partially | no, both differ |
| `fig5-ko-wd-weaker-low-velocities-p21` | partially | not reproduced | yes |
| `fig6a-fs-overall-vrc-ko-p16` | reproduced | not reproduced | yes |
| `figs2c-ko-bw-vrc-same-p16` | partially | reproduced | noise run differs |
| `figs2e-wt-bw-vrc-same-p21` | reproduced | partially | no, both differ |

The counts are now 18 reproduced, 11 partially and 22 not, plus the label link, which holds. Only two of the ten changes are stable. The notes and conclusions say so for each claim, and the README and summary list all 12 claims that rounding noise changes.

## Corrections the verifier asked for
- **Threshold values:** `table1-threshold-lower-ko-wd-p21` now records 453.3 and 346.7, the values of the reading that decides it.
- **"Same units on every processor":** the README and notebook now say what was tested: 600 deflections of one recording, the main sort and one emulated older processor. My round 2 responses still have the old wording, and the round 3 record points this out.
- **Run time:** the README now says about an hour.

## Re-running the entry
- **The exact command you gave failed:** the sorting cell passed the default limit of 60 minutes a cell.
- **What passed:** I ran it again with `--max-minutes 120 --timeout 7200`, the limits the registry's own check uses. The README now gives these.
- **Code changes since the verified run:** only two docstrings in `wd.py`; the analysis code is the same.
