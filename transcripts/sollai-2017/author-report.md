I've finished the author steps for sollai-2017, and the handover package for the verifier is built. 8 of the 28 claims could be tested and 20 are blocked because the data aren't in the dataset. `python tools/entry.py all entries/sollai-2017` reports 0 errors and the notebook passes in 123 s. Nothing is committed.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| subject-groups | partially reproduced: 12 NT, 13 MT, 12 ST and 2 records labelled `T`, against the paper's 13, 15, 15 |
| fig3-negative-monophasic | reproduced under every reading |
| fig3-amplitude-range | not reproduced: smallest is 17.6 mV in a medium taster; the largest super-taster value (138 to 143 mV) does match |
| fig3c-representative-derivatives | not reproduced: no super-taster near 130 mV/s (largest 107.5) |
| fig5a-amplitude-by-taster | reproduced, resting on an assumption (F = 11.61 against 12.84, NT < MT < ST, each step P ≤ 0.024) |
| fig5b-derivative-by-taster | not reproduced (F = 2.21, P = 0.13, against 7.63) |
| fig6a-amplitude-time-taster-parallel | not reproduced: the group by time interaction is significant (P = 0.011 after Greenhouse-Geisser), where the paper reports P = 0.161 |
| fig6b-rate-time-taster | partially reproduced: interaction significant under all 30 readings, but F is 3.9 to 6.2 against 7.48 ± 0.75 |
| 20 others (genotype, papillae, bitterness ratings, controls, rate-2p5s-twice) | blocked, data missing |

**2. What was found about the dataset**
- **What it holds:** 39 filtered recordings of 26 s each, with gender and taster category in the headers. It has no genotypes, papilla densities, bitterness ratings or control recordings, and the paper used 43 subjects.
- **Stimulus time (major):** the time of PROP application is not marked. The project page says about 6 s into each record, but the response starts between 3.5 and 6.2 s, and more than 1 s early in 5 records.
- **Minor problems:**
  - Records d8 and d9 have the category `T`, which the page doesn't define.
  - The genders are 24 female and 15 male; the page says 23 and 16.
  - The page refers to an `info.txt` that isn't in the version.
  - Records d12 and d23 start with a jump of about 34 mV in their first samples.
- No record is a copy of another, and all 79 files match their published checksums.

**Assumption:** for fig5a, time zero is where the response starts in the signal, found by a rule I chose, because the application time isn't marked. Measured from the nominal 6 s, F is 11.29, which is 0.26 below the tolerance.

**Questions for the paper's authors** (recorded as `methods_unavailable` findings):
- How was the start of depolarization and time zero found?
- How was the rate at 2.5, 5, 10 and 15 s calculated?
- How were the Newman-Keuls tests on the repeated-measures cells set up in STATISTICA?

I asked a reader no questions, since I found no misreading in the claims file.

**3. Where the protocol was unclear**
1. Some readings in the claims file assume the paper's 60 s recording with application at 15 s; the data are 26 s with no marker. I mapped "stimulus application" to the page's 6 s and said so.
2. rate-2p5s-twice is half testable (the taster ratio), but it depends on a blocked genotype claim. I blocked it as the rule says, and gave the ratio (2.04) in its notes.
3. fig6b's criterion doesn't cover "interaction significant, F outside tolerance, post hoc pattern holds". I chose partially reproduced, on the grounds that the effect is weaker.
4. There is no rule for count claims when the dataset is a declared subset of the paper's subjects. I tested subject-groups and judged it on the expected values.
5. `measured` has a rule for when several readings match but none for when no reading matches. I recorded the reading I adopted.
6. The clock check can't be done with one signal and no annotations. The notebook says so.
7. It isn't stated whether a cell may carry two `claim:` tags, so I gave each cell one.

**4. Runtime and failures**
The run took about 27 min (19:45 to 20:12 UTC). Reading the files takes about 40 s of the 123 s notebook. Nothing failed. The working tree also shows untracked dotfiles at the repo root (`.bashrc`, `scripts` and others); they are sandbox device mounts dated before this run, and I left them alone.

Files are in `entries/sollai-2017`:
- `reproduce_sollai_2017.ipynb`
- `etg.py`
- `README.md`
- `entry.yaml`

The attempt record is `attempts/sollai-2017-01.yaml`.
