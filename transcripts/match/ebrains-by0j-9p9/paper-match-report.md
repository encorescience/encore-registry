I judged the one paper `partial`, and the file passes `tools/paper_match.py validate`.

- **doi:10.3389/fpsyt.2019.00513** (Neuroligin 3 knock-out mice, the CA2 circuit and social cognition), verdict **partial**.
  - **Deciding evidence:** the dataset's description and file names (`NLG3 KO/…_CA2.abf`, `NLG3 KO controls/…_CA3.abf`) match the paper's in vivo recordings in anesthetized mice. These are local field potentials and single-neuron firing from CA2 and CA3 in knock-out mice and their controls. The paper's in vivo findings can be tested on them: weaker spike-related slow waves, lower theta and gamma power, and more bursting in CA2 cells.
  - **Missing from the dataset:** the paper's slice patch-clamp recordings, behavior tests, western blots and immunohistochemistry. The paper's data statement says only "All datasets generated for this study are included in the manuscript and the supplementary files", and it names no other dataset, so I left `data_in` empty.
  - **Unmatched data:** the dataset also holds recordings from NLG3 R451C knock-in mice and their controls, which this paper does not report.
