# lohani-2022 · recorder · run 52790620703

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; echo; echo "=== knierim"; cat docs/pilot-notes/knierim-2000-02.md; echo "=== row"; python tools/readme_row.py lohani-2022; ls -la transcripts/lohani-2022 attempts/lohani* summaries | head -60; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if '001172' in map(str,o.values()): print(json.dumps(o,indent=1))
        for k,v in o.items():
            if '001172' in k: print(k,json.dumps(v,indent=1))
            w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

**Agent calls Bash**

```bash
wc -c attempts/lohani-2022-02.yaml claims/lohani-2022.yaml transcripts/lohani-2022/*-report.md; cat claims/lohani-2022.yaml
```

**Agent calls Read**

```json
{
 "file_path": "attempts/lohani-2022-02.yaml",
 "allow_large": true
}
```

```
<persisted-output>
Output too large (43.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f1afad56-e4fd-4867-9a4c-9d7253811373/tool-results/bklnzi65j.txt

Preview (first 2KB):
=== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
[... 14 more lines not kept]
```

```
1	schema_version: 3
2	id: lohani-2022-02
3	datasets:
4	- archive: dandi
5	  id: '001172'
6	  version: draft
7	  modified: '2026-12-04T01:42:09.756976Z'
8	  relation: primary
9	paper: doi:10.1038/s41593-022-01202-6
10	date: '2026-12-30'
11	entry: lohani-2022
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1010 more lines not kept]
```

```
<persisted-output>
Output too large (30.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f1afad56-e4fd-4867-9a4c-9d7253811373/tool-results/bclrs8nt6.txt

Preview (first 2KB):
 67176 attempts/lohani-2022-02.yaml
 31280 claims/lohani-2022.yaml
  6361 transcripts/lohani-2022/author-report.md
  2671 transcripts/lohani-2022/author-revise-1-report.md
  2138 transcripts/lohani-2022/author-revise-2-report.md
  3637 transcripts/lohani-2022/reconcile-report.md
 10447 transcripts/lohani-2022/verifier-1-report.md
  8330 transcripts/lohani-2022/verifier-2-report.md
132040 total
# Claims for Lohani, Moberly et al. (2022) on dandiset 001172.
# Source: the accepted author manuscript in PubMed Central (PMC10661869), full text, read from its
# Results, figure legends and Methods. The version of record is not open access.
# Quotes and statistics added 2026-10-19 from the full text (PMC10661869, JATS XML via NCBI E-utilities).
#
# When these criteria were written, the author had seen the data check only, run outside the
# notebook while preparing: the file list, the metadata and every dataset of the files, the frame
[... 16 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f1afad56-e4fd-4867-9a4c-9d7253811373/tool-results/bklnzi65j.txt",
 "allow_large": true
}
```

```
1	=== docs/pilot-notes/abramson-2023-01.md
2	# abramson-2023, Abramson et al. 2023
3	
4	Ten claims reproduced on the dataset, three partially and three not
5	reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
6	keeping cells, which the paper leaves open: all 12 combinations of its readings
7	were run, and where they differ the one whose counts are closest to the paper's
8	444 and 235 cells (acb) decides, as the claims file directs. Both verification
9	rounds agreed with all 16 outcomes and nothing was proposed after the second,
10	so there was no third round. It pins version 288013. The paper, Abramson,
11	Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
12	distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
13	Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
14	fixed distance, and reports that distance cells are the majority in
15	fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
16	claims were written from the version of record and the authors' code, without
17	the figure images, so counts printed only in figures are not held to a value.
18	Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
19	BK49's own dependence on session type could not. Cell type depends on session
20	type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 629 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/lohani-2022.yaml",
 "allow_large": true
}
```

```
1	# Claims for Lohani, Moberly et al. (2022) on dandiset 001172.
2	# Source: the accepted author manuscript in PubMed Central (PMC10661869), full text, read from its
3	# Results, figure legends and Methods. The version of record is not open access.
4	# Quotes and statistics added 2026-10-19 from the full text (PMC10661869, JATS XML via NCBI E-utilities).
5	#
6	# When these criteria were written, the author had seen the data check only, run outside the
7	# notebook while preparing: the file list, the metadata and every dataset of the files, the frame
8	# counts of all 16 sessions, the stimulus and air-puff tables, the match of the ΔF/F brain mask to
9	# the paper code's brainMask.mat (rotated by 180 degrees), and, on one session (grabAM05,
10	# 11222019 spont), the frame offset between raw and ΔF/F movies (499 frames), the lag between
11	# wheel speed and the calcium signal under the files' timing (499 frames), the lag between
12	# FaceMap PC1 and wheel speed under the files' timestamps and under the camera pulses, and the
13	# identity of the parcellated series (calcium, 150 frames later than the ΔF/F). No claim's
14	# analysis had been run.
15	#
16	# The author also read the paper's code (github.com/cardin-higley-lab/Lohani_Moberly_et_al_2022,
17	# commit c337686fb3776112f1609ec1a19256d277c930fd) and the conversion code
18	# (github.com/catalystneuro/higley-lab-to-nwb, commit 20c40d39412e7c94219438f33cae52a765ba3d87).
19	#
20	# The dandiset holds 4 of the paper's 6 ACh3.0 and jRCaMP1b mice (grabAM05 to grabAM08; the code
[... 548 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/lohani-2022; cat author-report.md author-revise-1-report.md author-revise-2-report.md reconcile-report.md
```

```
The attempt is finished: 26 claims, of which 11 reproduced, 7 partially reproduced, 3 not reproduced and 5 blocked. The entry passes its checks and ran clean from a fresh environment. The handover package is built, and nothing was committed or pushed. I saw no earlier attempt's results.

## 1. Outcomes

"(A)" marks an outcome that rests on a stated assumption.

| Claim | Outcome | Key numbers |
|---|---|---|
| `allen-parcel-link` | Partial (A) | Masks fit under one orientation only; left VISp has the largest response in 2 of 4 mice |
| `fig2a-r2-differs-across-areas` | Reproduced | p = 1.9e-6 (ACh), 4.4e-6 (calcium) |
| `fig2b-ap-gradient-inverted` | Reproduced | rho -0.716 (ACh), 0.575 (calcium) |
| `fig2c-face-best-predictor-ach` | Reproduced | 4 of 4 mice, p = 0.018 |
| `fig2c-face-best-predictor-calcium` | Reproduced | 4 of 4 mice, but one by only 0.0001 in R² |
| `s7-face-onset-transients` | Partial | ACh 0.726%; calcium 0.918%, above tolerance |
| `s7-locomotion-onset-transients` | Partial | ACh 0.762%, p = 0.068; calcium 1.961%, above tolerance |
| `s7-ach-transients-same-across-states` | Reproduced | p = 0.868 |
| `s7-calcium-transients-largest-at-locomotion` | Partial | 4 of 4 mice, p = 0.084 |
| `s7-ap-gradient-transients` | Reproduced | ACh rho -0.595 and -0.752; calcium not significant |
| `fig3c-ach-sustained-face` | Reproduced (A) | -0.103% to 0.121%, p = 0.042; 11 of 24 variants reproduce, 13 are partial |
| `fig3c-ach-locomotion-no-further-increase` | Reproduced | p = 0.461 |
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/lohani-2022/verifier-1-report.md transcripts/lohani-2022/verifier-2-report.md
```

```
Exit code 2
cat: transcripts/lohani-2022/verifier-1-report.md: No such file or directory
cat: transcripts/lohani-2022/verifier-2-report.md: No such file or directory
```

**Agent calls Bash**

```bash
cd  && cat transcripts/lohani-2022/verifier-1-report.md transcripts/lohani-2022/verifier-2-report.md
```

```
# Verifier report, round 1: Lohani et al. (2022), DANDI:001172 draft

I read all executed outputs, ran `meso.py` helpers on synthetic data, and read the paper's text, its supplement and the linked code at commit c337686. I also queried the archive. I did not re-run the notebook.

The claims file has 26 claims: 21 tested and 5 treated as blocked. My outcomes for the 21 are 10 reproduced, 8 partially reproduced and 3 not reproduced.

**Reference analysis.** For the sustained-state claims I use all sessions, puffs "code", last quiet period **left out**. This is the only reading that matches Supplemental Table 1 (see B2).

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| allen-parcel-link | partially_reproduced | The mask matches under rot180 only (100% in 31 of 32 movies, best other 98.18%). One calcium movie is at 99.6%, below the 99.9% rule (B4). L-VISp is largest in 2 of 4 mice (3 needed), a left visual parcel is largest in 4 of 4, and left is above right in 4 of 4. |
| fig2a-r2-differs-across-areas | reproduced | Friedman p = 1.9e-6 (ACh) and 4.4e-6 (calcium). |
| fig2b-ap-gradient-inverted | reproduced | ACh rho = -0.716, p = 0.00012; calcium rho = +0.575, p = 0.0041. The paper has -0.871 and +0.574. |
| fig2c-face-best-predictor-ach | reproduced | p = 0.018, face highest in 4 of 4 mice. ΔR² agrees (p = 0.039). |
| fig2c-face-best-predictor-calcium | reproduced, fragile | p = 0.018, face highest in 4 of 4, but by 0.0884 to 0.0883 over wheel in grabAM07. The pooled-R² variant gives 3 of 4. |
| s7-face-onset-transients | partially_reproduced | Both are above 0 (p = 0.009 and 0.006). ACh 0.726 is within tolerance; calcium 0.918 is outside 0.69 ± 0.15. |
| s7-locomotion-onset-transients | partially_reproduced | Both are positive in every mouse. ACh 0.762 is within tolerance but p = 0.068; calcium 1.96 is outside 1.50 ± 0.11. |
| s7-ach-transients-same-across-states | reproduced | Onset type p = 0.868. This is weak evidence of absence: n = 4, and per-mouse 
[... 167 more lines not kept]
```

**Agent calls Bash**

```bash
head -qn 1 docs/pilot-notes/*-02.md | tail -n 25; ls docs/pilot-notes | grep lohani; cat summaries/README.md summaries/abramson-2023-01.md summaries/azcorra-2023-02.md summaries/asari-2009-02.md; cat docs/pilot-notes/azcorra-2023-02.md; git status --short
```

```
# 000691, Scherrer et al. 2023, second attempt
# schwab-2020, Schwab et al. 2020, second attempt
# 001271, Semenov et al. 2025
# 001516, Semenov et al. 2026
# senzai-2017, Senzai et al. 2017, second attempt
# siegle-2021, Siegle et al. 2021, again (blind repeat of siegle-2021-01)
# 001276, Silkuniene et al. 2025
# sylwestrak-2022, Sylwestrak et al. 2022, second attempt
# tang-2025, Tang et al. 2025, second attempt
# tingley-2018 again, Tingley et al. 2018
# tingley-2019, Tingley et al. 2019, second attempt
# valero-2022, Valero et al. 2022, again on version 0.261203.0131
# vu-2024, Vu et al. 2024, second attempt
# wang-2025, Wang et al. 2025, second attempt
# crcns-fcx-1, Watson et al. 2016
# xiao-2024, Xiao et al. 2024, second attempt
# yang-2025, Yang et al. 2025, second attempt
# yang-2025-integrator, Yang et al. 2025, second attempt
# yang-2026-electrophysiological, Yang et al. 2026, second attempt
# yang-2026-flexible, Yang et al. 2026, second attempt
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/lohani-2022-02.md <<'E'
# lohani-2022, Lohani et al. 2022, second attempt

Ten claims reproduced on the dataset, eight partially, three not reproduced and
four blocked, all four for missing data; the link claim `allen-parcel-link`,
that the paper's Allen parcel masks can be laid on the files' pixels, is counted
apart and partially reproduced. Seven outcomes rest on an assumption, the link
claim among them. The first verification round agreed with 24 of the 26 outcomes
and gave `fig3c-ach-sustained-face` as partially reproduced where the record had
reproduced, and held that `s3-hemodynamic-correction`, which the record had
blocked, could be tested in part; the author took both, and the second is now
partially reproduced. The second round agreed with all 26 and nothing was
proposed after it, so there was no third round. The attempt pins `draft`,
modified on 2026-12-04. The paper, Lohani, Moberly et al., "Spatiotemporally
heterogeneous coordination of cholinergic and neocortical activity"
(doi:10.1038/s41593-022-01202-6), images acetylcholine (ACh3.0) and calcium
(jRCaMP1b) together across the neocortex of awake mice, and reports that
behavioral state is linked most strongly to ACh in frontal and to calcium in
posterior areas, that facial movement is the best predictor of both, and that
facial movement and locomotion change the correlations between areas and between
the two signals. The claims were written from the accepted manuscript in PubMed
Central, as the version of record is not open access. The imaging claims could
be tested on 4 of the paper's 6 mice; the ECoG, scopolamine, sensor validation
and cholinergic axon claims could not, and the hemodynamic correction only in
the ACh3.0 mice. The gradients of the regression are inverted as reported (rho
-0.716 for ACh and 0.575 for calcium, against -0.871 and 0.574), and face
movement predicts both signals best in 4 of 4 mice, though for calcium by 0.0001
in R2 in grabAM07. Locomotion lowers ACh correlations in 158 of 253 pairs, and
face movement raises calcium correlations in 104. `fig5-coupling-up-with-face`
is partial with 2 of 23 parcels where the criterion asks for 12, and
`fig5-coupling-down-frontal-with-locomotion` finds no parcel, the largest
decrease being in MOs (uncorrected p = 0.006, corrected 0.51). Four outcomes
turn on one session, grabAM07 11262019, which the claims file leaves out for
want of an air-puff table that the draft now has, and which gives that mouse its
only matched epoch: without it `fig3c-ach-sustained-face`,
`fig3d-ach-frontal-above-visual` and `fig4a-ach-correlations-up-with-face` would
be reproduced and `fig3c-calcium-sustained` partially reproduced. The record
calls the rise of ACh correlations with face movement undecided by these data:
0 of 253 pairs pass with 10,000 permutations, where 16 must reach the smallest
possible p before any does, and 10 to 12 pass with 100,000. The two claims of no
difference in ACh between face movement and locomotion reproduce with weak
support, and the tolerances are the paper's SEM over 6 mice applied to 4. The
link claim is partial under a mask rule relaxed after one of 32 movies failed
it; read strictly it would be not reproduced. Round 1 also found that the epochs
match the paper's Supplemental Table 1 only when the quiet period after the last
run is left out, which became the main analysis, and that the paper's code runs
paired t-tests where the criterion uses a pooled LSD, so both are now shown;
tables leaving out each mouse and a comparison with the published Figure 2
values were added. Round 2 found that the summary counted three outcomes
depending on that session where there are four, and that two findings named cells
that did not show all they state, which were corrected. Against the first
attempt five outcomes changed: `fig3c-calcium-sustained` from partially to not
reproduced, `fig3d-ach-frontal-above-visual` from reproduced to partially and
`fig4a-ach-correlations-up-with-face` from reproduced to not reproduced, all
three because the draft has the air-puff table of that session;
`fig3c-ach-sustained-face` from reproduced to partially, from the reading of the
last quiet period together with that session; and `s3-hemodynamic-correction`
from blocked to partially, as the signals were rebuilt from the raw movies. The
attempt was blind to the first. Five questions went to a reader in
`questions/lohani-2022.yaml`. The notebook ran in 225 s at first, 1,147 s after
round 1 and 1,025 s after round 2. No model fit or claim test failed, though a
few of the author's scripts crashed during development and were fixed;
Supplemental Table 3 could not be downloaded, so the significant pairs are not
compared with it.

The dataset was converted by CatalystNeuro (catalystneuro/higley-lab-to-nwb). It
holds 4 of the paper's 6 ACh3.0 and jRCaMP1b mice and none of the data behind
the ECoG, pharmacology, control mouse (GFP, mCherry), sensor validation and
cholinergic axon results, so four of the 26 claims cannot be tested and a fifth
only in the ACh3.0 mice (major). Three sessions of the four mice that the paper
analysed are also missing, one of grabAM06 and two of grabAM08 (major). The
other findings on the data are minor. The control dF/F (`DfOverFControl`) is
smoothed in time over five raw frames, a Gaussian with an SD of one frame, which
neither its description nor the paper's Methods or code says. In the calcium
dF/F of grabAM08 11232019-spont, 263 of the 401 pixels of right auditory cortex
are NaN in every frame read, which the files do not mention, so the stored R-AUD
trace averages the other 138. The files with visual stimuli do not say on which
side of the mouse the monitor stood, the sex of all four mice is U, and the age
is the same range, P60D/P100D, for all. Of the first attempt's eleven findings,
eight are fixed (the times of the dF/F movies and of the face, pupil, eye and
video series, the parcellated series, the dF/F descriptions and Allen parcels,
the visual stimulus columns, the missing air-puff table, the selection of puffs,
and the units and sign of wheel speed), one is partly fixed (the pixels without
calcium data, zeros before and NaN now) and two are still present (the side of
the monitor, the missing mice and data). In the paper's code, the script for
sustained states keeps the quiet period after the last run, while Supplemental
Table 1 fits only without it (24.20 s for grabAM05 11222019-spont, where the
script gives 29.20 s); paired t-tests are run where the paper names LSD, and a
pooled LSD on the paper's calcium numbers would give p = 0.249 for high against
low face where it reports 0.020; and the baseline filter has a length of 1000
where the Methods give 100, with the files' control dF/F matching the longer
one. The questions put to the paper's authors are whether the quiet period after
the last run was left out, whether epochs were averaged or the frames of a
session pooled, whether both hemispheres were used for Figure 3d, whether air
puffs with locomotion near them were left in the quiet periods, and for Figure
S3 whether the minimum was taken in each trial or on the mean of the trials (p =
0.037 and 0.193 for calcium here), how the pixel-wise regression was done and
whether the 395 nm signal was smoothed before it.

The author's points on the protocol: it does not say what to do when a new draft
removes the reason for a choice in the claims file, and the paper was followed
with both versions shown; the mask criterion does not say whether each movie
must match alone or a session's two movies together, and they were taken
together; it asks for non-zero pixels where those outside the brain are now NaN,
so finite, non-zero pixels were counted; with 10,000 permutations at least 16 of
253 pairs must reach the smallest possible p before any can pass, and the
criterion was kept; `s3-hemodynamic-correction` has no criterion, and it was
blocked at first; "averaged over epochs and sessions" can be read in more than
one way, and the alternatives were shown; and the handover removes the
conclusion cells but not the outcomes the cells print for each variant, which
the verifier therefore sees, and the protocol should say whether that is
allowed.
E
cat > summaries/lohani-2022-02.md <<'E'
Several of the paper's main findings held up in this data, but others did not or held only in part. Behavioral state was linked most strongly to acetylcholine in frontal cortex and to calcium in posterior cortex, facial movement predicted both signals best, and locomotion reduced correlations between areas, as reported. Acetylcholine correlations did not rise significantly with facial movement, nor calcium consistently with locomotion, both decided by one mouse with a single usable epoch. Coupling between the two signals rose with facial movement in only 2 of 23 areas and showed no significant frontal drop with locomotion, in four of the paper's six mice. The electrocorticogram and scopolamine findings could not be tested, as those recordings are missing from the dataset.
E
wc -w summaries/lohani-2022-02.md; grep -nE '—|–|\*\*|\brather\b' docs/pilot-notes/lohani-2022-02.md summaries/lohani-2022-02.md; git status --short docs summaries attempts claims entries
grep -c '' questions/lohani-2022.yaml; awk 'length>80' docs/pilot-notes/lohani-2022-02.md
```

```
122 summaries/lohani-2022-02.md
?? docs/pilot-notes/lohani-2022-02.md
?? summaries/lohani-2022-02.md
61
depending on that session where there are four, and that two findings named cells
```

**Agent calls Bash**

```bash
sed -i 's/Several of the paper.s main findings held up in this data, but others did not or held only in part\./Several of the paper'"'"'s main findings held up in this data, but others failed or held only in part./; s/, as those recordings are missing from the dataset\./, as the dataset lacks those recordings./; s/Coupling between the two signals rose/Coupling between the signals rose/' summaries/lohani-2022-02.md
sed -i 's/^depending on that session where there are four, and that two findings named cells$/depending on that session where there are four, and that two findings named\ncells/' docs/pilot-notes/lohani-2022-02.md
python - <<'E'
import re
p='docs/pilot-notes/lohani-2022-02.md'
s=open(p).read().replace("named\ncells\nthat did","named\ncells that did")
open(p,'w').write(s)
E
wc -w summaries/lohani-2022-02.md; awk 'length>80' docs/pilot-notes/lohani-2022-02.md; cat docs/pilot-notes/lohani-2022-02.md summaries/lohani-2022-02.md
```

```
118 summaries/lohani-2022-02.md
# lohani-2022, Lohani et al. 2022, second attempt

Ten claims reproduced on the dataset, eight partially, three not reproduced and
four blocked, all four for missing data; the link claim `allen-parcel-link`,
that the paper's Allen parcel masks can be laid on the files' pixels, is counted
apart and partially reproduced. Seven outcomes rest on an assumption, the link
claim among them. The first verification round agreed with 24 of the 26 outcomes
and gave `fig3c-ach-sustained-face` as partially reproduced where the record had
reproduced, and held that `s3-hemodynamic-correction`, which the record had
blocked, could be tested in part; the author took both, and the second is now
partially reproduced. The second round agreed with all 26 and nothing was
proposed after it, so there was no third round. The attempt pins `draft`,
modified on 2026-12-04. The paper, Lohani, Moberly et al., "Spatiotemporally
heterogeneous coordination of cholinergic and neocortical activity"
(doi:10.1038/s41593-022-01202-6), images acetylcholine (ACh3.0) and calcium
(jRCaMP1b) together across the neocortex of awake mice, and reports that
behavioral state is linked most strongly to ACh in frontal and to calcium in
posterior areas, that facial movement is the best predictor of both, and that
facial movement and locomotion change the correlations between areas and between
[... 93 more lines not kept]
```

**Agent**

I wrote both files and changed nothing else: `docs/pilot-notes/lohani-2022-02.md` and `summaries/lohani-2022-02.md` (118 words). Nothing is committed.

# lohani-2022, Lohani et al. 2022, second attempt

Ten claims reproduced on the dataset, eight partially, three not reproduced and
four blocked, all four for missing data; the link claim `allen-parcel-link`,
that the paper's Allen parcel masks can be laid on the files' pixels, is counted
apart and partially reproduced. Seven outcomes rest on an assumption, the link
claim among them. The first verification round agreed with 24 of the 26 outcomes
and gave `fig3c-ach-sustained-face` as partially reproduced where the record had
reproduced, and held that `s3-hemodynamic-correction`, which the record had
blocked, could be tested in part; the author took both, and the second is now
partially reproduced. The second round agreed with all 26 and nothing was
proposed after it, so there was no third round. The attempt pins `draft`,
modified on 2026-12-04. The paper, Lohani, Moberly et al., "Spatiotemporally
heterogeneous coordination of cholinergic and neocortical activity"
(doi:10.1038/s41593-022-01202-6), images acetylcholine (ACh3.0) and calcium
(jRCaMP1b) together across the neocortex of awake mice, and reports that
behavioral state is linked most strongly to ACh in frontal and to calcium in
posterior areas, that facial movement is the best predictor of both, and that
facial movement and locomotion change the correlations between areas and between
the two signals. The claims were written from the accepted manuscript in PubMed
Central, as the version of record is not open access. The imaging claims could
be tested on 4 of the paper's 6 mice; the ECoG, scopolamine, sensor validation
and cholinergic axon claims could not, and the hemodynamic correction only in
the ACh3.0 mice. The gradients of the regression are inverted as reported (rho
-0.716 for ACh and 0.575 for calcium, against -0.871 and 0.574), and face
movement predicts both signals best in 4 of 4 mice, though for calcium by 0.0001
in R2 in grabAM07. Locomotion lowers ACh correlations in 158 of 253 pairs, and
face movement raises calcium correlations in 104. `fig5-coupling-up-with-face`
is partial with 2 of 23 parcels where the criterion asks for 12, and
`fig5-coupling-down-frontal-with-locomotion` finds no parcel, the largest
decrease being in MOs (uncorrected p = 0.006, corrected 0.51). Four outcomes
turn on one session, grabAM07 11262019, which the claims file leaves out for
want of an air-puff table that the draft now has, and which gives that mouse its
only matched epoch: without it `fig3c-ach-sustained-face`,
`fig3d-ach-frontal-above-visual` and `fig4a-ach-correlations-up-with-face` would
be reproduced and `fig3c-calcium-sustained` partially reproduced. The record
calls the rise of ACh correlations with face movement undecided by these data:
0 of 253 pairs pass with 10,000 permutations, where 16 must reach the smallest
possible p before any does, and 10 to 12 pass with 100,000. The two claims of no
difference in ACh between face movement and locomotion reproduce with weak
support, and the tolerances are the paper's SEM over 6 mice applied to 4. The
link claim is partial under a mask rule relaxed after one of 32 movies failed
it; read strictly it would be not reproduced. Round 1 also found that the epochs
match the paper's Supplemental Table 1 only when the quiet period after the last
run is left out, which became the main analysis, and that the paper's code runs
paired t-tests where the criterion uses a pooled LSD, so both are now shown;
tables leaving out each mouse and a comparison with the published Figure 2
values were added. Round 2 found that the summary counted three outcomes
depending on that session where there are four, and that two findings named
cells that did not show all they state, which were corrected. Against the first
attempt five outcomes changed: `fig3c-calcium-sustained` from partially to not
reproduced, `fig3d-ach-frontal-above-visual` from reproduced to partially and
`fig4a-ach-correlations-up-with-face` from reproduced to not reproduced, all
three because the draft has the air-puff table of that session;
`fig3c-ach-sustained-face` from reproduced to partially, from the reading of the
last quiet period together with that session; and `s3-hemodynamic-correction`
from blocked to partially, as the signals were rebuilt from the raw movies. The
attempt was blind to the first. Five questions went to a reader in
`questions/lohani-2022.yaml`. The notebook ran in 225 s at first, 1,147 s after
round 1 and 1,025 s after round 2. No model fit or claim test failed, though a
few of the author's scripts crashed during development and were fixed;
Supplemental Table 3 could not be downloaded, so the significant pairs are not
compared with it.

The dataset was converted by CatalystNeuro (catalystneuro/higley-lab-to-nwb). It
holds 4 of the paper's 6 ACh3.0 and jRCaMP1b mice and none of the data behind
the ECoG, pharmacology, control mouse (GFP, mCherry), sensor validation and
cholinergic axon results, so four of the 26 claims cannot be tested and a fifth
only in the ACh3.0 mice (major). Three sessions of the four mice that the paper
analysed are also missing, one of grabAM06 and two of grabAM08 (major). The
other findings on the data are minor. The control dF/F (`DfOverFControl`) is
smoothed in time over five raw frames, a Gaussian with an SD of one frame, which
neither its description nor the paper's Methods or code says. In the calcium
dF/F of grabAM08 11232019-spont, 263 of the 401 pixels of right auditory cortex
are NaN in every frame read, which the files do not mention, so the stored R-AUD
trace averages the other 138. The files with visual stimuli do not say on which
side of the mouse the monitor stood, the sex of all four mice is U, and the age
is the same range, P60D/P100D, for all. Of the first attempt's eleven findings,
eight are fixed (the times of the dF/F movies and of the face, pupil, eye and
video series, the parcellated series, the dF/F descriptions and Allen parcels,
the visual stimulus columns, the missing air-puff table, the selection of puffs,
and the units and sign of wheel speed), one is partly fixed (the pixels without
calcium data, zeros before and NaN now) and two are still present (the side of
the monitor, the missing mice and data). In the paper's code, the script for
sustained states keeps the quiet period after the last run, while Supplemental
Table 1 fits only without it (24.20 s for grabAM05 11222019-spont, where the
script gives 29.20 s); paired t-tests are run where the paper names LSD, and a
pooled LSD on the paper's calcium numbers would give p = 0.249 for high against
low face where it reports 0.020; and the baseline filter has a length of 1000
where the Methods give 100, with the files' control dF/F matching the longer
one. The questions put to the paper's authors are whether the quiet period after
the last run was left out, whether epochs were averaged or the frames of a
session pooled, whether both hemispheres were used for Figure 3d, whether air
puffs with locomotion near them were left in the quiet periods, and for Figure
S3 whether the minimum was taken in each trial or on the mean of the trials (p =
0.037 and 0.193 for calcium here), how the pixel-wise regression was done and
whether the 395 nm signal was smoothed before it.

The author's points on the protocol: it does not say what to do when a new draft
removes the reason for a choice in the claims file, and the paper was followed
with both versions shown; the mask criterion does not say whether each movie
must match alone or a session's two movies together, and they were taken
together; it asks for non-zero pixels where those outside the brain are now NaN,
so finite, non-zero pixels were counted; with 10,000 permutations at least 16 of
253 pairs must reach the smallest possible p before any can pass, and the
criterion was kept; `s3-hemodynamic-correction` has no criterion, and it was
blocked at first; "averaged over epochs and sessions" can be read in more than
one way, and the alternatives were shown; and the handover removes the
conclusion cells but not the outcomes the cells print for each variant, which
the verifier therefore sees, and the protocol should say whether that is
allowed.

**Summary**

Several of the paper's main findings held up in this data, but others failed or held only in part. Behavioral state was linked most strongly to acetylcholine in frontal cortex and to calcium in posterior cortex, facial movement predicted both signals best, and locomotion reduced correlations between areas, as reported. Acetylcholine correlations did not rise significantly with facial movement, nor calcium consistently with locomotion, both decided by one mouse with a single usable epoch. Coupling between the signals rose with facial movement in only 2 of 23 areas and showed no significant frontal drop with locomotion, in four of the paper's six mice. The electrocorticogram and scopolamine findings could not be tested, as the dataset lacks those recordings.

## End of run

12 turns, 2 minutes, $1.07 at API prices, result: success.
