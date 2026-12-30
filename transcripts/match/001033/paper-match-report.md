**DANDI:001033 has one linked paper, and I judged it `partial`.** `papers/match/001033.yaml` passes validation.

**doi:10.1016/j.xcrp.2025.102660** (Semenov et al. 2025, "Excitation and polarization of isolated neurons by high-frequency sine waves for temporal interference stimulation")

- **Deciding evidence:** the paper's data availability statement names this dataset: "Raw images have been deposited at the DANDI Archive (DANDI: 001030, 001031, 001032, 001033, 001034, 001035, 001271, 001272, 001273, and 001274)".
- **Supporting evidence:** the archive describes the same preparation as the Methods, E18 Sprague-Dawley rat hippocampal neurons from BrainBits. It also names the FluoVolt dye the paper used. Silkuniene, Semenov and Pakhomov are on both.
- **Why not `primary`:** this is "part2" of a four-part action potential series, with the other parts in 001032, 001034 and 001035. Going by the archive titles and descriptions, the 2-s ramped stimulation, tetrodotoxin, Di-8-ANEPPS and membrane charging experiments are in other datasets. All nine siblings are listed in `data_in`.
- **What can be tested:** some of the findings on firing patterns and excitation thresholds. Session names cover 2 and 20 kHz, with "sine" and "spindle" stimulation. I take "spindle" to mean amplitude-modulated, but the archive does not say so.

**Uncertain:** neither the paper nor the archive says which figure panels or neurons part 2 covers. Pooled threshold statistics (Figure 2D) may need the other three parts as well.

**Script error:** the checks recorded `names_this: false` and only DANDI:001030 as another dataset. That is wrong, probably because the script reads only the first number after "DANDI:" in a list. I left the `checks` block unchanged as instructed, but the sibling datasets may be affected in the same way.
