I added the `reconciliation` block to `attempts/liu-2025-02.yaml`. `python tools/entry.py check entries/liu-2025` gives 0 errors, and the record validates against `schemas/attempt.schema.json`. Nothing is committed, and the blind attempt's outcomes, statements, notes, claims file and notebooks are unchanged.

**1. Blind: yes.** `tools/blind.sh audit liu-2025` printed only links in the standard prompt (the pilot-notes link and the site description) and the author writing its own `liu-2025-02` record. Nothing in the author transcripts reads an earlier attempt's record, entry or results.

**2. Earlier findings.** All 13 are reported again by the new attempt, so `earlier_findings.ipynb` was not needed.

| Earlier | Problem | Status | Now |
|---|---|---|---|
| 1 | Three mice, stroke type and which is in the paper not recorded | still_present | 2 |
| 2 | Three sub-003 entries stamped 1.5 h, not labelled | still_present | 3 |
| 3 | Time stamps in "seconds" hold hours | still_present | 4 |
| 4 | Maps not registered across sessions | still_present | 6 |
| 5 | "R" series holds R^2 | still_present | 8 |
| 6 | Units "a.u."; tau, Rho meanings not stated | still_present | 8 |
| 7 | FSD beta fixed at 0.6992, not 0.72 | still_present | 7 |
| 8 | sub-002 contrast lacks 0.5 h | still_present | 5 |
| 9 | Oblique, phantom, OCT and code missing | still_present | 1 |
| 10 | Core ROI boxes not given | still_present | 9 |
| 11 | Registration of maps not stated | still_present | 10 |
| 12 | Figure 2 masks, mouse and session not given | still_present | 9 |
| 13 | Which mouse is in Figure 3, which 1.5 h recordings | still_present | 10 |

**3. New findings:** 11 (the deposited SSD maps cannot be exactly recovered by refitting the deposited contrast).

**4. Outcomes that changed**

| Claim | Earlier → now | Cause | Confidence |
|---|---|---|---|
| fig2c-rho2-means | not_reproduced → partially_reproduced | reading | medium |
| fig3b-permanent-ssd-fourfold-1h | blocked → reproduced | reading | high |
| fig3d-permanent-ssd-half-baseline | blocked → reproduced | reading | high |
| fig4a-transient-fsd-reduced | reproduced → partially_reproduced | label | high |
| fig4b-transient-ssd-falls-then-recovers | reproduced → partially_reproduced | label | high |

- **fig2c:** the choice is which mask stands in for the hand-drawn vessel pixels. On the same mask, sub-003's vessel mean is 0.0250 earlier and 0.0251 now, both just outside the band. The new attempt's band-passed mask gives 0.0260 and 0.0386, both within tolerance.
- **fig3b and fig3d:** the choice is which female mouse is the paper's permanent-stroke mouse. The earlier attempt left it open and recorded the claims as blocked; the new one took sub-001. The sub-001 numbers are about the same in both (for example 0.182 to 0.238 against 0.180 to 0.218 at 1 h).
- **fig4a and fig4b-falls:** the numbers are nearly identical (for example 0.116 to 0.182 against 0.106 to 0.187; 9.6% against 0.0995). The new attempt downgrades to partial: for fig4a because the box is placed on the maps it tests, for fig4b because the two thresholds disagree and the registration is uncertain.

I left `supports` out on all five, because each depends on a mouse, mask or box that the data cannot settle.

**5. What did not fit the protocol**
- **The earlier entry had to be recovered from history.** The checkout was a one-commit shallow clone and `earlier-entry/` was empty. I fetched the history of `attempt/liu-2025`. The only commit there that touches `attempts/liu-2025-01.yaml`, apart from the latest one, is 79873b58 ("author (failure)", 2026-12-09), and the record is unchanged since then. So I took the earlier entry from that commit, and its verification-round commits are not in the fetched history.
- **I emptied `earlier-entry/` again.** I had copied the earlier entry into it, but the folder is not in `.gitignore`, so I removed the files to keep them out of the workflow's commit.
- **The record moved after the author run.** Revision rounds changed it: there are now 11 findings and five differing outcomes, where the author-run version had 10 findings and four differing outcomes. I worked from the current file.
