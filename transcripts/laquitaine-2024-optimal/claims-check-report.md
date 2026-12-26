**Checker:** `claims/laquitaine-2024-optimal.yaml: 53 claims, 52 quotes, 42 statistical values, 0 problems`

**Ready:** yes. The file is marked `ready: true`, with a `checks` entry dated 2026-12-26. All ids are unchanged, and I did not look at the dataset.

**Sources read:** the main text, plus the supplement, review file and Figure 2 to 4 images, which I fetched from Europe PMC. That download was cut short, so the bottom strip of Figure 2 is missing. I did not view the Figure 1 image, and for Figs. S1, S2, S9, S10, S14 and S15 I read only the legends.

## Changes that affect judging
- **`figs17-insula-no-theta`**: the old rule failed the claim if any significant cluster touched 5-10 Hz. The paper's own Figure S17 cluster reaches about 8 Hz, so the paper would have failed it. The test now uses power averaged over 5-10 Hz, and the map is a variant.
- **`figs17-insula-gamma-beta`**: the rule-locked result now decides. Before, nothing said which alignment did.
- **`figs7-theta-onset-dmpfc-before-stn`, `figs7-theta-peak-dmpfc-before-stn`**: two 10% tolerances are replaced by the paper's SEMs (0.03 s and 0.052 s).
- **`fig2f-dmpfc-highgamma-hit-switch`** (and its non-switch twin): one reading cut the window at each trial's response, which the paper does not describe. It now uses the whole 98 to 625 ms cluster.
- **`figs16-pre-rule-theta`**: the causal wording ("lowers") is now an association, as in the paper.
- **Shared methods M6 and M7**: M6 no longer cites the Methods for the regression direction, which they do not give. M7 now writes out its power windows.

## Notes added, judging unchanged
- **Claims:** context for `fig1b-interaction-rt`, `fig2b-dmpfc-responsive-counts` and `fig4c-starting-point-lower`.
- **Header:** the name of the paper's cluster correction, and three more inconsistencies in the paper.

## Still open
- **Methods the paper leaves open:** these are the peak search interval, baseline, group statistic, contact-pair selection details, bins, and how contact-pairs enter the neural models. The code is available only on request.
- **DIC differences:** the paper never defines a significant one. The 16.5 limit in `fig4e-dmpfc-theta-model` comes from bars read by eye.
- **Figure 3e:** an unexplained significance bar may contradict `fig3e-stn-highgamma-no-accuracy-effect`.
- **Supplement:** it is not under `paper/`, so an author must fetch it to check many of the citations.
- **No claim:** three minor results are listed in the file without one. The main findings are all covered.
