**doi:10.1016/j.xcrp.2025.102660: `partial`**

- **Deciding evidence:** the paper's Data and code availability section names this dataset. It says "Raw images have been deposited at the DANDI Archive (DANDI: 001030, 001031, 001032, 001033, 001034, 001035, 001271, 001272, 001273, and 001274)". The automatic check only recognised the first number in that list, so it recorded `names_this: false`.
- **Supporting match:** the preparation, dye, stimuli and authors agree with the paper. Both use E18 Sprague Dawley rat hippocampal neurons with FluoVolt, and the file names give 2 and 20 kHz sine stimulation.
- **Why not `primary`:** the dataset is part 3 of a four-part series (001032 to 001035), and the paper's other raw images are in the nine other deposits, listed in `data_in`. It can test some of the excitation pattern and threshold findings in Figures 1 and 2. The paper does not say which neurons in those figures it holds.

**Possible duplicate:** 001034 may be a relabelled copy of 001032 (part 1). Both have 178 files, and they match one for one in subject number, stimulus, voltage and exact file size. The stored file objects differ, and I opened no data files, so this is not confirmed. I noted it in `reason`. Check it before running separate attempts on both datasets or pooling their neurons.

`papers/match/001034.yaml` passes validation, and nothing was committed.
