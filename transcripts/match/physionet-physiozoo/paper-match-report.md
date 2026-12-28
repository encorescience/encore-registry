I judged the one paper the archive links to PHYSIONET:physiozoo, and the match file passes validation.

**doi:10.3389/fphys.2018.01001** ("A Universal Scaling Relation for Defining Power Spectral Bands in Mammalian Heart Rate Variability Analysis"): **partial** (`by: agent`)
- **What the dataset holds:** the paper's animal ECGs. The dog (17) and mouse (8) counts in its Methods, and the dog (17) and rabbit (20 records) counts in its Table 1, match the file list (Dog_01 to Dog_17, 20 rabbit and 8 mouse folders). So the band findings for dogs, rabbits and mice can be tested on it.
- **Deciding evidence:** the Methods say "The public access MIT-BIH Normal Sinus Rhythm (MIT-NSR) database was used for human data". This dataset holds no human recordings. The human data trained the model and anchor the cross-species scaling laws, so those findings also need that second dataset.
- **`data_in`:** https://physionet.org/content/nsrdb/1.0.0/ (the human data).

`git status` lists some untracked files outside `papers/match/` that I did not create: `.bashrc`, `.idea`, `scripts` and others. Only the match file is meant to be kept.
