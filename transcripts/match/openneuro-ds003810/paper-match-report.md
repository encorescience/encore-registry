OPENNEURO:ds003810 has one linked paper, and it is the paper behind the data. The match file passes validation.

**doi:10.1016/j.heliyon.2020.e03425** ("A feasibility study of a complete low-cost consumer-grade brain-computer interface system"): `primary`, `by: agent`

- **Deciding evidence:** the paper's design matches the archive README. The paper says "our OpenBCI dataset finally includes EEG recording coming from 10 subjects". Both describe dominant-hand grasp imagery against rest, with a RUN0 of real movement followed by RUN1 to RUN4.
- **Supporting evidence:** the authors are the same, and the dataset's `HowToAcknowledge` field cites this paper. The paper itself does not name the OpenNeuro dataset. It promises the data at https://github.com/vpeterson/MI-OpenBCI, which I did not check.

**What the dataset cannot test:**
- **EMG screening:** the file list shows only EEG recordings, so the check that excluded trials with muscle activity cannot be repeated.
- **Clinical-grade comparison:** the Discussion compares accuracy with an earlier 10-subject Ant Neuro dataset (the paper's reference 26), which is not in this dataset. The abstract's claim of similar performance to clinical-grade systems relies partly on it.

I chose `primary` over `partial` because the paper's main results, the classification accuracies and spatial maps, come from the 10-subject EEG. The reason in the match file records both limits. I read only the archive's metadata and file list, and opened no recordings or participant tables.
