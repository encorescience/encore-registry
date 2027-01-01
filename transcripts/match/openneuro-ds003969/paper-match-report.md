**doi:10.1371/journal.pone.0170647** ("Increased Gamma Brainwave Amplitude Compared to Control in Three Different Meditation Traditions"): **`primary`**

**Deciding evidence:** the dataset's README and the paper's Methods describe the same recordings. Both name the Meditation Research Institute in Rishikesh and the same UC San Diego ethics approval, "IRB project # 090731".

**Supporting evidence:**
- **Subjects:** the archive lists 98; the paper says it collected 99 (20 Vipassana, 27 Himalayan Yoga, 20 Isha Shoonya, 32 controls).
- **Design:** both alternate meditation and thinking blocks. Meditation starts with breath focus and then moves to each tradition's own practice.
- **Authors:** both dataset authors, Delorme and Braboszcz, are also authors on the Zenodo record for this article.

**For the claims and attempt steps:**
- **The paper cites Zenodo, not this dataset.** Its data statement points to 10.5281/zenodo.57911, which holds preprocessed EEG and derived spectra. I still chose `primary` because OpenNeuro holds the recordings from the same study. The stored paper text lacks this statement, so I quoted it from Europe PMC.
- **The analysed subset is not identified.** The paper analyses 64 subjects (four groups of 16, matched on age and gender) and its text does not say which ones. An attempt may not be able to recreate that exact sample from this dataset alone.

I opened no data files from either archive. `papers/match/openneuro-ds003969.yaml` passes validation, its status is `matched`, and nothing was committed.
