# uhlmann-2020 · recorder · run 52044933862

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5) docs/pilot-notes/knierim-2000-02.md; do echo "== $f"; cat $f; echo; done; python tools/readme_row.py uhlmann-2020; ls -la transcripts/uhlmann-2020 summaries claims/uhlmann-2020.yaml attempts/uhlmann-2020*; wc -c attempts/uhlmann-2020-01.yaml; grep -n -B5 -A25 2621302 targets/dandisets.json
```

**Agent calls Bash**

```bash
cat claims/uhlmann-2020.yaml; cat transcripts/uhlmann-2020/author-report.md
```

```
<persisted-output>
Output too large (81.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7b5cb04e-484b-478f-8c3c-5f0d79bdaf05/tool-results/bm8mkpybv.txt

Preview (first 2KB):
== docs/pilot-notes/adams-2017-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
[... 14 more lines not kept]
```

```
<persisted-output>
Output too large (48.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7b5cb04e-484b-478f-8c3c-5f0d79bdaf05/tool-results/bmzfe51qw.txt

Preview (first 2KB):
# Claims for Uhlmann et al. (2020), "Seeing your own or someone else's hand moving in accordance
# with your action: The neural interaction of agency and hand identity", Human Brain Mapping,
# doi:10.1002/hbm.24958. The paper names one dataset, Zenodo 2621302.
#
# Provenance. Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md. No data or file of the dataset was seen, only
# its title and description on the archive ("Data supporting the findings of the publication", with
# details said to be in a readme file).
#
# Text read. The published open-access article as served by Europe PMC (PMC7268012, JATS XML
# flattened), in paper/10.1002-hbm.24958.txt, with the text of the supplement (Appendix S1,
# HBM-41-2474-s001.docx) at the end of that file. No PDF was supplied, so the plots of the main
# figures were not seen, only their legends. Video S1 is a demonstration of the task and was not
# seen. No claim rests on a value read from a plot.
#
# Code. The paper links no analysis code. It names SPM12, Psignifit4 and SPSS24. Where a criterion
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/uhlmann-2020-01.yaml"
}
```

```
1	schema_version: 3
2	id: uhlmann-2020-01
3	datasets:
4	- archive: zenodo
5	  id: '2621302'
6	  version: '2621302'
7	  doi: 10.5281/zenodo.2621302
8	  relation: primary
9	paper: doi:10.1002/hbm.24958
10	date: 2026-12-27
11	entry: uhlmann-2020
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 800 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/readme_row.py uhlmann-2020; ls transcripts/uhlmann-2020 summaries | head -40; python - <<'E'
import json
def f(o,p=''):
    if isinstance(o,dict):
        if '2621302' in json.dumps({k:v for k,v in o.items() if not isinstance(v,(list,dict))}): print(p,json.dumps(o,indent=1)[:4000])
        for k,v in o.items(): f(v,p+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): f(v,p+'/%d'%i)
f(json.load(open('targets/dandisets.json')))
E
head -c 9000 transcripts/uhlmann-2020/author-report.md; wc transcripts/uhlmann-2020/*
```

```
| [ZENODO:2621302](https://zenodo.org/records/2621302) | [Uhlmann et al. 2020](https://doi.org/10.1002/hbm.24958) | 23 | 0 | 0 | 2 | [`uhlmann-2020`](entries/uhlmann-2020) |
summaries:
README.md
adams-2017-01.md
agarwal-2018-01.md
aimon-2019-01.md
alasfour-2024-01.md
ali-2023-01.md
allen-2026-01.md
alonso-2020-01.md
alvarez-estevez-2022-01.md
amjad-2025-01.md
amjad-2025-02.md
anderson-2025-01.md
andreassen-2022-01.md
andrews-2024-01.md
arbabi-2023-02.md
armstrong-2026-01.md
arsenault-2019-01.md
asari-2009-01.md
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do wc -w $f; done; f=($(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5)); cat ${f[0]} ${f[1]} ${f[2]}
```

```
1134 docs/pilot-notes/adams-2017-01.md
1227 docs/pilot-notes/agarwal-2018-01.md
1230 docs/pilot-notes/aimon-2019-01.md
1255 docs/pilot-notes/alasfour-2024-01.md
1260 docs/pilot-notes/ali-2023-01.md
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
[... 276 more lines not kept]
```

**Agent calls Bash**

```bash
f=($(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5)); cat ${f[3]} ${f[4]}; head -5 docs/pilot-notes/knierim-2000-02.md; for s in $(ls -t summaries/* | head -3); do echo "== $s"; cat $s; done
```

```
# alasfour-2024, Alasfour et al. 2024

One claim reproduced on the dataset and one not reproduced; the 28 claims that
also use the electrode-to-ROI projection matrices of Peterson et al. (2021a) on
Figshare (`with_inputs`) are counted apart, with 19 reproduced and 9 partially
reproduced, and the link claim `roi-projection-link`, which the author added,
is partially reproduced. No claim is blocked. 28 outcomes rest on an
assumption, the main reading of the details the paper leaves open, and many on
a criterion met under few of the readings. The first verification round agreed
with all 31 outcomes but raised problems that bore on them; in reply three
outcomes changed, and the second round agreed with all 31. Nothing was proposed
after it, so there was no third round. It pins version 0.220127.0436. The
paper, Alasfour and Gilja, "Consistent spectro-spatial features of human ECoG
successfully decode naturalistic behavioral states" (Front. Hum. Neurosci.
18:1388267), decodes talking against watching TV with LDA from the band power
(theta, alpha, beta, low and high gamma) of eight regions in five AJILE12
participants, and reports that inferior temporal high gamma decodes best at
69%, that region and band both affect accuracy with no interaction, which
bands rise and fall during talking, a three-class analysis with using
electronics, and per-participant accuracies above 70% when regions are
[... 190 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 claims/uhlmann-2020.yaml
```

```
# Claims for Uhlmann et al. (2020), "Seeing your own or someone else's hand moving in accordance
# with your action: The neural interaction of agency and hand identity", Human Brain Mapping,
# doi:10.1002/hbm.24958. The paper names one dataset, Zenodo 2621302.
#
# Provenance. Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md. No data or file of the dataset was seen, only
# its title and description on the archive ("Data supporting the findings of the publication", with
# details said to be in a readme file).
#
# Text read. The published open-access article as served by Europe PMC (PMC7268012, JATS XML
# flattened), in paper/10.1002-hbm.24958.txt, with the text of the supplement (Appendix S1,
# HBM-41-2474-s001.docx) at the end of that file. No PDF was supplied, so the plots of the main
# figures were not seen, only their legends. Video S1 is a demonstration of the task and was not
# seen. No claim rests on a value read from a plot.
#
# Code. The paper links no analysis code. It names SPM12, Psignifit4 and SPSS24. Where a criterion
# below refers to the defaults of Psignifit4, they were read in that toolbox's own repository
# (https://github.com/wichmann-lab/psignifit, commit 5f7241f6288c7dd3e1b34353118ca919ad28e51b,
# psignifit.m and getThreshold.m). That is third-party software, not the paper's code, and the
# paper does not state its version or options.
[... 482 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/uhlmann-2020/{author-revise-1-report,author-revise-2-report,claims-check-report,claims-report,verifier-1-report,verifier-2-report}.md
```

```
Round 1 is answered and recorded for `uhlmann-2020-01`. No outcome changed: 23 claims stay reproduced and 2 stay blocked, and the verifier agreed with all 25. `entry.py all` finished with 0 errors, and I checked the main numbers behind the conclusions against the new run. Nothing is committed.

**Added**
- **Partial test of `table1-active-over-passive-none` (problem 2).**
  - The verifier's √2 approximation tracks the deposited map (r = 0.997) but gives T values a third too small.
  - I fitted the two coefficients to the maps instead, and the fit matches the deposited passive over active map to 0.000002.
  - In the 26,595 voxels where both baseline maps have a value, the largest T for active over passive is 2.805, below the 3.185 threshold.
  - This does not contradict the claim. It stays blocked because the contrast is unknown in 68.6% of the atlas voxels.
- **AAL atlas releases (problem 10).** Every region an outcome uses has the same voxels in both releases.
- **Requested printouts.** The notebook now shows all files in the three zips, the readme's column and slope definitions, the package versions, and excluded trials against missing durations. Reading the readme added `pypdf` to the locked requirements.

**Corrected**
- **`slope-no-effects` (problem 1).** The text now says the absence of a hand identity effect is not stable to the fit. On the standard deviation, the paper's own definition of slope, one of the two refits gives F = 4.39, p = .048.
- **`passive-over-active-visual-areas` (problem 3).** The text now says the outcome rests on one voxel in the left cuneus, and that a minimum of 5 or 10 voxels would make it partial.
- **`fig5b-interaction-pattern` (problems 5 and 6).** The text now gives the five clusters where the other hand shows no suppression, and states the two assumptions the claims file asks for.
- **Smaller fixes.** I corrected the helper's docstring, the statement that active over passive could not be examined at all, and finding 1. The summar
[... 293 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28000 claims/uhlmann-2020.yaml; cat summaries/README.md
```

```
opening
    comment) with peak T and size within tolerance, and the first has voxels in the left
    hippocampus, amygdala and parahippocampal regions of the AAL atlas. Partially reproduced when at
    least one cluster is found but another part fails. Not reproduced when none is found.
- id: table1-self-over-other
  statement: Seeing the own hand gives more activation than seeing someone else's hand in a cluster
    in the calcarine region of both hemispheres that extends to the left lingual gyrus.
  source: Results, Main effects of agency and hand identity, paragraph 2; Table 1, Self > Other
  quote: The opposite contrast [(active self + passive self) > (active other + passive other)]
    revealed a significant cluster in the bilateral calcarine gyrus, extending to the left lingual
    gyrus.
  statistics:
  - test: t contrast in a flexible factorial model, self over other
    statistic: peak T = 6.63 (right calcarine sulcus)
    p: 0.05
    p_relation: "<"
    corrected: Monte-Carlo cluster extent, voxel p < .001, at least 83 voxels
    n: 23 participants
  expected:
  - quantity: peak T, right calcarine sulcus (10, -94, 10)
[... 276 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i 2621302 -r targets | cut -c1-1500; grep -n -i uhlmann -r targets | cut -c1-600; head -c 1200 targets/dandisets.json; ls targets; grep -rl "not listed\|targets/" docs/pilot-notes | head
```

```
targets/zenodo.json:456:   "id": "2621302",
targets/zenodo.json:458:   "url": "https://zenodo.org/records/2621302",
targets/zenodo.json:459:   "doi": "10.5281/zenodo.2621302",
targets/zenodo.json:460:   "published_version": "2621302",
targets/zenodo.json:464:    "2621302"
targets/zenodo.json:471:   "description": "Data relative to the following publication:\n\nUhlmann, L., Pazen, M., van Kemenade, B. M., Steinstr&auml;ter, O., Harris, L. R., Kircher, T., Straube, B. (2020). Seeing your own or someone else&#39;s hand moving in accordance with your action: The neural interaction of agency and hand identity. Human Brain Mapping. DOI: 10.1002/hbm.24958\n\n&nbsp;\n\nDetails are specified in the readme file.",
{
 "schema_version": 1,
 "generated": "2026-12-21T00:16:19+00:00",
 "source": "https://api.dandiarchive.org/api",
 "counts": {
  "public_dandisets": 698,
  "with_a_paper": 425,
  "with_a_published_version": 376,
  "papers": 411,
  "converted_by_catalystneuro": 52
 },
 "targets": [
  {
   "dandiset": "000003",
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 440,500p targets/zenodo.json | cut -c1-500
cat > docs/pilot-notes/uhlmann-2020-01.md <<'E'
# uhlmann-2020, Uhlmann et al. 2020

23 claims reproduced on the dataset, none partially, none not reproduced and
two blocked for missing data. No outcome rests on an assumption. Both
verification rounds agreed with all 25 outcomes, and nothing was proposed after
the second, so there was no third round. It pins Zenodo record 2621302. The
paper, Uhlmann et al., "Seeing your own or someone else's hand moving in
accordance with your action: The neural interaction of agency and hand
identity" (Human Brain Mapping, doi:10.1002/hbm.24958), has 23 participants
judge whether the video of a moving hand, their own or someone else's, lags
behind an active or a passive hand movement during fMRI, and reports that
delays are harder to detect in active movements, that active movements give
less BOLD activation than passive ones, and that this suppression is stronger
for the own hand in parietal, frontal and temporal areas. The claims were
written from the open access full text and the supplement, without the plots of
the figures; the paper links no analysis code. The behavioural claims could be
tested on the authors' deposited fits, with refits from the raw answers as a
check, and on the deposited durations and ratings. The fMRI claims could be
tested only against the authors' own thresholded group maps and eigenvariates,
so their outcomes show that the deposit matches the paper's tables and not that
the group analysis repeats. Thresholds are 228.8 ms for active and 183.1 ms for
passive movements (F = 20.762, p = .0002), the effect holds for each hand, and
neither hand identity (p = .671) nor the interaction (p = .332) is significant.
Both refit readings, asymptotes free or fixed at 0, give the same conclusions
on thresholds, though with fixed asymptotes F for agency (24.06) is outside
tolerance. `slope-no-effects` reproduces on the deposited slopes (p = .398,
.125 and .320), but on the standard deviations of the refits, the paper's own
definition of the slope, hand identity gives p = .086 with free and p = .048
with fixed asymptotes, so the absence of that effect is not stable to the fit.
Every peak, T and cluster size of the passive over active, other over self and
interaction maps is as printed, and the interaction map holds the eight
clusters of Table 2 and no other. `passive-over-active-visual-areas` rests on
one voxel in the left cuneus, and with a minimum of 5 or 10 voxels per region
it would be partially reproduced. In `fig5b-interaction-pattern` passive minus
active is positive for the own hand in all eight clusters and negative for the
other hand in five. The blocked claims are the two reverse contrasts of Table
1, `table1-active-over-passive-none` and `table1-self-over-other`. Round 1
found that the notebook had not tried the two baseline maps on the first of
these, that the conclusions had to state the p = .048 and the mismatch in the
definition of the slope, and that the single cuneus voxel had to be given with
its outcome; in reply a partial test was added, in which no voxel of the 26,595
with both baseline values passes the threshold of 3.185 (largest T 2.805), which
does not contradict the claim but cannot confirm it, as the contrast is unknown
in the rest of the brain. Round 2 found seven sentences the outputs did not
support, none affecting an outcome, which were corrected. The author asked a
reader no questions. The notebook ran in 250 s at first, about 225 s of it for
the 188 refits, and in 242 s and 260 s in the last two runs. During development
one test script and one patch script failed and were fixed; in the second
revision two full runs failed because GitHub refused the download of the AAL
atlas with 503 errors, and the loader now tries up to five times. Two of the
repository's own test files could not be run, as `pytest` is not installed.

The dataset holds five group T maps, thresholded at T = 3.185 and 83 voxels with
every other value blank, and no image of any participant, neither the contrast
images that enter the group model nor the functional data, and the maps of
active over passive and self over other are not deposited (major). The group
analysis cannot be repeated, the self over other finding cannot be tested, and
the absence of clusters for active over passive can be tested only in part of
the brain. The other findings on the data are minor. The eigenvariate file
`MedFG_left.txt` is named for the left hemisphere, but the one medial frontal
cluster of the interaction map peaks on the right (4, 54, -14), with 82 voxels
right of the midline, 3 left and 13 on it, and Table 2 lists it as right. The
deposited preparatory fit of participant 4, passive other, counts a trial that
the raw file marks as excluded; the deposited threshold is 255.2 ms, and a refit
gives 255.1 with the trial and 246.5 without it. In the paper, the treatment of
the asymptotes in Psignifit4, its options and its version are not stated: 87 of
the 92 thresholds of the fMRI session are within 2 ms of the deposited ones with
both asymptotes free and 86 with both fixed at 0, and neither reading gives them
all. The Methods call the slopes standard deviations, while the deposited
slopes, whose ANOVAs give the printed F values, are derivatives at the
threshold. The supplement prints a partial omega squared of 0.089 for hand
identity on the preparatory slopes, which is the partial eta squared, where its
F gives 0.045. Supplementary Table 2 gives the coordinate (48, -22, 20) for both
the right Rolandic operculum (T = 6.36) and the right postcentral gyrus (T =
6.28), and in the deposited map the maximum with T = 6.28 is at (54, -22, 48).
One question is put to the paper's authors: how the asymptotes were treated in
Psignifit4, with which options, and whether these differed between fits.

The author's points on the protocol: it does not say whether a deposited group
map can test a claim whose criterion describes the full pipeline, and the maps
were used with the limit recorded as a deviation; the `with_labels` rules do not
fit a standard atlas that the criteria need while the claims are marked `data:
dataset`, and the AAL atlas was listed under `inputs`, pinned to a commit and
checked against every printed peak; the claims file lets the deposited fits
decide where the protocol asks for the outcome all readings give, and the claims
file was followed with the disagreement reported; the slope criterion asks for
standard deviations where the deposited slopes are derivatives, and both were
tested; the fig5b criterion states two assumptions that the deposited
eigenvariates made unnecessary, so `assumed` was not set; and no finding kind
fits a fit that includes an excluded trial, so `other` was used.
E
cat > summaries/uhlmann-2020-01.md <<'E'
The main behavioural finding held up in this data, and the main imaging findings match the authors' deposited group maps, though the group analysis could not be rerun without participants' images. Delays were harder to detect in active than in passive movements (thresholds of 229 against 183 ms), whichever hand was seen. The maps show less activation for active movements, and a stronger reduction for the own hand in parietal, frontal and temporal areas, as reported. Stronger visual activation for the own hand could not be tested, and the absence of any increase for active movements only in part of the brain, because those maps are not deposited. The minor claims held, though the absence of a hand effect on slopes depends on how the curves are fitted.
E
wc -w docs/pilot-notes/uhlmann-2020-01.md summaries/uhlmann-2020-01.md; grep -nE '—|–|\brather\b|\*\*' docs/pilot-notes/uhlmann-2020-01.md summaries/uhlmann-2020-01.md; awk 'length>80' docs/pilot-notes/uhlmann-2020-01.md; git status --short
```

```
"approaches": [],
   "keywords": [
    "EEG brain-computer interface movement decoding"
   ],
   "papers": [
    {
     "doi": "10.1038/s41598-019-43594-9",
     "title": "Attempted Arm and Hand Movements can be Decoded from Low-Frequency EEG from Persons with Spinal Cord Injury",
     "relation": "isSupplementTo",
     "resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "2621302",
   "name": "Data supporting the findings of the publication: \"Seeing your own or someone else's hand moving in accordance with your action: The neural interaction of agency and hand identity\"",
   "url": "https://zenodo.org/records/2621302",
   "doi": "10.5281/zenodo.2621302",
[... 57 more lines not kept]
```

**Agent calls Bash**

```bash
cat > summaries/uhlmann-2020-01.md <<'E'
The main behavioural finding held up in this data, and most main imaging findings match the authors' deposited group maps, though the group analysis could not be rerun without participants' images. Delays were harder to detect in active than in passive movements (thresholds of 229 against 183 ms), whichever hand was seen. The maps show less activation for active movements, with a stronger reduction for the own hand in parietal, frontal and temporal areas. Stronger visual activation for the own hand, and the absence of any increase for active movements, could not be tested because those maps are not deposited. The minor claims held, though the missing hand effect on slopes depends on how the curves are fitted.
E
wc -w summaries/uhlmann-2020-01.md
python -c "
import json
print([ (t['id'],t.get('catalystneuro')) for t in json.load(open('targets/zenodo.json'))['targets'] if t['id']=='2621302'])"
git status --short docs summaries
```

```
118 summaries/uhlmann-2020-01.md
[('2621302', [])]
?? docs/pilot-notes/uhlmann-2020-01.md
?? summaries/uhlmann-2020-01.md
```

**Agent**

I wrote both files and changed nothing else. This dataset has no entry in `targets/dandisets.json`. Its entry is in `targets/zenodo.json`, where the `catalystneuro` field is empty, so the notes have no conversion sentence.

`docs/pilot-notes/uhlmann-2020-01.md`:

# uhlmann-2020, Uhlmann et al. 2020

23 claims reproduced on the dataset, none partially, none not reproduced and two blocked for missing data. No outcome rests on an assumption. Both verification rounds agreed with all 25 outcomes, and nothing was proposed after the second, so there was no third round. It pins Zenodo record 2621302. The paper, Uhlmann et al., "Seeing your own or someone else's hand moving in accordance with your action: The neural interaction of agency and hand identity" (Human Brain Mapping, doi:10.1002/hbm.24958), has 23 participants judge whether the video of a moving hand, their own or someone else's, lags behind an active or a passive hand movement during fMRI, and reports that delays are harder to detect in active movements, that active movements give less BOLD activation than passive ones, and that this suppression is stronger for the own hand in parietal, frontal and temporal areas. The claims were written from the open access full text and the supplement, without the plots of the figures; the paper links no analysis code. The behavioural claims could be tested on the authors' deposited fits, with refits from the raw answers as a check, and on the deposited durations and ratings. The fMRI claims could be tested only against the authors' own thresholded group maps and eigenvariates, so their outcomes show that the deposit matches the paper's tables and not that the group analysis repeats. Thresholds are 228.8 ms for active and 183.1 ms for passive movements (F = 20.762, p = .0002), the effect holds for each hand, and neither hand identity (p = .671) nor the interaction (p = .332) is significant. Both refit readings, asymptotes free or fixed at 0, give the same conclusions on thresholds, though with fixed asymptotes F for agency (24.06) is outside tolerance. `slope-no-effects` reproduces on the deposited slopes (p = .398, .125 and .320), but on the standard deviations of the refits, the paper's own definition of the slope, hand identity gives p = .086 with free and p = .048 with fixed asymptotes, so the absence of that effect is not stable to the fit. Every peak, T and cluster size of the passive over active, other over self and interaction maps is as printed, and the interaction map holds the eight clusters of Table 2 and no other. `passive-over-active-visual-areas` rests on one voxel in the left cuneus, and with a minimum of 5 or 10 voxels per region it would be partially reproduced. In `fig5b-interaction-pattern` passive minus active is positive for the own hand in all eight clusters and negative for the other hand in five. The blocked claims are the two reverse contrasts of Table 1, `table1-active-over-passive-none` and `table1-self-over-other`. Round 1 found that the notebook had not tried the two baseline maps on the first of these, that the conclusions had to state the p = .048 and the mismatch in the definition of the slope, and that the single cuneus voxel had to be given with its outcome; in reply a partial test was added, in which no voxel of the 26,595 with both baseline values passes the threshold of 3.185 (largest T 2.805), which does not contradict the claim but cannot confirm it, as the contrast is unknown in the rest of the brain. Round 2 found seven sentences the outputs did not support, none affecting an outcome, which were corrected. The author asked a reader no questions. The notebook ran in 250 s at first, about 225 s of it for the 188 refits, and in 242 s and 260 s in the last two runs. During development one test script and one patch script failed and were fixed; in the second revision two full runs failed because GitHub refused the download of the AAL atlas with 503 errors, and the loader now tries up to five times. Two of the repository's own test files could not be run, as `pytest` is not installed.

The dataset holds five group T maps, thresholded at T = 3.185 and 83 voxels with every other value blank, and no image of any participant, neither the contrast images that enter the group model nor the functional data, and the maps of active over passive and self over other are not deposited (major). The group analysis cannot be repeated, the self over other finding cannot be tested, and the absence of clusters for active over passive can be tested only in part of the brain. The other findings on the data are minor. The eigenvariate file `MedFG_left.txt` is named for the left hemisphere, but the one medial frontal cluster of the interaction map peaks on the right (4, 54, -14), with 82 voxels right of the midline, 3 left and 13 on it, and Table 2 lists it as right. The deposited preparatory fit of participant 4, passive other, counts a trial that the raw file marks as excluded; the deposited threshold is 255.2 ms, and a refit gives 255.1 with the trial and 246.5 without it. In the paper, the treatment of the asymptotes in Psignifit4, its options and its version are not stated: 87 of the 92 thresholds of the fMRI session are within 2 ms of the deposited ones with both asymptotes free and 86 with both fixed at 0, and neither reading gives them all. The Methods call the slopes standard deviations, while the deposited slopes, whose ANOVAs give the printed F values, are derivatives at the threshold. The supplement prints a partial omega squared of 0.089 for hand identity on the preparatory slopes, which is the partial eta squared, where its F gives 0.045. Supplementary Table 2 gives the coordinate (48, -22, 20) for both the right Rolandic operculum (T = 6.36) and the right postcentral gyrus (T = 6.28), and in the deposited map the maximum with T = 6.28 is at (54, -22, 48). One question is put to the paper's authors: how the asymptotes were treated in Psignifit4, with which options, and whether these differed between fits.

The author's points on the protocol: it does not say whether a deposited group map can test a claim whose criterion describes the full pipeline, and the maps were used with the limit recorded as a deviation; the `with_labels` rules do not fit a standard atlas that the criteria need while the claims are marked `data: dataset`, and the AAL atlas was listed under `inputs`, pinned to a commit and checked against every printed peak; the claims file lets the deposited fits decide where the protocol asks for the outcome all readings give, and the claims file was followed with the disagreement reported; the slope criterion asks for standard deviations where the deposited slopes are derivatives, and both were tested; the fig5b criterion states two assumptions that the deposited eigenvariates made unnecessary, so `assumed` was not set; and no finding kind fits a fit that includes an excluded trial, so `other` was used.

`summaries/uhlmann-2020-01.md`:

The main behavioural finding held up in this data, and most main imaging findings match the authors' deposited group maps, though the group analysis could not be rerun without participants' images. Delays were harder to detect in active than in passive movements (thresholds of 229 against 183 ms), whichever hand was seen. The maps show less activation for active movements, with a stronger reduction for the own hand in parietal, frontal and temporal areas. Stronger visual activation for the own hand, and the absence of any increase for active movements, could not be tested because those maps are not deposited. The minor claims held, though the missing hand effect on slopes depends on how the curves are fitted.

## End of run

13 turns, 1 minutes, $0.88 at API prices, result: success.
