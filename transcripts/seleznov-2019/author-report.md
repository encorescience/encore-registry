The run is finished: all 26 claims have an outcome, the record is in `attempts/seleznov-2019-01.yaml`, and the handover package is in `executed/seleznov-2019/handover/`. Seven claims are blocked, one finding is rated major, and no reader questions were asked. Nothing is committed.

**1. Outcomes** (groups taken as the 12 subjects with the fewest subtractions; see 2)

| Claim | Outcome |
|---|---|
| groups-task-performance | reproduced (12 lowest-ranked: means 7.16 and 22.84, SDs 3.76 and 7.13) |
| dfa-orders-converge | not reproduced |
| rest-psd-g-theta | partially reproduced |
| rest-psd-beta-groups | not reproduced |
| rest-coherence-groups-similar | reproduced |
| rest-dfa-g-near-half, rest-dfa-b-theta, rest-dfa-b-beta | blocked (methods_underspecified) |
| count-psd-g-theta1 | partially reproduced |
| count-psd-g-theta2 | not reproduced (falls at 13/19 sites, but rises significantly at Fp1) |
| count-psd-g-beta1 | partially reproduced (not reproduced with the dataset's own labels) |
| count-coh-g-theta1 / theta2 / beta1 / beta2 | not / partially / not / partially reproduced |
| count-dfa-g-theta, count-dfa-g-beta, count-dfa-b-theta, count-dfa-b-beta | blocked (methods_underspecified) |
| count-psd-b-theta | partially reproduced (only under the claims file's group-G reading) |
| count-psd-b-beta | not reproduced |
| count-coh-b-theta | partially reproduced |
| count-coh-b-beta | not reproduced (partially with the dataset's own labels) |
| dfa-largest-during-count, dfa-g-stronger-theta-right, rest-low-correlation-most-areas | not reproduced |

All coherence outcomes are the same under the five seeds. Every claim that uses the groups is marked `assumed: true`.

**2. Dataset, assumptions, questions**
- **Group labels (major):** the `Count quality` column splits the subjects 10 B / 26 G, but the README and the paper say 12 / 24. Taking the 12 lowest by `Number of subtractions` matches the paper's sizes, means and SDs. It moves Subject16 and Subject35 from G to B. I adopted this as an assumption and show the label grouping as a variant throughout.
- **Minor problems with the description:**
  - The README says a 30 Hz high-pass filter was used; the EDF headers say 0.5 to 45 Hz, and most of the power is below 30 Hz.
  - The README says all recordings are 60 s. Count files are 62 s; rest files are 182 s except Subject04 (170 s), Subject10 (188 s) and Subject31 (80 s).
  - The README names `subjects_info.xlsx`; the file is `subject-info.csv`.
  - `Number of subtractions` is per 4 minutes in the README and per minute in the paper, and 24 of 36 values are fractional, with no explanation.
- **Checks that passed:** no duplicate recordings, and occipital alpha is lower during the count than at rest in 29 of 36 subjects, which is consistent with the state labels. Every file matched its SHA-256.
- **DFA:** the Methods' pipeline (10 s windows advanced by 0.1 s) gives exponents near 2 even for white noise, where the paper uses 0.5 as the reference for uncorrelated activity. Read literally, "0.1 s overlap" leaves 6 frames per minute, too few for DFA. So the seven claims about exponent levels are blocked. The claims that compare exponents were tested on this pipeline as an assumption.
- **Questions for the paper's authors** (recorded as `methods_unavailable` findings):
  - What DFA window step, window sizes and crossover fit produced the reported exponents?
  - Which 12 subjects formed group B?
  - What Welch and coherence segment lengths were used? The SciPy default of 256 samples puts no frequency bin inside either theta band.
  - What form did the surrogate t-test take, and how did coherences that failed it enter the group test?
  - Which test, if any, compared groups G and B?
- **Inconsistency in the paper:** the coherence threshold is Bonferroni-corrected (0.0125) in the Methods but p < 0.05 in the Figure 5 legend.
- **Questions to a reader:** none.

**3. Where the protocol was unclear**
1. The "chance level" rule (block when your reference is far from the paper's) is written for selection procedures. I applied it to the DFA reference level for uncorrelated input and blocked only the claims on exponent levels.
2. Seeds are per claim, but one coherence-surrogate computation feeds seven claims. I used the seed of the first coherence claim in the claims file for all of them, ran the four extra seeds, and recorded this as a deviation.
3. The protocol does not say how to handle an assumption, here the grouping, that applies to every claim. I marked each one `assumed: true` and wrote in each claim's notes where the label grouping changes its outcome.
4. Some readings the claims file offers cannot be computed at all, such as theta with 256-sample segments. I ran only the workable readings and said so.
5. The claims header lists readings without saying that a match under any of them counts. I applied reader step 3's rule: the best outcome over the listed readings.
6. The clock-sharing check has no events to work with here, since each state is a separate file. I used the occipital alpha contrast instead and report it as consistent with the labels, not as proof.

**4. Runtime and failures**
- The notebook takes 20.2 minutes, mostly coherence surrogates under five seeds; peak memory is 1.6 GB. That is over the 10-minute aim but under the 60-minute limit.
- Three full runs passed `tools/entry.py all`, and `check` reports 0 errors. Nothing failed.
- The protocol rules out pyedflib's file path for EDF (no files on disk), so `eegmat.py` parses the EDF bytes itself.
- An untracked `scripts` device node and some dotfiles in the checkout were created by the environment, not by this run.
