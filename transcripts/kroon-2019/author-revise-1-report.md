I left all outcomes as they were. The verifier gave the same outcome as the record for all 27 claims, so none changed. Three of the four Allen expression outcomes are now marked `assumed: true`, because the answer depends on which reads go into CPM. The entry was re-run with `python tools/entry.py all entries/kroon-2019`: 0 errors, and the notebook passes in 245 s.

**What I added or corrected**
- **Point B1 (how CPM is computed).** The helper (`kroon2019.py`) now also computes CPM from exon reads only, and the notebook runs every expression claim both ways. The paper says only "counts per million (CPM)". Here is what exon-only counts give:
  - **fig2h-grm-in-sst:** not reproduced instead of partially reproduced. The median CPM in SST nuclei is 0 for both genes.
  - **fig3g-grm-in-l1:** reproduced instead of not reproduced, but only for the L1 PAX6/LAMP5 group and narrowly. GRM5 is detected in 0.507 of those nuclei, against a limit of one half.
  - **fig5c-grm-in-pyr:** partially reproduced instead of reproduced. GRM5 is detected in 0.740 of nuclei, below the 0.9 for "virtually all". The verifier had expected fig5c not to move.
  - **fig4d-grm-in-pv:** reproduced either way.

  I kept exon plus intron as the adopted reading. The notebook now prints the Allen release's readme, which counts "intron and exon counts included" for its CPM and uses exon counts only for FPKM. I updated the notes and deviations of the four claims, the notebook's conclusions and summary, and the entry README. The open finding to the paper's authors (finding 6) now asks which counts they used.
- **Point B2 (weak criteria).** I added `questions/kroon-2019.yaml` with two questions for a reader. One asks whether "rarely" in fig3g means few nuclei with any GRM1 read or a low GRM1 level. The other asks whether "strong" in fig2h should be more than a median above zero. The claims file is unchanged.
- **Point B3 and output C2.** The notebook now lists every inhibitory cluster with the marker it is grouped by. The 134 nuclei with a GAD1 marker are left out of the PAX6/LAMP5 group, and only fig2h(b) uses that group, which fails on PVALB anyway.
- **Verification record.** Round 1 is recorded under `verifications` in `attempts/kroon-2019-01.yaml`, with the verifier's reasons and my response for each claim. The record passes its schema check.

**What I did not do**
- Points B4 and B5 needed no change. The layer variant for fig2h was already shown.
- Point C3 (which Allen release the paper used) can't be settled from the paper. It stays in finding 6 as a question for the authors.
- There were no findings rated critical to review, since that happens in round 2.
- Nothing is committed. Some untracked dotfiles and directories (`.bashrc`, `.idea`, `scripts`, and others) appeared at the repository root during the session. I didn't create them and they aren't part of this attempt, so they should not be committed.
