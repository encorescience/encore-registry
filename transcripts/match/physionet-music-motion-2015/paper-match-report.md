The one linked paper is `other_data`, so PHYSIONET:music-motion-2015 has no primary or partial paper and an attempt on it would be wasted. `papers/match/physionet-music-motion-2015.yaml` passes validation.

**doi:10.3389/fpsyg.2018.01382** ("Correspondences Between Music and Involuntary Human Micromotion During Standstill")
- **What decided it:** the paper's Methods say "The data collection took place during the University of Oslo 'Open Day' in March 2017."
- **Why it's a different session:** the dataset holds the March 12, 2015 session: 108 participants recorded at 100 Hz, with meditation, salsa and EDM music. The paper analyses 71 participants recorded at 200 Hz, with EDM, Indian classical and Norwegian fiddle music.
- The cheap checks had already found that the paper does not name this dataset. Several authors are shared (the 2015 dataset is by Gonzalez, Zelechowska and Jensenius), which suggests this is a sister session of the same project.

**Where the paper's data are:** unknown. The paper has no data availability section and names no repository. I tried the obvious PhysioNet address for a 2017 dataset (`music-motion-2017`) and it returned 404, so I left `data_in` empty. The validator requires `data_in` to be a list, and there was nothing to put in it. The dataset page links an earlier 2012 MICRO dataset (https://doi.org/10.13026/4h9d-gf10), but that does not hold the 2017 session either.
