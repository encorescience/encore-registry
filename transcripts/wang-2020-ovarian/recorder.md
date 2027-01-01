# wang-2020-ovarian · recorder · run 53088412039

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "=== $f"; cat "$f"; done; ls transcripts/wang-2020-ovarian entries/wang-2020-ovarian summaries | head -60; python tools/readme_row.py wang-2020-ovarian; wc attempts/wang-2020-ovarian-01.yaml claims/wang-2020-ovarian.yaml transcripts/wang-2020-ovarian/*.md; grep -n -B12 -A25 'ds003114' targets/dandisets.json | cut -c1-1500
```

**Agent calls Bash**

```bash
cat claims/wang-2020-ovarian.yaml
```

**Agent calls Bash**

```bash
cat transcripts/wang-2020-ovarian/author-report.md; for f in transcripts/wang-2020-ovarian/*-report.md; do case $f in *author-report.md) ;; *) echo "=== $f"; cat $f;; esac; done
```

**Agent calls Read**

```json
{
 "file_path": "attempts/wang-2020-ovarian-01.yaml"
}
```

```
<persisted-output>
Output too large (38.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0fc7a39f-6099-4837-957c-bea94c98e91a/tool-results/bs36j605b.txt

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
<persisted-output>
Output too large (44.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0fc7a39f-6099-4837-957c-bea94c98e91a/tool-results/bb5bltpqn.txt

Preview (first 2KB):
# Claims for Wang, Zhuang, Fu, Lei, Fan & Zhang (2020), "How ovarian hormones influence the
# behavioral activation and inhibition system through the dopamine pathway", PLoS ONE 15(8),
# e0237032, doi:10.1371/journal.pone.0237032, on OPENNEURO:ds003114.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (version pilot-20).
#
# Text read: the full text of the published article as served by PubMed Central (PMC7425921, JATS),
# in paper/10.1371-journal.pone.0237032.txt, with Tables 1 to 5 and all legends; and the four
# supplementary tables S1 to S4 (docx). No PDF and no images were supplied, so Figs 1 to 4 and
# S1 to S3 Figs were not seen; only their legends were read. Every number below is printed in the
# text, a table or a supplementary table.
# Code read: none. The paper links no analysis code. It names DPABI V3.2, SPM8, SPSS 19.0 and
# PROCESS (Model 1).
# The dataset's title and README were read (they cite this paper); its files were not looked at.
#
# DATA THE PAPER USED. 53 healthy right-handed women, 19 to 28 years; two excluded for head motion
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (35.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0fc7a39f-6099-4837-957c-bea94c98e91a/tool-results/bt4v2hoj1.txt

Preview (first 2KB):
The attempt on Wang et al. 2020 is finished and handed over: of 25 claims, 13 are reproduced, 11 are not, and 1 is blocked. The final clean run passed, the entry's checks gave 0 errors, and nothing is committed. **One notebook sentence is slightly out of date** (see "Runtime and failures").

## 1. Outcomes

| Claim | Outcome | Key numbers |
|---|---|---|
| demographics-age-no-difference | reproduced | p .298 |
| fig1-prog-higher-in-lp | reproduced | 68.2 vs 135.1 pg/ml, p .048 |
| fig1-e2-similar | reproduced | p .233 |
| tab3-e2-prog-correlated | reproduced | r .336, p .018 |
| panas-no-difference | blocked | data missing |
| tab2-bisbas-no-group-difference | reproduced | p .648 to .744 |
| tab3-subscale-intercorrelations | reproduced | r .494, .527, .444, .287 |
| tab3-prog-bas-drive-trend | reproduced | r -.267, p .067 |
| tab3-no-other-hormone-correlations | reproduced | smallest p .170 |
| fig2-prog-moderates-e2-bis | reproduced | F 4.494, p .040; lost if any one of six women is left out |
[... 14 more lines not kept]
```

```
1	schema_version: 3
2	id: wang-2020-ovarian-01
3	datasets:
4	- archive: openneuro
5	  id: ds003114
6	  version: 1.0.1
7	  doi: 10.18112/openneuro.ds003114.v1.0.1
8	  relation: primary
9	paper: doi:10.1371/journal.pone.0237032
10	date: '2026-12-31'
11	entry: wang-2020-ovarian
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 994 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 20000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0fc7a39f-6099-4837-957c-bea94c98e91a/tool-results/bs36j605b.txt
```

```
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
the figure images, so counts printed only in figures are not held to a value.
Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
BK49's own dependence on session type could not. Cell type depends on session
type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 257 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +20001 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0fc7a39f-6099-4837-957c-bea94c98e91a/tool-results/bs36j605b.txt
```

```
equence for all 36 subjects, where the paper
says the acquisition was interleaved, and the scan of CON09 has 46 slices where
the others have 42. The mean five-choice movement time of PAT29 in
`participants.tsv` is 4405 with a median of 440.5, likely a misplaced decimal
point. In the paper's code, the linked C code belongs to the group's hybrid
model and sets J_NMDA to 0, so as it stands it does not run the model the
Methods describe. In the paper, the Results give a negative association between
reaction time and J in tumor regions, while the Discussion says that patients
who did worse had higher values, and the sentence on cognitive scores without
an association names one measure twice. The questions put to the paper's
authors are how J was tuned, with what step, window and number of rounds, and
how many subjects had their optimal G at the limit of 3; which regions were
counted as tumor in each patient; whether J in the two average variants of
Figure 2 was one number, one per region or, for Figure 2A, tuned anew for each
matrix; and which regions entered the tests of size and connections, and
whether they were pooled or averaged per patient.

The author's points on the protocol: seeds are set per claim, but one set of
simulations serves 23 claims, and the seed of `model-fit-mean` was used for all
of them; it does not say what to do when five full runs exceed the time limit,
[... 289 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 20000 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0fc7a39f-6099-4837-957c-bea94c98e91a/tool-results/bt4v2hoj1.txt
```

```
The attempt on Wang et al. 2020 is finished and handed over: of 25 claims, 13 are reproduced, 11 are not, and 1 is blocked. The final clean run passed, the entry's checks gave 0 errors, and nothing is committed. **One notebook sentence is slightly out of date** (see "Runtime and failures").

## 1. Outcomes

| Claim | Outcome | Key numbers |
|---|---|---|
| demographics-age-no-difference | reproduced | p .298 |
| fig1-prog-higher-in-lp | reproduced | 68.2 vs 135.1 pg/ml, p .048 |
| fig1-e2-similar | reproduced | p .233 |
| tab3-e2-prog-correlated | reproduced | r .336, p .018 |
| panas-no-difference | blocked | data missing |
| tab2-bisbas-no-group-difference | reproduced | p .648 to .744 |
| tab3-subscale-intercorrelations | reproduced | r .494, .527, .444, .287 |
| tab3-prog-bas-drive-trend | reproduced | r -.267, p .067 |
| tab3-no-other-hormone-correlations | reproduced | smallest p .170 |
| fig2-prog-moderates-e2-bis | reproduced | F 4.494, p .040; lost if any one of six women is left out |
| fig2-conditional-e2-bis-tendencies | reproduced | .348, -.232 |
| no-other-bisbas-moderation | reproduced | p .390 to .806 |
| rsfc-no-group-difference | reproduced* | every corrected p above .9 |
| tab4-prog-rsn-parietal-positive | not reproduced* | T 1.06, 0.94 |
[... 216 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +20001 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0fc7a39f-6099-4837-957c-bea94c98e91a/tool-results/bt4v2hoj1.txt
```

```
it depends on fail. BIS also has a cluster for the VTA, the reverse of the claimed pattern. |
| fig3-prog-vta-ofc-negative | not_reproduced, resting on an assumption | Cell 61: partial r = 0.000, zero-order r = -0.069 (p = 0.655). One non-deciding reading of 30 reproduces it (47 women, (c), O4 (b)). The interval, -0.359 to 0.232, still includes the printed r. |
| fig4-prog-moderates-e2-sn-dlpfc | not_reproduced | Cell 63: F = 0.071, p = 0.79. No reading reaches p < 0.05; the smallest p is 0.089. See B2 on how little n = 44 can show. |
| fig4-conditional-e2-sn-dlpfc | not_reproduced, resting on an assumption | Cell 65: -0.0139 (p = 0.508) and 0.0014 (p = 0.972). Four readings are partial, all under (c). |

**Blocked claim, checked in the archive.** The snapshot has 155 files:
- 49 T1 images, 49 BOLD images and 49 BOLD sidecars.
- Eight top-level files. The only table is `participants.tsv`.

The table's header has no affect column, and `participants.json`, the README and `dataset_description.json` do not mention PANAS. No part of the claim can be tested.

## B. Problems

1. **[affects a conclusion] The sample decides tab4-e2-rsn-negative** (`group_stats.subsets`, `LEAD`; cells 34 and 43).
   - The claims file specifies all 49 participants. The n = 44 sample is the author's own choice, stated as such.
   - Dropping the duplicated pair is well justified: the images are byte-identical and the sidecars have the same id.
   - Dropping the three cut runs is reasonable for frontal regions. However, cell 34 says they were found after a first look at the results.
   - The cuts are at the front, so they do not remove the left occipital cluster, which is significant at the deciding settings with 47 and with 49.
   - The conclusion must state this dependence and not give a flat "not reproduced".

[... 167 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24000 claims/wang-2020-ovarian.yaml
```

```
# Claims for Wang, Zhuang, Fu, Lei, Fan & Zhang (2020), "How ovarian hormones influence the
# behavioral activation and inhibition system through the dopamine pathway", PLoS ONE 15(8),
# e0237032, doi:10.1371/journal.pone.0237032, on OPENNEURO:ds003114.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (version pilot-20).
#
# Text read: the full text of the published article as served by PubMed Central (PMC7425921, JATS),
# in paper/10.1371-journal.pone.0237032.txt, with Tables 1 to 5 and all legends; and the four
# supplementary tables S1 to S4 (docx). No PDF and no images were supplied, so Figs 1 to 4 and
# S1 to S3 Figs were not seen; only their legends were read. Every number below is printed in the
# text, a table or a supplementary table.
# Code read: none. The paper links no analysis code. It names DPABI V3.2, SPM8, SPSS 19.0 and
# PROCESS (Model 1).
# The dataset's title and README were read (they cite this paper); its files were not looked at.
#
# DATA THE PAPER USED. 53 healthy right-handed women, 19 to 28 years; two excluded for head motion
# (2.5 mm or more, or 2.5 degrees or more) and two for a cycle longer than 30 days. 49 analysed, each
# scanned once, 25 in the late follicular phase (FP) and 24 in the mid-luteal phase (LP), between
# subjects. Per participant: age; menstrual phase group; salivary estradiol (E2) and progesterone
# (PROG) in pg/ml; PANAS positive (PA) and negative (NA) affect, each the mean of 10 items rated 1
[... 415 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +24001 claims/wang-2020-ovarian.yaml
```

```
ferent activation of brain regions were found between late FP and mid-LP
    groups after FWE correction in the RSFC analyses of VTA or bilateral SN.
  criterion: A claim of absence, judged on the paper's test, an independent t-test of the two groups
    on the RSFC maps of each seed (Methods, Whole brain resting-state functional connectivity
    analysis), both directions, cluster-level FWE p < 0.05, with the shared imaging method. The
    left and right SN are separate seeds (S1 Fig legend). The cluster-forming threshold is open
    (O1), and the best supported reading, voxel p < 0.001, is adopted for the judgement as an
    assumption, with p < 0.005 shown. Normalisation is open (O2). Whether age was a covariate is
    open, as "these analyses" in the Methods can cover the t-test or only the regressions; both are
    run, and the test without age decides, as an assumption, because the Methods name a plain
    independent t-test and mention age only after the regressions. Reproduced when no cluster is
    significant for any seed, not reproduced when one is, and resting on an assumption when the
    readings differ. The largest cluster and its corrected p are given per seed.
- id: tab4-prog-rsn-parietal-positive
  statement: Higher progesterone goes with stronger connectivity between the right SN and a right
    parietal cluster (postcentral gyrus and inferior parietal lobe).
  source: Results, Ovarian hormones, paragraph 1; Table 4; S2 Fig, panel C
  quote: Increased correlated coupling between the SN with inferior parietal lobe was associated
    with higher PROG levels.
  statistics:
[... 333 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn -i 'ds003114' targets | cut -c1-600; grep -n -m5 'catalystneuro' targets/dandisets.json | cut -c1-300; ls targets; cat summaries/README.md summaries/adams-2017-01.md summaries/aimon-2019-01.md summaries/aerts-2018-01.md; ls docs/pilot-notes | grep wang; git status --short
```

```
targets/openneuro.json:40488:   "id": "ds003114",
targets/openneuro.json:40490:   "url": "https://openneuro.org/datasets/ds003114/versions/1.0.1",
targets/openneuro.json:40491:   "doi": "10.18112/openneuro.ds003114.v1.0.1",
10:  "converted_by_catalystneuro": 52
38:   "catalystneuro": [
66:   "catalystneuro": [
95:   "catalystneuro": []
122:   "catalystneuro": []
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
[... 28 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/wang-2020-ovarian-01.md <<'E'
# wang-2020-ovarian, Wang et al. 2020

Thirteen claims reproduced on the dataset, one partially, ten not reproduced
and one blocked for missing data. Seven outcomes, all on imaging claims, rest on
an assumption, chiefly a cluster-forming threshold of voxel p < 0.001, a
normalisation through the T1 image and the choice of covariates, which the paper
leaves open. The first verification round agreed with 24 of the 25 outcomes and
gave `tab4-e2-rsn-negative` as partially reproduced where the record had not
reproduced; the author took it. The second round agreed with all 25 and nothing
was proposed after it, so there was no third round. It pins version 1.0.1. The
paper, Wang, Zhuang, Fu, Lei, Fan and Zhang, "How ovarian hormones influence the
behavioral activation and inhibition system through the dopamine pathway" (PLoS
ONE 15(8):e0237032), scans 49 women at rest, 25 in the late follicular and 24 in
the mid-luteal phase, and relates salivary estradiol (E2) and progesterone
(PROG), BIS/BAS scores and the connectivity of the VTA and substantia nigra
(SN). The claims were written from the full text and supplementary tables,
without the figure images; the paper links no code. Every claim could be tested
but the one on positive and negative affect, whose PANAS scores are not
deposited, and the imaging claims were tested on 44 or 47 of the 49 women, with
SPM8 and DPABI replaced by code written after SPM's algorithms and by ANTs,
whose equivalence is untested. The eleven claims on age, hormones and scale
scores that could be tested all reproduce. The moderation by PROG of the
relation between E2 and BIS is among them (F = 4.494, p = 0.0396), but leaving
out any one of six women raises p to 0.05 or more, and without sub-223 it is
0.6857. The absence of a group difference in connectivity reproduces, with 56 of
60 readings agreeing. The negative relation of E2 with VTA connectivity to the
right inferior frontal gyrus reproduces (k = 127, peak T = -5.91), but there are
20 significant negative clusters where Table 4 lists one, and with mean grey
matter connectivity as a covariate the one left has p = 0.065 by permutation, so
a local effect is not established. Of the four clusters where E2 goes with
weaker right SN connectivity only the left occipital one is found (k = 36, p =
0.004), with 47 women; it is lost with 44 (p = 0.328) and without any one of
sub-121, sub-238 and sub-224. The parietal cluster for PROG is not found in the
deciding reading, and the PROG correlation with the VTA-OFC pair is absent
(zero-order r = -0.069 against -0.283, with a 95% interval of -0.359 to 0.232
that includes the printed value). None of the 30 readings finds any of the BIS
or BAS clusters of Table 5. The moderation by PROG of the relation between E2
and SN-dlPFC connectivity is not reproduced (F = 0.071, p = 0.791, against
11.129), but 44 women without sub-223 can show little; with all files p = 0.133,
and the interval includes the effect the paper implies. Round 1 found that the
sample decides the right SN outcome, that the E2 effect on the VTA is widespread
and that two of the three normalisations are poorly aligned, by 6 mm or more in
11 and 13 of 48 recordings; in reply the three runs with part of the brain cut
away were kept where they have signal at every printed place, a rule adopted
after the results were known, and tests of specificity, permutation tests and
27-voxel seeds were added. Round 2 found that the wording of a partly local
effect was not supported and that the EPI normalisation looked invalid for the
cut runs; a permutation test and an overlay confirmed both. One question went to
a reader in `questions/wang-2020-ovarian.yaml`, on a p-value noted in the claims
file, and no outcome depends on it. The first clean run showed that antspyx
ignores its seed argument, which was fixed. The notebook took 50 minutes at
first. In the second revision one full run was lost to a one-hour command limit,
and the last ran without an error in 64 minutes, over the 60 that
`tools/entry.py` allows, so the command reported a failure for time alone; some
readings with the EPI normalisation came out slightly different from the run
before, for a reason not found, and no deciding value moved.

Participants sub-223 and sub-232 hold the same recording (critical): their BOLD
runs are identical byte for byte once uncompressed, and so are their T1 images,
though `participants.tsv` lists two women of different age, hormone levels (PROG
452.56 and 20.05 pg/ml) and scores. At least one woman's images are missing, and
as the sidecars are identical in all 60 fields, nothing in the files says whose
the recording is; both women were left out of the deciding imaging analyses. In
the functional images of sub-117, sub-121 and sub-238 a block of the front of
the brain is set to zero, most likely by the defacing, so that 48 to 56% of
their voxels are zero, against 27% at most in the other runs, and prefrontal
regions the paper analyses are affected (major). The PANAS scores are not in the
dataset (major). The other findings on the data are minor. 26 of the 49
functional runs started outside 12:00 to 19:00, where the paper says all
sessions were held between those hours to control for the time of day in the
hormone levels. The functional voxels are 3.44 x 3.44 x 4.2 mm with a 220 mm
field of view, where the paper states 3 x 3 x 3.5 mm and 384 mm.
`participants.json` describes five columns that `participants.tsv` does not have
under those names, and the sidecars of the task-rest runs give the task name as
BAS/BIS. In the paper, Table 3 pairs the partial r of PROG with BAS drive
(-0.267) with the p of the zero-order correlation (0.061), and S2 Table gives
the effect of E2 at PROG 339.244 as 0.365, where the data give 0.348. Four
questions are put to the paper's authors: which cluster-forming threshold was
used; which method, template and voxel size brought the images to MNI space, and
at what point; which covariates the voxelwise hormone regressions, the VTA-OFC
correlation and the group comparison had; and whether the strength of a region
pair was taken from the seed's map or from the correlation of the two regions'
signals.

The author's points on the protocol: it does not say what to do when the owner
of a duplicated recording is unknown, and both women were left out with the
alternatives shown; it has no guidance on images damaged by defacing, and those
runs were excluded with the results including them shown; five seeds are not
feasible for a 50-minute pipeline, and one was run in full; it has no seed rule
for steps shared by several claims, and the paper key plus "registration" was
used; the claims file fixes the threshold though the printed tables do not
settle it, and the affected outcomes were marked as assumed; it does not cover a
claim whose parent claims fail, which was marked not reproduced and not blocked;
the choice of participants is a reading the claims file does not foresee, and it
was reported alongside the others; any change of wording forces a full rerun,
which is hard to fit with checking conclusions against a long run; and the
one-hour limit is tight for 49 participants under three normalisations, so
registrations were run at 2 mm.
E
cat > summaries/wang-2020-ovarian-01.md <<'E'
The paper's main behavioral finding held up in this data, but most of its brain connectivity findings did not. Progesterone moderated the relation between estradiol and behavioral inhibition (BIS) scores, though leaving out any one of six women removes the effect. Higher estradiol went with weaker VTA connectivity to the inferior frontal gyrus, but within a widespread decrease, and only one of its four right substantia nigra clusters was found. The links of BIS, behavioral activation and progesterone with midbrain connectivity did not reproduce, perhaps because the original imaging software was replaced by an untested equivalent. Progesterone's moderation of nigra-dlPFC connectivity did not reproduce either, but it hinges on a woman whose scan is deposited under two participants.
E
wc -w summaries/wang-2020-ovarian-01.md; grep -nE '—|–|rather|\*\*' docs/pilot-notes/wang-2020-ovarian-01.md summaries/wang-2020-ovarian-01.md; git status --short docs summaries
grep -n -i 'abstract' -A3 transcripts/wang-2020-ovarian/claims-report.md | head
```

```
118 summaries/wang-2020-ovarian-01.md
?? docs/pilot-notes/wang-2020-ovarian-01.md
?? summaries/wang-2020-ovarian-01.md
37:- The abstract states the E2 and BIS correlations as found, but the Results give only non-significant tendencies (p = 0.066 and 0.170).
38-
39-**Missing**
40-- No PDF or images were supplied, so I did not see Figs 1 to 4 or S1 to S3 Figs. No claim needed them.
```

**Agent calls Bash**

```bash
sed -i 's/only one of its four right substantia nigra clusters was found/only one of the four reported right substantia nigra clusters was found/; s/replaced by an untested equivalent/replaced by code not checked against it/; s/, perhaps because/, perhaps because/; s/did not reproduce either, but it hinges/also failed, but it hinges/' summaries/wang-2020-ovarian-01.md; wc -w summaries/*ovarian-01.md; cat summaries/wang-2020-ovarian-01.md
```

```
119 summaries/wang-2020-ovarian-01.md
The paper's main behavioral finding held up in this data, but most of its brain connectivity findings did not. Progesterone moderated the relation between estradiol and behavioral inhibition (BIS) scores, though leaving out any one of six women removes the effect. Higher estradiol went with weaker VTA connectivity to the inferior frontal gyrus, but within a widespread decrease, and only one of the four reported right substantia nigra clusters was found. The links of BIS, behavioral activation and progesterone with midbrain connectivity did not reproduce, perhaps because the original imaging software was replaced by code not checked against it. Progesterone's moderation of nigra-dlPFC connectivity also failed, but it hinges on a woman whose scan is deposited under two participants.
```

**Agent**

I wrote the notes in `docs/pilot-notes/wang-2020-ovarian-01.md` and the summary in `summaries/wang-2020-ovarian-01.md` (119 words). No other file was changed and nothing was committed. `ds003114` has no entry in `targets/dandisets.json` (it is listed in `targets/openneuro.json`), so there was no `catalystneuro` field to read and the notes say nothing about a conversion.

## Notes

# wang-2020-ovarian, Wang et al. 2020

Thirteen claims reproduced on the dataset, one partially, ten not reproduced and one blocked for missing data. Seven outcomes, all on imaging claims, rest on an assumption, chiefly a cluster-forming threshold of voxel p < 0.001, a normalisation through the T1 image and the choice of covariates, which the paper leaves open. The first verification round agreed with 24 of the 25 outcomes and gave `tab4-e2-rsn-negative` as partially reproduced where the record had not reproduced; the author took it. The second round agreed with all 25 and nothing was proposed after it, so there was no third round. It pins version 1.0.1. The paper, Wang, Zhuang, Fu, Lei, Fan and Zhang, "How ovarian hormones influence the behavioral activation and inhibition system through the dopamine pathway" (PLoS ONE 15(8):e0237032), scans 49 women at rest, 25 in the late follicular and 24 in the mid-luteal phase, and relates salivary estradiol (E2) and progesterone (PROG), BIS/BAS scores and the connectivity of the VTA and substantia nigra (SN). The claims were written from the full text and supplementary tables, without the figure images; the paper links no code. Every claim could be tested but the one on positive and negative affect, whose PANAS scores are not deposited, and the imaging claims were tested on 44 or 47 of the 49 women, with SPM8 and DPABI replaced by code written after SPM's algorithms and by ANTs, whose equivalence is untested. The eleven claims on age, hormones and scale scores that could be tested all reproduce. The moderation by PROG of the relation between E2 and BIS is among them (F = 4.494, p = 0.0396), but leaving out any one of six women raises p to 0.05 or more, and without sub-223 it is 0.6857. The absence of a group difference in connectivity reproduces, with 56 of 60 readings agreeing. The negative relation of E2 with VTA connectivity to the right inferior frontal gyrus reproduces (k = 127, peak T = -5.91), but there are 20 significant negative clusters where Table 4 lists one, and with mean grey matter connectivity as a covariate the one left has p = 0.065 by permutation, so a local effect is not established. Of the four clusters where E2 goes with weaker right SN connectivity only the left occipital one is found (k = 36, p = 0.004), with 47 women; it is lost with 44 (p = 0.328) and without any one of sub-121, sub-238 and sub-224. The parietal cluster for PROG is not found in the deciding reading, and the PROG correlation with the VTA-OFC pair is absent (zero-order r = -0.069 against -0.283, with a 95% interval of -0.359 to 0.232 that includes the printed value). None of the 30 readings finds any of the BIS or BAS clusters of Table 5. The moderation by PROG of the relation between E2 and SN-dlPFC connectivity is not reproduced (F = 0.071, p = 0.791, against 11.129), but 44 women without sub-223 can show little; with all files p = 0.133, and the interval includes the effect the paper implies. Round 1 found that the sample decides the right SN outcome, that the E2 effect on the VTA is widespread and that two of the three normalisations are poorly aligned, by 6 mm or more in 11 and 13 of 48 recordings; in reply the three runs with part of the brain cut away were kept where they have signal at every printed place, a rule adopted after the results were known, and tests of specificity, permutation tests and 27-voxel seeds were added. Round 2 found that the wording of a partly local effect was not supported and that the EPI normalisation looked invalid for the cut runs; a permutation test and an overlay confirmed both. One question went to a reader in `questions/wang-2020-ovarian.yaml`, on a p-value noted in the claims file, and no outcome depends on it. The first clean run showed that antspyx ignores its seed argument, which was fixed. The notebook took 50 minutes at first. In the second revision one full run was lost to a one-hour command limit, and the last ran without an error in 64 minutes, over the 60 that `tools/entry.py` allows, so the command reported a failure for time alone; some readings with the EPI normalisation came out slightly different from the run before, for a reason not found, and no deciding value moved.

Participants sub-223 and sub-232 hold the same recording (critical): their BOLD runs are identical byte for byte once uncompressed, and so are their T1 images, though `participants.tsv` lists two women of different age, hormone levels (PROG 452.56 and 20.05 pg/ml) and scores. At least one woman's images are missing, and as the sidecars are identical in all 60 fields, nothing in the files says whose the recording is; both women were left out of the deciding imaging analyses. In the functional images of sub-117, sub-121 and sub-238 a block of the front of the brain is set to zero, most likely by the defacing, so that 48 to 56% of their voxels are zero, against 27% at most in the other runs, and prefrontal regions the paper analyses are affected (major). The PANAS scores are not in the dataset (major). The other findings on the data are minor. 26 of the 49 functional runs started outside 12:00 to 19:00, where the paper says all sessions were held between those hours to control for the time of day in the hormone levels. The functional voxels are 3.44 x 3.44 x 4.2 mm with a 220 mm field of view, where the paper states 3 x 3 x 3.5 mm and 384 mm. `participants.json` describes five columns that `participants.tsv` does not have under those names, and the sidecars of the task-rest runs give the task name as BAS/BIS. In the paper, Table 3 pairs the partial r of PROG with BAS drive (-0.267) with the p of the zero-order correlation (0.061), and S2 Table gives the effect of E2 at PROG 339.244 as 0.365, where the data give 0.348. Four questions are put to the paper's authors: which cluster-forming threshold was used; which method, template and voxel size brought the images to MNI space, and at what point; which covariates the voxelwise hormone regressions, the VTA-OFC correlation and the group comparison had; and whether the strength of a region pair was taken from the seed's map or from the correlation of the two regions' signals.

The author's points on the protocol: it does not say what to do when the owner of a duplicated recording is unknown, and both women were left out with the alternatives shown; it has no guidance on images damaged by defacing, and those runs were excluded with the results including them shown; five seeds are not feasible for a 50-minute pipeline, and one was run in full; it has no seed rule for steps shared by several claims, and the paper key plus "registration" was used; the claims file fixes the threshold though the printed tables do not settle it, and the affected outcomes were marked as assumed; it does not cover a claim whose parent claims fail, which was marked not reproduced and not blocked; the choice of participants is a reading the claims file does not foresee, and it was reported alongside the others; any change of wording forces a full rerun, which is hard to fit with checking conclusions against a long run; and the one-hour limit is tight for 49 participants under three normalisations, so registrations were run at 2 mm.

## Summary

The paper's main behavioral finding held up in this data, but most of its brain connectivity findings did not. Progesterone moderated the relation between estradiol and behavioral inhibition (BIS) scores, though leaving out any one of six women removes the effect. Higher estradiol went with weaker VTA connectivity to the inferior frontal gyrus, but within a widespread decrease, and only one of the four reported right substantia nigra clusters was found. The links of BIS, behavioral activation and progesterone with midbrain connectivity did not reproduce, perhaps because the original imaging software was replaced by code not checked against it. Progesterone's moderation of nigra-dlPFC connectivity also failed, but it hinges on a woman whose scan is deposited under two participants.

## End of run

14 turns, 1 minutes, $1.02 at API prices, result: success.
