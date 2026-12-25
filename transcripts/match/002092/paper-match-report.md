I marked doi:10.1016/j.brs.2025.11.011 (Tuna, Mourão & Maren 2025, *Brain Stimulation*) as **partial**. The verdict is written to `papers/match/002092.yaml`, and the validator passes.

**What decided it:** the paper describes two experiments, and the dataset holds only one of them.
- **Electrophysiology experiment (in the dataset):** the paper reports "Adult male and female rats (n = 8, 2 males and 6 females)" with 4 ChR2 and 4 mCherry. The dataset has the same 8 rats, with baseline and extinction sessions, LFPs from the mPFC (IL and PL) and dorsal CA1, and the same authors. The paper's LFP findings can be tested on it: wavelet power, entrainment and mPFC-HPC phase locking under 8-Hz stimulation of the nucleus reuniens.
- **Behavioral optogenetics experiment (not in the dataset):** 32 rats whose freezing was measured during extinction and the retrieval test. The grooming scores are not in the dataset either.

**Where the rest of the data are:** the paper names no other dataset. Its Data availability section says only that the data are "available from the corresponding author upon request", so I left `data_in` empty.
