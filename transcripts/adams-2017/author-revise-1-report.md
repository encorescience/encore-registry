I've worked through all ten points and the "could not check" list in the round-1 report. The entry was re-run with `python tools/entry.py all entries/adams-2017`: 0 check errors, and the notebook passes in about 14 minutes. The final run gave the same numbers as the run that the text and record were written from. Nothing is committed.

**Outcome changes**
- **group-b-subset:** changed from not reproduced to blocked (`metadata_insufficient`), as the verifier said. The Group B dataset (nqmitcsxpd) has no medication records, so the levodopa filter can't be formed. The notebook now quotes the line in the dataset's readme that calls one of its two sets "De-Novo", and shows the readme never mentions medication. Excluding that other set's PD subjects is now labelled as my assumption, not the paper's.
- All other outcomes are unchanged, and the verifier agreed with each of them.

**Fixed while adding outputs the verifier asked for**
- **Group B conversion bug.** The new check of the converted Group B data showed that 819 rows in 78 files have a negative press time (about −1.4e9 s). With pauses over 800 ms kept, that gave a latency of about 1.4e12 ms in most files. These rows are now dropped before latencies are computed, as the dataset's own loader does.
- **Effect on Group B results.** Table 8 now ranges from 44.3% to 75.9% accuracy, with AUC at most 0.635, and still no combination is within tolerance. Fig 9 now has 9 matching readings (4 to 9 over the five seeds), still all from grouping by predicted class.

**Added**
- **Random-feature baseline.** The same pipeline run on 20 draws of random features shows that schemes b, e-b and c are biased upward: median accuracy 78% to 81%, AUC 0.86 to 0.87. One random draw even meets all four Table 7 tolerances. The text now says this.
- **Figs 7 and 9 matches.** Random features give p < 0.01 grouped by predicted class in 118 of 120 Group A readings and in all 20 Group B draws. The notebook and record now say the two "reproduced" matches are not evidence for the paper, and print the size of each predicted group.
- **Other outputs the verifier asked for:**
  - Group B hold and latency quantiles next to Group A's.
  - The share of keys mapped to left, right and space, and kept keys per subject.
  - Per-fold model failures (none with LDA).
  - The 4 readings where the ensemble condition holds (all scheme c).
  - The count of 24 of 27 features at exactly the majority-class accuracy.
  - A version of the under-400-words test that takes the first N letter keys in time order. The outcome is unchanged.
- **Notes on smaller points:** the no-LDA comparison is in effect seven models against eight, since QDA fails without LDA. The O4 point for Group B is now stated. The 2017 scikit-learn defaults I set by hand still differ from 0.19 in one place, QDA's behaviour, which matters only without LDA.
- **Record:**
  - The round-1 verification is recorded for all 15 claims, with the verifier's reasons and my responses.
  - New finding 11 (about the paper) says the Welch tests that group by predicted class are significant by construction. Existing findings keep their order and numbers.
  - The inputs entry now cites the dataset's loader and readme.
- **Reader questions:** new file `questions/adams-2017.yaml` asks a reader whether the Fig 7 and Fig 9 criteria should count the predicted-class grouping.

**Not done**
- No run under scikit-learn 0.19. It can't be installed on Python 3.13, so the remaining difference is recorded as a deviation.
- I didn't add a finding about the negative press times in nqmitcsxpd. That dataset is an outside input to this attempt, not its dataset, and its own loader already removes those rows.
- Untracked files (`.bashrc`, `.idea`, `scripts` and others) are in the working tree. I didn't create them and left them alone; they shouldn't go into the commit.
