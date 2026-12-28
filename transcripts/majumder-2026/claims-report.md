I wrote `claims/majumder-2026.yaml` with 65 claims. All 65 quotes match the paper's text. The checker still exits non-zero, because three p-values are printed only inside supplement figure panels: 0.69 and 0.38 (Supp. Fig. 9) and 0.049 (Supp. Fig. 13g). I confirmed all three by reading zoomed renders of those pages. I did not commit anything or look at the dataset's files.

**Text and code read**
- **Paper:** the version of record (Europe PMC, PMC13473605), with main text, legends and Methods.
- **Supplement:** Supplementary Figs. 1–14 and Tables 1–3. This is the file the previous run lacked.
- **Code:** `inagaki-lab/Majumder_et_al` at commit `b9a84be5`. It holds only the attractor model and an example script that plots one unit. It has nothing for the regression, modes, bootstrap, PCA or opto-tagging, so those methods rest on the Methods, legends and Supplementary Table 3.

**Counts**

| Item | Claims |
|---|---|
| Quote | 65 |
| Statistics | 42 |
| Criterion | 64 (the other is settled by its expected values) |
| Expected values | 7 |
| Data `elsewhere` | 20 (18 on the paper's Source Data file, 2 on the model code) |

**Details the paper leaves open** (the general ones are O1–O11 in the file's opening comment)
- **Encoding test:** the t-test across folds may be paired or two-sample. The Methods also print its direction backwards, so I used the only direction that means encoding.
- **Encoding proportions:** all pyramidal cells or only task-modulated ones.
- **Kruskal-Wallis unit:** cells, sessions or animals.
- **Permutation test across days:** permute each animal-by-stage set, or swap labels within an animal.
- **Cells entering the modes:** no rule explains the 2135, 384, 253 and 510 cells. The readings are all pyramidal cells or task-modulated cells, in sessions with enough trials.
- **"Activity explained":** three readings of the time window and trials, each with raw or baseline-subtracted rates.
- **Control group in Fig. 6:** all control mice in training, or the 10 in Supp. Fig. 13a.
- **Significance level:** the table divides 0.01 by the number of comparisons, while the legends use 0.05. I used 0.05.
- **Fig. 5 comparisons:** two or three.
- **Standard choices with variants:** random seeds and trial draws, and the lick time assigned to each bin.
- **Single claims:** readings are named in the criterion for the M1 comparison, the 34 mice in Fig. 1b, the measure for Fig. 3p, cell matching in Supp. Fig. 12a, and the PCA cells. The paper gives no measure for the time-scaling result (Fig. 3f) or the PT activity patterns (Fig. 5h). I built those criteria from its own plots and definitions, so the second reader should look at them closely.

**Missing from what was supplied**
- **Main-article PDF:** p-values printed only in the panels of Figs. 3n–p (left), 5g, 5i–k, 6b–d and 6h (PT upper) were not read. The affected claims say so.
- **Other files:** the Source Data file, Reporting Summary and Peer Review file were not supplied.
- **M1 control (Fig. 1c):** the paper itself gives no p-values for it.

The opening comment also lists inconsistencies within the paper. For example, the Methods give 14,906 units, but the rows of Supplementary Table 3 sum to 14,096.
