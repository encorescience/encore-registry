No outcome changed in this round. The entry passes `python tools/entry.py all` (the last run took 39 minutes with 0 errors), I checked the conclusions against that run's output, and the round is recorded under `verifications` in `attempts/escalona-vargas-2015-01.yaml`. The verifier agreed with all 11 outcomes.

**Outcomes**
- All 11 stay as they were. With the bootstrap now run on every pipeline, two claims turn out to depend on the random seed, so I set `seed_sensitive: true` on them:
  - **fig4b-median-speeds:** under the claim's own seed the best is still 5 of 6 medians, so it stays partially reproduced. Under the seed plus 4000, one bootstrap combination gets all 6.
  - **high-speed-outliers:** under the claim's own seed none of 384 combinations matches, so it stays not reproduced. Under each of the four other seeds one combination matches every part (top speed 36.7 cm/s, distances 19.5 and 20.8 cm).
- **fig6b-delay-count-test** now rests on one combination, not two (the protected LSD below drops the second). It stays reproduced, noted as fragile.

**What I changed for each point in the report**
1. **Detector saturation:** the notebook now prints each sensor's SNR and threshold. 7.2% of sensors have every window marked. It also prints the cited detection as written, summed over all sensors: that marks 488 of 795 windows but gives one marker per record, so every quadrant would be active in the same windows and the Fig 5 counts could not differ between pairs. I kept detection per sensor, which is what the paper's "for each sensor" asks for, and now state it as an assumption. The 1.2 to 9 range in the cited paper is its noise scale, not its SNR.
2. **Array orientation:** I looked at `figure1.png` and `figure2.png` outside the notebook. They show axes and channel names only, nothing about the body. The notebook now also runs the array upside down (+y down). That variant decides two claims:
   - fig5 holds in 0 of 8 cases and fig6b in none, so both rest on the assumption that +y is up. This is now a stated deviation and marked `assumed`.
   - I raised the finding that the orientation is undocumented from minor to major, and added the question to the paper's authors.
3. **Bootstrap on every pipeline:** it now runs on all 48 pipelines under all five seeds. To fit the time, the 50 surrogates are computed in one batch, which gives the same results about three times faster. The combinations now total 384.
4. **Protected LSD:** an LSD comparison now counts only when the Kruskal-Wallis test is significant at 0.01. The unprotected result is shown as a variant.
5. **Artefact channels:** the variant that keeps them now runs on all 48 pipelines, with and without the bootstrap. No outcome changes.
6. **15 s maximum lag:** the notes now say it cannot give the paper's 16 s delay, and that the criterion only asks for delays inside the range.
7. **Seeds:** the notes give the per-seed results for subject 202.
- From the verifier's "not checked" list: the matching combinations for fig4a and fig6a are now printed, and a new cell shows whether combinations that pass a claim also pass the claim it depends on.
- The README, the notebook summary and the helper's docstring are updated to match.

**What I did not do**
- I added nothing to `questions/escalona-vargas-2015.yaml`, because the report names no place where the claims file misreads the paper.
- I did not check the cited bootstrap rule against its source, or MATLAB's tie handling in the post hoc test. The verifier also left both unchecked.
- `runtime_minutes` in `entry.yaml` still says 35, but the last two runs took 35 and 39 minutes. Editing it would make the next run a real one, so I left it.
- Untracked files in the repository root (`.bashrc`, `.gitconfig` and others) are not mine and I left them alone. Nothing is committed.
