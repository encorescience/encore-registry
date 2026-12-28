I've revised the attempt for every point in the round-1 report. Re-running `python tools/entry.py all entries/erb-2018` passed (0 errors, about 2.3 min), `check` passed, and the record is valid against its schema. All 34 claims are still blocked, since no claim could be tested.

**Changes in the outcomes**
- **The 5 human-only claims:** the blocked reason changed from `not_runnable` to `other` (no access to Dryad in this run). I did not use `data_missing`, which the verifier asked for. The protocol never allows it for a claim whose data are deposited elsewhere, and these data are public on Dryad. I recorded the verifier as disagreeing on these five, with this reply.
- **The other 29 claims:** no change. The verifier agreed with each.

**What I added or corrected**
- **Dryad (problem 1):** the files still could not be downloaded. The notebook now shows the API's 401 and the website's 403. It says the macaque claims are blocked by this run's lack of Dryad access as well as by what the dataset lacks. It also sets out the comparison a later run with the files should make: each macaque sequence's run length (243, 223, 232, 245, 235, 238, 233 and 233 volumes) against the Dryad protocol files. The notes of the 28 claims blocked as `metadata_insufficient` now say this.
- **Claims file (problem 3):** I added a question to `questions/erb-2018.yaml` asking whether the human claims should name the Dryad deposit as their location. The claim itself is unchanged.
- **Run counts (problem 4):** a new cell, and finding 3, now say the deposit is neither the collected nor the analysed set of runs. So "the runs as deposited" cannot stand for the analysed runs, and M2's 60 runs cannot be picked as the paper's "20 lowest of 80" from the 77 deposited.
- **Second EBRAINS dataset (problem 5):** 10.25493/9BGG-8QU is now in the notebook, from its public metadata. It belongs to the same project, its description names Erb et al. 2019, and its file list answers 401 (controlled access). I listed it under `missing_datasets` and mention it in finding 1.
- **File-name pattern (problem 7):** the helper now requires the monkey in a file name to match its folder. All 187 runs still parse.
- **Raw or preprocessed (not checked by the verifier):** cell 13 now tracks the centre of the bright voxels through one run per monkey. It moves 0.35 to 0.40 mm along one axis over a run and up to 0.19 to 0.44 mm between volumes. That is consistent with head motion left in the data, but it does not prove the runs are uncorrected.
- **Round 1 recorded:** it is under `verifications`, with the verifier's reasons for each claim and my replies. The README, the notebook's header and its summary now match these results.

**What I did not do**
- **Echo time (problem 6):** no change, since the verifier found the wording right.
- **Dryad protocol comparison and the test fit:** not done, because the files cannot be downloaded without a Dryad token.
- **Contents of 9BGG-8QU:** not checked, because seeing them needs an EBRAINS account and granted access.
- **Critical findings:** none to record. No finding is rated `critical`, and this is round 1.
- **Stray files:** `git status` shows untracked files (`.bashrc`, `.profile`, `.idea`, `scripts` and others) that I did not create. I left them alone.

The paper should be listed on EBRAINS 10.25493/9BGG-8QU, which its authors deposited for this paper. It is controlled access, so a later attempt can use it only if someone with an EBRAINS account is granted access.
