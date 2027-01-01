# Report: feng-2021, author run

I tested all 39 claims from the raw images and events: 21 are reproduced, 8 partially reproduced, 10 not reproduced and none blocked. The entry passes its checks, the final clean run passed and the handover is written. Nothing was committed, and I did not verify my own work.

- **Entry:** `entries/feng-2021/`
- **Record:** `attempts/feng-2021-01.yaml`

## 1. Outcomes

(A) marks the 15 outcomes that rest on a stated assumption.

| Claim | Outcome | Main numbers |
|---|---|---|
| fig1c-accuracy-increases | reproduced | II .314 to .460, RB .282 to .450; t 5.38 and 6.60 |
| accuracy-main-effect-block | reproduced | F 26.64, as in the paper |
| accuracy-no-group-difference | reproduced | F 1.434, p .232; interaction p .612 |
| rt-increases-over-blocks | not reproduced | falls, 1278 to 1238 ms, p .147 |
| rt-rb-slower | reproduced | 1293 against 1206 ms, p .007 |
| rt-no-interaction | reproduced | p .155 |
| brsa-increases-over-blocks | reproduced | F 30.7 |
| brsa-no-group-difference | reproduced | p .124; interaction p .64 |
| rdm-ii-rb-correlation | reproduced | r .9965 (log), .965 (raw) |
| fig3a-ii-learners-use-ii-strategies | partially (A) | chi-square 20.9, paper 25.7 |
| fig3a-rb-learners-use-rb-strategies | partially (A) | chi-square 14.9, paper 70.5 |
| fig3a-strategy-group-difference | partially (A) | b .873, .704, -.170 |
| outlier-scans | partially | 0.90%, paper 1.75%; no group difference |
| figs4a-feedback-activation | reproduced (A) | 7 of 7 regions in both groups |
| feedback-no-group-difference | reproduced | no cluster |
| figs4b-feedback-valence-striatum | reproduced | 4 of 4 in both groups |
| feedback-valence-no-group-difference | reproduced | no cluster |
| fig3b-feedback-group-by-block | reproduced (A) | 9 of 9 with a linear contrast, 3 of 9 with F(5) |
| fig3c-roi-main-effect-block | partially (A) | STG only |
| fig3c-roi-interaction | partially (A) | putamen, IPL and PreCG |
| fig3c-roi-no-group-effect | reproduced (A) | smallest p .109 |
| fig3c-direction-of-change | reproduced | every variant agrees |
| figs5a-sound-activation-ii | reproduced | 15 of 15 |
| figs5b-sound-activation-decreases-ii | reproduced (A) | 2 of 2 |
| figs5cd-sound-activation-rb | partially (A) | network 15 of 15, decrease 2 of 3 |
| sound-activation-no-group-difference | not reproduced | 9 group clusters by the paper's test, none by a t-test on participants' means |
| fig4a-rsa-main-effect-block | not reproduced | at most 4 of 9 |
| fig4a-rsa-main-effect-group | reproduced | both regions, every reading |
| fig4a-rsa-interaction | not reproduced | 0 of 2 |
| fig4b-rsa-profiles | reproduced (A) | signs as in the paper in both regions |
| rsa-slope-ii-faster | not reproduced | no cluster |
| fig4c-ii-brain-behaviour | not reproduced (A) | only STG at blocks 5-6, r .372 |
| fig4c-ii-correlation-grows | partially (A) | STG only |
| fig4c-rb-no-brain-behaviour | reproduced (A) | smallest p .051 |
| fig5a-ii-increasing | not reproduced (A) | 0 of 7 |
| fig5a-ii-no-other-pattern | reproduced | no cluster, but low power |
| fig6a-rb-decreasing | not reproduced | 0 of 3 |
| fig6b-rb-inverted-u | not reproduced | 0 of 5 on the main reading |
| fig6c-rb-increasing | not reproduced | 0 of 3 |

## 2. Dataset, assumptions and questions

**Dataset (five minor findings)**
- `stim.RT` and `stim.ACC` are 0 for the 693 trials without a response, and the sidecar does not say so.
- The headers give 3.5 mm slice spacing; the paper's slices and gap imply 4.6 mm. A fit to the T1 supports the headers.
- Every event duration is 0.
- There is no `participants.tsv`; the same information is in a sourcedata spreadsheet.
- `metadata/` duplicates `derivatives/`.

**Paper and its code**
- **Response times:** the paper's values come out exactly only when missed trials are averaged in as 0 ms. The reported rise reflects fewer misses, not slower responses.
- **Perceptual RDMs:** the deposited ones use raw frequencies; the Methods say log.
- **Cluster extents:** the deposited stRSA maps use 60 to 80 voxels. Family-wise correction asks for 234 to 341 voxels at the smoothness I found.
- **Group effects:** they are tested against error that is not between participants.
- **Strategy fits:** the deposited table differs from the Methods in parameter counts and in its unidimensional models.
- **Misprint:** one standard error is printed as .391; the paper's counts give .350.

**Main assumptions, each also a question for the authors**
- Feedback after no response has its own regressor.
- Figure 3B uses a linear block contrast.
- The ROI ANOVAs are mixed models.
- The group mask and subject factor behind Figures S5, 5 and 6 are my choice.
- Figures 4B and 4C use one RDM per region, as the Methods describe. The mean over spheres would change all four of those outcomes.
- The strategy models were fitted on the normalized stimulus space, and I rebuilt their exact form.

**Questions to a reader:** none.

## 3. Protocol points

1. The OpenNeuro API lists files of other directories for this snapshot. I took the file list from the git tag and matched each file to its S3 version by size and MD5.
2. The protocol does not say whether deposited derivatives may settle open methods. I used them for that, as references, and as the Figure 4B and 4C regions, but never as an outcome.
3. It is unclear whether "under one combination of readings" also covers a partial outcome. I used one reading for all four ROI claims, so `fig4c-ii-brain-behaviour` is not reproduced; under the other reading it would be partial.
4. The claims file has no reading for F tests with one degree of freedom, which the deposited maps show. I ran both.
5. A claim of absence is judged on the paper's test even when its error term is wrong. I followed that and showed the cleaner test.
6. There is no rule for replacing SPM12, which needs MATLAB. I wrote equivalents and recorded normalization as a substitution.
7. Any text edit in an entry forces a full rerun. I reran once to remove bold labels and correct one digit.
8. The example entry uses bold labels, which your brief forbids. I followed the brief.

## 4. Runtime and failures

- **Runtime:** the final run took 46 minutes, 35 of them imaging, at about 1.4 GB per process. The two full runs printed identical results.
- **ANTs:** too slow for 60 participants, so I wrote the registration myself.
- **First coregistration:** it was wrong; I fixed it before any group analysis.
- **Coverage:** the mask of voxels present in all 60 participants keeps only about a third of the putamen and little of the pallidum, which limits what can be found there.
