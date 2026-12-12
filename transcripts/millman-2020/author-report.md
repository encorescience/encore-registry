I finished steps 1 to 6. The entry is at `entries/millman-2020/` and the record at `attempts/millman-2020-02.yaml`. `entry.py check` reports 0 errors, `all` ran both notebooks, and the handover is in `executed/millman-2020/handover/`. I did not look at any earlier attempt and did not come across one.

**1. Outcomes (31 claims: 13 reproduced, 13 partially reproduced, 4 not reproduced, 1 blocked)**

| Claim | Outcome |
|---|---|
| manifest-sessions (link) | reproduced |
| fig2a-majority-responsive | reproduced (0.645 of 1495 cells) |
| fig2b-vip-low-contrast-front-to-back | not reproduced (0.706, below the 0.75 bound for partial) |
| fig2c-vip-greatest-bias | partially (Vip has the largest bias, but it points to -26°, outside 22.5° of 0) |
| fig2s1a-vip-bias-consistent | not reproduced (3 of 6 sessions within 45°) |
| fig2s1b-running-not-direction-selective | reproduced |
| fig2d-vip-suppressed-by-contrast | partially (Vip is 1.94 times Cux2, the criterion asks for twice) |
| fig2s2-vip-fluorescence-suppression | reproduced (63 cells) |
| fig2e-vip-low-sst-high | reproduced (Vip 0.941 low-preferring, Sst 0.968 high-preferring) |
| fig2e-pyramidal-layer-progression | partially (Rbp4 0.714 and Ntsr1 0.811, below the 0.9 bound) |
| fig2e-layer4-both-preferences | reproduced |
| fig2c-l23-bias-low-contrast | partially (bias holds at 5% only) |
| fig2-sst-weak-selectivity | partially (Sst bias exceeds the null bound at 60 and 80%) |
| fig2-pyramidal-selective-tile-directions | partially (Rbp4 median DSI is below Vip's) |
| fig2-transition-near-20-percent | reproduced (5 of 6 lines) |
| fig3-running-increases-activity | reproduced |
| fig3-vip-running-front-to-back | reproduced |
| fig3-sst-running-high-contrast | partially (weakest direction is 0.468 of the peak, half required) |
| fig3-cux2-low-over-high | reproduced |
| fig3-rorb-comparable-across-contrast | not reproduced |
| fig3-low-contrast-enhancement-specific | reproduced |
| fig4-glm-sparse-weights | partially |
| fig4b-vip-glm-terms | partially |
| fig4c-sst-glm-terms | partially |
| fig4d-cux2-glm-terms | not reproduced (only 1 to 3 of 8 direction terms are non-zero) |
| fig5c, fig5e (model) | reproduced |
| fig5d, fig5i (model) | partially (fig5i rests on an assumption) |
| fig5g (model) | blocked: methods underspecified |
| fig5jl (model) | partially, rests on an assumption |

**2. The dataset, assumptions and questions**
- **Version:** I pinned 0.230223.1216. The paper cites no version, and both published versions hold identical blobs.
- **Sessions:** all 35 VISp sessions the paper's code analyses are present, with matching experiment id, mouse, genotype and depth. The trial windows are aligned with the responses.
- **Findings about the data:**
  - Epoch start and stop times are frame indices, though described as seconds (minor).
  - The two event series have no description and are named against their content: `true_false_events` holds the event magnitudes and `dff_events` holds a dense signal (minor).
  - Session 795892214 is labelled VISp in its file but VISpm in the code's manifest and in its own subject description (major).
  - Nothing in the files marks the cells imaged in an earlier session. The paper's count of 63 VIP cells needs the code's `duplicate_rois.csv`; without it the count is 80 (major). Part of this rests on a cell_id check I ran outside the notebook, and the record says so.
  - Running speed has artefact values down to -880 cm/s in some sessions (minor).
- **Findings about the paper:**
  - The Cux2;Camk2a-CreERT2 mouse is left out of the Cux2 analyses without mention.
  - The code's GLM fit stops before convergence (statsmodels, maxiter 200), and the number of non-zero terms depends on that.
- **Assumptions:**
  - For fig5i, the critical VIP-to-SST weight is read from the change in the rates, between scale 1.0 and 1.1.
  - For fig5jl, a "discontinuous change" is read as a factor-of-2 step in the pyramidal rate between adjacent ratios.
- **Questions for the authors (recorded as findings):**
  - How was the E-E stability of Figure 5g computed? The code does not compute it and the published formula is garbled.
  - How was the bifurcation near 0.8 in Figure 5j to 5l identified?
- **Questions to a reader:** none.

**3. Where the protocol was unclear or did not fit**
1. A finding cell can't be added after the full run without running everything again. For the duplicate-ROI finding I pointed to the `sanity` cell and stated the cell_id check as not run in the notebook, with no numbers from it.
2. A claim with a range as its expected value (fig4) needs one measured number, but the result is one count per line. I recorded the median of the three lines under the first reading and said so in the notes.
3. Running five seeds on the 200,000-shuffle tests was too slow. For the four extra seeds I redrew only the cells near the threshold, and recorded this as a deviation.
4. After the run I corrected one conclusion sentence (fig4) in both the notebook and its executed copy, and changed `runtime_minutes` from 30 to 54. Both changed after the run, so the next `run` will re-execute the entry.
5. The harness left an empty `entries/millman-2020/.claude/.cc-writes` directory. Removing it needed an approval this session can't give, so it is still there.

**4. Runtime and failures**
- `reproduce_millman_2020.ipynb` took 54 min, close to the 60-minute limit. Most of it is the bootstrap tests and the GLM cross-validation.
- `ssn_model.ipynb` took 16 min.
- I could not use statsmodels' solver for the GLM cross-validation (about 5 s per fit, some 300 fits per model). I used a converged solver of the same objective and show statsmodels' fit at the chosen penalty beside it.
- The DANDI API returned 503 for a while, so files are streamed from S3 by blob id and the helper retries API calls.
- Nothing else failed.
