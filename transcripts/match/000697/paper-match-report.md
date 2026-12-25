**doi:10.1016/j.cub.2025.09.053, "Behavioral and circuit principles of temperature gradient navigation": `partial`**

- **Deciding evidence:** the paper's key resources table lists `https://doi.org/10.48324/dandi.000697/0.250814.1911` under Deposited data, as "Constant temperature behavior 16 °C", "This study".
- **What the dataset holds:** one of the paper's 12 behavioral conditions. It has 15 larval zebrafish, one file each, swimming in light at a uniform 16 °C. The archive description, "Fish swimming behavior in light at constant 16C", matches the Methods.
- **What can be tested on it:** the 16 °C swim kinematics, meaning the 16 °C curves for displacement, interbout interval and turn angle in Figure 1C to 1E.
- **What cannot be tested on it alone:** comparisons across temperatures, gradient navigation and the Markov model, and the calcium imaging. An attempt on this dataset alone can cover only a narrow part of the paper.

The rest of the paper's raw data are in these dandisets, all listed in `data_in`:

| Data | Dandisets |
|---|---|
| Other uniform temperatures, 18 to 34 °C | DANDI:000698 to DANDI:000706 |
| Cold and hot gradients | DANDI:000707, DANDI:000708 |
| Medulla and trigeminal imaging | DANDI:001337, DANDI:001339 |

The match file gives the relation as `IsDescribedBy`, but the archive's `relatedResource` field is empty in both the published version and the current draft. I left the relation as the script wrote it, and the verdict does not depend on it.

`papers/match/000697.yaml` passes validation. Nothing was committed, and I opened no data files.
