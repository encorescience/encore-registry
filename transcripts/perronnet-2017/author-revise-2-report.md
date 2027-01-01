The round-2 revision of `perronnet-2017-01` is done. No outcome changed and I propose no change, so no third round is needed. The final `entry.py all` run passed with 0 errors in 22 minutes, and the outcomes and conclusions match its output.

**Outcomes**
- The verifier agreed with all 35: 9 reproduced, 3 partially reproduced, 19 not reproduced and 4 blocked.
- **`fig6-nf-above-mipre` depends on one participant.** This came from the verifier's point about xp102, whose EEG-NF image is missing; the verifier did not expect it to matter.
  - Without xp102, the claim would be partially reproduced under four registration seeds and reproduced under the fifth.
  - The missing run does not seem to be the reason. With every participant's region picked without that run, the claim is still not reproduced under any seed.
  - I kept the verified outcome because the paper's test includes xp102. The conclusion, summary, README and record all state the dependence.

**Corrected**
- **Summary:**
  - "No added value of NF" is now limited to the main analysis, with the significant p-values for bimodal NF against MI_post.
  - It now says that the paper's NF2 EEG laterality result was not reproduced.
- **Conclusions:**
  - The fig4 claims now say that empty maps tell little about the paper.
  - The other incomplete sentences the verifier listed are completed, including the 8–30 Hz result for imagery without NF.
- **Smaller fixes:** the README's running time, the registration description, and findings 3 and 6.
- **Round-1 record:** the verifier's labels, a marked cut, and problems 4 and 10 are restored under the claims they concern.

**Added**
- Each post-hoc fMRI claim that the xp102 gap touches is now tested in three more ways: without xp102, without each other participant, and with every region picked without the EEG-NF run.
- The EEG score filter is now read from all 30 NF runs, and it is the same in each.
- The notebook also prints the dataset README's wording, the memory used and how much of the template each brain covers.

**Not done**
- There is no reader question, because the verifier found no misreading in the claims file.
- There is no review of critical findings, because none is rated critical.
- Nothing is committed. `git status` also lists untracked placeholders such as `.bashrc`, `.mcp.json` and `scripts`. The sandbox made them, so they should not be committed.
