**doi:10.1101/2020.01.20.911412: `partial`**

**Deciding evidence:** the dataset's file paths show nine recordings from three GCaMP mice (gcamp30, gcamp31, gcamp39), with tracking files for 30 distinct movements. The paper analyses six GCaMP mice with 78 successful movements, plus three GFP control mice.

**Why it is the same study:** the authors, the mouse line (Thy1-GCaMP6f GP5.17), the reach-to-grasp task, the wide-field imaging and the metacarpus tracking all match.

**What is uncertain:**
- The text names no dataset, so I inferred from the match that these recordings are among those the paper analysed. For the same reason there is no `data_in`; I don't know where the other mice's data are.
- The stored text is the 2022 Journal of Neuroscience version, "Distributed and Localized Dynamics Emerge in the Mouse Neocortex during Reach-to-Grasp Behavior", although its header says preprint. The mouse and movement counts come from that version, and I did not read the preprint's full text. The abstracts differ: the preprint ties kinematics to secondary motor areas, the published version to sensorimotor areas. Whoever writes the claims should know which version they are reading.
- The EBRAINS page timed out, so I used the DataCite record and the `targets/ebrains.json` entry instead.

**For the attempt:** the folder `gcamp31_0226_3` contains tracking files named for `gcamp31_0228_4`, with the same names as those in that recording's own folder. This looks like a deposit error.

The match file passes validation. I opened no data files.
