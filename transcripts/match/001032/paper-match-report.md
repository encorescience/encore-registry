**DANDI:001032 has one paper, and I judged it `partial`.** The match file passes validation.

- **Paper:** doi:10.1016/j.xcrp.2025.102660, "Excitation and polarization of isolated neurons by high-frequency sine waves for temporal interference stimulation".
- **Deciding evidence:** the paper's data statement names this dataset among ten: "Raw images have been deposited at the DANDI Archive (DANDI: 001030, 001031, 001032, 001033, ...)".
- **Supporting evidence:** the preparation (E18 Sprague Dawley rat hippocampal neurons), dye (FluoVolt) and stimuli match, and the two share authors.
- **Why not `primary`:** the archive titles this dataset "part1" of a four-part series (001032 to 001035).
    - The series covers firing evoked by sine and modulated sine waves, which are the pattern and threshold findings in Figures 1 and 2.
    - By their titles and descriptions, the long 2 kHz exposures, tetrodotoxin, Di-8-ANEPPS and membrane charging experiments are in the other deposits. All nine others are listed in `data_in`.
- **Uncertain:** neither the paper nor the archive says which neurons in Figures 1 and 2 are in part 1. Pooled thresholds may need all four parts.

**Problem in the sibling file:** `papers/match/001030.yaml` has `primary` by checks because "The paper names DANDI:001030 and no other dataset." That is wrong, since the paper names nine more. The script appears to read only the first number after the "DANDI:" prefix, which would also explain `names_this: false` here. I left that file and the script unchanged. By the same reasoning, 001030 probably should be `partial`.
