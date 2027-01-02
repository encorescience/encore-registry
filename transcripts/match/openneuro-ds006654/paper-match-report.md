**OPENNEURO:ds006654: one paper, judged `primary`**

- **10.1016/j.neuroimage.2017.08.053** (Mandelkow, de Zwart and Duyn 2017, "Effects of spatial fMRI resolution on the classification of naturalistic movies"): **`primary`**.
  - **Deciding evidence:** the dataset's README says of its data, "Please find details in below publication [Mandelkow et al. 2017]".
  - **Supporting evidence:** the paper's Methods match the dataset on the NIH protocol (00-N-0082), 7 T movie fMRI at 1.2 mm and 2 mm, and eye tracking. The authors are the same.

**For the claims reader:**
- The stored text does not name this dataset or any other, so the link comes from the archive's side.
- The paper analyses four subjects. The dataset has files for seven, and its README says four of them have more than 16 movie repetitions. Those four are probably the paper's subjects, but neither source maps the subject IDs.
- The dataset also holds runs with a third movie clip (`Gbu1`) and stimulus-free fast fMRI runs (`ffMRI`). The paper's Methods describe only two 5-minute scenes from one action movie.

`papers/match/openneuro-ds006654.yaml` passes validation. I read only the paper text, the archive metadata and the file paths, and opened no imaging or eye-tracking files.
