I judged the one paper `partial`, and `papers/match/physionet-sleep-accel.yaml` passes validation.

**doi:10.1093/sleep/zsz180** (Walch et al. 2019, SLEEP): **partial**
- **Deciding evidence:** the paper's "Data repository" section says "The data described in this manuscript is available on PhysioNet". Its Apple Watch and polysomnography data come from 31 University of Michigan subjects, and the dataset's archive metadata gives the same 31 subjects and the same collection site.
- **Why not primary:** the paper also tests its models on a 188-subject subset of MESA Sleep from the National Sleep Research Resource (NSRR), and that subset is not in this dataset. So the generalization results in "Algorithm testing in MESA dataset" can't be reproduced from it. I named NSRR MESA Sleep in `data_in`.
- **What can be reproduced:** the main classifier comparisons rest on this dataset and can be tested on it.

The choice between `primary` and `partial` was close. I picked `partial` because the task's rule says to when another dataset holds data some of the findings rest on. Either verdict still lets an attempt go ahead on this paper.
