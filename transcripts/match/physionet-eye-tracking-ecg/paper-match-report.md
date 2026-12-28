I wrote one verdict to `papers/match/physionet-eye-tracking-ecg.yaml`, and the file passes `python tools/paper_match.py validate`.

- **doi:10.2196/34058**, "Understanding Cardiology Practitioners' Interpretations of Electrocardiograms: An Eye-Tracking Study": **primary** (`by: agent`).
  - **Deciding evidence:** the dataset's PhysioNet page asks users to cite this paper as "the original publication", and the dataset's four authors are all authors of the paper.
  - **Matching study:** the paper's study is the one the dataset describes. Both have 63 participants, 10 ECGs, a Tobii Pro X2-60 eye tracker at 60 Hz and 30 seconds per ECG.
  - **Uncertain points (noted in the reason):**
    - The paper has no data availability statement naming the dataset.
    - The dataset lists six expertise categories, including residents, but the paper analyses five.
