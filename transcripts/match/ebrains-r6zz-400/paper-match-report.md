I judged the one paper `partial`, and the match file passes validation.

**doi:10.7554/elife.34789**, "Spatial cell firing during virtual navigation of open arenas by head-restrained mice": `partial`
- **Deciding evidence:** the dataset's data descriptor (`DataDescriptor_VRnavigation.pdf`, a documentation file, not data) lists one file, `all11generalshuffle.mat`. Its code note gives only two trials per animal: "a R trial: trialno=1; a VR trial: trialno=2". That is the paper's main experiment: 11 mice, each with a real-arena trial and a virtual-reality trial. So the paper's main comparisons of place, grid and head-direction cell firing between the two can be tested on this dataset.
- **What is missing:** two of the paper's experiments are not in it:
  - the cue-rotation experiment ("four mice also underwent a virtual cue rotation experiment"), which needs a third, rotated trial;
  - the trial-order control experiment, which recorded four mice, three of them new, and added cylinder arenas.
- **Where the rest may be:** the paper's own Data availability section names OSF (`https://osf.io/yvmf4/`), so I set `data_in: OSF:yvmf4`. I did not check whether the OSF deposit holds the rotation and control sessions.

The paper is usable for an attempt, but only its main findings can be reproduced from this dataset.
