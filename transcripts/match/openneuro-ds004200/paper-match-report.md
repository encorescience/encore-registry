**doi:10.1073/pnas.2214638119, "Temporal scaling of human scalp-recorded potentials": `partial`**

- **Deciding evidence:** the paper's data availability section says "Raw data for the production and perception tasks are available at https://openneuro.org/datasets/ds004200/versions/1.0.0". The archive metadata agrees: 20 participants, EEG, and the same two subtasks.
- **What can be tested on this dataset:** the findings on the temporal production and perception tasks. These include the link between the scaled-time component and response time in the production task.
- **What cannot:** the findings on the other two tasks, which re-analyse earlier data held elsewhere. The prediction task is at Dryad 10.5061/dryad.5vb8h and the decision-making task is at OpenNeuro ds002734. Both are listed in `data_in`.
- **Version:** the paper cites version 1.0.0, and the registry targets 1.0.1. I did not compare the two.

The verdict is in `papers/match/openneuro-ds004200.yaml`, which passes validation. I opened no data files.
