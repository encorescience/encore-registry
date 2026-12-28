The claims file for `lanfranco-2025` is ready for an attempt. I made 10 corrections, and none changed a claim's id or the main findings.

**Checker:** `claims/lanfranco-2025.yaml: 35 claims, 33 quotes, 37 statistical values, 0 problems`. That is on the final file. The run before it failed once because one of my own `checks` lines contained ": ", which I then fixed.

**Changes, by claim:**
- **Header and `exp3-rt-no-asynchrony-effect`:** the file said the Experiment 3 ANOVA error degrees of freedom (120, 156, 176) match no repeated-measures design on 65 or 41 participants. That is wrong for 120: 3 × 40 is exactly a one-way repeated-measures design on 41. The header now says what each value fits, and decision times are also run on those 41.
- **`exp3-vratio-drift-increases`:** the file said reading (a) matches the printed F(3, 156). A between-groups ANOVA on 41 participants gives 160, so it now says neither reading fits exactly.
- **`exp1-bias-left` and `exp1-pas-bias-none`:** the paper never says whether the bias t-tests are one-sided or two-sided. The two claims had settled it in opposite ways, one-sided for one and two-sided for the other. It is now named as open, and both readings are run.
- **Header, Experiment 2 post hoc tests:** reading (b) used Bonferroni correction, which the paper never mentions. It is now uncorrected paired t-tests, since Fig. S4 marks "*p < .05" and names no correction.
- **`exp1-mratio-constant` and `ce2-mratio-88-above-52`:** the criteria cited Fig. 2H and Fig. 3H for which pairs of asynchronies are compared. The writer says it never saw those figures as images, so they now cite the text's "31 ms vs. 18 ms, 52 ms vs. 31 ms, and so on" and the Fig. 3H legend. The statement now uses the paper's wording.
- **`exp1-mratio-bayes-anova`:** removed "as JASP computes it". The paper analysed Experiment 1 in MATLAB and names JASP only for Experiment 3.
- **`exp1-table-s2-means`:** the criterion said the Table S2 SDs are "matched to 10%" but never counted them. They are now reported but not counted.
- **`exp2-mratio-touches-constant` and `exp2-mratio-asynchrony-constant`:** both pool trials over the other factor, which the paper never states. That is now named as open in the header and in each criterion.

**Still open:**
- **Details read only from figure images:** no PDF renderer was available, so I couldn't confirm what the writer read from SI images. That covers the Experiment 2 asynchronies (18, 36, 72, 144 ms), which experiment is higher in Fig. S3A (`exp1-vs-ce2-dprime`), and nine touches being lower than six in Fig. S4K. The Fig. S5C legend does confirm 18 and 36 ms for Experiment 3.
- **The paper's own inconsistencies:** these stay recorded, not resolved:
  - the 31 ms meta-d′ Bayes factor (text says above 10; Fig. 2F gives 6.8 to 11.6);
  - d = 0.183 at 88 ms in Control Experiment 2, which doesn't follow from its t;
  - Experiment 2's meta-d′ degrees of freedom don't fit 44 participants, and the main text says 44 where the SI says 45;
  - the Fig. 4C and 4F Bayes factors are below 1.4 although the legends call the evidence "overwhelming" (no claim uses them).
- **Tight tolerances:** the 10% tolerances on near-zero Table S2 means follow the protocol rule but are very narrow. The claims already allow for this by needing only 8 of 10 (or 4 of 5) values to match.

Every main finding has a claim, and none comes from outside this paper. Nothing was committed or pushed.
