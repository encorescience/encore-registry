The round-1 revision is done. The full run passed on all five notebooks, `entry.py check` reports 0 errors, and nothing is committed or pushed.

## Outcomes
No outcome changed, and the verifier's outcome matches mine on all 38 claims. For `figs1b-nonlearners-order`, the main reason for the block is now `methods_underspecified`. The unknown presentation order of participant 1 is now the second reason.

## Added or corrected
- **Reaction-time (RT) model:** with RT, episode and dS standardised, all of Table 2 is matched, including t = -8.42. The claims file's misreading is now two questions in `questions/cecchini-2023.yaml`.
- **Alpha tied to beta (as in the linked code):** I ran this for Table 1, Figure 9D, Figure 10 and parameter recovery.
    - **Table 1:** at most 3 of 9 values match in 64 readings. One of eight extra runs reaches 5, which would count as partial.
    - **Recovery:** one further seed passes all three parameters, by Spearman's correlation only.
- **Figure 10:** the second block matches in only three of five seeds, so that match is not firm. These fits are in a new notebook, `all-participants-checks.ipynb`.
- **Supplementary Figure 2:** 150 of 168 blocks agree, or 157 if the figure orders blocks by number.
- **Smaller points:** I added checks on the learning-time count, the initial bias, the Figure 7B definition, how lenient the Figure 8 test is, and the RT levels.
- **Record:** three new findings are at the end, and round 1 covers all 38 claims.

## Not done, or still open
- **Gap in the `all-participants.ipynb` text:** without the four participants whose RTs pile up at the end of the second stimulus, the first block matches 2 of 3 under the claim's seed. It matches 3 of 3 under three of the four further seeds. The text gives only the first result; the output and the record give all five. I saw this after the run, too late for another. The outcome stays partial because the claim covers all 28 participants.
- **Dropped for time:** fits with 10 simulated blocks per grid point. The verifier had not asked for them.
- **Unexplained:** simulated RTs are about 1.3 times those in Supplementary Figure 4, and eight blocks still differ from Supplementary Figure 2.
- **Cannot be settled from the dataset:** the presentation order in `subj_069`.

While assembling the notebooks I ran `git checkout` on two modified ones without looking at them first. The session log shows the only changes there were my own script's output, which I regenerated, so nothing was lost.
