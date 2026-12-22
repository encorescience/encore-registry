I judged the one paper on PHYSIONET:taichidb as `primary`, and `papers/match/physionet-taichidb.yaml` passes validation.

- **doi:10.1371/journal.pone.0186212**, "Can Tai Chi training impact fractal stride time dynamics…": `primary`, `by: agent`.
  - **Deciding evidence:** the paper's cohort and recording match what the dataset describes. The paper studies "27 TC experts … and 60 age- and gender matched TC-naïve older adults", recorded during 10-minute walks at their preferred pace with footswitches on the heels and toes. The archive describes the same 27 experts and 60 Tai Chi-naive subjects, with walking at preferred speed "for 10 minutes under the single-task condition".
  - **File names agree:** the dataset's `Single-task/` folder has files per subject and visit (for example `S0088_ST_V1` to `V3`), which fits the three visits of the randomized arm.
  - **No other data source:** the paper names no other dataset as its data.

One gap remains. The paper's statistical models also adjust for confounders and include executive function scores. I couldn't tell whether `TCPCHA_Subjects.csv` holds those, because I was not allowed to open data files. If it doesn't, those parts of the analysis can't be fully reproduced, but the paper is still the dataset's paper.
