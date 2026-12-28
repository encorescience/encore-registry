# Stevenson et al. (2020) from Figshare 11841708

Tests the findings of [Stevenson et al. (2020)](https://doi.org/10.1098/rsos.191338) on the workbook
deposited with the paper, [Figshare 11841708, version 1](https://doi.org/10.6084/m9.figshare.11841708.v1).
It holds one row for each of 105 adults who ate a Western-style diet or their habitual diet for a week.

Of 38 claims, 29 are reproduced, 3 are not reproduced and 6 are blocked because the workbook lacks the data.
The analyses behind the paper's main findings give its printed statistics.
Three of those results, the two wanting and liking interactions and memory retention on Day 8, are not significant
without the 30 participants whose Day 1 values fall outside an inclusion criterion. Leaving out 30 participants at
random has the same effect on each of the three, taken separately, in 44 to 64% of draws.

| Claim | Outcome |
|---|---|
| The WS-diet and control groups did not differ significantly on any baseline measure taken on Day 1 (gender, age, body mass index, waist, mood, WS-diet score, activity, eating attitudes, sleep quality and matrix reasoning). | Reproduced |
| Both groups' Western-style dietary intake scores fell around 0.7 s.d. below the normative mean for students, indicating a generally healthier diet than average. | Reproduced |
| Energy intake at the laboratory breakfast was higher in the WS-diet group than in controls on Days 1 and 8, and did not change between days or differently by group. | Reproduced |
| The volume eaten at breakfast did not differ by day, by group or by their interaction. | Reproduced |
| Blood glucose rose significantly across breakfast. | Reproduced |
| The change in blood glucose across breakfast did not differ by day, by group or by their interaction. | Reproduced |
| Hunger, fullness and thirst ratings changed across breakfast, hunger and thirst falling and fullness rising. | Reproduced |
| The changes in hunger, fullness and thirst across breakfast did not differ by day, by group or by their interaction. | Not reproduced |
| Ratings of how much breakfast was liked and how filling it was did not differ by group, by day or by their interaction; participants found it generally pleasant and filling. | Reproduced |
| Ratings of happiness, sadness, relaxedness and alertness showed no group-related differences. | Not reproduced |
| Weight, height and waist circumference did not differ across test days. | Blocked: data missing |
| The WS-diet group reported eating most of the target food (92.5% of the fast food, 88.0% of the waffles); 60% returned both fast-food receipts, 75% at least one, and 89% returned photographs of all waffle occasions. | Blocked: data missing |
| During the intervention the WS-diet group's diaries showed higher saturated fat and sugar intake and greater overall energy intake than controls'. | Reproduced |
| The WS-diet group's diaries also showed a lower share of protein and a higher share of total fat than controls', with no significant difference in total carbohydrate. | Reproduced |
| Liking ratings fell significantly less across breakfast than wanting and want more ratings did, in each group and on each day. | Reproduced |
| How the three ratings changed across breakfast depended jointly on rating type, day and diet group. | Reproduced |
| No effect other than Rating type and the three-way interaction was found in the ANOVA of the changes in the three ratings. | Reproduced |
| The interaction of rating type, day and group was significant when only wanting and liking were contrasted, the difference between their changes across breakfast being smaller in the WS-diet group after the intervention. | Reproduced |
| The interaction of rating type, day and group was not significant when want more was contrasted with liking, or wanting with want more. | Reproduced |
| Within the WS-diet group, the difference between the changes in wanting and liking across breakfast was significantly smaller on Day 8 than on Day 1. | Reproduced |
| In controls, the difference between the changes in wanting and liking across breakfast did not change between Day 1 and Day 8. | Reproduced |
| On Day 8, after the intervention, the difference between the changes in wanting and liking across breakfast was smaller in the WS-diet group than in controls. | Reproduced |
| The group difference on the wanting and liking test was not present on Day 1, before the intervention. | Reproduced |
| After the intervention, wanting and liking declined to an equivalent degree across breakfast in the WS-diet group. | Not reproduced |
| Before breakfast, the WS-diet group gave lower wanting, liking and want more ratings than controls on both days. | Blocked: data missing |
| The group difference in pre-breakfast ratings did not depend on rating type or day. | Blocked: data missing |
| Controlling for energy intake at breakfast increased the size of the key effects on the wanting and liking test. | Reproduced |
| On Day 8, adjusting for Day 1, HVLT delayed retention was lower in the WS-diet group (92.0%) than in controls (97.0%). | Reproduced |
| Digit span on Day 8, a control test, did not differ between groups. | Reproduced |
| At the three-week follow-up (Day 29), HVLT retention no longer differed between groups. | Reproduced |
| Digit span on Day 29 did not differ between groups. | Reproduced |
| Both groups learned the HVLT word list over three trials and kept most of it at the delayed trial on every test day, with the mean scores of Table 3. | Blocked: data missing |
| The everyday memory scale and the food craving measure showed no group effects on Day 8 or Day 29. | Blocked: data missing |
| The appetitive control score changed from Day 1 to Day 8 by 9.5 in the WS-diet group, a loss of control, and by -3.5 in controls. | Reproduced |
| Over all participants, a larger fall in HVLT retention from Day 1 to Day 8 went with a larger loss of appetitive control (Spearman's rho 0.25). | Reproduced |
| In the WS-diet group, the fall in HVLT retention was strongly correlated with the loss of appetitive control (Spearman's rho 0.46). | Reproduced |
| In controls, the change in HVLT retention was not related to the change in appetitive control (Spearman's rho 0.01). | Reproduced |
| The correlation between HVLT change and appetitive control change was reliably stronger in the WS-diet group than in controls. | Reproduced |

A failure to reproduce here may be a failure of this attempt, not of the paper: see the reasoning and the differences from the paper's method.

Checks made on the data: counts by group, gender and day against the paper; the group means against
Tables 1 to 3; the DASS total against its subscales; the diary percentages against 100; the two
derived difference columns against the columns they come from; and the helper's ANOVA against nested
least-squares models. The problems found are in the attempt record,
[`attempts/stevenson-2020-01.yaml`](../../attempts/stevenson-2020-01.yaml), with the reasons for each
outcome and the differences from the paper's method.

- `reproduce_stevenson_2020.ipynb`: the analysis.
- `wsdiet.py`: reads the workbook, names its columns, and holds the ANOVA, ANCOVA, bootstrap and
  correlation tests. Other notebooks on this dataset can import it.
