The claims file for `connolly-2024-seizure` is ready for an attempt (`ready: true`). I found no wrong quote, statistic or expected value, so the changes below only add detail.

**Checker, after my edits:** `claims/connolly-2024-seizure.yaml: 22 claims, 22 quotes, 41 statistical values, 0 problems`

I checked every claim against the full text, the DOCX supplement tables and Figures 1 to 6, which I viewed on the PLOS site. Each main finding in the Results has a claim, and every claim comes from this paper.

**Changes, by claim**
- **Header:** I added two places where the paper disagrees with itself.
  - NHP 2 post-ictal hippocampal power at 13-25 Hz is 0.028 in S1 Table but about 0.003 in Figure 2E.
  - Results 3.2 limits the HPC/SN coherence rise to seizure onset, but S2 Table and Figure 3B also mark rises at offset and post-ictally in NHP 1.
- **`fig2e-hpc-power-onset` (M1):** the file did not say how the cortical (SI) pair is normalized. The order of normalizing and subtracting is now named as open.
- **`fig3b-hpc-sn-coherence-onset`:** the claim is judged on the onset only. The 13-25 Hz marks at offset and post-ictally are reported.
- **`fig4d-sn-power-laf-has` and `fig5e-sn-power-postictal`:** differences between patterns that are marked in the figures but not stated in the text are now reported, and do not count.
- **`checks`:** I added the entry dated 2026-12-28.

**What remains open** (recorded under `checks`)
- **Unstated methods:** the paper does not give the normalization, the tapers or the Bonferroni family. The second taper reading is the file's own choice, and the expected coherence means depend on the tapers.
- **"Chi-square 0.22":** this could be a p-value or a statistic, and the Figure 4C counts give neither. It is recorded as a p-value and is not a target.
- **Figures 6D and 6E:** the marks between patterns have no brackets, so what each is compared with is a reading.
- **Figure 5D:** the NHP 2 pie shows about half ARR, against 35 of 59 in the Results.
- **Partial-outcome cut-offs:** these are the file's, not the paper's.
- **Not checked:** the header says the published peer review adds no method. That review is not under `paper/`.

Nothing was committed or pushed.
