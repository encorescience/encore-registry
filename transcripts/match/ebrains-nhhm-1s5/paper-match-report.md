I judged the one paper the archive names as **partial**, and the match file passes validation.

**doi:10.1038/s41598-018-36087-8** (Schnabel et al. 2018, *Sci Rep*): **partial**
- **What decided it:** the paper's recording experiment is "a total of 29 penetrations" in "four male adult C57BL6/J mice". The dataset's file list has exactly 4 mice (Douwe, Luigi, Mario, Napoleon) with 7 + 9 + 6 + 7 = 29 sessions. Each session has a recording file (MUA, LFP and CSD) and a single-unit file, so the paper's findings from the V1 recordings can be tested on this dataset.
- **What is missing:** the paper's behavioral touchscreen experiment on eight other mice (the figure-ground perception findings) is not in the dataset. The archive's description covers the electrophysiology only.
- **Where the rest of the data are:** the paper says its data are "available upon request" and names no other dataset, so I left `data_in` empty.

Since the paper is partial, no other dataset needs to be found. I did not open any data files, only the file list.

Files I did not create have appeared as untracked in the working tree (`.bashrc`, `.idea`, `scripts` and others). I left them alone; only `papers/match/ebrains-nhhm-1s5.yaml` is meant to be kept.
