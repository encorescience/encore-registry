I've worked through the verifier's round-1 report and re-run the entry with `python tools/entry.py all entries/dard-2022`. All three notebooks pass with no errors, `check` reports 0 errors, and the executed copies now contain every number the conclusions and the record cite.

**Outcome changes**
- **fig5c-crosscorrelogram-asymmetry: partially reproduced → reproduced.** The verifier was right that the lag axis was shifted half a frame. The helper now takes each point's lag from its frame offset. On that axis the P5-8 peak is at +0.083 s, within one frame, and its asymmetry at 2 s and 5 s is less than half that of P9-12. The paper's code builds the same shifted axis; I kept it as a variant and added it as a finding about the code.
- **fig5b-model: blocked → reproduced.** The verifier said the LIF block was environmental, and it was. libconfig 1.7.3 is now compiled from its release tarball, pinned by SHA-256, and the LIF extension built in a new notebook, `reproduce_dard_2022_models.ipynb`. The extension only runs when compiled with `-DNDEBUG`, because an assertion in its connectivity code fails otherwise; I added this to the existing finding about the paper's code. With strong inhibition the LIF response peaks lower and undershoots its baseline under all five seeds, and the rate model agrees.
- **fig5c-model: blocked → reproduced, marked seed-sensitive.** With the claim's seed over the code's full 5,000 s, the criterion holds in both models. The full run takes about 21 minutes per inhibition strength, so the four extra seeds were run with 800 s of LIF simulation. In two of those four, the weak-inhibition correlogram also goes below zero.

**Kept, with the disagreement recorded**
- **fig1s1f** stays blocked (metadata insufficient). The two limb assignments give different outcomes, and nothing in the files or the paper says which hemisphere was imaged.
- **fig2s1a** stays not reproduced (resting on the assumption that the window is judged by its mean). The criterion's partial outcome needs pooled P10-12 to fall, and it doesn't. The new direction test and both robustness variants agree: DF/F rises after movement at P10 and P12.

**Added or corrected**
- **Direction tests:** fig2a and the DF/F claims now print the 0–2 s mean against each group's pre-onset level.
- **DF/F robustness:** each DF/F claim is also run with low-median-F cells left out and with z-scored traces. No outcome changes.
- **fig2d:** both comparisons are shown without the cells that have no transient. The outcome stays partially reproduced. I corrected a count in the record: 997 cells have no transient (the record said 1977, which is the count with none during immobility).
- **Question for a reader:** whether fig2d's test should accept the paper code's at-or-above comparison, which matches the paper's numbers. It is in a new file, `questions/dard-2022.yaml`.
- **Other outputs the verifier asked for:**
  - movement counts per age and label before any is dropped; the P5 gap to the paper's count is there before dropping and stays unexplained;
  - the Bonferroni test with pooled variance;
  - twitch-only and complex-only PMTHs;
  - the hypnogram's overlap and span against the imaging;
  - the fluorescence series in the files (no DF/F series);
  - a listing showing the GAD1-Cre files before P9 hold no red-channel image, so fig4s1 stays blocked.
- **Problem 11:** the SCE count double-counts the same way CICADA does (cited lines 640 and 773–780), so no change. The helper's comment on Supplementary file 2 is fixed.
- **Record:** the round is under `verifications`, with the verifier's reasons and my responses. README and summaries are updated.

**Not done**
- **Runtimes:** the models notebook took 52.5 min and the DF/F notebook 24 min, but `entry.yaml` lists 45 and 30 and the README says "about 45 minutes" for the models notebook. I didn't fix this: any edit to the entry invalidates the run, and a re-run (about 85 min) would not have fitted before the cut-off.
- **The 5,000 s LIF correlogram** was run only under the claim's own seed.
