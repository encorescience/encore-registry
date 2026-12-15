I responded to all 11 points and the "could not check" list in the verifier's report. The re-run was cut short, though. `python tools/entry.py all entries/cowley-2024` hit the 2-hour command limit while it was in notebook 04, so it left no stamp. Notebook 02 took 64 min in that run, over the 60-min limit, and notebook 03 took 45. I then ran notebook 04 by itself in the entry's environment and its numbers are unchanged. All four executed copies now match the entry and `check` gives 0 errors, but the workflow will need a full run, and notebook 02 is too slow for that run to pass as it stands.

**Outcome changes.** Three move from partially reproduced to not reproduced, as the verifier proposed. In each case the criterion has no partial case and one required part fails:
- **`extfig1c-distance-values`:** LC6 is −1.82 mm, outside −2.15 ± 0.215, and is not the largest decrease.
- **`fig3e-variance-decomposition`:** the mean interaction share is 32.3%, against 25 ± 2.5%.
- **`extfig2-simulation-recovery`:** the criterion holds under only 1 of the 10 seeds.

**Outcomes kept, with the disagreement recorded:**
- **`extfig1c-blind-larger`:** still blocked as `other`, not `data_missing`. The claim's data are marked as held elsewhere, and the protocol doesn't allow `data_missing` for those. The paper's reference 9 also gives a public deposit (Princeton DataSpace ark:/88435/dsp01rv042w888) that I didn't check for the blind CSTul sessions. The notes and the notebook header now say this.
- **`fig3a-units-respond`:** still reproduced under the claims file's reading b. I added the verifier's point, that reading b can't fail, to `questions/cowley-2024.yaml` for a reader.

**Outputs added:**
- **Imaging metadata for all 36 files** (in the `finding-imaging-unlabelled` cell):
  - There is no genotype field, and the descriptions are the same generic text in every file.
  - The 32 stimulus series are templates that all start at time 0, with no timestamps and no intervals table. The blocks stand, and the header and finding 2 now say this instead of "no stimulus timing".
  - dF/F is sampled at 30 Hz, where the paper imaged at 50 Hz, and each trace is split into 108 to 173 unlabelled segments.
- **`methods-courtship-frames`:** each of the four criteria's share of frames, pooled per genotype over all sessions. The angle criterion admits most of the frames the others don't: for LC9, 15.2% under reading a and 41.8% under reading b. The outcome is unchanged.
- **`fig1f-behaviour-prediction`:** the outcome is still not reproduced.
  - The 75 angular-jump frames in the test windows carry 22% of the angular variance. Without them angular R² is 0.121, still below 0.135.
  - Two new independent draws both keep forward R² below 0.45. New windows from another chunk of each session give 0.422 pooled. Windows under courtship reading b give 0.328.
- **`fig3e` and `fig3d`:** I added the other size scale (width = 2 × size) on a 25-point grid, to keep the notebook's run time down. On the same coarse grid, the scale I used first reproduces its full-grid shares. The new scale's interaction share is 44.5%, and none of the three tuning examples holds there either.
- **`fig5bc-connectome-sharing`:** notebook 03 now has a section and a header row saying it was not attempted and why.

I also added a fourth question for the paper's authors, on the angular jumps, to the `methods_unavailable` finding. The round is recorded under `verifications`, with all 36 claims, the verifier's reasons and my responses. The README, entry.yaml run times and conclusion text are updated.

**Not done:**
- No full clean run, for the reasons above.
- I didn't attempt the connectome claim or search Princeton DataSpace for the CSTul blind sessions, for lack of time.
- I didn't add a question on the verifier's point 10: the two readings of "in front" in `extfig1b-female-in-front` are the same test, which is redundant but isn't a misreading of the paper.

Sources:
- [FlyWire download notes (Virtual Fly Brain)](https://www.virtualflybrain.org/docs/data/download-connectomes/)
- [flyconnectome/flywire_annotations](https://github.com/flyconnectome/flywire_annotations)
- [Calhoun et al. 2019, Nature Neuroscience](https://www.nature.com/articles/s41593-019-0533-x)
- [Calhoun et al. 2019, PDF](https://pillowlab.princeton.edu/pubs/Calhoun2019_NN.pdf)
